"""Step 9: persistence and streaming. Shared by the command line and the UI."""
import uuid
from collections.abc import Iterator

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer

from deep_research.graph import build_graph


def new_checkpointer() -> InMemorySaver:
    """In memory: runs can be inspected and resumed while this process lives, not after it exits."""
    # Name our own type, so checkpoints may rebuild it.
    return InMemorySaver(serde=JsonPlusSerializer(allowed_msgpack_modules=[("deep_research.state", "Finding")]))


def new_thread_id() -> str:
    # A fresh id per question: reusing one would append to the earlier run's findings.
    return uuid.uuid4().hex[:8]


def run_config(thread_id: str, tracker=None) -> dict:
    config = {"configurable": {"thread_id": thread_id}, "max_concurrency": 4, "recursion_limit": 15}
    if tracker:  # sees every model call made inside the nodes
        config["callbacks"] = [tracker]
    return config


def describe(node: str, update: dict) -> str:
    """One finished node as a line a person can read."""
    if node == "planner":
        questions = "".join(f"\n  - {q}" for q in update["sub_questions"])
        return f"Researching {len(update['sub_questions'])} sub-questions:{questions}"
    if node == "research":
        found = update["findings"]
        return f"Found {len(found)} findings for: {found[0].sub_question}" if found else "A search found nothing usable"
    if node == "reflect":
        gaps = update["sub_questions"]
        return f"Found {len(gaps)} gaps, searching again" if gaps else "Finished searching"
    if node == "write":
        return "Report drafted"
    if node == "trim":
        return f"Too long: cut {update['trimmed']} sentences" if update["trimmed"] else ""
    if node == "repair":
        return f"Repaired {len(update['repaired'])} sentence(s)"
    if node == "verify":
        if update["verdict"] == "pass":
            return "Verification passed"
        return f"Verification found {len(update['errors'])} problem(s)"
    return node


def stream_updates(graph, question: str | None, thread_id: str, tracker=None) -> Iterator[tuple[str, dict]]:
    """Yield (node, what it returned) as each node finishes. question=None resumes the thread where it stopped."""
    inputs = None if question is None else {"question": question}
    for chunk in graph.stream(inputs, run_config(thread_id, tracker), stream_mode="updates"):
        yield from chunk.items()


def stream_research(graph, question: str | None, thread_id: str, tracker=None) -> Iterator[str]:
    """Yield progress lines as each node finishes."""
    for node, update in stream_updates(graph, question, thread_id, tracker):
        if message := describe(node, update):
            yield message


__all__ = ["build_graph", "describe", "new_checkpointer", "new_thread_id", "run_config", "stream_research",
           "stream_updates"]
