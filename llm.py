import json
import re

from dotenv import load_dotenv
from groq import Groq

from config import (
    CHAT_MODEL,
    REAL_WORLD_PROMPT,
    ROUTER_PROMPT,
    SYSTEM_PROMPT,
    TITLE_MODEL,
    TITLE_PROMPT,
)

load_dotenv()
client = Groq()

UNICODE_SPACES_RE = re.compile(r"[\u00a0\u1680\u2000-\u200a\u202f\u205f\u3000]+")
LONG_SPACE_RUN_RE = re.compile(r"[ \t]{20,}")
UNICODE_SPACE_RUN_RE = re.compile(r"[\u2000-\u200a\u202f\u205f\u3000]{20,}")
REPEAT_CHAR_RE = re.compile(r"([^\n])\1{200,}")


def is_degenerate(text):
    # gpt-oss occasionally loops on em-spaces or repeats a character until the token limit
    text = text or ""
    return bool(UNICODE_SPACE_RUN_RE.search(text) or REPEAT_CHAR_RE.search(text))


def clean_text(text):
    text = UNICODE_SPACES_RE.sub(" ", text or "")
    text = LONG_SPACE_RUN_RE.sub(" ", text)
    return text.strip()


def extract_json(text):
    # tolerate common LLM JSON slips: trailing commas and stray quotes before brackets
    start, end = text.find("{"), text.rfind("}")
    payload = re.sub(r",\s*(?:\"\"|\")?\s*([}\]])", r"\1", text[start:end + 1])
    return json.loads(payload)


def fetch_response(context, system_prompt=SYSTEM_PROMPT, model=CHAT_MODEL, temperature=0.5):
    # only role/content go to Groq; UI metadata like syntax refs stays local
    messages = [{"role": "system", "content": system_prompt}] + [
        {"role": m["role"], "content": m["content"]} for m in context
    ]
    content = ""
    for attempt in range(2):
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature if attempt == 0 else min(temperature, 0.2),
        )
        content = response.choices[0].message.content or ""
        finish = response.choices[0].finish_reason
        if finish != "length" and not is_degenerate(content):
            return clean_text(content)
        print(f"Degenerate/truncated reply (finish={finish}); retrying...")
    return clean_text(content)


def route_request(user_prompt):
    try:
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=[
                {"role": "system", "content": ROUTER_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0,
            max_tokens=100,
        )
        data = extract_json(response.choices[0].message.content)
        return data.get("mode") == "quiz", str(data.get("topic") or "").strip(" .?!")
    except Exception:
        return False, ""


def judge_real_world(query, ref):
    try:
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=[
                {"role": "system", "content": REAL_WORLD_PROMPT},
                {"role": "user", "content": f"Question: {query}\n\nMicrosoft Learn samples:\n{ref[:2000]}"},
            ],
            temperature=0,
            max_tokens=100,
        )
        data = extract_json(response.choices[0].message.content)
        label = str(data.get("label") or "").strip()[:70]
        return label if data.get("show") and label else None
    except Exception:
        # if judge fails, keep the existing filtered-sample behavior
        return "Microsoft Learn example"


def generate_title(chat):
    suffix = {"role": "user", "content": "Summarize our chat above as a 3-5 word title."}
    title = fetch_response(
        chat + [suffix],
        system_prompt=TITLE_PROMPT,
        model=TITLE_MODEL,
        temperature=0.2,
    )
    return title.strip().strip('"')[:60] or "Saved chat"
