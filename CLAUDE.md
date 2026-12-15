# Day 1: Deep Research Agent with Verified Citations
Read ../CLAUDE.md first (program rules). Full Day 1 spec: docs/day-01-plan.md (13 steps, metrics, interview Q&A, LinkedIn post).

Architecture: Question -> Planner (3-5 sub-questions, one hunts counter-evidence) -> Send() fan-out ->
Researcher xN (Tavily -> {claim,url,snippet}) -> Reflector (gaps and round<2 -> loop) -> Writer ([n] citations,
sources numbered in code) -> Citation Verifier (regex check + LLM spot-check, one rewrite on fail) -> END.
Baseline to beat: repo ashishpatel26/500-AI-Agents-Projects, agents/01-web-research-agent (run in its own venv, save 3 answers to baseline/).

Status
- [x] Project scaffolded, deps installed, .env.example, folders
- [x] Step 2 written (untested): src/deep_research/react_scratch.py (framework-free ReAct loop)
- [ ] User must create .env (ANTHROPIC_API_KEY, TAVILY_API_KEY) and set an API spend limit
- [ ] Run baseline, write NOTES.md (3 baseline weaknesses), test react_scratch, then steps 3-13
