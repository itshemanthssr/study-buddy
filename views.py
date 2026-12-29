import re

import streamlit as st

import sessions
from components import heading, notebook_uri, render_message, render_quiz, reply_in_chat
from config import (
    FOLLOWUP_QUIZ_RE,
    FOLLOWUP_USER_RE,
    FOCUS_ERROR,
    GREETING_RE,
    GREETING_REPLY,
    NO_TOPIC,
    QUIZ_ERROR,
    QUIZ_TOPIC_EXAMPLES,
    QUIZ_TRIGGER_RE,
    QUIZ_SHORT_RE,
    REFUSAL,
    THANKS_RE,
    THANKS_REPLY,
)
from focus import build_lesson
from kb import list_subjects, retrieve_notes, subject_context
from llm import fetch_response, judge_real_world, route_request
from mslearn import verify_syntax
from quiz import build_quiz, reset_quiz, set_quiz, start_quiz

FOLLOWUP_WORD_RE = re.compile(r"[a-z][a-z_]{2,}")
FOLLOWUP_FILLER = {
    "the", "and", "for", "with", "what", "does", "did", "how", "why", "are", "you", "your",
    "has", "have", "had", "was", "were", "can", "could", "would", "should", "will", "from",
    "about", "not", "but", "all", "any", "some", "they", "their", "our", "its", "into",
    "than", "then", "also", "just", "very", "too", "please", "give", "show", "tell", "provide",
}
FOLLOWUP_CUES = {
    "that", "this", "those", "these", "them", "more", "else", "another", "sure", "really",
    "explain", "elaborate", "simpler", "simple", "example", "examples", "continue", "clarify",
    "detail", "details", "describe", "mean", "means", "understand", "confused", "again", "wait",
}
EXPLICIT_FOLLOWUP_RE = re.compile(
    r"\b(?:(?:did|do)\s+not|didn'?t|don'?t)\s+understand\b"
    r"|\b(?:explain|say|put)\b[^.?!]{0,40}\b(?:simpler|simple|again|like\s+i(?:'m|\s+am)\s+(?:five|5|a\s+child|a\s+kid))\b"
    r"|\beli5\b|\b(?:still\s+)?confused\b|\bnot\s+clear\b"
    r"|\b(?:did\s+not|didn'?t|do\s+not|don'?t)\s+get\s+(?:it|that)\b",
    re.I,
)


def is_contextual_followup(prompt, prior_user):
    # vague short follow-ups reuse the prior topic; new questions with unknown content words stay gated
    if not prior_user:
        return False
    if EXPLICIT_FOLLOWUP_RE.search(prompt):
        return True
    if len(prompt.split()) > 12:
        return False
    prior = {w for w in FOLLOWUP_WORD_RE.findall(prior_user.lower()) if w not in FOLLOWUP_FILLER}
    tokens = {w for w in FOLLOWUP_WORD_RE.findall(prompt.lower()) if w not in FOLLOWUP_FILLER}
    if not tokens:
        return True
    unknown = tokens - prior - FOLLOWUP_CUES
    return bool(tokens & (prior | FOLLOWUP_CUES)) and not unknown


def handle_tutor_prompt(session, user_prompt, collection):
    # show user's prompt immediately, before any retrieval/MCP/LLM work
    session.chat.append({"role": "user", "content": user_prompt})
    render_message({"role": "user", "content": user_prompt})
    sessions.ensure_session(session)
    sessions.save_store(session)
    process_tutor_prompt(session, user_prompt, collection)


def process_tutor_prompt(session, user_prompt, collection):
    # greetings/thanks are handled locally; no retrieval, MCP, or LLM call
    if GREETING_RE.match(user_prompt.strip()):
        reply_in_chat(session, GREETING_REPLY)
        sessions.save_store(session)
        return
    if THANKS_RE.match(user_prompt.strip()):
        reply_in_chat(session, THANKS_REPLY)
        sessions.save_store(session)
        return

    quiz_match = QUIZ_TRIGGER_RE.search(user_prompt) or QUIZ_SHORT_RE.match(user_prompt.strip())
    prior_user = sessions.last_user(session.chat[:-1])
    words = user_prompt.split()
    followup_quiz = (
        not quiz_match
        and prior_user
        and len(words) <= 8
        and FOLLOWUP_QUIZ_RE.search(user_prompt)
        and (len(words) <= 4 or FOLLOWUP_USER_RE.search(user_prompt))
    )

    if quiz_match or followup_quiz:
        topic = ((quiz_match.group(1) if quiz_match else "") or "").strip(" .?!")
        if not topic:
            topic = prior_user or ""
        with st.spinner("Generating quiz..."):
            error = start_quiz(session, topic, collection)
        if error:
            reply_in_chat(session, error)
            sessions.save_store(session)
            return
        sessions.save_store(session)
        st.rerun()

    reset_quiz(session)
    lookup = user_prompt
    rag_context = retrieve_notes(lookup, collection)

    # vague follow-ups ("are you sure? range has more") only retrieve when combined with the prior turn
    if rag_context is None and is_contextual_followup(user_prompt, prior_user):
        lookup = f"{prior_user} {user_prompt}"
        rag_context = retrieve_notes(lookup, collection)

    if rag_context is None:
        # out-of-syllabus: block LLM/MCP immediately
        reply_in_chat(session, REFUSAL)
        sessions.save_store(session)
        return

    # gate passed; let the router detect natural-language quiz requests
    is_quiz, topic = route_request(user_prompt)
    if is_quiz:
        with st.spinner("Generating quiz..."):
            error = start_quiz(session, topic, collection)
        if error:
            reply_in_chat(session, error)
            sessions.save_store(session)
            return
        sessions.save_store(session)
        st.rerun()

    with st.spinner("Thinking..."):
        mcp_ref = verify_syntax(lookup)
        syntax_state = "verified" if mcp_ref else "unverified"
        prompt_ref = mcp_ref or "Unavailable or no relevant sample. Answer from <rag_ssot> only and note that syntax was not verified."

        grounded_prompt = (
            f"<rag_ssot>\n{rag_context}\n</rag_ssot>\n\n"
            f"<ms_learn_ref>\n{prompt_ref}\n</ms_learn_ref>\n\n"
            f"Question: {user_prompt}"
        )
        reply = fetch_response(session.chat[:-1] + [{"role": "user", "content": grounded_prompt}])

    real_label = judge_real_world(lookup, mcp_ref) if syntax_state == "verified" else None
    reply_in_chat(
        session,
        reply,
        syntax=syntax_state,
        mcp_ref=mcp_ref if syntax_state == "verified" else None,
        real_label=real_label,
    )
    if len(session.chat) == 4:
        sessions.update_title(session)
    sessions.save_store(session)

    # two-step check: offer the quiz, only generate it from what was just taught
    session.quiz_offer = {"topic": user_prompt.strip(" .?!")[:60], "notes": reply}
    st.rerun()


def render_tutor(session, collection):
    if not session.chat and not session.quiz:
        with st.container(key="welcome_shell"):
            art = notebook_uri()
            title = "A quiet moment to learn." if session.night_mode else "Curiosity starts here."
            subtitle = "Learn peacefully, one concept at a time." if session.night_mode else "Every question is a new beginning."
            st.markdown(
                '<section class="welcome-hero">'
                '<div class="study-particles" aria-hidden="true">'
                "<i>&lt;/&gt;</i><i>SELECT</i><i>def</i><i>✧</i><i>·</i></div>"
                + (f'<img class="notebook-art" src="{art}" alt="Python and SQL notebook with pencil">' if art else "")
                + f"<h1>{title}</h1>"
                + f'<p class="subtitle">{subtitle}</p>'
                + "</section>",
                unsafe_allow_html=True,
            )
            user_prompt = st.chat_input("Ask anything about Python or SQL from the notes...")
        if user_prompt:
            # switch to chat layout on the next rerun so the prompt renders at the top, not below the hero
            session.chat.append({"role": "user", "content": user_prompt})
            sessions.ensure_session(session)
            sessions.save_store(session)
            session.pending_prompt = user_prompt
            st.rerun()
        return

    heading("Study session", "Ask about Python or SQL from the notes.")
    for msg in session.chat:
        render_message(msg)

    if session.quiz:
        with st.chat_message("assistant"):
            if session.quiz_topic:
                st.caption(f"Quiz – {session.quiz_topic}")
            render_quiz(session)
    elif session.quiz_offer:
        offer = session.quiz_offer
        with st.container(key="quiz_offer"):
            st.markdown("**Was that clear?**")
            yes, no = st.columns(2)
            if yes.button("Got it, quiz me", type="primary", key="quiz_offer_yes", width="stretch"):
                with st.spinner("Generating quiz..."):
                    quiz = build_quiz(offer["notes"], offer["topic"])
                if quiz:
                    set_quiz(session, quiz, offer["topic"])
                    sessions.save_store(session)
                    st.rerun()
                st.error(QUIZ_ERROR)
            if no.button("Not yet, ask a follow-up", key="quiz_offer_no", width="stretch"):
                session.quiz_offer = None
                st.rerun()

    user_prompt = st.chat_input("Ask anything related to Python and SQL")
    if user_prompt:
        handle_tutor_prompt(session, user_prompt, collection)
    elif session.pending_prompt:
        pending = session.pending_prompt
        session.pending_prompt = None
        process_tutor_prompt(session, pending, collection)


def render_focused(session, collection):
    heading("Guided Learning", "One step at a time, then a quick quiz.")
    lesson = session.lesson

    if session.quiz and lesson:
        with st.container(border=True):
            st.caption(f"Topic: {lesson['topic']}")
            st.caption(f"Quiz – {session.quiz_topic}")
            render_quiz(session)
        if session.quiz_index >= len(session.quiz) and st.button("Learn another topic", key="focus_restart"):
            reset_quiz(session)
            session.lesson = None
            st.rerun()
        return

    if not lesson:
        topic = st.text_input("Topic to learn", key="focus_topic", placeholder=QUIZ_TOPIC_EXAMPLES)
        if st.button("Start Learning", type="primary", key="focus_start"):
            topic = topic.strip(" .?!")
            if not topic:
                st.warning("Enter a topic from the notes.")
                return
            rag_context = retrieve_notes(topic, collection)
            if rag_context is None:
                st.error(REFUSAL)
                return
            with st.spinner("Preparing lesson..."):
                steps = build_lesson(rag_context, topic)
            if not steps:
                st.error(FOCUS_ERROR)
                return
            session.lesson = {"topic": topic[:60], "notes": rag_context, "steps": steps, "index": 0}
            reset_quiz(session)
            st.rerun()
        return

    steps = lesson["steps"]
    index = lesson["index"]
    st.caption(f"Topic: {lesson['topic']}")
    st.progress((index + 1) / len(steps), text=f"Step {index + 1} of {len(steps)}")
    with st.container(border=True):
        step = steps[index]
        title, body, code = step.get("title", ""), step.get("body", ""), step.get("code", "")
        if title:
            st.markdown(f"#### {title}")
        st.markdown(body)
        if code:
            st.code(code, language="sql" if "sql" in lesson["topic"].lower() else "python")

    if index < len(steps) - 1:
        if st.button("Next step →", type="primary", key="focus_next"):
            lesson["index"] += 1
            st.rerun()
    elif st.button("Finish & Quiz", type="primary", key="focus_finish"):
        with st.spinner("Generating quiz..."):
            quiz = build_quiz(lesson["notes"], lesson["topic"])
        if quiz:
            set_quiz(session, quiz, lesson["topic"])
            st.rerun()
        st.error(QUIZ_ERROR)
    if index > 0 and st.button("← Previous step", key="focus_prev"):
        lesson["index"] -= 1
        st.rerun()

    if st.button("Change topic", key="focus_change"):
        reset_quiz(session)
        session.lesson = None
        st.rerun()


def render_miniquiz(session, collection):
    heading("Mini-Quiz", "Already know the topic? Jump straight to 3 questions.")
    if session.quiz:
        if session.quiz_topic:
            st.caption(f"Topic: {session.quiz_topic}")
        render_quiz(session)

    if not session.quiz or session.quiz_index >= len(session.quiz):
        scope = st.radio("Quiz scope", ["Topic-wise", "Full subject"], horizontal=True, key="quiz_scope")
        if scope == "Full subject":
            subjects = list_subjects(collection)
            if not subjects:
                st.caption("No subjects loaded from the notes.")
                return
            subject = st.selectbox("Subject", subjects, key="quiz_subject")
            if st.button("Start New Quiz", type="primary", key="start_subject_quiz"):
                context = subject_context(collection, subject)
                if not context:
                    st.error(REFUSAL)
                    return
                with st.spinner("Generating quiz..."):
                    quiz = build_quiz(context, f"{subject} (full subject)")
                if quiz:
                    set_quiz(session, quiz, f"{subject} (full subject)")
                    st.rerun()
                st.error(QUIZ_ERROR)
        else:
            topic = st.text_input("Quiz topic", key="quiz_topic_input", placeholder=QUIZ_TOPIC_EXAMPLES)
            if st.button("Start New Quiz", type="primary", key="start_new_quiz"):
                with st.spinner("Generating quiz..."):
                    error = start_quiz(session, topic, collection)
                if error:
                    (st.warning if error == NO_TOPIC else st.error)(error)
                else:
                    st.rerun()
            elif not session.quiz:
                st.caption(f"Enter a topic from the notes ({QUIZ_TOPIC_EXAMPLES}) for 3 MCQs.")
