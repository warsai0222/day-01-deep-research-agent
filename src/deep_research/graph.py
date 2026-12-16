"""The research graph. Built up one step at a time; so far: planner -> research x N -> reflect (loop) -> write -> verify (one rewrite) -> END."""
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from deep_research.planner import planner
from deep_research.reflector import reflector
from deep_research.researcher import research
from deep_research.state import State
from deep_research.verifier import MAX_REWRITES, verifier
from deep_research.writer import writer


def fan_out(state: State) -> list[Send]:
    """One parallel research branch per sub-question."""
    return [Send("research", {"sub_question": q}) for q in state["sub_questions"]]


def after_reflect(state: State):
    """Another round if the reflector left queries, otherwise write the report."""
    return fan_out(state) if state["sub_questions"] else "write"


def after_verify(state: State):
    """A failed report goes back to the writer once."""
    retry = state["verdict"] == "fail" and state.get("rewrites", 0) < MAX_REWRITES
    return "write" if retry else END


def build_graph(checkpointer=None):
    g = StateGraph(State)
    g.add_node("planner", planner)
    g.add_node("research", research)
    g.add_edge(START, "planner")
    g.add_conditional_edges("planner", fan_out, ["research"])
    g.add_node("reflect", reflector)
    g.add_edge("research", "reflect")  # runs once, after all parallel branches finish
    g.add_conditional_edges("reflect", after_reflect, ["research", "write"])
    g.add_node("write", writer)
    g.add_node("verify", verifier)
    g.add_edge("write", "verify")
    g.add_conditional_edges("verify", after_verify, ["write", END])
    return g.compile(checkpointer=checkpointer)
