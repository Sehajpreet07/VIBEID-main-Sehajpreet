import streamlit as st


FONTS = (
    "@import url('https://fonts.googleapis.com/css2?"
    "family=Bricolage+Grotesque:opsz,wght@12..96,500..800&"
    "family=DM+Sans:opsz,wght@9..40,400..700&display=swap');"
)


def style_base_layout():
    st.markdown(
        f"""
<style>
{FONTS}

:root {{
    --ink: #1d1b2e;
    --ink-soft: #6a6780;
    --bg: #faf9ff;
    --card: rgba(255, 255, 255, .78);
    --line: #e7e3f5;
    --violet: #6c4cf5;
    --pink: #ff5c9a;
    --orange: #ff9f43;
    --teal: #1fbfa8;
    --sun: #ffd43b;
    --sky: #4aa8ff;
    --grad: linear-gradient(120deg, #6c4cf5 0%, #b44cf0 45%, #ff5c9a 100%);
    --display: 'Bricolage Grotesque', 'DM Sans', sans-serif;
    --body: 'DM Sans', system-ui, sans-serif;
    --shadow: 0 1px 2px rgba(29, 27, 46, .04), 0 12px 32px -12px rgba(76, 52, 180, .18);
}}

#MainMenu, footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"] {{ display: none !important; }}
[data-testid="stHeader"] {{ background: transparent !important; }}

.stApp {{ background: var(--bg) !important; }}
.block-container {{
    position: relative;
    z-index: 1;
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1000px;
}}

.stApp, .stApp p, .stApp label, .stApp input, .stApp textarea {{ font-family: var(--body); }}
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {{
    font-family: var(--display) !important;
    color: var(--ink) !important;
    letter-spacing: -0.02em;
}}
.stApp h2 {{ font-size: 1.65rem !important; font-weight: 750 !important; }}
.stApp h3 {{ font-size: 1.2rem !important; font-weight: 700 !important; }}

/* ---------- animated background ---------- */
.vb-bg {{ position: fixed; inset: 0; z-index: -1; pointer-events: none; overflow: hidden; }}
.vb-bg::after {{
    content: "";
    position: absolute; inset: 0;
    background-image: radial-gradient(rgba(108, 76, 245, .10) 1px, transparent 1px);
    background-size: 26px 26px;
    mask-image: linear-gradient(to bottom, rgba(0,0,0,.9), rgba(0,0,0,.2));
}}
.vb-blob {{
    position: absolute;
    border-radius: 50%;
    filter: blur(70px);
    opacity: .55;
    will-change: transform;
}}
.vb-blob.b1 {{ width: 520px; height: 520px; background: #b9a8ff; top: -160px; left: -120px; animation: vbFloat1 18s ease-in-out infinite alternate; }}
.vb-blob.b2 {{ width: 440px; height: 440px; background: #ffb3d1; top: 8%;  right: -140px; animation: vbFloat2 22s ease-in-out infinite alternate; }}
.vb-blob.b3 {{ width: 420px; height: 420px; background: #ffe08a; bottom: -160px; left: 18%; animation: vbFloat3 20s ease-in-out infinite alternate; }}
.vb-blob.b4 {{ width: 360px; height: 360px; background: #9ee8dc; bottom: 4%; right: 8%; animation: vbFloat1 24s ease-in-out infinite alternate-reverse; }}
.vb-bg.soft .vb-blob {{ opacity: .32; }}

.vb-shape {{ position: absolute; opacity: .55; animation: vbDrift 16s ease-in-out infinite; }}
.vb-shape.s1 {{ top: 16%; left: 7%;  width: 18px; height: 18px; border-radius: 50%; border: 3px solid var(--violet); }}
.vb-shape.s2 {{ top: 30%; right: 9%; width: 16px; height: 16px; border-radius: 4px; background: var(--orange); animation-duration: 19s; animation-delay: -4s; }}
.vb-shape.s3 {{ bottom: 22%; left: 10%; width: 14px; height: 14px; border-radius: 50%; background: var(--teal); animation-duration: 14s; animation-delay: -7s; }}
.vb-shape.s4 {{ bottom: 12%; right: 16%; width: 20px; height: 20px; border-radius: 6px; border: 3px solid var(--pink); animation-duration: 21s; animation-delay: -2s; }}
.vb-shape.s5 {{ top: 62%; left: 48%; width: 10px; height: 10px; border-radius: 50%; background: var(--sky); animation-duration: 17s; animation-delay: -9s; }}

@keyframes vbFloat1 {{ from {{ transform: translate(0, 0) scale(1); }} to {{ transform: translate(120px, 90px) scale(1.15); }} }}
@keyframes vbFloat2 {{ from {{ transform: translate(0, 0) scale(1.05); }} to {{ transform: translate(-110px, 120px) scale(.9); }} }}
@keyframes vbFloat3 {{ from {{ transform: translate(0, 0) scale(.95); }} to {{ transform: translate(90px, -110px) scale(1.1); }} }}
@keyframes vbDrift {{
    0%, 100% {{ transform: translate(0, 0) rotate(0deg); }}
    50% {{ transform: translate(0, -28px) rotate(140deg); }}
}}
@keyframes vbUp {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: translateY(0); }} }}
@keyframes vbShine {{ to {{ background-position: 200% center; }} }}

@media (prefers-reduced-motion: reduce) {{
    .vb-blob, .vb-shape, [class*="st-key-"] {{ animation: none !important; }}
}}

/* ---------- buttons ---------- */
button[data-testid="stBaseButton-primary"],
button[data-testid="stBaseButton-secondary"],
button[data-testid="stBaseButton-tertiary"] {{
    border-radius: 999px !important;
    font-weight: 600 !important;
    min-height: 2.65rem;
    padding: .45rem 1.25rem !important;
    transition: transform .15s ease, box-shadow .2s ease, background-color .15s ease, border-color .15s ease, color .15s ease !important;
}}
button[data-testid^="stBaseButton-"] * {{ color: inherit !important; }}
button[data-testid^="stBaseButton-"]:active {{ transform: translateY(1px) scale(.99); }}
button[data-testid^="stBaseButton-"]:focus-visible {{ box-shadow: 0 0 0 4px rgba(108, 76, 245, .25) !important; }}
button[data-testid^="stBaseButton-"]:disabled {{ opacity: .45; }}

button[data-testid="stBaseButton-primary"] {{
    background: var(--grad) !important;
    background-size: 160% auto !important;
    border: none !important;
    color: #fff !important;
    box-shadow: 0 8px 20px -8px rgba(108, 76, 245, .6) !important;
}}
button[data-testid="stBaseButton-primary"]:hover:not(:disabled) {{
    background-position: right center !important;
    transform: translateY(-2px);
    box-shadow: 0 12px 26px -10px rgba(255, 92, 154, .65) !important;
}}

button[data-testid="stBaseButton-secondary"] {{
    background: #fff !important;
    border: 1px solid var(--line) !important;
    color: var(--ink) !important;
    box-shadow: 0 1px 2px rgba(29, 27, 46, .05) !important;
}}
button[data-testid="stBaseButton-secondary"]:hover:not(:disabled) {{
    border-color: var(--violet) !important;
    color: var(--violet) !important;
    transform: translateY(-1px);
}}

button[data-testid="stBaseButton-tertiary"] {{
    background: transparent !important;
    border: 1px solid transparent !important;
    color: var(--ink-soft) !important;
}}
button[data-testid="stBaseButton-tertiary"]:hover:not(:disabled) {{
    background: rgba(108, 76, 245, .08) !important;
    color: var(--violet) !important;
}}

/* ---------- inputs ---------- */
.stApp [data-baseweb="input"],
.stApp [data-baseweb="input"] > div,
.stApp [data-baseweb="input"] input,
.stApp [data-baseweb="select"] > div {{ background: #fff !important; }}
.stApp [data-baseweb="input"],
.stApp [data-baseweb="select"] > div {{ border-radius: 12px !important; }}

/* ---------- metrics, tables, dialogs ---------- */
.stApp [data-testid="stMetric"] {{
    background: var(--card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--line);
    border-top: 4px solid var(--violet);
    border-radius: 18px;
    padding: 14px 18px;
    min-height: 134px;
    box-shadow: var(--shadow);
    animation: vbUp .6s ease both;
}}
.stApp [data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"] {{ border-top-color: var(--pink); animation-delay: .08s; }}
.stApp [data-testid="stColumn"]:nth-child(3) [data-testid="stMetric"] {{ border-top-color: var(--orange); animation-delay: .16s; }}
.stApp [data-testid="stColumn"]:nth-child(4) [data-testid="stMetric"] {{ border-top-color: var(--teal); animation-delay: .24s; }}
.stApp [data-testid="stMetricLabel"] p {{ color: var(--ink-soft) !important; font-weight: 500; }}
.stApp [data-testid="stMetricValue"] {{ font-family: var(--display); font-weight: 750; color: var(--ink); }}

.stApp [data-testid="stDataFrame"] {{
    background: #fff;
    border: 1px solid var(--line);
    border-radius: 14px;
    box-shadow: var(--shadow);
}}
div[role="dialog"] {{ border-radius: 24px !important; }}
.stApp hr {{ border-color: var(--line) !important; }}

/* ---------- shared pieces ---------- */
.vb-brand {{ display: flex; align-items: center; gap: 12px; }}
.vb-brand img {{ width: 46px; height: 46px; border-radius: 14px; box-shadow: 0 6px 16px -6px rgba(108, 76, 245, .45); }}
.vb-brand-name {{
    font-family: var(--display);
    font-weight: 800;
    font-size: 1.3rem;
    letter-spacing: .04em;
    background: var(--grad);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    line-height: 1.1;
}}
.vb-brand-sub {{ font-size: .9rem; color: var(--ink-soft); margin-top: 2px; }}

.vb-footer {{
    margin-top: 3rem;
    text-align: center;
    font-size: .82rem;
    letter-spacing: .06em;
    color: var(--ink-soft);
}}
.vb-footer b {{ color: var(--violet); }}
</style>
""",
        unsafe_allow_html=True,
    )


def _background(extra_class=""):
    st.markdown(
        f"""
<div class="vb-bg {extra_class}">
    <div class="vb-blob b1"></div><div class="vb-blob b2"></div>
    <div class="vb-blob b3"></div><div class="vb-blob b4"></div>
    <div class="vb-shape s1"></div><div class="vb-shape s2"></div><div class="vb-shape s3"></div>
    <div class="vb-shape s4"></div><div class="vb-shape s5"></div>
</div>
""",
        unsafe_allow_html=True,
    )


def style_background_home():
    _background()
    st.markdown(
        """
<style>
.vb-hero { text-align: center; padding: 2rem 1rem 1rem; animation: vbUp .7s ease both; }
.vb-hero-logo {
    width: 100px; height: 100px; border-radius: 28px;
    box-shadow: 0 0 0 8px rgba(255, 255, 255, .7), 0 22px 44px -14px rgba(108, 76, 245, .55);
    animation: vbBob 5s ease-in-out infinite;
}
@keyframes vbBob { 0%, 100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-8px) rotate(2deg); } }
.vb-hero-title {
    font-family: var(--display);
    font-weight: 800;
    font-size: clamp(3rem, 8vw, 4.8rem);
    letter-spacing: .05em;
    line-height: 1;
    margin: 1.5rem 0 .9rem;
    background: linear-gradient(90deg, #6c4cf5, #ff5c9a, #ff9f43, #6c4cf5);
    background-size: 200% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: vbShine 6s linear infinite;
}
.vb-hero-sub {
    margin: 0 auto;
    color: var(--ink-soft);
    font-family: var(--display);
    font-size: 1.35rem;
    font-weight: 600;
    letter-spacing: -0.01em;
}
.vb-hero-sub span { color: var(--violet); position: relative; white-space: nowrap; }
.vb-hero-sub span::after {
    content: ""; position: absolute; left: 0; right: 0; bottom: 1px; height: 8px; z-index: -1;
    background: #ffd43b; opacity: .55; border-radius: 4px;
    transform-origin: left; animation: vbMark 1s .6s ease both;
}
@keyframes vbMark { from { transform: scaleX(0); } to { transform: scaleX(1); } }
.vb-hero-tags { display: flex; gap: 8px; justify-content: center; flex-wrap: wrap; margin-top: 1.4rem; }
.vb-hero-tags span {
    font-size: .82rem; font-weight: 600;
    padding: 6px 13px; border-radius: 999px;
    animation: vbUp .6s ease both;
}
.vb-hero-tags span:nth-child(1) { background: #ece7ff; color: #5236d6; animation-delay: .15s; }
.vb-hero-tags span:nth-child(2) { background: #ffe3ee; color: #d23a76; animation-delay: .25s; }
.vb-hero-tags span:nth-child(3) { background: #fff0dc; color: #c86a0b; animation-delay: .35s; }
.vb-hero-tags span:nth-child(4) { background: #dcf7f2; color: #11806f; animation-delay: .45s; }
.vb-kicker {
    text-align: center; font-size: .75rem; font-weight: 600;
    letter-spacing: .18em; text-transform: uppercase;
    color: var(--ink-soft); margin: 2.2rem 0 .5rem;
}

.st-key-portal_student, .st-key-portal_teacher {
    position: relative;
    background: var(--card);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, .9);
    border-radius: 26px;
    padding: 26px 24px 22px;
    box-shadow: var(--shadow);
    overflow: hidden;
    transition: transform .25s ease, box-shadow .25s ease;
    animation: vbUp .7s ease both;
}
.st-key-portal_teacher { animation-delay: .12s; }
.st-key-portal_student::before, .st-key-portal_teacher::before {
    content: ""; position: absolute; inset: 0 0 auto 0; height: 132px;
    background: linear-gradient(135deg, #ece7ff, #e3f0ff);
    z-index: -1;
}
.st-key-portal_teacher::before { background: linear-gradient(135deg, #ffe3ee, #fff0dc); }
.st-key-portal_student:hover, .st-key-portal_teacher:hover {
    transform: translateY(-6px);
    box-shadow: 0 2px 4px rgba(29, 27, 46, .04), 0 26px 50px -18px rgba(108, 76, 245, .35);
}
.st-key-portal_student [data-testid="stImage"] img,
.st-key-portal_teacher [data-testid="stImage"] img {
    height: 96px !important; width: auto !important; object-fit: contain;
    filter: drop-shadow(0 10px 14px rgba(29, 27, 46, .12));
    transition: transform .3s ease;
}
.st-key-portal_student:hover [data-testid="stImage"] img,
.st-key-portal_teacher:hover [data-testid="stImage"] img { transform: scale(1.06) rotate(-2deg); }
.vb-portal-title { font-family: var(--display); font-weight: 750; font-size: 1.5rem; color: var(--ink); margin-top: .3rem; }
.vb-portal-text { color: var(--ink-soft); font-size: .96rem; line-height: 1.55; margin-bottom: .6rem; }
</style>
""",
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    _background("soft")
    st.markdown(
        """
<style>
.st-key-topbar {
    background: var(--card);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, .9);
    border-radius: 20px;
    padding: 12px 14px 12px 16px;
    margin-bottom: .75rem;
    box-shadow: var(--shadow);
    animation: vbUp .5s ease both;
}

.st-key-teacher_nav {
    background: var(--card);
    backdrop-filter: blur(14px);
    border: 1px solid var(--line);
    border-radius: 999px;
    padding: 6px;
    box-shadow: var(--shadow);
}
.st-key-teacher_nav [data-testid="stHorizontalBlock"] { gap: 6px !important; }

.st-key-auth_card, .st-key-register_card {
    background: var(--card);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, .9);
    border-radius: 26px;
    padding: 30px 30px 26px;
    max-width: 580px;
    margin: 1.5rem auto 0;
    box-shadow: var(--shadow);
    animation: vbUp .6s ease both;
}
.vb-auth-icon {
    width: 52px; height: 52px; border-radius: 16px;
    display: grid; place-items: center;
    font-size: 1.6rem;
    background: var(--grad);
    box-shadow: 0 10px 22px -10px rgba(108, 76, 245, .7);
    margin-bottom: 14px;
}
.vb-auth-title { font-family: var(--display); font-weight: 750; font-size: 1.65rem; color: var(--ink); letter-spacing: -0.02em; }
.vb-auth-sub { color: var(--ink-soft); margin-top: 4px; font-size: .95rem; }

[class*="st-key-subject-"] {
    position: relative;
    overflow: hidden;
    background: var(--card);
    backdrop-filter: blur(14px);
    border: 1px solid var(--line);
    border-radius: 20px;
    padding: 24px 20px 16px;
    margin-bottom: .5rem;
    box-shadow: var(--shadow);
    transition: transform .2s ease, box-shadow .2s ease;
    animation: vbUp .55s ease both;
}
[class*="st-key-subject-"]:hover { transform: translateY(-3px); box-shadow: 0 2px 4px rgba(29,27,46,.04), 0 22px 40px -18px rgba(108,76,245,.35); }
[class*="st-key-subject-"]::before {
    content: ""; position: absolute; top: 0; left: 0; right: 0; height: 5px;
    background: linear-gradient(90deg, var(--c1, #6c4cf5), var(--c2, #ff5c9a));
}
[class*="st-key-subject-c1-"]::before { --c1: #ff5c9a; --c2: #ff9f43; }
[class*="st-key-subject-c2-"]::before { --c1: #1fbfa8; --c2: #4aa8ff; }
[class*="st-key-subject-c3-"]::before { --c1: #ff9f43; --c2: #ffd43b; }
.vb-subject-top { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.vb-code {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: .78rem; font-weight: 700;
    background: #ece7ff; color: #5236d6;
    padding: 3px 9px; border-radius: 8px;
}
.vb-section { font-size: .82rem; color: var(--ink-soft); }
.vb-subject-name { font-family: var(--display); font-weight: 750; font-size: 1.3rem; color: var(--ink); margin: 8px 0 12px; line-height: 1.25; }
.vb-stats { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 6px; }
.vb-stat { font-size: .85rem; font-weight: 600; padding: 6px 12px; border-radius: 999px; }
.vb-stat b { font-family: var(--display); font-size: 1rem; margin-right: 4px; }
.vb-stat:nth-child(1) { background: #ece7ff; color: #5236d6; }
.vb-stat:nth-child(2) { background: #ffe3ee; color: #c3306a; }
.vb-stat:nth-child(3) { background: #dcf7f2; color: #11806f; }
.vb-stat:nth-child(4) { background: #fff0dc; color: #b45f07; }

.vb-empty {
    text-align: center;
    padding: 34px 20px;
    border: 2px dashed #d9d2f5;
    border-radius: 20px;
    background: rgba(255, 255, 255, .6);
    color: var(--ink-soft);
}
.vb-empty b { display: block; font-family: var(--display); font-size: 1.15rem; color: var(--ink); margin-bottom: 4px; }
</style>
""",
        unsafe_allow_html=True,
    )
