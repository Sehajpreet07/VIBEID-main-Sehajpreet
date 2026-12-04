import streamlit as st

from src.database.db import create_attendance


def show_attendance_result(df, logs):
    if "Source" in df.columns:
        df["Source"] = df["Source"].fillna("-").astype(str)

    present = int(sum(1 for log in logs if log["is_present"]))
    st.write(f"**{present} of {len(logs)}** students marked present. Check the list before saving.")
    st.dataframe(df, hide_index=True, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Discard", type="secondary", icon=":material/close:", use_container_width=True):
            st.session_state.voice_attendance_results = None
            st.session_state.attendance_images = []
            st.rerun()

    with col2:
        if st.button("Save attendance", type="primary", icon=":material/check:", use_container_width=True):
            try:
                clean_logs = [
                    {
                        "student_id": int(log["student_id"]),
                        "subject_id": str(log["subject_id"]),
                        "timestamp": str(log["timestamp"]),
                        "is_present": bool(log["is_present"]),
                    }
                    for log in logs
                ]
                create_attendance(clean_logs)
                st.toast("Attendance saved")
                st.session_state.attendance_images = []
                st.session_state.voice_attendance_results = None
                st.rerun()
            except Exception as e:
                st.error(f"Could not save attendance: {e}")


@st.dialog("Attendance result", width="large")
def attendance_result_dialog(df, logs):
    show_attendance_result(df, logs)
