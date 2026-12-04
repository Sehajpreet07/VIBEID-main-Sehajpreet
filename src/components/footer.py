import streamlit as st


def _footer():
    st.markdown(
        '<div class="vb-footer">Created by <b>GHOTRA FIRM</b></div>',
        unsafe_allow_html=True,
    )


def footer_home():
    _footer()


def footer_dashboard():
    _footer()
