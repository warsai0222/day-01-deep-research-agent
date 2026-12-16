"""Cost tracking tests (no API calls)."""
import pytest
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langgraph.graph import END, START, StateGraph

from deep_research import researcher
from deep_research.cost import cost_line, llm_cost, new_tracker
from deep_research.state import State


def test_cost_is_tokens_times_price_and_unknown_models_fail():
    usage = {"claude-sonnet-5-5": {"input_tokens": 1_000_000, "output_tokens": 100_000},
             "claude-haiku-5-5": {"input_tokens": 2_000_000, "output_tokens": 0}}
    assert llm_cost(usage) == pytest.approx(2.00 + 1.00 + 0.20)
    assert "Tavily searches: 3" in cost_line(usage, 3)
    with pytest.raises(KeyError):
        llm_cost({"some-other-model": {"input_tokens": 1, "output_tokens": 1}})


def test_tracker_sees_model_calls_made_inside_graph_nodes():
    message = AIMessage(content="x", response_metadata={"model_name": "claude-haiku-5-5"},
                        usage_metadata={"input_tokens": 10, "output_tokens": 5, "total_tokens": 15})
    model = GenericFakeChatModel(messages=iter([message, message]))

    def node(_):
        model.invoke("hi")  # no config passed, like our nodes
        return {}

    g = StateGraph(State)
    g.add_node("a", node)
    g.add_node("b", node)
    g.add_edge(START, "a")
    g.add_edge(START, "b")  # parallel, like the researchers
    g.add_edge("a", END)
    g.add_edge("b", END)
    tracker = new_tracker()
    g.compile().invoke({"question": "q"}, {"callbacks": [tracker]})
    assert tracker.usage_metadata["claude-haiku-5-5"]["input_tokens"] == 20


def test_searches_are_counted_only_when_they_succeed(monkeypatch):
    monkeypatch.setattr(researcher, "web_search", lambda q: [])
    assert researcher.research({"sub_question": "q"})["searches"] == 1

    def down(q):
        raise RuntimeError("down")

    monkeypatch.setattr(researcher, "web_search", down)
    assert researcher.research({"sub_question": "q"})["searches"] == 0
