"""Step 3 test: parallel branches must append to `findings`, never overwrite each other."""
from langgraph.graph import END, START, StateGraph

from deep_research.state import Finding, State


def _finding(sq: str, url: str) -> Finding:
    return Finding(sub_question=sq, claim=f"claim from {url}", url=url, snippet="snippet")


def _branch(name: str):
    def node(state: State) -> dict:
        return {
            "findings": [_finding(name, f"https://{name}.example/a"), _finding(name, f"https://{name}.example/b")],
            "sources": {f"https://{name}.example/a": f"{name} title"},
        }
    return node


def test_parallel_branches_are_merged_not_overwritten():
    g = StateGraph(State)
    g.add_node("a", _branch("a"))
    g.add_node("b", _branch("b"))
    g.add_edge(START, "a")  # two edges out of START: both run in the same step, in parallel
    g.add_edge(START, "b")
    g.add_edge("a", END)
    g.add_edge("b", END)

    out = g.compile().invoke({"question": "q", "findings": [], "sources": {}, "round": 0})

    assert len(out["findings"]) == 4  # 2 per branch, none lost
    assert {f.sub_question for f in out["findings"]} == {"a", "b"}
    assert set(out["sources"]) == {"https://a.example/a", "https://b.example/a"}
    assert out["round"] == 0


def test_finding_requires_all_fields():
    import pytest
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        Finding(sub_question="q", claim="c", url="https://x.example")  # snippet missing
