"""CLI entry point to (re)build the Chroma index from the policy corpus."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.ingest import build_index

if __name__ == "__main__":
    build_index()
