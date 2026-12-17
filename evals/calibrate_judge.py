"""Block E: compare the Haiku judges with 20 hand labels in calibration/pairs.md.

Usage: uv run python evals/calibrate_judge.py      (about 40 small Haiku calls, after labelling)
Scores both places a judge is used: the claim check (before writing) and the sentence check (after).
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

from deep_research.llm import fast_llm  # noqa: E402
from deep_research.researcher import check_claims  # noqa: E402
from deep_research.state import Finding  # noqa: E402
from deep_research.verifier import check_support  # noqa: E402
from report import Report  # noqa: E402


def read_labels(text: str, count: int) -> dict[int, bool]:
    labels = {}
    for block in re.split(r"(?m)^## Pair ", text)[1:]:
        number = int(block.split()[0])
        answer = re.search(r"(?mi)^Answer:[ \t]*(yes|no|y|n)\b", block)
        if answer:
            labels[number] = answer.group(1).lower().startswith("y")
    missing = [n for n in range(1, count + 1) if n not in labels]
    if missing:
        sys.exit(f"No yes/no answer for pair(s): {missing}")
    return labels


def main() -> None:
    pairs = json.loads((HERE / "calibration" / "pairs.json").read_text())
    labels = read_labels((HERE / "calibration" / "pairs.md").read_text(), len(pairs))
    llm = fast_llm()
    judges = {"claim check": [], "sentence check": []}
    reasons = {}
    for p in pairs:
        finding = Finding(sub_question="q", claim=p["claim"], url="https://example", snippet=p["snippet"])
        judges["claim check"].append(bool(check_claims([finding], llm)))
        [(_, j)] = check_support(f"{p['claim']} [1]", [finding], llm=llm, only=[f"{p['claim']} [1]"])
        judges["sentence check"].append(j.supported)
        reasons[len(judges["sentence check"])] = j.reason

    report = Report("judge-calibration")
    report.add(f"Pairs: {len(pairs)}, labelled supported: {sum(labels.values())}")
    for name, verdicts in judges.items():
        wrong = [(i, v) for i, v in enumerate(verdicts, 1) if v != labels[i]]
        report.add(f"\n## {name}: agrees on {len(pairs) - len(wrong)}/{len(pairs)}")
        report.add(f"too strict (judge no, you yes): {[i for i, v in wrong if not v]}")
        report.add(f"too lenient (judge yes, you no): {[i for i, v in wrong if v]}")
        if name == "sentence check":
            for i, _ in wrong:
                report.add(f"- pair {i}, judge's reason: {reasons[i]}")
    report.save()


if __name__ == "__main__":
    main()
