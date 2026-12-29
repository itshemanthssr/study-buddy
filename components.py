from base64 import b64encode

import streamlit as st

import sessions
from config import BASE_DIR


@st.cache_data
def notebook_uri():
    path = BASE_DIR / "assets" / "notebook.png"
    if not path.exists():
        return ""
    return "data:image/png;base64," + b64encode(path.read_bytes()).decode("ascii")


def heading(title, subtitle=""):
    st.markdown(
        f'<div class="page-heading"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


MODES = [
    ("Tutor", ":material/chat:"),
    ("Guided Learning", ":material/auto_stories:"),
    ("Mini-Quiz", ":material/quiz:"),
]


def render_mode_switcher(session):
    with st.container(key="mode_bar"):
        cols = st.columns(len(MODES))
        for col, (mode, icon) in zip(cols, MODES):
            active = session.mode == mode
            key = "mode_" + mode.lower().replace(" ", "_").replace("-", "_")
            col.button(
                mode,
                icon=icon,
                key=key,
                width="stretch",
                type="primary" if active else "secondary",
                on_click=sessions.open_mode,
                args=(session, mode),
            )


def render_sidebar(session):
    with st.sidebar:
        st.markdown(
            '<div class="brand"><span class="brand-book" aria-hidden="true"><i></i><i></i></span>'
            "<span>Study Buddy</span></div>",
            unsafe_allow_html=True,
        )
        st.caption("Python & SQL tutor grounded in your notes")
        st.button("＋  New chat", key="new_chat", on_click=sessions.new_session, args=(session,), width="stretch", type="primary")
        st.markdown('<div class="history-title">History</div>', unsafe_allow_html=True)
        if not session.history:
            st.markdown('<div class="history-empty">Your conversations will appear here.</div>', unsafe_allow_html=True)
        for i, entry in enumerate(session.history, start=1):
            row, remove = st.columns([6, 1])
            row.button(
                f"{i}: {entry.get('title', 'Saved chat')}",
                key=f"hist{i}",
                on_click=sessions.restore_chat,
                args=(session, entry),
                width="stretch",
            )
            remove.button(
                "✕",
                key=f"del{i}",
                help="Delete chat",
                on_click=sessions.delete_session,
                args=(session, entry),
            )
        st.divider()
        st.toggle("Night study mode", key="night_mode")


def render_message(msg):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("syntax") == "verified":
            st.caption("✓", help="Syntax verified via Microsoft Learn MCP")
            if msg.get("mcp_ref") and msg.get("real_label"):
                with st.expander("Real-world examples"):
                    st.markdown(msg["mcp_ref"])
        elif msg.get("syntax") == "unverified":
            st.caption("Not verified (notes only)", help="No usable Microsoft Learn syntax reference")


def reply_in_chat(session, reply, syntax=None, mcp_ref=None, real_label=None):
    message = {"role": "assistant", "content": reply}
    if syntax:
        message["syntax"] = syntax
        message["mcp_ref"] = mcp_ref or ""
    if real_label:
        message["real_label"] = real_label
    session.chat.append(message)
    render_message(message)


def render_quiz(session):
    if not session.quiz:
        return
    if session.quiz_index >= len(session.quiz):
        st.markdown(f'<div class="big-score">{session.quiz_score}/{session.quiz_counter}</div>', unsafe_allow_html=True)
        st.success(f"Score: {session.quiz_score}/{session.quiz_counter}")
        return

    q = session.quiz[session.quiz_index]
    answered = session.quiz_feedback is not None
    st.progress((session.quiz_index + (1 if answered else 0)) / len(session.quiz))
    st.markdown(f"**Question {session.quiz_index + 1} of {len(session.quiz)}**")
    st.markdown(q["question"])

    if not answered:
        choice = st.radio(
            "Choose one:",
            q["options"],
            index=None,
            key=f"ans_{session.quiz_id}_{session.quiz_index}",
            label_visibility="collapsed",
        )
        if st.button("Submit Answer", type="primary", key=f"submit_{session.quiz_id}_{session.quiz_index}", disabled=choice is None):
            correct = choice == q["options"][q["answer"]]
            session.quiz_score += int(correct)
            session.quiz_counter += 1
            session.quiz_feedback = {"choice": choice, "correct": correct}
            st.rerun()
    else:
        feedback = session.quiz_feedback
        if feedback["correct"]:
            st.success("Correct!")
        else:
            st.error(f"Incorrect. Correct answer: {q['options'][q['answer']]}")
        if q.get("explanation"):
            st.caption(q["explanation"])

        last_question = session.quiz_index == len(session.quiz) - 1
        if st.button("See Score" if last_question else "Next Question", type="primary", key=f"next_{session.quiz_id}_{session.quiz_index}"):
            session.quiz_feedback = None
            session.quiz_index += 1
            st.rerun()
