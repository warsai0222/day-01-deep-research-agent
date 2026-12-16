"""Does the real judge reject the unsupported $5,000 claim found in Step 5? Two Haiku calls.

This is a smoke test, not the 20-pair calibration (that is Block E).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deep_research.state import Finding  # noqa: E402
from deep_research.verifier import check_support  # noqa: E402
from report import Report  # noqa: E402

SNIPPET = ("Techniques observed in the wild include: zero font-size, opacity:0, off-screen positioning "
           "with negative coordinates, CSS display:none, and XML CDATA sections")
CASES = [
    ("unsupported", False, "The most severe hidden instructions tried to start $5,000 unauthorized transfers [1]."),
    ("supported", True, "Techniques seen in the wild include zero font-size and CSS display:none [1]."),
]

report = Report("judge-check")
right = 0
for name, expected, sentence in CASES:
    finding = Finding(sub_question="q", claim=sentence, url="https://example", snippet=SNIPPET)
    [(_, j)] = check_support(sentence, [finding])
    right += j.supported == expected
    report.add(f"{name}: judged supported={j.supported} (expected {expected}). {j.reason}")
report.add(f"\ncorrect: {right}/{len(CASES)}")
report.save()
sys.exit(0 if right == len(CASES) else 1)
