import os
import json
import threading
import time
import re
from typing import Dict, Any, List

UPLOAD_DIR = "uploads"
METADATA_PATH = os.path.join(UPLOAD_DIR, "metadata.json")

_lock = threading.Lock()

# Ensure upload dir exists
os.makedirs(UPLOAD_DIR, exist_ok=True)


def _load_metadata() -> Dict[str, Any]:
    if not os.path.exists(METADATA_PATH):
        return {}
    try:
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save_metadata(meta: Dict[str, Any]):
    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)


def save_document(file_id: str, original_filename: str, language: str, text: str) -> None:
    """
    Persist the cleaned text and update metadata so it can be queried later.
    """
    text_path = os.path.join(UPLOAD_DIR, f"{file_id}.txt")
    with open(text_path, "w", encoding="utf-8") as f:
        f.write(text)

    with _lock:
        meta = _load_metadata()
        meta[file_id] = {
            "id": file_id,
            "original_filename": original_filename,
            "language": language,
            "text_path": text_path,
            "saved_at": int(time.time()),
        }
        _save_metadata(meta)


def get_document_text(file_id: str) -> str:
    meta = _load_metadata()
    if file_id not in meta:
        raise FileNotFoundError(f"Document with id {file_id} not found")
    text_path = meta[file_id].get("text_path")
    if not text_path or not os.path.exists(text_path):
        raise FileNotFoundError(f"Text for document {file_id} not found on disk")
    with open(text_path, "r", encoding="utf-8") as f:
        return f.read()


# Basic stopword list for English — used for naive keyword matching
_STOPWORDS = {
    "the", "is", "a", "an", "and", "or", "in", "on", "at", "of", "for", "to", "with", "that",
    "this", "it", "as", "are", "was", "were", "by", "be", "have", "has", "had", "from",
}


def _tokens(text: str) -> List[str]:
    # Lowercase, split on non-word characters
    tokens = re.findall(r"\w+", text.lower())
    return [t for t in tokens if t not in _STOPWORDS]


def answer_question(file_id: str, question: str, top_k: int = 3) -> Dict[str, Any]:
    """
    Very simple extractive QA:
    - load document text
    - split into sentences
    - rank sentences by keyword overlap with the question
    - return top_k sentences as the "answer" with a simple score

    This is intentionally lightweight and does not require external models. It provides
    a reasonable fallback while more advanced QA (LLM-based) can be integrated later.
    """
    text = get_document_text(file_id)

    # Split into sentences (simple heuristic)
    sentences = re.split(r'(?<=[.!?])\s+', text)
    question_tokens = set(_tokens(question))

    if not question_tokens:
        return {"answer": "", "sources": [], "scores": []}

    scored = []
    for s in sentences:
        s_tokens = set(_tokens(s))
        # overlap score = number of shared tokens
        overlap = len(question_tokens.intersection(s_tokens))
        if overlap > 0:
            scored.append((overlap, s.strip()))

    # Sort by overlap desc, then by sentence length (shorter preferred)
    scored.sort(key=lambda x: (-x[0], len(x[1])))

    top = scored[:top_k]
    answers = [s for _, s in top]
    scores = [o for o, _ in top]

    # Compose final answer: join top sentences
    final_answer = "\n".join(answers).strip()

    return {
        "answer": final_answer,
        "sources": answers,
        "scores": scores,
    }
