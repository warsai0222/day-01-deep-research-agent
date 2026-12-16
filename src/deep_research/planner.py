"""Step 4: split the question into 3-5 sub-questions, one of which hunts counter-evidence."""
from pydantic import BaseModel, Field

from deep_research.llm import fast_llm, today_line
from deep_research.state import State

PROMPT = """You plan web research. {today}
Split the research question into 3 to 5 sub-questions.
Rules:
- Each sub-question must be searchable on its own, without seeing the others or the original question.
- No overlap between sub-questions.
- Exactly one sub-question must look for criticism, failures, limitations or counter-evidence.
- Do not limit a search to a single year unless the question asks for that year; say "recent" instead."""


class Plan(BaseModel):
    sub_questions: list[str] = Field(min_length=3, max_length=5, description="3-5 independent search questions")


def make_plan(question: str, llm=None) -> Plan:
    llm = llm or fast_llm()
    return llm.with_structured_output(Plan).invoke(
        [("system", PROMPT.format(today=today_line())), ("human", question)]
    )


def planner(state: State) -> dict:
    return {"sub_questions": make_plan(state["question"]).sub_questions, "round": 0}
