from datetime import datetime

import pandas as pd
import streamlit as st

from src.pipelines.voice_pipeline import process_bulk_audio
from src.database.config import supabase
from src.components.dialog_attendance_results import show_attendance_result


@st.dialog("Voice attendance", width="large")
def voice_attendance_dialog(selected_subject_id):
    st.caption("Record students saying \"I am present\" one after another. "
               "Each voice is matched with the voice sample saved at registration.")

    audio_data = st.audio_input("Record classroom audio")

    if st.button("Check voices", use_container_width=True, type="primary", icon=":material/graphic_eq:"):
        if audio_data is None:
            st.warning("Please record the audio first.")
            return

        with st.spinner("Matching voices..."):
            enrolled_res = (
                supabase.table("subject_students")
                .select("*, students(*)")
                .eq("subject_id", selected_subject_id)
                .execute()
            )
            enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning("No students are enrolled in this subject yet.")
                return

            candidates_dict = {
                s["students"]["student_id"]: s["students"]["voice_embedding"]
                for s in enrolled_students
                if s["students"].get("voice_embedding")
            }

            if not candidates_dict:
                st.error("None of the enrolled students have a voice sample yet.")
                return

            detected_scores = process_bulk_audio(audio_data.read(), candidates_dict)

            results = []
            attendance_to_log = []
            current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

            for node in enrolled_students:
                student = node["students"]
                score = detected_scores.get(student["student_id"], 0.0)
                is_present = score > 0

                results.append({
                    "Name": student["name"],
                    "ID": student["student_id"],
                    "Source": f"{score:.2f}" if is_present else "-",
                    "Status": "✅ Present" if is_present else "❌ Absent",
                })
                attendance_to_log.append({
                    "student_id": student["student_id"],
                    "subject_id": selected_subject_id,
                    "timestamp": current_timestamp,
                    "is_present": is_present,
                })

            st.session_state.voice_attendance_results = (pd.DataFrame(results), attendance_to_log)

    if st.session_state.get("voice_attendance_results"):
        st.divider()
        df_results, logs = st.session_state.voice_attendance_results
        show_attendance_result(df_results, logs)
