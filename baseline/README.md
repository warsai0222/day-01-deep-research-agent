# Baseline runs (Block B)

Baseline: `ashishpatel26/500-AI-Agents-Projects`, `agents/01-web-research-agent`.
Run on 2026-12-15 with the model `claude-haiku-5-5`. Flow: one Tavily search (5 results) -> one LLM call.

## Questions and results

| File | Question | Time | Words | `[n]` markers |
|---|---|---|---|---|
| `q1-fraud` | How are mid-size banks using AI agents in fraud operations, and what are the main risks and limitations? | 9s | 592 | 0 |
| `q2-scribes` | What does current evidence show about AI scribes reducing clinician documentation time, and what concerns have been raised? | 12s | 746 | 0 |
| `q3-security` | What are the most significant AI security risks that have emerged recently, such as prompt injection, agent hijacking and data leaks, and how are organizations responding? | 10s | 654 | 0 |

Each question has a `.md` (readable report) and a `.json` (query, report, and the 5 retrieved search results,
which the citation checks need). Times are wall-clock for one run and include Python start-up.

Observed: no inline `[n]` citations in any report, so strict citation coverage is 0% by construction.
Every URL listed in a report was among the 5 results Tavily returned (no invented URLs in this sample).
Whether each claim is supported by those sources has not been measured yet (Block E).

## Changes made to the baseline (the published code could not run as is)

1. **Model:** `ChatOpenAI("gpt-4o-mini", temperature=0)` replaced by `ChatAnthropic(FAST_MODEL)`, so both agents use
   the same model family and no OpenAI key is needed. `temperature` was dropped because the model rejects it
   ("deprecated for this model"), so answers vary slightly between runs.
2. **Dependencies:** the published `requirements.txt` cannot be installed. `langchain-tavily==0.1.0` does not exist on
   PyPI (earliest is 0.1.5), and its pins contradict each other. Exact pins were replaced by ranges inside the same
   version families. See `requirements.published.txt`, `requirements.used.txt`, `installed-versions.txt`.
3. **Output handling:** `--out` flag saves the query, report and search results to JSON. Claude returns a list of
   content blocks including a hidden `thinking` block, so only the text blocks are kept as the report.
4. **`max_tokens=8000`:** an earlier cap of 2000 truncated one answer (hidden thinking shares that budget).
5. **Keys** are loaded from the Day 1 `.env`.
6. **Token use** is saved with each answer (added 2026-12-16, after the 3 runs above, so they do not have it).
7. **Its own run time** is saved (added 2026-12-16), so timings leave out Python start-up.

Prompt, search settings (`max_results=5`, 500 characters of each result) and graph are unchanged.
`agent.patch.diff` is the exact diff against the original `agent.py`, including changes 6 and 7. The patched file itself is not in this repo: clone the original repository and apply the diff.

## Rerunning

The baseline venv lives outside this repo at `../../_baseline/web-research-agent/.venv` (about 137 MB). To rebuild it:
`uv venv --python 3.12 && uv pip install -r requirements.used.txt langchain-anthropic`, then
`git apply` the diff to the original `agent.py`, then `python agent.py --query "..." --out out.json`. Run it from
`_baseline/web-research-agent/`: it finds the `.env` through a relative path that only works from that folder.
