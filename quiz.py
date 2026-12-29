import re

from config import NO_TOPIC, QUIZ_ERROR, QUIZ_PROMPT, REFUSAL
from kb import retrieve_notes
from llm import extract_json, fetch_response

# questions that point at notes/datasets the student cannot see are not self-contained
EXTERNAL_REF_RE = re.compile(
    r"\breference\s+dataset\b"
    r"|\b(?:shown|given|listed|seen)\s+in\s+the\s+(?:notes|reference|dataset|syllabus|material)\b"
    r"|\b(?:shown|given)\s+(?:above|in\s+the\s+notes)\b"
    r"|\bfrom\s+the\s+(?:notes|reference\s+dataset)\b"
    r"|\b(?:current|shown|given|above)\s+row\s+order\b|\brow\s+order\s+(?:shown|above)\b",
    re.I,
)


def reset_quiz(session):
    session.quiz = []
    session.quiz_id = 0
    session.quiz_index = 0
    session.quiz_score = 0
    session.quiz_counter = 0
    session.quiz_feedback = None
    session.quiz_topic = ""
    session.quiz_offer = None


def set_quiz(session, quiz, topic):
    session.quiz = quiz
    session.quiz_id += 1
    session.quiz_index = 0
    session.quiz_score = 0
    session.quiz_counter = 0
    session.quiz_feedback = None
    session.quiz_topic = topic
    session.quiz_offer = None


def parse_quiz(text):
    try:
        questions = extract_json(text).get("questions", [])
        if not isinstance(questions, list) or len(questions) != 3:
            return None
        normalized = []
        for q in questions:
            raw_options = q.get("options", [])
            options = (
                [option.strip() for option in raw_options if isinstance(option, str) and option.strip()]
                if isinstance(raw_options, list)
                else []
            )
            if not (isinstance(q.get("question"), str) and q["question"].strip() and len(options) == 4):
                return None
            if EXTERNAL_REF_RE.search(q["question"]):
                return None
            answer = q.get("answer")
            if isinstance(answer, bool):
                return None
            if isinstance(answer, str):
                value = answer.strip().upper()
                if value.isdigit():
                    answer = int(value)
                elif value[:1] in "ABCD":
                    answer = "ABCD".index(value[0])
                else:
                    return None
            if not isinstance(answer, int) or not 0 <= answer < 4:
                return None
            item = {
                "question": q["question"].strip(),
                "options": options,
                "answer": answer,
            }
            if q.get("explanation"):
                item["explanation"] = str(q["explanation"]).strip()
            normalized.append(item)
        return normalized
    except (ValueError, TypeError, KeyError, AttributeError):
        return None


def build_quiz(notes_context, topic="Mixed"):
    for temperature in (0.3, 0.1):
        try:
            raw_quiz = fetch_response(
                [{"role": "user", "content": f"<topic>{topic}</topic>\n<rag_ssot>\n{notes_context}\n</rag_ssot>"}],
                system_prompt=QUIZ_PROMPT,
                temperature=temperature,
            )
            quiz = parse_quiz(raw_quiz)
            if quiz:
                return quiz
            print("Quiz parse failed; retrying...")
        except Exception as e:
            print(f"Quiz generation failed: {e}")
    return None


def start_quiz(session, topic, collection):
    # gate topic through Chroma before any quiz LLM call; returns error string or None
    topic = topic.strip(" .?!")
    if not topic:
        return NO_TOPIC
    quiz_notes = retrieve_notes(topic, collection)

    # resolve vague follow-up topics like "this topic" against the previous user turn (skip current prompt)
    if quiz_notes is None and len(topic.split()) <= 4:
        prior_user = next((m["content"] for m in reversed(session.chat[:-1]) if m["role"] == "user"), None)
        if prior_user:
            quiz_notes = retrieve_notes(f"{prior_user} {topic}", collection)
            if quiz_notes is not None:
                topic = prior_user.strip(" .?!")
    if quiz_notes is None:
        return REFUSAL
    quiz = build_quiz(quiz_notes, topic[:60])
    if not quiz:
        return QUIZ_ERROR
    set_quiz(session, quiz, topic[:60])
    return None
