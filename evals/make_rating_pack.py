"""Block E: write the blind quality-rating sheet and the manual-timing sheet.

Usage: uv run python evals/make_rating_pack.py      (no model calls; never overwrites a filled sheet)
"""
import json
import random
import re
import sys
from pathlib import Path

from metrics import AGENTS, HERE, body_of

OUT = HERE / "ratings"


def blind(report: str) -> str:
    """Remove what gives the agent away: citation numbers, links and the source list."""
    text = body_of(report)
    text = re.sub(r"\[([^\]]+)\]\(https?://[^)]*\)", r"\1", text)
    text = re.sub(r"<?https?://[^\s>)]+>?", "", text)
    text = re.sub(r"[ \t]*\[\d+\]", "", text)
    # push the report's headings below the sheet's own two levels
    return re.sub(r"(?m)^(#{1,4})[ \t]+", r"##\1 ", text).strip()


def main() -> None:
    if (OUT / "ratings.md").exists() or (OUT / "manual_timing.md").exists():
        sys.exit("Rating sheets already exist; delete evals/ratings/ by hand to make new ones.")
    questions = json.loads((HERE / "questions.json").read_text())
    rng = random.Random(7)
    key, sheet = {}, [
        "# Blind quality rating", "",
        "Rate every answer from 1 (useless) to 5 (excellent): would you trust and use it as a research brief?",
        "Type the number after `Rating A:` and `Rating B:`. A and B are shuffled for each question.",
        "Do not open key.json. Do the manual timing (manual_timing.md) BEFORE reading q03, q08 and q12 here.",
        "Citation numbers, links and source lists are removed; citations are measured separately."]
    for q in questions:
        order = list(AGENTS)
        rng.shuffle(order)
        key[q["id"]] = dict(zip("AB", order))
        sheet += ["", f"# Question {q['id']}", "", f"**{q['question']}**"]
        for letter, agent in zip("AB", order):
            report = json.loads((HERE / "runs" / agent / f"{q['id']}.json").read_text())["report"]
            sheet += ["", f"## Answer {letter}", "", blind(report), "", f"Rating {letter}: "]
    OUT.mkdir(exist_ok=True)
    (OUT / "ratings.md").write_text("\n".join(sheet) + "\n")
    (OUT / "key.json").write_text(json.dumps(key, indent=2) + "\n")

    timing = ["# Manual research timing", "",
              "For each question, start a timer, research it yourself the way you normally would, and write a short",
              "cited brief. Stop when you would hand it to someone. Do not read either agent's answer first.",
              "Type the minutes after `minutes:`."]
    for q in questions:
        if q["manual_timing"]:
            timing += ["", f"## {q['question']}", "", f"{q['id']} minutes: "]
    (OUT / "manual_timing.md").write_text("\n".join(timing) + "\n")
    print(f"written: {OUT}/ratings.md, manual_timing.md, key.json")


if __name__ == "__main__":
    main()
