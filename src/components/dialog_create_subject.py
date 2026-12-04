import streamlit as st

from src.database.db import create_subject


@st.dialog("New subject")
def create_subject_dialog(teacher_id):
    st.caption("Students will use the subject code to join.")
    sub_id = st.text_input("Subject code", placeholder="CS101")
    sub_name = st.text_input("Subject name", placeholder="Introduction to Computer Science")
    sub_section = st.text_input("Section", placeholder="A")

    if st.button("Create subject", type="primary", icon=":material/add:", use_container_width=True):
        if sub_id and sub_name and sub_section:
            try:
                create_subject(sub_id, sub_name, sub_section, teacher_id)
                st.toast("Subject created")
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
        else:
            st.warning("Please fill all the fields.")
