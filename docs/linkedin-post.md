# LinkedIn post (draft)

Replace [GitHub link] and [Live demo link] once they exist. Every number is in evals/results/metrics.md.

---

I built an AI research agent that only cites pages it actually fetched. Then I measured how well that holds up. 🔎

Most "AI research assistants" run one search and summarize. I wanted one an analyst could check, so I built a LangGraph agent:

→ A planner splits the question into sub-questions (one hunts for counter-evidence)
→ Researchers search in parallel, and code checks every snippet really appears on its page
→ A reflection step looks for gaps and searches again (max 2 extra rounds)
→ The writer cites numbered sources that I assign in code, so it can't invent a citation number
→ A second model spot-checks the citations, and only the failing sentences get rewritten

I ran it and a single-search baseline on 15 questions across finance, healthcare and tech:

• Factual sentences with a citation: 0% → 77%
• Citation numbers pointing to no source: 0 out of 623
• Sources per report: 5 → 10 (median)
• Blind quality rating (1-5): 3.5 → 4.2, higher on 8 questions, tied on 7, lower on none
• Time: 35 seconds per report. A brief like this takes me about 30 minutes by hand
• Cost: about $0.04 per report, roughly 35x the baseline's model cost

What I did not expect: about 1 in 5 cited sentences was still judged unsupported by its own source, and the verifier only samples 5 sentences per report, so it misses most of them. Only 8 of 15 reports passed verification after repair. "Has citations" and "is faithful to its citations" are different things, and measuring the gap taught me more than building the agent.

I also checked my judge against 20 pairs I labelled by hand: it agreed on 19.

Limits: one run per question, one rater (me), a judge that is itself noisy (asked twice, about 1 in 12 flagged sentences flips), and "supported" means a snippet says it, not that the source is right.

Code, results and the write-up: [GitHub link]
Try it: [Live demo link]

#AIEngineering #LangGraph #AIAgents #LLM #RAG
