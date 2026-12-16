"""The research graph. Built up one step at a time; so far: START -> planner -> END."""
from langgraph.graph import END, START, StateGraph

from deep_research.planner import planner
from deep_research.state import State


def build_graph():
    g = StateGraph(State)
    g.add_node("planner", planner)
    g.add_edge(START, "planner")
    g.add_edge("planner", END)
    return g.compile()
