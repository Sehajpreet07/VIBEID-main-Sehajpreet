import time

import numpy as np
import streamlit as st
from PIL import Image

from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.snapheader import header_dashboard
from src.components.footer import footer_dashboard
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card
from src.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import (
    get_all_students,
    create_student,
    get_student_subjects,
    get_student_attendance,
    unenroll_student_to_subject,
)


def top_bar(subtitle, button_label, button_icon):
    with st.container(key="topbar"):
        c1, c2 = st.columns([3, 1], vertical_alignment="center")
        with c1:
            header_dashboard(subtitle)
        with c2:
            return st.button(button_label, type="secondary", key="loginbackbtn", icon=button_icon,
                             use_container_width=True)


def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data["student_id"]

    if top_bar(f"Student · {student_data['name']}", "Logout", ":material/logout:"):
        st.session_state["is_logged_in"] = False
        del st.session_state.student_data
        st.rerun()

    st.write("")
    c1, c2 = st.columns([2, 1], vertical_alignment="center")
    with c1:
        st.header("My subjects")
    with c2:
        if st.button("Join a subject", type="primary", icon=":material/add:", use_container_width=True):
            enroll_dialog()

    with st.spinner("Loading your subjects..."):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}
    total_classes_all = 0
    total_attended_all = 0

    for log in logs:
        sid = log["subject_id"]
        if sid not in stats_map:
            stats_map[sid] = {"total": 0, "attended": 0}

        stats_map[sid]["total"] += 1
        total_classes_all += 1

        if log.get("is_present"):
            stats_map[sid]["attended"] += 1
            total_attended_all += 1

    overall_pct = round((total_attended_all / total_classes_all * 100), 1) if total_classes_all > 0 else 0.0

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Subjects joined", len(subjects))
    with m2:
        st.metric("Classes attended", f"{total_attended_all} / {total_classes_all}")
    with m3:
        if overall_pct >= 75:
            st.metric("Overall attendance", f"{overall_pct}%", delta="Eligible (75%+)")
        else:
            st.metric("Overall attendance", f"{overall_pct}%", delta="Below 75%", delta_color="inverse")

    st.write("")

    if not subjects:
        st.markdown(
            '<div class="vb-empty"><b>No subjects yet</b>'
            "Ask your teacher for the subject code, or scan the QR code they share.</div>",
            unsafe_allow_html=True,
        )

    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node["subjects"]
        sid = sub["subject_id"]

        stats = stats_map.get(sid, {"total": 0, "attended": 0})
        sub_pct = round((stats["attended"] / stats["total"] * 100), 1) if stats["total"] > 0 else 0.0

        def unenroll_button(subject_id=sid, subject_name=sub["name"]):
            if st.button("Leave subject", type="tertiary", use_container_width=True,
                         icon=":material/logout:", key=f"unenroll_{subject_id}"):
                unenroll_student_to_subject(student_id, subject_id)
                st.toast(f"You left {subject_name}.")
                st.rerun()

        with cols[i % 2]:
            subject_card(
                name=sub["name"],
                code=sub["subject_code"],
                section=sub["section"],
                stats=[
                    ("classes", stats["total"]),
                    ("attended", stats["attended"]),
                    ("attendance", f"{sub_pct}%"),
                ],
                footer_callback=unenroll_button,
                key=f"s{i}",
                color=i,
            )

    footer_dashboard()


def student_screen():
    style_base_layout()
    style_background_dashboard()

    if "student_data" in st.session_state:
        student_dashboard()
        return

    if top_bar("Student portal", "Back to home", ":material/arrow_back:"):
        st.session_state["login_type"] = None
        st.rerun()

    show_registration = False

    with st.container(key="auth_card"):
        st.markdown(
            '<div class="vb-auth-icon">🙂</div>'
            '<div class="vb-auth-title">Log in with your face</div>'
            '<div class="vb-auth-sub">Look straight at the camera in good light. '
            "New here? You can create your profile right after the photo.</div>",
            unsafe_allow_html=True,
        )
        photo_source = st.camera_input("Keep your face in the centre", label_visibility="collapsed")

        if photo_source:
            img = np.array(Image.open(photo_source))

            with st.spinner("Checking your face..."):
                detected, all_ids, num_faces = predict_attendance(img)

                if num_faces == 0:
                    st.warning("No face found. Try again with better light.")
                elif num_faces > 1:
                    st.warning("More than one face in the photo. Make sure only you are in the frame.")
                else:
                    if detected:
                        student_id = list(detected.keys())[0]
                        all_students = get_all_students()
                        student = next((s for s in all_students if s["student_id"] == student_id), None)

                        if student:
                            st.session_state.is_logged_in = True
                            st.session_state.user_role = "student"
                            st.session_state.student_data = student
                            st.toast(f"Welcome back {student['name']}!")
                            time.sleep(1)
                            st.rerun()
                    else:
                        st.info("We couldn't find your profile. Create one below.")
                        show_registration = True

    if show_registration:
        with st.container(key="register_card"):
            st.markdown(
                '<div class="vb-auth-title">Create your profile</div>'
                '<div class="vb-auth-sub">Your photo from above will be used for face login.</div>',
                unsafe_allow_html=True,
            )
            new_name = st.text_input("Full name", placeholder="e.g. Simran Kaur")

            st.write("")
            st.markdown("**Voice sample** (optional)")
            st.caption("Record a short line so your teacher can also mark you present by voice.")

            audio_data = None
            try:
                audio_data = st.audio_input("Say something like: I am present, my name is Simran.")
            except Exception:
                st.error("Could not load the audio recorder.")

            if st.button("Create profile", type="primary", icon=":material/person_add:", use_container_width=True):
                if new_name:
                    with st.spinner("Creating your profile..."):
                        img = np.array(Image.open(photo_source))
                        encodings = get_face_embeddings(img)
                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())

                            response_data = create_student(new_name, face_embedding=face_emb,
                                                           voice_embedding=voice_emb)

                            if response_data:
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = "student"
                                st.session_state.student_data = response_data[0]
                                st.toast(f"Profile created. Hi {new_name}!")
                                time.sleep(1)
                                st.rerun()
                        else:
                            st.error("Couldn't read your face clearly. Please take the photo again.")
                else:
                    st.warning("Please enter your name.")

    footer_dashboard()
