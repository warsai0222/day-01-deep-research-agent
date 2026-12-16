"""Step 6: look for gaps in the evidence and decide whether to search again (hard stop)."""
from pydantic import BaseModel, Field

from deep_research.llm import fast_llm, today_line
from deep_research.state import State

MAX_ROUNDS = 2  # extra search rounds after the first
MAX_GAPS = 3

PROMPT = """You review the evidence gathered for a research report. {today}
Decide whether it is enough to answer the research question.
A gap is a MAJOR part of the research question that has no evidence at all.
These are not gaps: verifying or double-checking a claim already found, getting the original
source, methodology details, more statistics, or newer examples of a covered topic.
(Checking claims is a later step's job.)
Set done=true if every major part has some evidence. Most reviews should end with done=true.
Otherwise set done=false and list up to 3 gaps. Each gap must be a short search query that
stands on its own and is not a repeat of a sub-question already searched."""


class Reflection(BaseModel):
    done: bool
    gaps: list[str] = Field(default_factory=list)


def reflect(question: str, searched: list[str], findings: list, llm=None) -> Reflection:
    llm = llm or fast_llm()
    asked = "\n".join(f"- {q}" for q in searched)
    evidence = "\n".join(f"- {f.claim}" for f in findings) or "(none)"
    return llm.with_structured_output(Reflection).invoke([
        ("system", PROMPT.format(today=today_line())),
        ("human", f"Research question: {question}\n\nSub-questions searched:\n{asked}\n\n"
                  f"Claims found:\n{evidence}"),
    ])


def reflector(state: State) -> dict:
    """Sets sub_questions to the next round's queries, or to [] to stop."""
    round_ = state.get("round", 0)
    if round_ >= MAX_ROUNDS:  # hard stop, decided in code: no model call
        return {"sub_questions": []}
    findings = state.get("findings", [])
    searched = list(dict.fromkeys([f.sub_question for f in findings] + state.get("sub_questions", [])))
    result = reflect(state["question"], searched, findings)
    if result.done or not result.gaps:
        return {"sub_questions": []}
    return {"sub_questions": result.gaps[:MAX_GAPS], "round": round_ + 1}
