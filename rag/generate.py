"""
Generation layer: builds the grounded prompt from retrieved chunks and calls
the OpenRouter API. Includes guardrails: refusal on empty/irrelevant context,
output length cap, and a required citation format.
"""
import re
import time
import requests

from rag.config import (
    RERANK,
    TOP_K,
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    GENERATION_MODEL,
    MAX_OUTPUT_TOKENS,
    TEMPERATURE,
    SYSTEM_PROMPT,
    REFUSAL_MESSAGE,
)
from rag.retrieve import retrieve


def format_context(chunks):
    """Render retrieved chunks into a numbered, citable context block."""
    blocks = []
    for c in chunks:
        meta = c["metadata"]
        blocks.append(
            f"[{meta['doc_id']}] ({meta['title']} — {meta['heading']})\n{c['text']}"
        )
    return "\n\n---\n\n".join(blocks)


def call_llm(messages):
    """Call OpenRouter's chat completions endpoint."""
    if not OPENROUTER_API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not set. Add it to your .env file (see .env.example)."
        )

    response = requests.post(
        f"{OPENROUTER_BASE_URL}/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": GENERATION_MODEL,
            "messages": messages,
            "max_tokens": MAX_OUTPUT_TOKENS,
            "temperature": TEMPERATURE,
        },
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


def answer_question(question: str, k: int = TOP_K, rerank: bool = RERANK):
    """Full RAG pipeline: retrieve -> prompt -> generate. Returns a result dict."""
    start = time.time()

    chunks = retrieve(question, k=k, rerank=rerank)

    if not chunks:
        return {
            "answer": REFUSAL_MESSAGE,
            "citations": [],
            "snippets": [],
            "latency_seconds": round(time.time() - start, 3),
        }

    context = format_context(chunks)
    user_prompt = f"Retrieved policy excerpts:\n\n{context}\n\nQuestion: {question}"

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    answer_text = call_llm(messages)

    # Guardrail: hard-cap output length even if the model ignores the prompt instruction.
    words = answer_text.split()
    if len(words) > 200:
        answer_text = " ".join(words[:200]) + " [truncated]"

    snippets = [
        {
            "doc_id": c["metadata"]["doc_id"],
            "title": c["metadata"]["title"],
            "heading": c["metadata"]["heading"],
            "text": c["text"][:400],
            "full_text": c["text"],  # untruncated, used by the eval LLM judge
        }
        for c in chunks
    ]
    # Only report documents the answer actually cites (and that were really retrieved),
    # not every document that happened to be retrieved. A refusal therefore has no citations.
    retrieved_ids = {c["metadata"]["doc_id"] for c in chunks}
    # Handles [POL-003], [DocID: POL-003], [POL-003, Section 4] and [POL-002, POL-010].
    cited_ids = set()
    for bracket in re.findall(r"\[([^\]]*)\]", answer_text):
        cited_ids.update(re.findall(r"POL-\d+", bracket))
    citations = sorted(cited_ids & retrieved_ids)

    return {
        "answer": answer_text,
        "citations": citations,
        "snippets": snippets,
        "latency_seconds": round(time.time() - start, 3),
    }
