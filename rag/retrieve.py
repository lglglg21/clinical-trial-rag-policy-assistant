"""
Retrieval layer: top-k retrieval over the Chroma collection, with an optional
cross-encoder re-ranking pass.
"""
import chromadb
from chromadb.utils import embedding_functions

from rag.config import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL, TOP_K, RERANK

_client = None
_collection = None
_reranker = None


def _get_collection():
    global _client, _collection
    if _collection is None:
        _client = chromadb.PersistentClient(path=CHROMA_DIR)
        embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=EMBEDDING_MODEL
        )
        _collection = _client.get_collection(name=COLLECTION_NAME, embedding_function=embed_fn)
    return _collection


def _get_reranker():
    global _reranker
    if _reranker is None:
        from sentence_transformers import CrossEncoder
        _reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
    return _reranker


def retrieve(query: str, k: int = TOP_K, rerank: bool = RERANK):
    """Return the top-k chunks (dicts with text, metadata, distance) for a query."""
    collection = _get_collection()

    # Over-fetch when reranking so the reranker has candidates to choose from.
    fetch_k = max(k * 4, k) if rerank else k

    results = collection.query(
        query_texts=[query],
        n_results=fetch_k,
        include=["documents", "metadatas", "distances"],
    )

    candidates = []
    for doc, meta, dist in zip(
        results["documents"][0], results["metadatas"][0], results["distances"][0]
    ):
        candidates.append({"text": doc, "metadata": meta, "distance": dist})

    if rerank and candidates:
        reranker = _get_reranker()
        pairs = [(query, c["text"]) for c in candidates]
        scores = reranker.predict(pairs)
        for c, s in zip(candidates, scores):
            c["rerank_score"] = float(s)
        candidates.sort(key=lambda c: c["rerank_score"], reverse=True)

    return candidates[:k]
