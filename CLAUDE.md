# Day 1: Deep Research Agent with Verified Citations
Read ../CLAUDE.md first (program rules). Full Day 1 spec: ../day-01-plan.md, kept out of this public repo (13 steps, metrics, interview Q&A, LinkedIn post).

Architecture: Question -> Planner (3-5 sub-questions, one hunts counter-evidence) -> Send() fan-out ->
Researcher xN (Tavily -> {claim,url,snippet}) -> Reflector (gaps and round<2 -> loop) -> Writer ([n] citations,
sources numbered in code) -> Citation Verifier (regex check + LLM spot-check, one rewrite on fail) -> END.
Baseline to beat: repo ashishpatel26/500-AI-Agents-Projects, agents/01-web-research-agent (run in its own venv, save 3 answers to baseline/).

Status
- [x] Blocks A-B: baseline weaknesses (NOTES.md), 3 baseline answers in baseline/ (patched to Haiku, see its README)
- [x] Block C (Steps 2-7): ReAct scratch loop, state, planner, parallel researchers, reflector, writer
- [ ] Step 6 gap: a live vague question giving exactly one extra round was not observed (unit-tested only)
- [x] Step 8 citation verifier (regex + 5-sentence judge, one rewrite). Judge calibrated on 20 hand labels: 19/20 (both checks)
- [x] Step 9 streaming + InMemorySaver (main.py). Saved runs are lost when the process exits
- [x] Step 10 Streamlit UI (`uv run streamlit run ui/app.py`)
- [ ] Step 10 demo video (user records)
- [x] Block E prep: evals/questions.json (15; q01/q06/q11 seen in development), cost tracking (src/deep_research/cost.py)
- [x] After first q02 run: claim check per branch, sentence repair (editor.py, replaces rewrite), 1000-word trim. Flow: docs/updated-flow.pdf. q02 is now seen in development
- [x] Block E machine metrics: all 15 run on both agents, evals/results/metrics.md (code frozen at 28ad13b)
- [ ] Block E: user does manual timing (q03/q08/q12) then blind ratings in evals/ratings/; rerun evals/metrics.py
- [x] Blocks F-G drafts: README, docs/linkedin-post.md. Ratings done (ours 4.2, baseline 3.5)
- [x] Public GitHub repo (warsai0222/day-01-deep-research-agent). UI: live flow view (flow.py), example reports tab, PUBLIC_DEMO limits (guard.py)
- [ ] Streamlit Cloud app: user sets secrets (PUBLIC_DEMO=1, keys); then add the link to README and the post

Checks: `uv run pytest`; `uv run python evals/{planner,research,report}_check.py` (real API calls, saved to evals/results/).
Baseline venv: ../_baseline/web-research-agent/.venv (needed again in Block E).
