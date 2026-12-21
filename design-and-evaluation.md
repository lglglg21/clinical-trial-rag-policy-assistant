# Design and Evaluation

## 1. Design and Architecture Decisions

### 1.1 Corpus

**Choice:** A synthetic 11-document, ~11,500-word corpus describing a fictional
clinical trial site (Riverbend Clinical Research Center), in a regulatory
framing (ICH GCP, 21 CFR Part 11/50/312 referenced by name, not reproduced).

**Why:** The assignment requires a corpus that is legal to include in the repo.
Writing it synthetically removes any licensing question entirely, and lets us
fix every fact (SAE reporting windows, storage temperatures, retention
periods) ourselves — which makes writing an evaluation set with unambiguous
gold answers and known expected source documents far easier than it would be
with a scraped or borrowed corpus. A clinical-trial-site domain was chosen
because its documents naturally cross-reference each other (a protocol
deviation references the AE/SAE log, which references the deviation log,
etc.), giving the retrieval and citation-accuracy evaluation real substance to
test against — including multi-document questions, not just single-doc
lookups.

### 1.2 Chunking

**Choice:** Split each document on `##`-level markdown headings first; any
section that still exceeds 350 words is further split with a sliding 350-word
window and 60-word overlap.

**Why considered against the alternative:** A fixed-size token window alone
(e.g., 300 tokens regardless of structure) is simpler to implement but risks
cutting a procedure's steps or a table mid-section, which would hurt both
retrieval relevance and citation accuracy (a chunk that's half of one
procedure and half of the next cites awkwardly). Since this corpus's SOP-style
documents already have short, well-labeled sections (3.1 Why Considered,
7. FAQ, etc.), heading-based chunking aligns each chunk to a human-meaningful
unit, which also makes the citation shown to the user ("[POL-003] — Adverse
Events — Reporting Timelines") immediately legible. The sliding-window
fallback exists only for the rare long section, so we don't lose this benefit
if a document grows later.

### 1.3 Embedding Model

**Choice:** `sentence-transformers/all-MiniLM-L6-v2`, run locally.

**Why:** It requires no API key, no rate limit, and no network dependency at
query time, which matters for both reliability during grading and for keeping
embedding cost at zero regardless of how many questions are asked. Its
384-dimension output is small and fast to index for a corpus this size (about
130 chunks). The tradeoff is lower retrieval quality than a larger hosted
embedding model (e.g., Cohere's `embed-english-v3.0` or Voyage's
`voyage-2`) on more nuanced semantic matches; for a corpus this size and this
domain-specific in vocabulary, that tradeoff was judged acceptable, and is a
documented candidate ablation (Section 3.3).

### 1.4 Vector Store

**Choice:** Chroma, persisted to a local directory (`data/chroma_db/`).

**Why:** Zero infrastructure to stand up, works identically in local
development and in CI/CD build checks, and is explicitly called out as an
acceptable option in the assignment brief. A cloud-hosted store (e.g.,
Pinecone) was not necessary at this corpus size and would add a dependency
(API key, network call, potential cost) with no retrieval-quality benefit for
~90 chunks.

### 1.5 Retrieval (k and re-ranking)

**Choice:** `k=5` by default, with a cross-encoder re-ranker
(`cross-encoder/ms-marco-MiniLM-L-6-v2`) on by default. It can be switched off via
`RERANK = False` in `rag/config.py`.

**Why:** `k=5` was chosen empirically: most questions in the eval set are
answerable from 1–2 chunks, but multi-document questions (e.g., "what else
might a sample redraw trigger?") need chunks from two different policies, so
`k` needed headroom above 2–3. Re-ranking was turned on after manual testing
showed the bi-encoder sometimes ranked a tangential chunk above the directly
relevant one (e.g., for "what temperature is Solenast stored at?", the backup-storage
section outranked the Storage Conditions section). The re-ranker fixed that case
and the consent-delegation case, but it also demoted the correct chunk for a
protocol-deviation timeline question (from 1st to 3rd), so it is not strictly better and it
adds latency; the on-vs-off comparison is the ablation in Section 2.4.

### 1.6 Prompting and Guardrails

**Choice:** A system prompt that (a) requires `[DocID]` citations on every
claim, (b) instructs a fixed, exact refusal string when the retrieved context
doesn't support an answer, and (c) caps the answer at ~150 words. The
application layer additionally hard-truncates any answer over 200 words,
since an instruction-following failure in the small generation model shouldn't be
able to bypass the length guardrail entirely.

**Why:** Relying on the prompt alone for the length cap is not robust against
a model that ignores instructions (common on smaller models), so the
guardrail is enforced twice: once as an instruction (cheap, usually
sufficient) and once as a hard server-side limit (not bypassable). The
citation requirement is the main lever for citation-accuracy evaluation —
without it, the model has no reason to mention which document it drew from at
all.

### 1.7 Web Framework

**Choice:** Flask, with a single-page vanilla-JS chat UI (no frontend
framework) and three endpoints (`/`, `/chat`, `/health`).

**Why:** The assignment explicitly allows Flask or Streamlit; Flask was chosen
because the required endpoint shape (`/chat` as a POST JSON API separate from
the UI) maps directly onto Flask routes, whereas Streamlit would require more
work to expose a separate JSON API endpoint alongside its UI. LangChain was
not used for orchestration — the retrieval→prompt→generate pipeline here is
three straightforward steps, and implementing them directly keeps the code
inspectable for debugging and for this document's design discussion, at the
cost of not getting LangChain's built-in prompt-chaining utilities "for free."

## 2. Evaluation Approach

### 2.1 Evaluation Set

25 questions covering informed consent, protocol deviations, adverse events,
IP accountability, source documentation, TMF management, privacy, screening,
training/delegation, vendor oversight, and monitoring — plus 2 deliberately
unanswerable questions (not covered by the corpus) to test the refusal
guardrail, and a handful of cross-document questions. See `eval/questions.json`.

### 2.2 Metrics

**Citation accuracy (automated, required metric):** For each question, we
check whether the set of `[DocID]`s the model actually cited overlaps with the
question's `expected_docs` (recall-style: fraction of expected docs that were
cited). For the 2 unanswerable questions, a correct refusal (no citations)
scores 1.0, and any confident citation scores 0.0. This is implemented in
`scripts/run_eval.py::citation_accuracy()` and run automatically.

**Groundedness (required metric):** Judged by reading each answer against its
retrieved context and marking it GROUNDED (every claim is supported by the
context) or UNGROUNDED (any claim is absent from or contradicts the context).
The harness scaffolds this as a `groundedness_manual` column for hand-scoring,
and optionally runs an LLM self-judge pass (`--llm-judge` flag) as a
convenience first draft. **The LLM judge pass is not treated as the final
number** — at least 10 of its verdicts should be spot-checked by hand before
reporting the aggregate, since an LLM judging its own retrieval-grounded
output can be a biased grader.

**Latency (required metric):** Wall-clock time from request to answer,
measured end-to-end (retrieval + generation) for all 25 questions in the eval
set. p50 and p95 are reported; with fewer than 20 samples, the harness
reports the max in place of a true p95 and notes this explicitly.

### 2.3 Results

Run with `python scripts/run_eval.py --llm-judge` on 28 questions, with the
re-ranker on (`RERANK = True`), `k=5`, and `meta-llama/llama-3.1-8b-instruct`. The
`groundedness_manual` column in `eval/results.csv` was filled in by hand.

| Metric | Result |
|---|---|
| Mean citation accuracy | 98.2 % |
| Groundedness (manual, N=28) | 100 % GROUNDED (28/28) |
| Groundedness (LLM judge, pre spot-check) | 67.9 % GROUNDED (19/28) |
| Latency p50 | 0.63 s |
| Latency p95 | 3.06 s |

**Failure analysis:**

- **Citation miss (Q22):** the redraw question is a two-document question
  (expected POL-010 and POL-002), and the answer cited only POL-010, so it scored 0.5.
  The POL-010 text only said a missed-window redraw was "evaluated under POL-002 ... if"
  it pushed a visit outside its window. I later changed it to say the redraw is *always*
  logged as a protocol deviation. The numbers above were produced before that edit.
- **LLM judge vs. manual review:** the self-judge marked 9 answers UNGROUNDED and the manual
  review reversed all of them, so the judge agreed with the manual score on only 19 of 28
  answers. Part of this was a harness bug that I fixed: the judge was shown only the
  first 400 characters of each excerpt (the preview shown in the UI), so
  correct claims later in a chunk looked unsupported. Fixing that cut the false
  UNGROUNDED verdicts from 12 to 9, but the 8B judge remained too strict, which is why the manual score
  is the reported number.
- **Parsing bugs found by the eval:** the model sometimes writes citations as
  `[DocID: POL-003]` or `[POL-002, POL-010]`. The first version of the citation parser only
  accepted `[POL-003]`, which scored a correct answer 0 on citation accuracy.
- **A wrong answer found by manual testing before the eval:** the model read the SAE
  reporting-timelines markdown table wrongly (reporting "5 working days" instead of
  "10 working days for any SAE, 5 for fatal/unexpected"). Rewriting the tables as bullet
  lists fixed it without changing the model or the prompt.
- **Caveat on groundedness:** a 28/28 manual score is on a corpus I wrote and
  with questions I wrote, so it shows the system stays inside its retrieved context. It does
  not show that the policies themselves are complete (several gaps were found and fixed
  during manual testing).

### 2.4 Ablations (optional)

Two ablations are easy to run with the existing harness:

1. **k=3 vs k=5 vs k=8**: change `TOP_K` in `rag/config.py`, rerun
   `scripts/run_eval.py`, and compare citation accuracy — multi-document
   questions (e.g., Q22) are the most k-sensitive.
2. **Re-ranking on vs. off**: set `RERANK = False` in `rag/config.py` to get the baseline (the re-ranker requires
   `sentence-transformers`' `CrossEncoder`, already in `requirements.txt`) and
   compare citation accuracy and latency against the baseline.

*(Fill in actual numbers here once run.)*
