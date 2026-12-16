"""Step 4 "done when": valid Plan objects for 5 test questions. Real API calls.

Run: uv run python evals/planner_check.py
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deep_research.graph import build_graph  # noqa: E402

QUESTIONS = [
    "How are mid-size banks using AI agents in fraud operations, and what are the main risks and limitations?",
    "What does current evidence show about AI scribes reducing clinician documentation time, and what concerns have been raised?",
    "What are the most significant AI security risks that have emerged recently, such as prompt injection, agent hijacking and data leaks, and how are organizations responding?",
    "Is a four-day work week good for software teams?",
    "Tell me about AI in education.",  # deliberately vague
]

graph = build_graph()
valid = 0
for i, q in enumerate(QUESTIONS, 1):
    start = time.time()
    try:
        out = graph.invoke({"question": q})
    except Exception as e:  # report every question, then fail at the end
        print(f"\nQ{i} FAILED: {type(e).__name__}: {str(e)[:300]}")
        continue
    valid += 1
    print(f"\nQ{i} ({time.time() - start:.1f}s): {q}")
    for s in out["sub_questions"]:
        print(f"   - {s}")
print(f"\nvalid plans: {valid}/{len(QUESTIONS)}")
sys.exit(0 if valid == len(QUESTIONS) else 1)
