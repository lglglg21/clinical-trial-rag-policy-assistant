"""
Flask web application for the RCRC Policy Assistant.

Endpoints:
  GET  /        - chat UI (simple text box)
  POST /chat    - { "question": "..." } -> { answer, citations, snippets, latency_seconds }
  GET  /health  - { "status": "ok" }
"""
import os
import traceback

from flask import Flask, request, jsonify, render_template

from rag.generate import answer_question

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("question") or "").strip()

    if not question:
        return jsonify({"error": "Missing 'question' in request body."}), 400

    if len(question) > 1000:
        return jsonify({"error": "Question is too long (max 1000 characters)."}), 400

    try:
        result = answer_question(question)
        return jsonify(result)
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": f"Internal error: {str(e)}"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=os.environ.get("FLASK_DEBUG", "0") == "1")
