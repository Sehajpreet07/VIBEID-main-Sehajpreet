import html

import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None, key=None, color=0):
    card_key = f"subject-c{color % 4}-{key if key is not None else code}"

    with st.container(key=card_key):
        stats_html = ""
        if stats:
            items = "".join(
                f'<div class="vb-stat"><b>{html.escape(str(item[-1]))}</b>{html.escape(str(item[-2]))}</div>'
                for item in stats
            )
            stats_html = f'<div class="vb-stats">{items}</div>'

        st.markdown(
            f"""
<div class="vb-subject-top">
    <span class="vb-code">{html.escape(str(code))}</span>
    <span class="vb-section">Section {html.escape(str(section))}</span>
</div>
<div class="vb-subject-name">{html.escape(str(name))}</div>
{stats_html}
""",
            unsafe_allow_html=True,
        )

        if footer_callback:
            footer_callback()
