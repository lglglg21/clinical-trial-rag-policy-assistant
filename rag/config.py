"""
Central configuration for the RAG pipeline.
Keep all tunable parameters here so ablations (POL eval step 7) are a one-line change.
"""
import os
import random

from dotenv import load_dotenv

# Load variables from a local .env file (if present) before anything reads os.environ.
load_dotenv(override=True)  # .env wins over stale shell variables

# ---- Reproducibility -------------------------------------------------------
SEED = 42
random.seed(SEED)

# ---- Paths ------------------------------------------------------------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS_DIR = os.path.join(PROJECT_ROOT, "data", "policies")
CHROMA_DIR = os.path.join(PROJECT_ROOT, "data", "chroma_db")
COLLECTION_NAME = "rcrc_policies"

# ---- Chunking -----------------------------------------------------------
# Chunk by markdown heading first (## sections); if a section exceeds
# CHUNK_SIZE tokens (approximated by whitespace-split words), fall back to a
# sliding token window with overlap.
CHUNK_SIZE = 350          # approx words per chunk
CHUNK_OVERLAP = 60        # approx words of overlap between windowed chunks

# ---- Embeddings -----------------------------------------------------------
# Local, free, no API key required.
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ---- Retrieval --------------------------------------------------------------
TOP_K = 5
RERANK = True  # cross-encoder re-ranker; set False for the bi-encoder-only baseline

# ---- Generation -------------------------------------------------------------
# OpenRouter: https://openrouter.ai/docs/api-reference/limits
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
# A free-tier-friendly model. Change here for ablations.
GENERATION_MODEL = os.environ.get("GENERATION_MODEL", "meta-llama/llama-3.1-8b-instruct")
MAX_OUTPUT_TOKENS = 400
TEMPERATURE = 0.1

REFUSAL_MESSAGE = (
    "I can only answer questions about Riverbend Clinical Research Center's "
    "policies and procedures based on the documents I have access to. "
    "I couldn't find relevant information in the corpus to answer that question."
)

SYSTEM_PROMPT = """You are a policy assistant for Riverbend Clinical Research Center (RCRC).
Answer the user's question using ONLY the retrieved policy excerpts provided below.

Rules:
1. If the retrieved excerpts do not contain enough information to answer the question, \
respond with exactly: "{refusal}"
2. Every factual claim in your answer MUST be followed by a citation in the form [DocID], \
e.g. [POL-003]. Only cite documents that were actually provided to you below.
3. Do not use any outside knowledge. Do not speculate beyond what the excerpts state.
4. Keep your answer under 150 words.
""".format(refusal=REFUSAL_MESSAGE)
