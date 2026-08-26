import os
import json
import urllib.request
import urllib.error
from typing import Dict, Any

from app.services import qa_service

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
OPENAI_API_BASE = os.environ.get("OPENAI_API_BASE", "https://api.openai.com")


def _call_openai_chat(messages, model="gpt-3.5-turbo", timeout=30) -> Dict[str, Any]:
    """Simple call to OpenAI Chat Completions endpoint using stdlib urllib.

    This avoids adding external dependencies. It expects OPENAI_API_KEY to be set in the environment.
    """
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY not set")

    url = OPENAI_API_BASE.rstrip("/") + "/v1/chat/completions"

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.0,
        "max_tokens": 512,
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body)
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8")
            return json.loads(body)
        except Exception:
            raise


def generate_ai_answer(file_id: str, question: str, top_k: int = 5) -> Dict[str, Any]:
    """
    Use the lightweight extractor to select top_k candidate sentences, then call an LLM (if configured)
    to generate a concise answer using those excerpts. If no OPENAI_API_KEY is available or the
    call fails, fall back to the extractive answer.
    """
    # Get candidate sentences from existing extractor
    extractor_result = qa_service.answer_question(file_id, question, top_k=top_k)
    excerpts = extractor_result.get("sources", [])
    scores = extractor_result.get("scores", [])

    # Compose the prompt with excerpts (numbered)
    excerpt_text = "\n\n".join(f"[{i+1}] {s}" for i, s in enumerate(excerpts))

    system_msg = (
        "You are an assistant that answers user questions using only the provided document excerpts. "
        "If the excerpts do not contain enough information to answer, say you don't know rather than guessing. "
        "Be concise and reference the excerpt numbers when appropriate."
    )

    user_msg = (
        f"Document excerpts:\n{excerpt_text}\n\nQuestion: {question}\n\n"
        "Answer the question concisely using the excerpts. If you cannot answer from the excerpts, reply with 'I don't know based on the provided document.'"
    )

    # Attempt to call OpenAI if configured
    if OPENAI_API_KEY:
        messages = [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ]
        try:
            resp = _call_openai_chat(messages)
            # Extract assistant content if present
            if resp and "choices" in resp and len(resp["choices"]) > 0:
                text = resp["choices"][0]["message"]["content"]
                return {
                    "answer": text.strip(),
                    "sources": excerpts,
                    "scores": scores,
                    "llm": True,
                    "raw": resp,
                }
        except Exception as e:
            # On any error, fall back to extractive
            # Do not propagate API errors to the client; just fallback
            pass

    # Fallback: return the extractive result
    return {
        "answer": extractor_result.get("answer", ""),
        "sources": excerpts,
        "scores": scores,
        "llm": False,
    }
