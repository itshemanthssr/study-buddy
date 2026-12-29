from config import FOCUS_PROMPT
from llm import extract_json, fetch_response


def parse_steps(text):
    try:
        data = extract_json(text)
        raw_steps = data.get("steps", [])
        if not isinstance(raw_steps, list):
            return None
        steps = []
        for step in raw_steps:
            if isinstance(step, dict):
                title = str(step.get("title") or "").strip()
                body = str(step.get("body") or "").strip()
                code = str(step.get("code") or "").strip()
                if title and body:
                    steps.append({"title": title, "body": body, "code": code})
        return steps if 3 <= len(steps) <= 5 else None
    except (ValueError, TypeError, AttributeError):
        return None


def build_lesson(rag_context, topic=""):
    for temperature in (0.3, 0.1):
        try:
            raw = fetch_response(
                [{"role": "user", "content": f"<topic>{topic}</topic>\n<rag_ssot>\n{rag_context}\n</rag_ssot>"}],
                system_prompt=FOCUS_PROMPT,
                temperature=temperature,
            )
            steps = parse_steps(raw)
            if steps:
                return steps
            print("Lesson parse failed; retrying...")
        except Exception as e:
            print(f"Lesson generation failed: {e}")
    return None
