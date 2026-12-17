"""Block E: how reliable are the sentences the support judge called unsupported?

Usage: uv run python evals/judge_audit.py      (about 350 small Haiku calls, about 5 cents)
Takes every sentence the judge flagged in the 15 final reports, plus 40 it accepted, and asks again:
  1. the same judge (how often does a repeat flip the verdict?),
  2. a judge that writes its reason before its verdict (does the field order matter?).
Nothing in the agent changes. Run after metrics.py, which saves the first verdicts.
"""
import json
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pydantic import BaseModel

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

from deep_research import verifier  # noqa: E402
from deep_research.llm import fast_llm  # noqa: E402
from deep_research.state import Finding  # noqa: E402
from report import Report  # noqa: E402


class ReasonFirst(BaseModel):
    reason: str
    supported: bool


SAYS_SUPPORTED = re.compile(r"(making it supported|is supported\b|are supported\b|therefore supported|"
                            r"is fully supported|accurate in substance)", re.I)
SAYS_NOT = re.compile(r"\b(not|un)supported|not fully supported|not established", re.I)
ABOUT_EVIDENCE = re.compile(r"\b(snippets?|sources?|evidence)\b[^.]{0,40}\b(do not|does not|give no|gives no|say|says|"
                            r"report|reports|describe|describes)\b|\b(not stated|is not given|no sample)\b", re.I)


def contradicts(reason: str) -> bool:
    """The reason's last words conclude 'supported'."""
    tail = reason[-260:]
    return bool(SAYS_SUPPORTED.search(tail)) and not SAYS_NOT.search(tail)


def rejudge(item: dict, schema, llm) -> object:
    old, verifier.Judgement = verifier.Judgement, schema
    try:
        [(_, verdict)] = verifier.check_support(item["report"], item["findings"], llm=llm, only=[item["text"]])
    finally:
        verifier.Judgement = old
    return verdict


def run_all(items: list[dict], schema, llm) -> list:
    # the schema swap is process-wide, so the two judges run one after the other, not at the same time
    with ThreadPoolExecutor(6) as pool:
        return list(pool.map(lambda i: rejudge(i, schema, llm), items))


def main() -> None:
    detail = json.loads((HERE / "results" / "metrics-detail.json").read_text())["calls"]
    items = []
    for n in range(1, 16):
        qid = f"q{n:02d}"
        run = json.loads((HERE / "runs" / "ours" / f"{qid}.json").read_text())
        findings = [Finding(**f) for f in run["findings"]]
        items += [{"report": run["report"], "findings": findings, **j} for j in detail[f"ours/{qid}"]["judged"]]
    flagged = [i for i in items if not i["supported"]]
    accepted = random.Random(1).sample([i for i in items if i["supported"]], 40)
    llm = fast_llm()

    again = run_all(flagged, verifier.Judgement, llm), run_all(accepted, verifier.Judgement, llm)
    first = run_all(flagged, ReasonFirst, llm), run_all(accepted, ReasonFirst, llm)

    report = Report("judge-audit")
    report.add(f"Sentences judged in the 15 final reports: {len(items)}. Called unsupported: {len(flagged)}.")
    report.add(f"- Flagged, and the judge's own reason ends by calling them supported: "
               f"{sum(contradicts(i['reason']) for i in flagged)} of {len(flagged)}")
    report.add(f"- Flagged sentences that talk about what the sources lack or say (cannot be checked against "
               f"a snippet): {sum(bool(ABOUT_EVIDENCE.search(i['text'])) for i in flagged)} of {len(flagged)}")
    report.add("\n## Same judge, asked again")
    report.add(f"- flagged ones now supported: {sum(v.supported for v in again[0])} of {len(flagged)}")
    report.add(f"- accepted ones now unsupported: {sum(not v.supported for v in again[1])} of {len(accepted)}")
    report.add("\n## Judge that writes its reason before its verdict")
    report.add(f"- flagged ones now supported: {sum(v.supported for v in first[0])} of {len(flagged)}")
    report.add(f"- accepted ones now unsupported: {sum(not v.supported for v in first[1])} of {len(accepted)}")
    both = first[0] + first[1]
    report.add(f"- verdicts that contradict their own reason: "
               f"{sum(contradicts(v.reason) and not v.supported for v in both)} of "
               f"{sum(not v.supported for v in both)} unsupported verdicts")
    report.save()


if __name__ == "__main__":
    main()
