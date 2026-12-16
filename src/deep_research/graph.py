"""The research graph. Built up one step at a time; so far: planner -> research x N -> reflect (loop) -> END."""
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from deep_research.planner import planner
from deep_research.reflector import reflector
from deep_research.researcher import research
from deep_research.state import State


def fan_out(state: State) -> list[Send]:
    """One parallel research branch per sub-question."""
    return [Send("research", {"sub_question": q}) for q in state["sub_questions"]]


def after_reflect(state: State):
    """Another round if the reflector left queries, otherwise stop (the writer comes in Step 7)."""
    return fan_out(state) if state["sub_questions"] else END


def build_graph():
    g = StateGraph(State)
    g.add_node("planner", planner)
    g.add_node("research", research)
    g.add_edge(START, "planner")
    g.add_conditional_edges("planner", fan_out, ["research"])
    g.add_node("reflect", reflector)
    g.add_edge("research", "reflect")  # runs once, after all parallel branches finish
    g.add_conditional_edges("reflect", after_reflect, ["research", END])
    return g.compile()
