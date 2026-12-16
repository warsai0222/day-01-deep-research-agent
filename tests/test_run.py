"""Step 9 tests with fake nodes: progress streams, a run can be inspected and resumed."""
import logging

import pytest

from deep_research import graph as graph_module
from deep_research.run import build_graph, new_checkpointer, run_config, stream_research
from deep_research.state import Finding

FINDING = Finding(sub_question="a?", claim="c", url="https://a", snippet="s")


@pytest.fixture
def calls(monkeypatch):
    """Fake every node; `calls` records what ran. Set calls.fail_writer to break the writer once."""
    class Calls(list):
        fail_writer = False

    ran = Calls()

    def node(name, result):
        def fake(_):
            ran.append(name)
            if name == "write" and ran.fail_writer:
                ran.fail_writer = False
                raise RuntimeError("api down")
            return result
        return fake

    monkeypatch.setattr(graph_module, "planner", node("planner", {"sub_questions": ["a?"]}))
    monkeypatch.setattr(graph_module, "research", node("research", {"findings": [FINDING], "sources": {}}))
    monkeypatch.setattr(graph_module, "reflector", node("reflect", {"sub_questions": []}))
    monkeypatch.setattr(graph_module, "writer", node("write", {"report": "r"}))
    monkeypatch.setattr(graph_module, "verifier", node("verify", {"verdict": "pass", "errors": []}))
    return ran


def test_progress_streams_and_thread_can_be_inspected(calls, caplog):
    graph = build_graph(new_checkpointer())
    with caplog.at_level(logging.WARNING):
        messages = list(stream_research(graph, "q", "t1"))
        state = graph.get_state(run_config("t1")).values
    assert [m.split(":")[0] for m in messages] == [
        "Researching 1 sub-questions", "Found 1 findings for", "Finished searching",
        "Report drafted", "Verification passed"]
    assert state["report"] == "r" and state["findings"] == [FINDING]
    assert "unregistered type" not in caplog.text
    assert graph.get_state(run_config("other")).values == {}


def test_failed_run_resumes_without_repeating_finished_work(calls):
    graph = build_graph(new_checkpointer())
    calls.fail_writer = True
    with pytest.raises(RuntimeError):
        list(stream_research(graph, "q", "t2"))
    list(stream_research(graph, None, "t2"))  # resume
    assert calls == ["planner", "research", "reflect", "write", "write", "verify"]
    assert graph.get_state(run_config("t2")).values["report"] == "r"
