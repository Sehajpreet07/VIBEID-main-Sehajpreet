import time
from datetime import datetime

import numpy as np
import pandas as pd
import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.snapheader import header_dashboard
from src.components.footer import footer_dashboard
from src.components.subject_card import subject_card
from src.components.dialog_create_subject import create_subject_dialog
from src.components.dialog_share_subject import share_subject_dialog
from src.components.dialog_add_photo import add_photos_dialog
from src.components.dialog_attendance_results import attendance_result_dialog
from src.components.dialog_voice_attendance import voice_attendance_dialog
from src.pipelines.face_pipeline import predict_attendance
from src.database.config import supabase
from src.database.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login,
    get_teacher_subjects,
    get_attendance_for_teacher,
    get_subject_students,
    calculate_particular_student_attendance,
)


def teacher_screen():
    style_base_layout()
    style_background_dashboard()

    if "teacher_data" in st.session_state:
        teacher_dashboard()
    elif st.session_state.get("teacher_login_type", "login") == "login":
        teacher_screen_login()
    else:
        teacher_screen_register()


def top_bar(subtitle, button_label, button_icon):
    with st.container(key="topbar"):
        c1, c2 = st.columns([3, 1], vertical_alignment="center")
        with c1:
            header_dashboard(subtitle)
        with c2:
            return st.button(button_label, type="secondary", key="loginbackbtn", icon=button_icon,
                             use_container_width=True)


def empty_state(title, text):
    st.markdown(f'<div class="vb-empty"><b>{title}</b>{text}</div>', unsafe_allow_html=True)


def teacher_dashboard():
    teacher_data = st.session_state.teacher_data

    if top_bar(f"Teacher · {teacher_data['name']}", "Logout", ":material/logout:"):
        st.session_state["is_logged_in"] = False
        del st.session_state.teacher_data
        st.rerun()

    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab = "take_attendance"

    tabs = [
        ("take_attendance", "Take Attendance", ":material/photo_camera:"),
        ("manage_subjects", "Subjects", ":material/menu_book:"),
        ("attendance_records", "Records", ":material/bar_chart:"),
    ]
    with st.container(key="teacher_nav"):
        cols = st.columns(len(tabs), gap="small")
        for col, (tab_id, label, icon) in zip(cols, tabs):
            with col:
                active = st.session_state.current_teacher_tab == tab_id
                if st.button(label, type="primary" if active else "tertiary", icon=icon,
                             use_container_width=True, key=f"tab_{tab_id}"):
                    st.session_state.current_teacher_tab = tab_id
                    st.rerun()

    st.write("")

    if st.session_state.current_teacher_tab == "take_attendance":
        teacher_tab_take_attendance()
    elif st.session_state.current_teacher_tab == "manage_subjects":
        teacher_tab_manage_subjects()
    elif st.session_state.current_teacher_tab == "attendance_records":
        teacher_tab_attendance_records()

    footer_dashboard()


def teacher_tab_take_attendance():
    teacher_id = st.session_state.teacher_data["teacher_id"]
    st.header("Take attendance")
    st.caption("Pick a subject, add class photos and run the face scan. Or record students saying \"I am present\".")

    if "attendance_images" not in st.session_state:
        st.session_state.attendance_images = []

    subjects = get_teacher_subjects(teacher_id)

    if not subjects:
        empty_state("No subjects yet", "Create your first subject from the Subjects tab to start taking attendance.")
        return

    subject_options = {f"{s['name']} - {s['subject_code']}": s["subject_id"] for s in subjects}

    col1, col2 = st.columns([3, 1], vertical_alignment="bottom")
    with col1:
        selected_subject_label = st.selectbox("Subject", options=list(subject_options.keys()))
    with col2:
        if st.button("Add photos", type="secondary", icon=":material/add_a_photo:", use_container_width=True):
            add_photos_dialog()

    selected_subject_id = subject_options[selected_subject_label]

    st.write("")

    if st.session_state.attendance_images:
        st.subheader(f"Added photos ({len(st.session_state.attendance_images)})")
        gallery_cols = st.columns(4)
        for idx, img in enumerate(st.session_state.attendance_images):
            with gallery_cols[idx % 4]:
                st.image(img, width="stretch", caption=f"Photo {idx + 1}")
    else:
        empty_state("No photos added", "Click <i>Add photos</i> to take a picture of the class or upload one.")

    st.write("")
    has_photos = bool(st.session_state.attendance_images)
    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("Clear photos", use_container_width=True, type="tertiary", icon=":material/delete:",
                     disabled=not has_photos):
            st.session_state.attendance_images = []
            st.rerun()

    with c2:
        if st.button("Run face scan", use_container_width=True, type="primary", icon=":material/face:",
                     disabled=not has_photos):
            with st.spinner("Scanning photos for faces..."):
                all_detected_ids = {}

                for idx, img in enumerate(st.session_state.attendance_images):
                    img_np = np.array(img.convert("RGB"))
                    detected, _, _ = predict_attendance(img_np)

                    if detected:
                        for sid in detected.keys():
                            all_detected_ids.setdefault(int(sid), []).append(f"Photo {idx + 1}")

                enrolled_res = (
                    supabase.table("subject_students")
                    .select("*, students(*)")
                    .eq("subject_id", selected_subject_id)
                    .execute()
                )
                enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning("No students are enrolled in this subject yet.")
            else:
                results, attendance_to_log = [], []
                current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

                for node in enrolled_students:
                    student = node["students"]
                    sources = all_detected_ids.get(int(student["student_id"]), [])
                    is_present = len(sources) > 0

                    results.append({
                        "Name": student["name"],
                        "ID": student["student_id"],
                        "Source": ", ".join(sources) if is_present else "-",
                        "Status": "✅ Present" if is_present else "❌ Absent",
                    })
                    attendance_to_log.append({
                        "student_id": student["student_id"],
                        "subject_id": selected_subject_id,
                        "timestamp": current_timestamp,
                        "is_present": bool(is_present),
                    })

                attendance_result_dialog(pd.DataFrame(results), attendance_to_log)

    with c3:
        if st.button("Voice attendance", type="secondary", use_container_width=True, icon=":material/mic:"):
            voice_attendance_dialog(selected_subject_id)


def teacher_tab_manage_subjects():
    teacher_id = st.session_state.teacher_data["teacher_id"]

    col1, col2 = st.columns([2, 1], vertical_alignment="center")
    with col1:
        st.header("Your subjects")
    with col2:
        if st.button("New subject", type="primary", icon=":material/add:", use_container_width=True):
            create_subject_dialog(teacher_id)

    subjects = get_teacher_subjects(teacher_id)

    if not subjects:
        empty_state("No subjects yet", "Create a subject, then share its QR code so students can join.")
        return

    for i, sub in enumerate(subjects):
        stats = [
            ("students", sub["total_students"]),
            ("classes held", sub["total_classes"]),
        ]

        def subject_actions(subject=sub, idx=i):
            b1, b2 = st.columns(2)
            with b1:
                if st.button("Share QR", key=f"share_{subject['subject_id']}_{idx}",
                             icon=":material/qr_code_2:", use_container_width=True):
                    share_subject_dialog(subject_name=subject["name"], subject_code=subject["subject_code"])
            with b2:
                show_key = f"show_students_{subject['subject_id']}"
                if st.button("View students", key=f"students_{subject['subject_id']}_{idx}",
                             icon=":material/groups:", use_container_width=True):
                    st.session_state[show_key] = not st.session_state.get(show_key, False)

            if st.session_state.get(f"show_students_{subject['subject_id']}"):
                students = get_subject_students(subject["subject_id"])
                if students:
                    st.markdown("  \n".join(f"• {s['name']}" for s in students))
                else:
                    st.caption("No students enrolled yet.")

        subject_card(
            name=sub["name"],
            code=sub["subject_code"],
            section=sub["section"],
            stats=stats,
            footer_callback=subject_actions,
            key=f"t{i}",
            color=i,
        )


def teacher_tab_attendance_records():
    st.header("Attendance records")

    teacher_id = st.session_state.teacher_data["teacher_id"]
    records = get_attendance_for_teacher(teacher_id)

    if not records:
        empty_state("No records yet", "Records show up here after you save your first attendance.")
        return

    data = []
    student_dict = {}
    for r in records:
        ts = r.get("timestamp")
        std = r.get("students")
        if std:
            student_dict[std["student_id"]] = std["name"]

        data.append({
            "ts_group": ts.split(".")[0] if ts else None,
            "Time": datetime.fromisoformat(ts).strftime("%d %b %Y, %I:%M %p") if ts else "N/A",
            "Subject": r["subjects"]["name"],
            "Subject Code": r["subjects"]["subject_code"],
            "Student Name": std["name"] if std else "Unknown",
            "Student ID": std["student_id"] if std else "-",
            "is_present": bool(r.get("is_present", False)),
        })

    df = pd.DataFrame(data)

    student_overall_stats = {}
    for s_id in student_dict.keys():
        s_logs = [r for r in records if r.get("students") and r["students"]["student_id"] == s_id]
        s_total = len(s_logs)
        s_present = sum(1 for r in s_logs if r.get("is_present"))
        s_pct = round((s_present / s_total * 100), 1) if s_total > 0 else 0.0
        student_overall_stats[s_id] = f"{s_pct}% ({s_present}/{s_total})"

    rec_mode = st.segmented_control(
        "View",
        options=["Class sessions", "Single student"],
        default="Class sessions",
        label_visibility="collapsed",
    ) or "Class sessions"

    st.write("")

    if rec_mode == "Class sessions":
        summary = (
            df.groupby(["ts_group", "Time", "Subject", "Subject Code"])
            .agg(Present_Count=("is_present", "sum"), Total_Count=("is_present", "count"))
            .reset_index()
        )
        summary["Pct_Val"] = (summary["Present_Count"] / summary["Total_Count"] * 100).round(1)
        summary["Present"] = summary["Present_Count"].astype(str) + " / " + summary["Total_Count"].astype(str)

        sorted_summary = summary.sort_values(by="ts_group", ascending=False)
        display_df = sorted_summary[["Time", "Subject", "Subject Code", "Present", "Pct_Val"]]

        st.caption("Select a row to see who was present in that class.")
        selection_event = st.dataframe(
            display_df,
            width="stretch",
            hide_index=True,
            on_select="rerun",
            selection_mode="single-row",
            column_config={
                "Pct_Val": st.column_config.ProgressColumn(
                    "Attendance", min_value=0, max_value=100, format="%.1f%%"
                ),
            },
        )

        if selection_event and selection_event.selection.rows:
            selected_row_idx = selection_event.selection.rows[0]
            selected_ts = sorted_summary.iloc[selected_row_idx]["ts_group"]
            selected_code = sorted_summary.iloc[selected_row_idx]["Subject Code"]

            st.write("")
            st.subheader(f"Class details · {selected_code}")

            filtered_students = df[(df["ts_group"] == selected_ts) & (df["Subject Code"] == selected_code)].copy()
            filtered_students["Status"] = filtered_students["is_present"].apply(
                lambda x: "✅ Present" if x else "❌ Absent"
            )
            filtered_students["Overall attendance"] = filtered_students["Student ID"].apply(
                lambda sid: student_overall_stats.get(sid, "N/A")
            )

            breakdown_df = filtered_students[["Student ID", "Student Name", "Status", "Overall attendance"]]
            st.dataframe(breakdown_df, width="stretch", hide_index=True)

    else:
        if not student_dict:
            st.warning("No student data available in attendance records.")
            return

        student_options = {f"{name} (ID: {sid})": sid for sid, name in student_dict.items()}
        selected_label = st.selectbox("Student", options=list(student_options.keys()))
        selected_student_id = student_options[selected_label]

        stats = calculate_particular_student_attendance(selected_student_id, teacher_id=teacher_id)

        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Total classes", stats["total_classes"])
        with m2:
            st.metric("Attended", stats["present_count"])
        with m3:
            st.metric("Missed", stats["absent_count"])
        with m4:
            pct_val = stats["percentage"]
            if pct_val >= 75:
                st.metric("Attendance", f"{pct_val}%", delta="Eligible (75%+)")
            else:
                st.metric("Attendance", f"{pct_val}%", delta="Below 75%", delta_color="inverse")

        st.write("")
        st.subheader("By subject")
        if stats["subject_breakdown"]:
            sub_df = pd.DataFrame(stats["subject_breakdown"])
            st.dataframe(
                sub_df[["Subject Code", "Subject Name", "Total Classes", "Present", "Absent", "raw_pct"]],
                width="stretch",
                hide_index=True,
                column_config={
                    "raw_pct": st.column_config.ProgressColumn(
                        "Attendance", min_value=0, max_value=100, format="%.1f%%"
                    ),
                },
            )
        else:
            st.info("No subject breakdown available.")

        st.subheader("Class history")
        if stats["detailed_logs"]:
            history_data = []
            for log in stats["detailed_logs"]:
                ts = log.get("timestamp")
                history_data.append({
                    "Date & time": datetime.fromisoformat(ts).strftime("%d %b %Y, %I:%M %p") if ts else "N/A",
                    "Subject Code": log.get("subject_code"),
                    "Subject": log.get("subject_name"),
                    "Status": "✅ Present" if log.get("is_present") else "❌ Absent",
                })
            st.dataframe(pd.DataFrame(history_data), width="stretch", hide_index=True)
        else:
            st.info("No class history for this student yet.")


def login_teacher(username, password):
    if not username or not password:
        return False

    teacher = teacher_login(username, password)
    if teacher:
        st.session_state.user_role = "teacher"
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True

    return False


def teacher_screen_login():
    if top_bar("Teacher portal", "Back to home", ":material/arrow_back:"):
        st.session_state["login_type"] = None
        st.rerun()

    with st.container(key="auth_card"):
        st.markdown(
            '<div class="vb-auth-icon">🔐</div>'
            '<div class="vb-auth-title">Welcome back</div>'
            '<div class="vb-auth-sub">Log in with your teacher username and password.</div>',
            unsafe_allow_html=True,
        )

        teacher_username = st.text_input("Username", placeholder="ananyaroy")
        teacher_pass = st.text_input("Password", type="password", placeholder="Enter password")

        st.write("")
        btnc1, btnc2 = st.columns(2)
        with btnc1:
            if st.button("Log in", type="primary", icon=":material/login:",
                         use_container_width=True):
                if login_teacher(teacher_username, teacher_pass):
                    st.toast("Welcome back!", icon="👋")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("Wrong username or password.")
        with btnc2:
            if st.button("Create account", type="secondary", icon=":material/person_add:",
                         use_container_width=True):
                st.session_state.teacher_login_type = "register"
                st.rerun()

    footer_dashboard()


def register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm):
    if not teacher_username or not teacher_name or not teacher_pass:
        return False, "All fields are required."
    if check_teacher_exists(teacher_username):
        return False, "This username is already taken."
    if teacher_pass != teacher_pass_confirm:
        return False, "Passwords don't match."

    try:
        create_teacher(teacher_username, teacher_pass, teacher_name)
        return True, "Account created! You can log in now."
    except Exception:
        return False, "Something went wrong. Please try again."


def teacher_screen_register():
    if top_bar("Teacher portal", "Back to home", ":material/arrow_back:"):
        st.session_state["login_type"] = None
        st.rerun()

    with st.container(key="register_card"):
        st.markdown(
            '<div class="vb-auth-icon">✏️</div>'
            '<div class="vb-auth-title">Create teacher account</div>'
            '<div class="vb-auth-sub">You will use this username and password to log in.</div>',
            unsafe_allow_html=True,
        )

        teacher_username = st.text_input("Username", placeholder="ananyaroy")
        teacher_name = st.text_input("Full name", placeholder="Ananya Roy")
        teacher_pass = st.text_input("Password", type="password", placeholder="Enter password")
        teacher_pass_confirm = st.text_input("Confirm password", type="password", placeholder="Enter password again")

        st.write("")
        btnc1, btnc2 = st.columns(2)
        with btnc1:
            if st.button("Create account", type="primary", icon=":material/person_add:",
                         use_container_width=True):
                success, message = register_teacher(teacher_username, teacher_name, teacher_pass,
                                                    teacher_pass_confirm)
                if success:
                    st.success(message)
                    time.sleep(2)
                    st.session_state.teacher_login_type = "login"
                    st.rerun()
                else:
                    st.error(message)
        with btnc2:
            if st.button("I have an account", type="secondary", icon=":material/login:",
                         use_container_width=True):
                st.session_state.teacher_login_type = "login"
                st.rerun()

    footer_dashboard()
