import time

import streamlit as st

from src.database.db import enroll_student_to_subject
from src.database.config import supabase


@st.dialog("Join a subject")
def enroll_dialog():
    st.caption("Enter the subject code your teacher gave you.")
    join_code = st.text_input("Subject code", placeholder="e.g. CS101")

    if st.button("Join", type="primary", icon=":material/add:", use_container_width=True):
        if not join_code:
            st.warning("Please enter a subject code.")
            return

        res = (
            supabase.table("subjects")
            .select("subject_id, name, subject_code")
            .eq("subject_code", join_code.strip())
            .execute()
        )
        if not res.data:
            st.error("No subject found with this code.")
            return

        subject = res.data[0]
        student_id = st.session_state.student_data["student_id"]

        check = (
            supabase.table("subject_students")
            .select("*")
            .eq("subject_id", subject["subject_id"])
            .eq("student_id", student_id)
            .execute()
        )
        if check.data:
            st.warning("You have already joined this subject.")
        else:
            enroll_student_to_subject(student_id, subject["subject_id"])
            st.success(f"Joined {subject['name']}!")
            time.sleep(1)
            st.rerun()
