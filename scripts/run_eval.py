"""
Evaluation harness.

Runs the question set in eval/questions.json through the RAG pipeline and
reports:
  - Citation accuracy (automated): does the set of cited doc IDs match/overlap
    the expected_docs for that question?
  - Groundedness: left as a manual/spot-check column in the output CSV, since
    judging whether an answer's claims are fully supported by the retrieved
    context requires reading each answer (see design-and-evaluation.md for the
    scoring rubric used). This script scaffolds the column for you to fill in,
    and optionally calls an LLM judge if --llm-judge is passed.
  - Latency: wall-clock p50/p95 across all questions.

Usage:
  python scripts/run_eval.py                 # writes eval/results.csv
  python scripts/run_eval.py --llm-judge      # also asks the LLM to self-judge groundedness
"""
import argparse
import csv
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.generate import answer_question, call_llm

QUESTIONS_PATH = os.path.join(os.path.dirname(__file__), "..", "eval", "questions.json")
RESULTS_PATH = os.path.join(os.path.dirname(__file__), "..", "eval", "results.csv")


def citation_accuracy(predicted_docs, expected_docs):
    """1.0 if every expected doc is cited (recall-style); UNANSWERABLE cases
    score 1.0 if the model refused (predicted empty) and 0.0 otherwise."""
    if not expected_docs:
        return 1.0 if not predicted_docs else 0.0
    if not predicted_docs:
        return 0.0
    overlap = set(predicted_docs) & set(expected_docs)
    return len(overlap) / len(expected_docs)


def llm_judge_groundedness(question, answer, context_snippets):
    """Optional: ask the LLM itself whether the answer is fully supported by
    the provided context. This is a convenience pass, NOT a substitute for
    the manual spot-check described in design-and-evaluation.md -- spot-check
    at least 10 of these against your own reading before reporting the
    aggregate number."""
    context_text = "\n\n".join(s.get("full_text", s["text"]) for s in context_snippets)
    judge_prompt = (
        "You are a strict fact-checker. Given the CONTEXT and an ANSWER, respond with "
        "exactly one word: GROUNDED if every claim in the answer is supported by the "
        "context, or UNGROUNDED if the answer contains any claim not present in or "
        "contradicted by the context.\n\n"
        f"CONTEXT:\n{context_text}\n\nANSWER:\n{answer}\n\nVERDICT:"
    )
    try:
        verdict = call_llm([{"role": "user", "content": judge_prompt}])
        return "GROUNDED" if "GROUNDED" in verdict.upper() and "UNGROUNDED" not in verdict.upper() else "UNGROUNDED"
    except Exception as e:
        return f"JUDGE_ERROR: {e}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--llm-judge", action="store_true", help="Also run an LLM self-judge pass for groundedness")
    parser.add_argument("--limit", type=int, default=None, help="Only run the first N questions (useful for a quick smoke test)")
    args = parser.parse_args()

    with open(QUESTIONS_PATH) as f:
        questions = json.load(f)
    if args.limit:
        questions = questions[:args.limit]

    rows = []
    latencies = []

    for q in questions:
        print(f"[{q['id']}] {q['question']}")
        result = answer_question(q["question"])
        latencies.append(result["latency_seconds"])

        acc = citation_accuracy(result["citations"], q["expected_docs"])

        groundedness_verdict = ""
        if args.llm_judge:
            groundedness_verdict = llm_judge_groundedness(q["question"], result["answer"], result["snippets"])

        rows.append({
            "id": q["id"],
            "question": q["question"],
            "gold_answer": q["gold_answer"],
            "model_answer": result["answer"],
            "expected_docs": ";".join(q["expected_docs"]),
            "predicted_docs": ";".join(result["citations"]),
            "citation_accuracy": round(acc, 2),
            "groundedness_manual": "",  # fill in by hand after reading the answer
            "groundedness_llm_judge": groundedness_verdict,
            "latency_seconds": result["latency_seconds"],
        })

    with open(RESULTS_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nWrote {len(rows)} results to {RESULTS_PATH}")

    avg_citation_acc = statistics.mean(r["citation_accuracy"] for r in rows)
    p50 = statistics.median(latencies)
    p95 = statistics.quantiles(latencies, n=20)[18] if len(latencies) >= 20 else max(latencies)

    print("\n--- Summary ---")
    print(f"Mean citation accuracy: {avg_citation_acc:.2%}")
    print(f"Latency p50: {p50:.2f}s")
    print(f"Latency p95 (or max, if <20 samples): {p95:.2f}s")
    print("\nNOTE: groundedness_manual column must be filled in by hand (GROUNDED/UNGROUNDED) "
          "by reading each answer against its context, per design-and-evaluation.md. "
          "If --llm-judge was used, spot-check at least 10 of its verdicts against your own "
          "judgment before reporting the aggregate groundedness %% in design-and-evaluation.md.")


if __name__ == "__main__":
    main()
