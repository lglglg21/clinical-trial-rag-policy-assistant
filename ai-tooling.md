# AI Tooling

This document describes the AI tools used in building this project, as required
by the assignment.

## Tools Used

**Claude (Anthropic), in an agentic coding session:**
- Drafted the entire synthetic policy corpus (`data/policies/`), given a
  prompt specifying the domain (clinical trial site), cardiac and diabetic
  investigational product (IP) focus, and regulatory framing.
- Scaffolded the full project structure: ingestion pipeline (`rag/ingest.py`),
  retrieval layer (`rag/retrieve.py`), generation/guardrails layer
  (`rag/generate.py`), the Flask app (`app.py`, `templates/index.html`), the
  evaluation harness (`scripts/run_eval.py`) and question set
  (`eval/questions.json`), the GitHub Actions CI workflow, and the initial
  draft of this documentation set (README, design-and-evaluation.md).

**Other tools and services:**
- **Claude Code** aided in debugging, fixes, corpus edits, the CI workflow and
  running the evaluation. Claude also aided in outlining the demo script for the
  recorded video.
- **Grok Build / Cursor** were used to code and run commands.
- **OpenRouter** provides the LLM (purchased credit for Llama 3.1 8B).
  `all-MiniLM-L6-v2` runs locally for embeddings.

## What Worked Well

- Generating a large, internally consistent synthetic corpus (11 documents,
  cross-referencing shared facts like reporting timelines and retention
  periods) was far faster than sourcing and relicensing real documents, and
  it made writing an evaluation set with unambiguous gold answers much easier.
- AI easily revised connected and referenced documents after my manual review of
  incorrect or missing citations. It was very helpful in generating `INDEX.md`
  and impactful sections like POL-008 section 4.1 and POL-006 section 2.3, which
  explain regulatory needs in more detail.
- Scaffolding the RAG pipeline's three stages (ingest, retrieve, generate) as
  separate modules with a single `config.py` made it straightforward to
  describe design tradeoffs in `design-and-evaluation.md`.
- `rag/config.py` keeps the settings (chunk size, model, re-ranking, prompt) in
  one place, which made them easy to find and explain.
- The CI workflow mocks the LLM call in tests, so the build/test check doesn't
  depend on a live API key, rate limit or OpenRouter's availability. The mock
  shows that the code works but does not prove the app gives good answers. The
  evaluation script, using Llama on 28 real questions, plus my manual check
  covers answer quality.

## What Didn't Work, and Where I Corrected the AI

### Setup and configuration

- **The API key in `.env` was not read.** When I asked the running app its first
  question, it failed with "OPENROUTER_API_KEY is not set", even though the key
  line was in `.env`. Nothing in the code loaded that file. Adding
  `load_dotenv()` to `rag/config.py` fixed that. I then got "401 Unauthorized",
  first because `.env` still held the placeholder key. After I entered the real
  key the error remained, although the key itself tested as valid. The most
  likely cause was an old placeholder value still set in my terminal, which took
  priority over the file. `load_dotenv(override=True)` makes `.env` win.
- **The re-ranker setting was ignored.** I noticed that for "what temperature is
  Solenast stored at?", the backup-storage section ranked above the Storage
  Conditions section. `rag/config.py` had a `RERANK` switch for a second ranking
  pass, but `answer_question()` in `rag/generate.py` hard-coded `rerank=False`,
  so changing the switch would have had no effect on the app. After the fix, the
  Storage Conditions section ranked first. In spot checks on four questions,
  re-ranking helped two, hurt one and made little difference on one. I did not
  run a full on/off evaluation. TOP_K had the same problem, with k=5 hard-coded,
  and is fixed, too.
- The default free Llama model returned a 404 and was replaced with the paid
  version.

### Answers and citations

- In an early live test ("What is the timeline window to report an SAE to the
  IRB?"), the "Sources" line listed every document retrieved, not only those
  cited in the answer. After the fix, a refusal returns no citations. This
  matches `design-and-evaluation.md`, which states that citation accuracy is
  scored on what the model actually cited.
- For the same question, the model misread a table and answered "5 working
  days". The correct answer is 10 working days for any SAE, or 5 working days if
  it is fatal or life-threatening and unexpected. Retrieval was working, since
  the right table was the top result, but the 8B model picked the last row.
  Rewriting the POL-003 timeline table as plain bullets fixed it without
  changing the model or the prompt. I then had the tables in POL-002, 004, 009
  and 010 replaced with bullet text too.
- The citation parser first missed formats such as `[DocID: POL-003]` and
  `[POL-002, POL-010]`, so some cited documents were not counted.
- A leftover sub-header, "Ask about PTO ...", appeared in the UI. I caught it
  and had it removed.

### Evaluation

- The LLM judge was first shown truncated text, which produced false UNGROUNDED
  verdicts. Even after that fix, the 8B judge was too strict: it marked only 19
  of 28 answers GROUNDED. I checked the 9 it flagged as UNGROUNDED and found
  that all were supported. I also reviewed the remaining verdicts and confirmed
  they were correctly labeled. I rely on my manual score and use the judge only
  as a rough first pass.

### Corpus gaps in the AI-drafted policies

The first corpus was AI-generated. It read as complete, but real questions
showed where it wasn't.

1. **Enrolled but later found ineligible.** I asked what happens when a patient
   didn't meet 2 or 3 eligibility criteria, was enrolled anyway, is halfway
   through the diabetes trial and signed an outdated consent form. The policies
   only covered screen failures, meaning people rejected before enrollment. The
   assistant stitched together the screen-fail steps and a rescreening FAQ, and
   suggested the subject could carry on if they still wished to. That was wrong
   for someone already being treated.

   *Fix:* a new POL-008 section 4.1. It treats this as an enrollment error and a
   major protocol deviation, holds study drug until the sponsor decides, sets
   reporting to the sponsor and IRB, keeps and flags the data, notifies the
   vendors and handles re-consent. I also added a matching FAQ and listed the
   related records in POL-006 (new section 2.3).

2. **Undefined and unclear wording.** The Screening Log was mentioned, but
   nothing said what goes in it. POL-008 section 4 now lists the fields.
   "Confirms the subject still wishes to proceed" didn't say proceed with what.
   It now says the subject agrees to repeat the screening procedures.

3. **Vague re-consent timing.** POL-001 required re-consent before the next
   study visit or procedure, but didn't cover subjects who take the study drug
   at home between visits. It now says before the next visit or the next dose,
   including one taken at home, whichever comes first.

4. **A rule that was too conditional.** For a lab sample redrawn after a missed
   processing window, POL-010 said to evaluate it as a deviation only if a visit
   fell outside its window, and the model answered that it "might trigger" one.
   I decided it should always be logged. I also updated the evaluation's gold
   answer to match.

5. **Leftover references after reformatting.** After the tables became bullet
   lists, some sentences still pointed to them, such as "the same information in
   the table below is…" and "This table is maintained…". These were caught while
   investigating a ranking problem, not from a wrong answer, and were reworded.

The AI drafted the new wording from my review notes, so I needed to read it for
accuracy.

## Lessons

- Test with real questions early. Most problems only appeared in live answers,
  not from reading the code or documents.
- A setting that exists may not work, so test that changing it changes the
  result.
- Formatting affects accuracy. The small model misread a table and gave the
  wrong reporting timeline. Rewriting it as a list fixed that.
- Don't let an AI grade itself unchecked. The judge was strict and, at first,
  was only shown part of each excerpt.
- A corpus can look thorough and still miss what happens when something goes
  wrong. Scenario questions that combine several problems found more gaps than
  simple lookups.
- AI speeds up drafting, but domain review is still needed. The policies looked
  complete until I applied my industry knowledge to find the gaps.
