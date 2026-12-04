import streamlit as st

from src.components.snapheader import show_header
from src.components.footer import footer_home
from src.ui.base_layout import style_background_home, style_base_layout


def home_screen():
    style_base_layout()
    style_background_home()
    show_header()

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        with st.container(key="portal_student"):
            st.image("https://i.ibb.co/844D9Lrt/mascot-student.png", width=88)
            st.markdown(
                '<div class="vb-portal-title">Student</div>'
                '<div class="vb-portal-text">Sign in with your face, join classes with a code '
                'and keep track of your attendance.</div>',
                unsafe_allow_html=True,
            )
            if st.button("Student portal", type="primary", icon=":material/arrow_outward:",
                         icon_position="right", use_container_width=True, key="go_student"):
                st.session_state["login_type"] = "student"
                st.rerun()

    with col2:
        with st.container(key="portal_teacher"):
            st.image("https://i.ibb.co/CsmQQV6X/mascot-prof.png", width=88)
            st.markdown(
                '<div class="vb-portal-title">Teacher</div>'
                '<div class="vb-portal-text">Create subjects, take attendance from a class photo '
                'or voice, and check records anytime.</div>',
                unsafe_allow_html=True,
            )
            if st.button("Teacher portal", type="primary", icon=":material/arrow_outward:",
                         icon_position="right", use_container_width=True, key="go_teacher"):
                st.session_state["login_type"] = "teacher"
                st.rerun()

    footer_home()
