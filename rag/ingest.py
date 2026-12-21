"""
Ingestion and indexing.

Parses markdown policy documents, chunks them by heading (falling back to a
sliding token window for oversized sections), embeds each chunk with a local
sentence-transformers model, and stores the result in a persistent Chroma
collection.

Run directly: `python -m rag.ingest` (or via scripts/build_index.py)
"""
import os
import re
import glob
import hashlib

import chromadb
from chromadb.utils import embedding_functions

from rag.config import (
    CORPUS_DIR,
    CHROMA_DIR,
    COLLECTION_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBEDDING_MODEL,
    SEED,
)

HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$", re.MULTILINE)


def extract_doc_id(text: str, filename: str) -> str:
    """Pull the Document ID out of the file's header block, or fall back to filename."""
    match = re.search(r"\*\*Document ID:\*\*\s*(\S+)", text)
    if match:
        return match.group(1)
    return os.path.splitext(os.path.basename(filename))[0]


def extract_title(text: str) -> str:
    match = re.search(r"^#\s+(.*)$", text, re.MULTILINE)
    return match.group(1).strip() if match else "Untitled"


def split_by_heading(text: str):
    """Split a markdown document into (heading, section_text) chunks on '## ' headings."""
    sections = []
    matches = list(re.finditer(r"^##\s+(.*)$", text, re.MULTILINE))
    if not matches:
        return [(None, text)]
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        heading = m.group(1).strip()
        sections.append((heading, text[start:end].strip()))
    return sections


def sliding_window(text: str, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Fallback: split long text into overlapping word windows."""
    words = text.split()
    if len(words) <= chunk_size:
        return [text]
    windows = []
    step = max(chunk_size - overlap, 1)
    for start in range(0, len(words), step):
        window = words[start:start + chunk_size]
        if not window:
            break
        windows.append(" ".join(window))
        if start + chunk_size >= len(words):
            break
    return windows


def chunk_document(filepath: str):
    """Return a list of chunk dicts for a single markdown file."""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    doc_id = extract_doc_id(text, filepath)
    title = extract_title(text)
    filename = os.path.basename(filepath)

    chunks = []
    for section_idx, (heading, section_text) in enumerate(split_by_heading(text)):
        windows = sliding_window(section_text)
        for window_idx, window_text in enumerate(windows):
            chunk_id = hashlib.sha1(
                f"{doc_id}-{section_idx}-{window_idx}-{window_text[:50]}".encode()
            ).hexdigest()[:16]
            chunks.append({
                "id": chunk_id,
                "text": window_text,
                "metadata": {
                    "doc_id": doc_id,
                    "title": title,
                    "filename": filename,
                    "heading": heading or title,
                    "section_idx": section_idx,
                    "window_idx": window_idx,
                },
            })
    return chunks


def build_index(corpus_dir: str = CORPUS_DIR, persist_dir: str = CHROMA_DIR, reset: bool = True):
    """Ingest every markdown file in corpus_dir and (re)build the Chroma collection."""
    filepaths = sorted(glob.glob(os.path.join(corpus_dir, "*.md")))
    filepaths = [f for f in filepaths if os.path.basename(f) not in ("INDEX.md", "SOURCES.md")]

    if not filepaths:
        raise FileNotFoundError(f"No .md policy files found in {corpus_dir}")

    all_chunks = []
    for fp in filepaths:
        all_chunks.extend(chunk_document(fp))

    print(f"Parsed {len(filepaths)} documents into {len(all_chunks)} chunks.")

    client = chromadb.PersistentClient(path=persist_dir)

    if reset:
        try:
            client.delete_collection(COLLECTION_NAME)
        except Exception:
            pass

    embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embed_fn,
        metadata={"hnsw:space": "cosine"},
    )

    collection.add(
        ids=[c["id"] for c in all_chunks],
        documents=[c["text"] for c in all_chunks],
        metadatas=[c["metadata"] for c in all_chunks],
    )

    print(f"Indexed {collection.count()} chunks into Chroma collection '{COLLECTION_NAME}' at {persist_dir}")
    return collection


if __name__ == "__main__":
    build_index()
