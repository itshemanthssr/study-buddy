import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
NOTES_DIR = BASE_DIR / "notes"
CHROMA_PATH = BASE_DIR.parent / "chromaDB_vec"
HISTORY_PATH = BASE_DIR / "chat_history.json"
COLLECTION_NAME = "study_buddy_notes"
MAX_DISTANCE = 1.2
MCP_URL = "https://learn.microsoft.com/api/mcp?maxTokenBudget=2000"

# Groq models: gpt-oss for chat, quiz, routing and judging; qwen only for chat titles
MODELS = ["openai/gpt-oss-120b", "qwen/qwen3.8-27b"]
CHAT_MODEL = MODELS[0]
TITLE_MODEL = MODELS[1]

SYSTEM_PROMPT = (
    "You are Study Buddy, a tutor for the supplied Python and SQL syllabus. "
    "The text inside <rag_ssot> is the strict Single Source of Truth: answer only from it, "
    "and say when the notes do not contain the answer. "
    "For concept or code explanations, use clear numbered steps (Step 1, Step 2, ...) when the flow actually has multiple stages. "
    "For simple factual lookups (a list, a definition, a yes/no), answer directly in plain prose or bullets; never force 'Step 1/Step 2' headings or invent tutorial filler. "
    "The text inside <ms_learn_ref> is only for verifying syntax examples from <rag_ssot>; "
    "never use it to introduce new topics or contradict <rag_ssot>. If it is unavailable, "
    "answer from <rag_ssot> and note that syntax was not verified. Refuse topics outside the notes. "
    "Be concise, zero filler and fluff."
)

QUIZ_PROMPT = (
    "Create exactly 3 multiple-choice questions using only <rag_ssot>. "
    "Focus strictly on <topic> when it is provided; do not drift to unrelated concepts. "
    "Never ask about document metadata such as schedules, page numbers, or file names. "
    "Every question must be fully self-contained for a student who cannot see <rag_ssot>: never mention a function, class, variable, or code example unless its complete exact code is included in the question text. "
    "If a question asks for output or behavior of code, paste the full runnable snippet inside the question string (with \\n newlines). Never write 'given X' without showing X. "
    "Never mention 'the notes', 'the provided material', 'the syllabus', or '<rag_ssot>' in a question. "
    "Never ask about a named sample dataset or table (such as SCOTT.EMP) unless every row/value needed to solve the question is included in the question itself. "
    "Prefer questions whose answer does not depend on unseen table rows, memorized values, or assumed row order; if row order matters, include the rows in the question. "
    "Each question must have 4 options, exactly one correct answer, and a one-line explanation grounded in <rag_ssot>. "
    'Return only raw JSON: {"questions":[{"question":"...","options":["...","...","...","..."],"answer":0,"explanation":"..."}]} '
    "where answer is the 0-based index of the correct option. No markdown fences."
)

FOCUS_PROMPT = (
    "Create a focused lesson using only <rag_ssot>. "
    "Focus strictly on <topic>; ignore unrelated concepts that appear in the same excerpt. "
    'Return only raw JSON: {"steps":[{"title":"<short heading>","body":"<markdown explanation>","code":"<optional code snippet or empty string>"}]} '
    "with between 3 and 5 steps. Choose the step count (3 to 5) based on how many concepts <rag_ssot> covers. "
    "Never prefix titles with 'Step 1', 'Step 2', numbers, or labels; the UI already shows step progress, so use only the topic heading. "
    "Each body must be a self-contained explanation of at least 3-5 sentences, and may go longer as needed: "
    "explain the concept, why it matters, and use proper Markdown (blank lines between paragraphs and before/after lists or tables). "
    "Put any code example in the separate code field as plain code without markdown fences; use inline backticks only for single identifiers/expressions in body. "
    "Order steps simplest first. If the request asks for an in-depth or detailed explanation, add depth inside each step rather than more steps. "
    "Never mention dates, schedules, page numbers, or file names. Do not wrap the JSON in code fences."
)

TITLE_PROMPT = "Strictly output a 3-5 word title summarizing this conversation."

ROUTER_PROMPT = (
    "You route chat messages for a study app. Decide whether the user is asking to be quizzed/tested "
    "on a topic (including 'ask me questions about X', 'give me a quiz on X', 'practice X', "
    "'test my knowledge of X', 'quiz me on X'). Return only raw JSON: "
    '{"mode":"quiz","topic":"<short topic from the message>"} or {"mode":"tutor"}. '
    "If quiz with no topic, use an empty topic string. Do not answer the message."
)

REAL_WORLD_PROMPT = (
    "You decide if Microsoft Learn code samples genuinely help a beginner understand the given Python/SQL question "
    "by showing a real-world use. Accept if the core code pattern clearly demonstrates the concept, even with some "
    "Microsoft/Azure context. Reject if the sample is mostly product setup, CLI steps, SDK boilerplate, or only "
    "mentions the topic in passing. "
    'Return only raw JSON: {"show":true,"label":"<real-world use, max 8 words, beginner-friendly>"} '
    'or {"show":false,"label":""}. No markdown fences.'
)

REFUSAL = "This topic is outside the syllabus notes, so I can't answer it."
NO_TOPIC = "Which topic from the notes should I quiz you on?"
QUIZ_ERROR = "Could not generate the quiz. Try again."
FOCUS_ERROR = "Could not prepare the lesson. Try again."
QUIZ_TOPIC_EXAMPLES = "e.g. datatypes, exceptions, OOP, file handling, SQL joins"

GREETING_RE = re.compile(
    r"^(?:hi+|hello+|hey+|yo|greetings|good\s+(?:morning|afternoon|evening))(?:\s+there)?[!. ]*$",
    re.I,
)
GREETING_REPLY = 'Hello! Ask me a Python or SQL question from the notes, or say "quiz me on <topic>".'
THANKS_RE = re.compile(
    r"^(?:thanks|thank\s+you|thx|ty)(?:\s+(?:a\s+lot|so\s+much|very\s+much))?[!. ]*$",
    re.I,
)
THANKS_REPLY = "You're welcome! Ask another Python or SQL question anytime."

QUIZ_TRIGGER_RE = re.compile(
    r"\b(?:quiz|test|assess|evaluate|grill|examine)\s+(?:me|my\s+knowledge)(?:\s+(?:on|about|of))?\s*(.*)",
    re.I,
)
QUIZ_SHORT_RE = re.compile(
    r"^(?:quiz|test|assess|evaluate|grill|examine)(?:\s+(?:on|about))?\s*(.*)$",
    re.I,
)
FOLLOWUP_QUIZ_RE = re.compile(r"\b(?:quiz|assess|assessment|evaluate|evaluation)\b", re.I)
FOLLOWUP_USER_RE = re.compile(r"\b(?:me|my|mine|us|our)\b", re.I)

MCP_STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "what", "who", "how", "do", "does", "did",
    "i", "me", "my", "of", "in", "on", "to", "for", "about", "and", "or", "with", "explain",
    "tell", "show", "give", "python", "sql", "please", "this", "that", "it", "can", "could",
    "would", "should",
}
