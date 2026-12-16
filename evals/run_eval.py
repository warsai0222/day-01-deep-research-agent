"""Block E: run both agents on questions from questions.json and save everything.

Usage: uv run python evals/run_eval.py q02 [q04 ...] | all      (--force reruns saved ones)
Prints numbers only, never report text, so the later quality rating can stay blind.
"""
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
sys.path.insert(0, str(PROJECT / "src"))

from deep_research.cost import llm_cost, new_tracker  # noqa: E402
from deep_research.graph import build_graph  # noqa: E402
from deep_research.run import new_thread_id, run_config  # noqa: E402
from deep_research.verifier import split_body  # noqa: E402

BASELINE = PROJECT.parent / "_baseline" / "web-research-agent"


def run_ours(question: str) -> dict:
    tracker, started = new_tracker(), time.time()
    out = build_graph().invoke({"question": question}, run_config(new_thread_id(), tracker))
    return {
        "report": out["report"], "seconds": round(time.time() - started, 1),
        "usage": tracker.usage_metadata, "searches": out.get("searches", 0),
        "findings": [f.model_dump() for f in out.get("findings", [])], "sources": out.get("sources", {}),
        "verdict": out.get("verdict"), "errors": out.get("errors", []), "metrics": out.get("metrics", {}),
        "repairs": out.get("repairs", 0), "trimmed": out.get("trimmed", 0), "extra_rounds": out.get("round", 0),
    }


def run_baseline(question: str, path: Path) -> dict:
    done = subprocess.run([str(BASELINE / ".venv/bin/python"), "agent.py", "--query", question, "--out", str(path)],
                          cwd=BASELINE, capture_output=True, text=True, timeout=600)
    if done.returncode:
        raise RuntimeError(done.stderr.strip()[-500:])
    return {**json.loads(path.read_text()), "searches": 1}  # its graph searches exactly once


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--force"]
    questions = {q["id"]: q for q in json.loads((HERE / "questions.json").read_text())}
    ids = list(questions) if args == ["all"] else args
    if not ids or any(i not in questions for i in ids):
        sys.exit(__doc__)
    failed = 0
    for qid in ids:
        for agent in ("baseline", "ours"):
            path = HERE / "runs" / agent / f"{qid}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists() and "--force" not in sys.argv:
                print(f"{qid} {agent}: already saved, skipped")
                continue
            question = questions[qid]["question"]
            try:
                result = run_ours(question) if agent == "ours" else run_baseline(question, path)
            except Exception as e:  # keep going; a failed run leaves no file and is rerun next time
                failed += 1
                path.unlink(missing_ok=True)
                print(f"{qid} {agent}: FAILED {type(e).__name__}: {str(e)[-300:]}")
                continue
            result.update(id=qid, query=question, run_at=f"{datetime.now():%Y-%m-%d %H:%M}",
                          llm_cost_usd=round(llm_cost(result["usage"]), 5))
            path.write_text(json.dumps(result, indent=2) + "\n")
            words = len(split_body(result["report"]).split())
            extra = (f", verdict {result['verdict']}, repairs {result['repairs']}, trimmed {result['trimmed']}, {result['metrics']}"
                     if agent == "ours" else "")
            print(f"{qid} {agent}: {result['seconds']}s, ${result['llm_cost_usd']:.4f}, "
                  f"{result['searches']} searches, {words} words{extra}", flush=True)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
