# Day 1: Deep Research Agent with Verified Citations
Read ../CLAUDE.md first (program rules). Full Day 1 spec: docs/day-01-plan.md (13 steps, metrics, interview Q&A, LinkedIn post).

Architecture: Question -> Planner (3-5 sub-questions, one hunts counter-evidence) -> Send() fan-out ->
Researcher xN (Tavily -> {claim,url,snippet}) -> Reflector (gaps and round<2 -> loop) -> Writer ([n] citations,
sources numbered in code) -> Citation Verifier (regex check + LLM spot-check, one rewrite on fail) -> END.
Baseline to beat: repo ashishpatel26/500-AI-Agents-Projects, agents/01-web-research-agent (run in its own venv, save 3 answers to baseline/).

Status
- [x] Blocks A-B: baseline weaknesses (NOTES.md), 3 baseline answers in baseline/ (patched to Haiku, see its README)
- [x] Block C (Steps 2-7): ReAct scratch loop, state, planner, parallel researchers, reflector, writer
- [ ] Step 6 gap: a live vague question giving exactly one extra round was not observed (unit-tested only)
- [x] Step 8 citation verifier (regex + 5-sentence judge, one rewrite). Judge not yet calibrated (Block E)
- [x] Step 9 streaming + InMemorySaver (main.py). Saved runs are lost when the process exits
- [x] Step 10 Streamlit UI (`uv run streamlit run ui/app.py`)
- [ ] Step 10 demo video (user records)
- [ ] Blocks E-G: 15-question eval vs baseline, README, LinkedIn post

Checks: `uv run pytest`; `uv run python evals/{planner,research,report}_check.py` (real API calls, saved to evals/results/).
Baseline venv: ../_baseline/web-research-agent/.venv (needed again in Block E).
