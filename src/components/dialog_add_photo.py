import streamlit as st
from PIL import Image


@st.dialog("Add class photos")
def add_photos_dialog():
    st.caption("Add one or more photos of the class. Every face found will be matched with enrolled students.")

    if "photo_tab" not in st.session_state:
        st.session_state.photo_tab = "camera"

    t1, t2 = st.columns(2)
    with t1:
        type_camera = "primary" if st.session_state.photo_tab == "camera" else "tertiary"
        if st.button("Camera", type=type_camera, icon=":material/photo_camera:", use_container_width=True):
            st.session_state.photo_tab = "camera"
    with t2:
        type_upload = "primary" if st.session_state.photo_tab == "upload" else "tertiary"
        if st.button("Upload", type=type_upload, icon=":material/upload:", use_container_width=True):
            st.session_state.photo_tab = "upload"

    if st.session_state.photo_tab == "camera":
        cam_photo = st.camera_input("Take a photo", key="dialog_cam")
        if cam_photo:
            st.session_state.attendance_images.append(Image.open(cam_photo))
            st.toast("Photo added")
            st.rerun()

    if st.session_state.photo_tab == "upload":
        uploaded_files = st.file_uploader("Choose images", type=["jpg", "png", "jpeg"],
                                          accept_multiple_files=True, key="dialog_upload")
        if uploaded_files:
            for f in uploaded_files:
                st.session_state.attendance_images.append(Image.open(f))
            st.toast("Photos uploaded")
            st.rerun()

    st.divider()
    if st.button("Done", type="primary", use_container_width=True):
        st.rerun()
