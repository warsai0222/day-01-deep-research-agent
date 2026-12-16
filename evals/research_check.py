"""Step 5 "done when": one run shows N research branches and findings with URLs. Real API calls.

Run: uv run python evals/research_check.py ["your question"]
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deep_research.graph import build_graph  # noqa: E402
from report import Report  # noqa: E402

question = " ".join(sys.argv[1:]) or (
    "What are the most significant AI security risks that have emerged recently, such as prompt injection, "
    "agent hijacking and data leaks, and how are organizations responding?")

report = Report("research-check")
report.add(f"Question: {question}")
start, planned, findings, branches, rounds = time.time(), 0, [], 0, 0
for update in build_graph().stream({"question": question}, {"max_concurrency": 4, "recursion_limit": 12}, stream_mode="updates"):
    if "planner" in update:
        planned += len(update["planner"]["sub_questions"])
        report.add(f"\nPlanner: {planned} sub-questions")
    if "reflect" in update:
        gaps = update["reflect"]["sub_questions"]
        planned += len(gaps)
        rounds += bool(gaps)
        report.add(f"\nReflector at {time.time() - start:.1f}s: " + ("search again" if gaps else "stop"))
        for gap in gaps:
            report.add(f"   - {gap}")
    if "research" in update:
        branches += 1
        got = update["research"]["findings"]
        findings += got
        report.add(f"\n## Branch {branches} done at {time.time() - start:.1f}s: {len(got)} findings")
        if got:
            report.add(f"Sub-question: {got[0].sub_question}")
        for f in got:
            report.add(f"- {f.claim}\n  url: {f.url}\n  snippet: {f.snippet}")

ok = branches == planned and rounds <= 2 and findings and all(f.url.startswith("http") for f in findings)
report.add(f"\nTotals: {rounds} extra rounds, {branches}/{planned} branches, {len(findings)} findings, "
           f"{len({f.url for f in findings})} distinct urls, {time.time() - start:.1f}s")
report.save()
sys.exit(0 if ok else 1)
