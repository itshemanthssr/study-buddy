import json
from uuid import uuid4

from config import HISTORY_PATH
from llm import generate_title
from quiz import reset_quiz


def first_prompt_title(chat):
    text = next((m.get("content", "") for m in chat if m.get("role") == "user"), "Saved chat")
    text = " ".join(str(text).split()) or "Saved chat"
    return text[:44].rstrip() + "…" if len(text) > 44 else text


def load_store():
    try:
        data = json.loads(HISTORY_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    history = [entry for entry in data.get("history", []) if isinstance(entry, dict)]
    for entry in history:
        if not entry.get("id"):
            entry["id"] = uuid4().hex[:8]
    active_id = data.get("active_id")
    if active_id not in {entry["id"] for entry in history}:
        active_id = None
    return {"history": history, "active_id": active_id}


def find_entry(history, entry_id):
    return next((entry for entry in history if entry.get("id") == entry_id), None)


def save_store(session):
    entry = find_entry(session.history, session.active_id)
    if entry is not None:
        entry["chat"] = list(session.chat)
    data = {"history": session.history, "active_id": session.active_id}
    tmp = HISTORY_PATH.with_suffix(".tmp")
    try:
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        tmp.replace(HISTORY_PATH)
    except OSError as e:
        print(f"History save failed: {e}")


def init_state(session):
    store = load_store()
    entry = find_entry(store["history"], store["active_id"])
    defaults = {
        "history": store["history"],
        "active_id": store["active_id"],
        "chat": list(entry.get("chat", [])) if entry else [],
        "pending_prompt": None,
        "mode": "Tutor",
        "night_mode": False,
        "quiz": [],
        "quiz_id": 0,
        "quiz_index": 0,
        "quiz_score": 0,
        "quiz_counter": 0,
        "quiz_feedback": None,
        "quiz_topic": "",
        "quiz_offer": None,
        "lesson": None,
    }
    for key, value in defaults.items():
        if key not in session:
            session[key] = value


def ensure_session(session):
    # create the history entry as soon as the first message of a chat is sent
    if session.active_id:
        return
    entry = {"id": uuid4().hex[:8], "title": first_prompt_title(session.chat), "chat": list(session.chat)}
    session.history.append(entry)
    session.active_id = entry["id"]


def reset_lesson(session):
    session.lesson = None


def clear_chat(session):
    save_store(session)
    session.chat = []
    session.active_id = None
    session.pending_prompt = None
    reset_quiz(session)
    reset_lesson(session)
    save_store(session)


def open_mode(session, mode):
    if session.mode == mode:
        return
    session.mode = mode
    clear_chat(session)


def update_title(session):
    entry = find_entry(session.history, session.active_id)
    if entry is not None and session.chat:
        try:
            entry["title"] = generate_title(session.chat)
        except Exception as e:
            print(f"Title generation failed: {e}")


def new_session(session):
    entry = find_entry(session.history, session.active_id)
    if entry is not None and entry.get("chat"):
        update_title(session)
    elif session.chat:
        session.history.append({
            "id": uuid4().hex[:8],
            "title": first_prompt_title(session.chat),
            "chat": list(session.chat),
        })
    session.chat = []
    session.active_id = None
    reset_quiz(session)
    reset_lesson(session)
    save_store(session)


def delete_session(session, entry):
    session.history = [e for e in session.history if e.get("id") != entry.get("id")]
    if session.active_id == entry.get("id"):
        session.chat = []
        session.active_id = None
        reset_quiz(session)
        reset_lesson(session)
    save_store(session)


def restore_chat(session, entry):
    save_store(session)
    session.chat = list(entry.get("chat", []))
    session.active_id = entry.get("id")
    session.mode = "Tutor"
    reset_quiz(session)
    reset_lesson(session)
    save_store(session)


def last_user(messages):
    return next((m["content"] for m in reversed(messages) if m.get("role") == "user"), None)
