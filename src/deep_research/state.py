"""Step 3: the graph state shared by every node."""
import operator
from typing import Annotated, TypedDict

from pydantic import BaseModel


class Finding(BaseModel):
    """One factual claim, tied to the exact URL and snippet that support it."""
    sub_question: str
    claim: str
    url: str
    snippet: str


def merge_dicts(left: dict, right: dict) -> dict:
    """Reducer for `sources`: parallel branches each add their own urls without overwriting."""
    return {**left, **right}


class State(TypedDict, total=False):
    question: str
    sub_questions: list[str]
    # Reducer: parallel research branches append to this list instead of overwriting each other.
    findings: Annotated[list[Finding], operator.add]
    sources: Annotated[dict[str, str], merge_dicts]  # url -> title
    round: int
    report: str
    verdict: str
    errors: list[str]  # what the verifier found in the latest draft
    problems: list[dict]  # the same, with the text to repair
    repairs: int
    repaired: list[str]  # sentences the repair step changed
    trimmed: int  # sentences removed to meet the length limit
    metrics: dict
    searches: Annotated[int, operator.add]  # successful search calls, for cost
