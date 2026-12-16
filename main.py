"""Run one research question with live progress.

Usage: uv run python main.py "your question"
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from deep_research.cost import cost_line, new_tracker  # noqa: E402
from deep_research.run import build_graph, new_checkpointer, new_thread_id, run_config, stream_research  # noqa: E402


def main() -> None:
    question = " ".join(sys.argv[1:]).strip()
    if not question:
        sys.exit('usage: uv run python main.py "your question"')
    graph, thread_id, start = build_graph(new_checkpointer()), new_thread_id(), time.time()
    tracker = new_tracker()
    print(f"thread_id: {thread_id}")
    for message in stream_research(graph, question, thread_id, tracker):
        print(f"[{time.time() - start:5.1f}s] {message}", flush=True)

    config = run_config(thread_id)
    state = graph.get_state(config).values
    print(f"\n{state['report']}\n")
    print(f"verdict: {state['verdict']}, metrics: {state.get('metrics')}")
    print(cost_line(tracker.usage_metadata, state.get("searches", 0)))
    print(f"checkpoints saved for this thread: {len(list(graph.get_state_history(config)))}")


if __name__ == "__main__":
    main()
