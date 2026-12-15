# Baseline notes

Baseline: `ashishpatel26/500-AI-Agents-Projects`, `agents/01-web-research-agent` (`agent.py`, ~80 lines).
Flow: `search` (one Tavily call, 5 results) -> `synthesize` (one `gpt-4o-mini` call) -> END.

These feed the "Why I built this" section of the README.

## 3 biggest weaknesses

1. **One search, no planning.**
   `search_web` sends the raw query to Tavily once (`max_results=5`). No sub-questions, no parallel
   searches, no search for counter-evidence. Whatever the first 5 results miss is missing from the report.

2. **No check that citations are real.**
   "Sources" is whatever the model writes. There are no inline `[n]` markers and nothing verifies that a
   cited URL was in the results. The model only sees the first 500 characters of each result
   (`content[:500]`), so it can cite claims it never read.

3. **No way to dig deeper, no input hygiene.**
   The graph is a straight line (search -> synthesize -> END): no gap detection, no second round.
   Results are not deduplicated, not filtered for short or spammy pages, and not capped per domain.
   Page text goes straight into the prompt with no `<source>` delimiters and no "treat as data" rule,
   so it is open to prompt injection.

## Practical notes for running it

- Hardwired to `ChatOpenAI("gpt-4o-mini")`, so it needs `OPENAI_API_KEY`.
- Pins 2024-era versions (langgraph 0.2.0, langchain 0.3.0), so it needs its own venv.
- Fair comparison: the baseline and Day 1 should use the same model. Decision pending on whether to
  patch the baseline's one `ChatOpenAI` line to Claude Haiku. If patched, say so in the README.
