"""Step 7 "done when": a question becomes a markdown report with a sources list. Real API calls.

Run: uv run python evals/report_check.py ["your question"]
"""
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deep_research.cost import cost_line, new_tracker  # noqa: E402
from deep_research.graph import build_graph  # noqa: E402
from deep_research.verifier import split_body  # noqa: E402
from report import Report  # noqa: E402

question = " ".join(sys.argv[1:]) or (
    "What are the most significant AI security risks that have emerged recently, such as prompt injection, "
    "agent hijacking and data leaks, and how are organizations responding?")

tracker, start = new_tracker(), time.time()
out = build_graph().invoke({"question": question}, {"max_concurrency": 4, "recursion_limit": 15,
                                                   "callbacks": [tracker]})
seconds = time.time() - start

text = out["report"]
body, sources = split_body(text), text.partition("\n## Sources")[2]
listed = {int(n) for n in re.findall(r"(?m)^(\d+)\. ", sources)}
cited = [int(n) for n in re.findall(r"\[(\d+)\]", body)]
unknown = sorted(set(cited) - listed)

report = Report("report-check")
report.add(f"Writer model: {os.environ.get('LLM_MODEL', 'claude-sonnet-5-5')}")
report.add(f"Question: {question}")
report.add(f"Time: {seconds:.1f}s, extra search rounds: {out.get('round', 0)}, findings: {len(out['findings'])}")
report.add(cost_line(tracker.usage_metadata, out.get("searches", 0)))
report.add(f"Words (without sources): {len(body.split())}, citations: {len(cited)}, "
           f"sources listed: {len(listed)}, sources cited: {len(set(cited) & listed)}, unknown numbers: {unknown}")
report.add(f"Has 'What we don't know': {'what we don' in body.lower()}")
report.add(f"Verifier: {out['verdict']}, repairs: {out.get('repairs', 0)}, trimmed: {out.get('trimmed', 0)}, {out['metrics']}")
for error in out["errors"]:
    report.add(f"   - {error}")
report.add("\n---\n")
report.add(text)
report.save()
sys.exit(0 if cited and listed and not unknown else 1)
