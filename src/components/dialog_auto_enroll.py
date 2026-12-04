import time

import streamlit as st

from src.database.db import enroll_student_to_subject
from src.database.config import supabase


@st.dialog("Join subject")
def auto_enroll_dialog(subject_code):
    student_id = st.session_state.student_data["student_id"]

    res = supabase.table("subjects").select("subject_id, name").eq("subject_code", subject_code).execute()
    if not res.data:
        st.error("This subject code doesn't exist.")
        if st.button("Close", key="err_close", use_container_width=True):
            st.query_params.clear()
            st.rerun()
        return
    subject = res.data[0]

    check = (
        supabase.table("subject_students")
        .select("*")
        .eq("subject_id", subject["subject_id"])
        .eq("student_id", student_id)
        .execute()
    )
    if check.data:
        st.info("You have already joined this subject.")
        if st.button("Okay", key="already_enrolled_got_it", use_container_width=True):
            st.query_params.clear()
            st.rerun()
        return

    st.markdown(f"Do you want to join **{subject['name']}**?")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Not now", key="enrolled_nothanks", type="secondary", use_container_width=True):
            st.query_params.clear()
            st.rerun()
    with col2:
        if st.button("Join", type="primary", use_container_width=True, key="finallyenrolled"):
            enroll_student_to_subject(student_id, subject["subject_id"])
            st.success("Joined successfully!")
            st.query_params.clear()
            time.sleep(2)
            st.rerun()
