# Deep Research Agent with Verified Citations

A LangGraph agent that plans a research question, searches the web in parallel, checks what it found, and writes a
short report in which every factual sentence points at a numbered source. A second model then spot-checks the
citations, and sentences that fail are repaired.

I measured it on 15 questions (finance, healthcare, technology) against a single-search baseline.

## Results

Both agents ran once per question. Every number comes from [`evals/results/metrics.md`](evals/results/metrics.md),
which is produced by `evals/metrics.py` from the saved runs in `evals/runs/`.

| 15 questions | Baseline (one search, one call) | This agent |
|---|---|---|
| Quality, blind rating 1-5 (mean) | 3.5 | **4.2** |
| Factual sentences with a citation | 0% (0/303) | **77%** (356/465) |
| Cited sentences their source supports | no citations to check | **79%** (281/356) |
| Citation numbers pointing to no source | no citation numbers | **0 of 623** |
| Sources per report (median) | 5 | **10** |
| Time per report (median) | **11 s** | 35 s |
| Model cost per report (mean) | **$0.0012** | $0.0414 |
| Web searches per report (mean) | 1 | 6.1 |

- **Quality:** I rated each pair of answers without knowing which agent wrote which (only partly blind, see Limitations). This agent scored higher on 8 questions, tied on 7 and lower on
  none. On the 11 questions I never used while developing, the means were 3.55 and 4.27, with 6 wins and 5 ties.
- **Citations:** the baseline writes no inline citations, so its 0% describes its format, not a failure to cite.
  Our 77% means about a quarter of factual sentences have no citation.
- **Support:** a Haiku judge compared each cited sentence with the snippet of its source. About 1 in 5 was judged
  unsupported. That judge agreed with my hand labels on 19 of 20 test pairs, and its one mistake was being too lenient.
- **Verification:** 8 of 15 reports passed the verifier. The other 7 still had problems after one repair round, and
  the report lists them at the end.
- **Time:** a brief like this takes about 30 minutes by hand. The agent's median is 0.6 minutes.
- **Cost:** about 35 times the baseline's model cost. Part of that is the writer, which uses a larger model
  (Sonnet) than the baseline's single Haiku call. Search credits are not priced.

## How it works

![flow](docs/updated-flow.png)

1. **Planner** (Haiku) splits the question into 3-5 sub-questions, one of them looking for counter-evidence.
2. **Researchers** (Haiku), one per sub-question, run in parallel. Each searches Tavily, filters the results
   (short pages, duplicates, more than 2 per domain), and extracts claims with a verbatim snippet. Code checks that
   the URL was really fetched and the snippet really appears on the page. A **claim check** then drops any claim
   its own snippet does not fully support.
3. **Reflector** (Haiku) asks whether a major part of the question has no evidence. If so, and fewer than 2 extra
   rounds have run, it sends more searches.
4. **Writer** (Sonnet) writes the report. Source numbers are assigned in code, so the model can only cite numbers
   it was given. A length check trims anything over 1,000 words.
5. **Verifier**: code rejects citation numbers that don't exist and uncited paragraphs, and Haiku judges 5 sampled
   sentences against their snippets. On a fail, Sonnet repairs only the flagged sentences (the rest of the report
   is untouched), and the repaired sentences are checked again.

Built from scratch first as a plain ReAct loop (`src/deep_research/react_scratch.py`), then ported to LangGraph, so
I could see exactly what the framework adds: typed state with reducers, parallel `Send`, checkpointing and streaming.

## Why I built it

I started from a published baseline (`agents/01-web-research-agent` in `ashishpatel26/500-AI-Agents-Projects`) and
wrote down its three biggest weaknesses before building anything ([NOTES.md](NOTES.md)):

1. One search and no planning, so whatever the first 5 results miss is missing from the report.
2. No check that citations are real. It has no inline markers, and the model only sees the first 500 characters of
   each page.
3. No second round and no input hygiene: no deduplication, and page text goes into the prompt with no
   "treat as data" rule.

## What changed from the original plan

The first full run on one question (q02) failed its own verification, with 1,112 words and 7 searches. Reading the
failures showed that most unsupported sentences came from claims that went beyond their snippets, so I added three
things (all before the final 15-question run, and the code was frozen after that):

- the **claim check** inside each researcher,
- **sentence repair** instead of rewriting the whole report, to keep its flow,
- a **length trim**.

After the final run, the only code added was the hosting guard (`src/deep_research/guard.py` and `ui/app.py`:
an optional access code and run limits). The agent graph itself did not change.

## Limitations

- **One run per question.** The numbers are not averages over repeats, and a single run can hit slow searches
  (the slowest took 180 s).
- **Support is not truth.** "Supported" means a snippet says it, not that the source is right. Many sources are
  vendor or content-farm pages.
- **About 1 in 5 cited sentences is unsupported**, and the verifier samples only 5 per report, so most are not
  caught. The verifier's judge and the support metric above are the same Haiku model, so the metric is not an independent check.
- **The judges are lightly checked.** The support judge was compared with 20 hand labels (19 agreed). The labeller
  that decides which sentences are factual was not checked.
- **Ratings are mine alone**, on a 1-5 scale, and only partly blind: our reports are longer and have a
  "What we don't know" section.
- **Not measured:** whether an answer is complete, whether the retrieved sources were the most relevant ones, and
  accuracy against a gold answer. Open-ended questions have no gold answer.
- **2 of 15 reports exceeded the 1,000-word cap**, because repair runs after the length check.
- **Extra search rounds** ran on 4 questions and all went to the 2-round limit. I never saw exactly one.
- **The support judge is noisy and strict, so treat 79% as approximate.** I re-judged the 75 sentences it flagged
  (`evals/judge_audit.py`). Asked again, 6 of them came back supported, and 1 of 40 accepted sentences came back
  unsupported. In 4 of the 75, the judge's own explanation ends by calling the sentence supported. 9 are about what
  the sources lack, which a snippet cannot show. And the judge sees only the snippet, not the page title, so naming a
  source can count against a sentence. I left the judge unchanged; a version that writes its reason first changed
  results by a similar amount in both directions.
- **Checkpoints live in memory** and are lost when the process exits.

## Baseline

The published baseline could not run as is: it needs an OpenAI key and its pinned dependencies are not installable.
I changed it as little as possible (same prompt, same search settings, same graph): its model call became Claude
Haiku, the pins became ranges, and it saves its output as JSON. The exact diff and the reasons are in
[baseline/README.md](baseline/README.md).

## Run it

Needs Python 3.12 and [uv](https://docs.astral.sh/uv/).

The screen shows the agent's path live: the question, the sub-questions the planner made, each parallel search with how
many claims it kept, any extra rounds, the writer, the length check, the verifier and any repair. A second tab shows
the 15 saved reports from the evaluation without calling any model.

```bash
uv sync
cp .env.example .env        # then add ANTHROPIC_API_KEY and TAVILY_API_KEY
uv run python main.py "Your research question"
uv run streamlit run ui/app.py
```

Models: `LLM_MODEL=claude-sonnet-5-5` (writer, repair, trim) and `FAST_MODEL=claude-haiku-5-5` (everything else).
Hosting settings (environment variables or Streamlit secrets): `PUBLIC_DEMO=1` lets anyone run it with limits
(`MAX_RUNS_PER_SESSION`, default 1, and `MAX_RUNS_PER_DAY`, default 10). `ACCESS_CODE` lifts the limits for whoever
enters it, or, without `PUBLIC_DEMO`, makes the whole page need the code. With neither set, nothing is limited.
Set `LANGSMITH_TRACING=true` and a LangSmith key to see every run as a trace.

```bash
uv run pytest                                   # 35 unit tests, no API calls
uv run python evals/run_eval.py all             # run both agents on the 15 questions (costs about $0.60)
uv run python evals/metrics.py                  # rebuild evals/results/metrics.md
uv run python evals/calibrate_judge.py          # compare the support judge with the hand labels
```

## Layout

```
src/deep_research/   planner, researcher, reflector, writer, verifier, editor, graph, cost
ui/app.py            Streamlit screen
main.py              command line with progress and cost
evals/               questions, runners, metrics, judge calibration, ratings, saved runs
baseline/            the patched baseline and its 3 first answers
docs/                plan, flow chart
tests/
```
