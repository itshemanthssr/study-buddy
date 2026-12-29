import json
import re

import requests

from config import MCP_STOPWORDS, MCP_URL


def clean_description(raw):
    # MCP descriptions arrive as "description: ...\npackage: ...\nlanguage: ..." metadata blocks
    parts = []
    for line in str(raw).splitlines():
        line = line.strip()
        if not line:
            continue
        key, sep, value = line.partition(":")
        if sep and key.strip().lower() in {"description", "package", "language", "title"}:
            if key.strip().lower() == "description" and value.strip():
                parts.append(value.strip())
            continue
        parts.append(line)
    return " ".join(parts)


def parse_mcp_response(text, language="python", query=""):
    if text.lstrip().startswith("{"):
        payload = json.loads(text)
    else:
        data_lines = [line[5:].strip() for line in text.splitlines() if line.startswith("data:")]
        payload = json.loads(data_lines[-1])

    if payload.get("error"):
        return None

    # Microsoft Learn samples skew Azure; keep only matching language + topic-relevant, deduped samples
    keywords = {
        word
        for word in re.findall(r"[a-z_]+", query.lower())
        if len(word) >= 3 and word not in MCP_STOPWORDS
    }
    seen = set()
    refs = []
    for item in payload.get("result", {}).get("content", []):
        try:
            samples = json.loads(item.get("text", "")).get("results", [])
        except (TypeError, json.JSONDecodeError):
            continue
        for sample in samples:
            if len(refs) == 2:
                break
            if not sample.get("codeSnippet"):
                continue
            if str(sample.get("language", "")).lower() != language:
                continue
            description = clean_description(sample.get("description", ""))[:300]
            snippet = sample["codeSnippet"].replace("\r\n", "\n").strip()[:1200].rstrip()
            blob = f"{description} {snippet}".lower()
            if keywords and not any(word in blob for word in keywords):
                continue
            link = str(sample.get("link", "")).strip()
            key = (description, link)
            if key in seen:
                continue
            seen.add(key)
            parts = ([f"**{description}**"] if description else []) + [f"```{language}\n{snippet}\n```"]
            if link:
                parts.append(f"[View sample on Microsoft Learn]({link})")
            refs.append("\n\n".join(parts))
    return "\n\n---\n\n".join(refs)[:4000] or None


SQL_TERMS_RE = re.compile(
    r"\b(?:sql|select|from|where|group\s+by|having|order\s+by|join|insert|update|delete|create\s+table|drop|alter|truncate|commit|rollback|savepoint|grant|revoke|ddl|dml|tcl|dcl|primary\s+key|foreign\s+key|constraint|normalization|subquery|aggregate)\b",
    re.I,
)


def verify_syntax(query):
    # synchronous JSON-RPC tools/call to Microsoft Learn MCP
    language = "sql" if SQL_TERMS_RE.search(query) else "python"
    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "microsoft_code_sample_search",
            "arguments": {"query": query, "language": language},
        },
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    try:
        response = requests.post(MCP_URL, headers=headers, json=body, timeout=20)
        response.raise_for_status()
        ref = parse_mcp_response(response.text, language, query)
        print(f"MCP called: status={response.status_code} chars={len(ref or '')} query={query!r}")
        return ref
    except (requests.RequestException, ValueError) as e:
        print(f"MCP failed: {e}")
        return None
