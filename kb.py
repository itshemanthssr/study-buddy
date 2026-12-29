import re

import chromadb
import streamlit as st

from config import CHROMA_PATH, COLLECTION_NAME, MAX_DISTANCE, NOTES_DIR

SUBJECT_RE = {
    "SQL": re.compile(r"\b(?:sql|oracle|dbms|rdbms|ddl|dml|tcl|dcl)\b", re.I),
    "Python": re.compile(r"\bpython\b", re.I),
}


def query_subject(query):
    # explicit subject in the query keeps retrieval inside that subject's notes
    hits = [subject for subject, pattern in SUBJECT_RE.items() if pattern.search(query)]
    return hits[0] if len(hits) == 1 else None


# drop frontmatter and source/date headers so retrieval/quiz stay on study content
def clean_note(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text.strip(), flags=re.S)
    if re.match(r"^(?:title|source_file|date_range|total_pages|topics):", text):
        h1 = re.search(r"^# .*$", text, flags=re.M)
        if h1:
            text = text[h1.start():]
    text = re.sub(r"^>\s*\*\*Source:\*\*.*\n?", "", text, flags=re.M)
    return text.strip()


def note_subject(path):
    head = path.read_text(encoding="utf-8")[:600].lower()
    return "SQL" if "sql" in path.stem.lower() or re.search(r"^\ufeff?title:.*sql|^# .*sql", head, re.M) else "Python"


# cache ChromaDB (with its bundled MiniLM embedder) and load syllabus notes
@st.cache_resource
def load_kb():
    ids, docs, metadatas = [], [], []
    for path in sorted(NOTES_DIR.glob("*.md")):
        subject = note_subject(path)
        for i, block in enumerate(re.split(r"\n(?=#{2,3} )", path.read_text(encoding="utf-8"))):
            text = clean_note(block)
            if text:
                ids.append(f"{path.stem}:{i}")
                docs.append(text)
                metadatas.append({"subject": subject})

    chromadb_client = chromadb.PersistentClient(path=str(CHROMA_PATH))
    collection = chromadb_client.get_or_create_collection(COLLECTION_NAME)
    collection.upsert(ids=ids, documents=docs, metadatas=metadatas)
    stale = set(collection.get().get("ids") or []) - set(ids)
    if stale:
        collection.delete(ids=list(stale))
    return collection


def retrieve_notes(query, collection):
    subject = query_subject(query)
    where = {"subject": subject} if subject else None
    results = collection.query(query_texts=[query], n_results=3, where=where)
    docs = (results["documents"] or [[]])[0]
    distances = (results["distances"] or [[]])[0]
    if not docs or distances[0] > MAX_DISTANCE:
        return None
    return "\n\n".join(doc for doc, distance in zip(docs, distances) if distance <= MAX_DISTANCE)


def list_subjects(collection):
    metadatas = collection.get(include=["metadatas"]).get("metadatas") or []
    return sorted({m.get("subject") for m in metadatas if m and m.get("subject")})


def subject_context(collection, subject, max_chunks=8):
    docs = collection.get(where={"subject": subject}, include=["documents"]).get("documents") or []
    if not docs:
        return None
    step = max(1, len(docs) // max_chunks)
    picked = docs[::step][:max_chunks]
    return "\n\n".join(doc[:1500] for doc in picked)
