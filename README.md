# Study Buddy

A Python & SQL tutor built with Streamlit, grounded strictly in your uploaded syllabus notes.

## Features

- **Tutor (Chat):** Ask questions in plain English. Searches your notes first, verifies syntax via Microsoft Learn MCP, explains answers from the notes, and optionally offers a 3-question follow-up quiz built from what was just taught.
- **Guided Learning:** Enter a topic to get a 3 to 5 step lesson grounded in your notes, ending with a quick quiz.
- **Mini-Quiz:** Jump straight to 3 multiple-choice questions, either topic-wise or across a full subject (Python or SQL).
- **Local chat history:** Conversations are saved to `chat_history.json` and auto-titled after the second turn (or when starting a new chat).
- **Day & Night mode:** Warm paper light theme and dark night study theme in the sidebar.

## How it works

1. **Fast local checks** handle greetings, thanks, and explicit quiz requests with zero API calls.
2. **ChromaDB retrieval** searches `notes/*.md` using Chroma's default `all-MiniLM-L6-v2` ONNX embedder. Off-syllabus questions are declined before any LLM call.
3. **Groq LLM** powers answers, guided lessons, quizzes, casual quiz-intent routing, and real-world example filtering (`openai/gpt-oss-120b`), plus short chat titles (`qwen/qwen3.8-27b`).
4. **Microsoft Learn MCP** checks syntax and pulls relevant real-world code examples in Tutor mode.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Add your Groq API key in a `.env` file:
   ```env
   GROQ_API_KEY=your_key_here
   ```
3. Place your Markdown study notes in `notes/`.
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit entry point, theme CSS variables, mode dispatch |
| `components.py` | Sidebar, mode switcher, chat messages, quiz UI |
| `views.py` | Tutor, Guided Learning, and Mini-Quiz views |
| `sessions.py` | Session state, `chat_history.json` persistence, auto-titling |
| `kb.py` | Note cleaning, ChromaDB indexing, and retrieval |
| `llm.py` | Groq client, retry/cleanup, router, judge, title generator |
| `mslearn.py` | Microsoft Learn MCP JSON-RPC syntax & sample lookup |
| `quiz.py` | Quiz generation, strict validation, and state helpers |
| `focus.py` | Guided Learning lesson generation and parser |
| `config.py` | Prompts, regexes, model names, and paths |
| `styles.css` | Light/dark theme styling |
| `notes/` | Python & SQL Markdown syllabus notes |
