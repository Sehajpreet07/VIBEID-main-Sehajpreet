import html

import streamlit as st

LOGO_URL = "https://i.ibb.co/YTYGn5qV/logo.png"


def show_header():
    st.markdown(
        f"""
<div class="vb-hero">
    <img class="vb-hero-logo" src="{LOGO_URL}" alt="VIBE ID logo" />
    <div class="vb-hero-title">VIBE <span>ID</span></div>
    <div class="vb-hero-sub">Face and voice based attendance for classrooms.
    Students sign in with their face, teachers mark the whole class from a photo or a short voice clip.</div>
    <div class="vb-hero-tags">
        <span>Face login</span>
        <span>Photo attendance</span>
        <span>Voice roll call</span>
        <span>QR class joining</span>
    </div>
</div>
<div class="vb-kicker">Choose your portal</div>
""",
        unsafe_allow_html=True,
    )


def header_dashboard(subtitle=None):
    sub = f'<div class="vb-brand-sub">{html.escape(subtitle)}</div>' if subtitle else ""
    st.markdown(
        f"""
<div class="vb-brand">
    <img src="{LOGO_URL}" alt="VIBE ID logo" />
    <div><div class="vb-brand-name">VIBE ID</div>{sub}</div>
</div>
""",
        unsafe_allow_html=True,
    )
