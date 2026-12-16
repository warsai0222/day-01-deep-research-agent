"""Step 6 tests: the loop stops when done, and never runs more than MAX_ROUNDS extra rounds."""
import pytest

from deep_research import graph as graph_module
from deep_research import reflector as reflector_module
from deep_research.reflector import Reflection


def _run(monkeypatch, answers):
    """answers: the Reflection the fake model gives on each call. Returns the queries researched."""
    searched, calls = [], iter(answers)

    def fake_research(task):
        searched.append(task["sub_question"])
        return {"findings": [], "sources": {}}

    monkeypatch.setattr(graph_module, "planner", lambda state: {"sub_questions": ["first?"], "round": 0})
    monkeypatch.setattr(graph_module, "research", fake_research)
    monkeypatch.setattr(graph_module, "writer", lambda state: {"report": "r"})
    monkeypatch.setattr(graph_module, "verifier", lambda state: {"verdict": "pass"})
    monkeypatch.setattr(reflector_module, "reflect", lambda *args: next(calls))
    graph_module.build_graph().invoke({"question": "q"}, {"recursion_limit": 12})
    return searched


def _gap(q):
    return Reflection(done=False, gaps=[q])


@pytest.mark.parametrize("answers, expected", [
    ([Reflection(done=True)], ["first?"]),
    ([_gap("second?"), Reflection(done=True)], ["first?", "second?"]),
    ([_gap("second?"), _gap("third?"), _gap("never?")], ["first?", "second?", "third?"]),
])
def test_rounds(monkeypatch, answers, expected):
    assert _run(monkeypatch, answers) == expected
