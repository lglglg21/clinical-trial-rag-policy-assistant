"""
Minimal smoke tests for CI. These do NOT call the live OpenRouter API (no
network/API key in CI) -- they mock the LLM call so CI validates the app
wiring (routes, request handling, guardrails) without needing a paid or
rate-limited external call.
"""
import os
import sys
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest


@pytest.fixture
def client():
    from app import app
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_index_page(client):
    resp = client.get("/")
    assert resp.status_code == 200


def test_chat_missing_question(client):
    resp = client.post("/chat", json={})
    assert resp.status_code == 400


def test_chat_question_too_long(client):
    resp = client.post("/chat", json={"question": "a" * 2000})
    assert resp.status_code == 400


@patch("rag.generate.call_llm")
@patch("rag.generate.retrieve")
def test_chat_happy_path(mock_retrieve, mock_call_llm, client):
    mock_retrieve.return_value = [
        {
            "text": "Sponsor must be notified within 24 hours of any SAE.",
            "metadata": {"doc_id": "POL-003", "title": "Adverse Events", "heading": "Reporting Timelines"},
            "distance": 0.1,
        }
    ]
    mock_call_llm.return_value = "The sponsor must be notified within 24 hours. [POL-003]"

    resp = client.post("/chat", json={"question": "What is the SAE reporting window?"})
    assert resp.status_code == 200
    data = resp.get_json()
    assert "POL-003" in data["citations"]
    assert "24 hours" in data["answer"]
    assert "latency_seconds" in data


@patch("rag.generate.call_llm")
@patch("rag.generate.retrieve")
def test_citations_only_include_docs_cited_in_answer(mock_retrieve, mock_call_llm, client):
    def chunk(doc_id):
        return {
            "text": "x",
            "metadata": {"doc_id": doc_id, "title": "T", "heading": "H"},
            "distance": 0.1,
        }

    mock_retrieve.return_value = [chunk("POL-003"), chunk("POL-006"), chunk("POL-011")]
    mock_call_llm.return_value = "Report within 10 working days. [POL-003]"

    data = client.post("/chat", json={"question": "SAE to IRB?"}).get_json()
    assert data["citations"] == ["POL-003"]


@patch("rag.generate.call_llm")
@patch("rag.generate.retrieve")
def test_citations_parse_combined_brackets(mock_retrieve, mock_call_llm, client):
    def chunk(doc_id):
        return {"text": "x", "metadata": {"doc_id": doc_id, "title": "T", "heading": "H"}, "distance": 0.1}

    mock_retrieve.return_value = [chunk("POL-002"), chunk("POL-010"), chunk("POL-006")]
    mock_call_llm.return_value = "This may trigger a deviation [POL-002, POL-010]."
    data = client.post("/chat", json={"question": "redraw?"}).get_json()
    assert data["citations"] == ["POL-002", "POL-010"]
