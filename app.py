import streamlit as st

from components import render_mode_switcher, render_sidebar
from config import BASE_DIR
from kb import load_kb
from sessions import init_state
from views import render_focused, render_miniquiz, render_tutor

st.set_page_config(page_title="Study Buddy", page_icon="📖", layout="wide", initial_sidebar_state="expanded")

session = st.session_state
init_state(session)

css = (BASE_DIR / "styles.css").read_text(encoding="utf-8")
if session.night_mode:
    # dark palette from the reference design
    css += """
:root {
    --paper: #202030; --sidebar-paper: #292536; --ink: #f1b6c8; --ink-dark: #ffd6e1;
    --text: #f5e9e4; --muted: #cbb5c0; --line: #534556; --card: #302936;
    --surface: #392f40; --glow: #b78b7955; --button-fill: #78364f; --button-hover: #8f4260; --button-text: #fff5ea;
    --hero-end: #292337; --accent: #e7bc89; --bar: #292536; --bar-hover: #3d3346;
}
.notebook-art { mix-blend-mode: normal; border-radius: 18px; }
"""
st.markdown("<style>" + css + "</style>", unsafe_allow_html=True)
collection = load_kb()

render_sidebar(session)
render_mode_switcher(session)

if session.mode == "Guided Learning":
    render_focused(session, collection)
elif session.mode == "Mini-Quiz":
    render_miniquiz(session, collection)
else:
    render_tutor(session, collection)
