import io

import segno
import streamlit as st


@st.dialog("Share subject")
def share_subject_dialog(subject_name, subject_code):
    app_domain = "vibeid-main.streamlit.app"
    join_url = f"https://{app_domain}/?join-code={subject_code}"

    qr = segno.make(join_url)
    out = io.BytesIO()
    qr.save(out, kind="png", scale=10, border=1)

    st.markdown(f"Students can scan this QR or open the link to join **{subject_name}**.")

    col1, col2 = st.columns(2)
    with col1:
        st.caption("Join link")
        st.code(join_url, language="text")
        st.caption("Subject code")
        st.code(subject_code, language="text")
    with col2:
        st.image(out.getvalue(), caption="Scan to join")
