"""Step 4 tests with a fake model (no API calls)."""
from datetime import date

import pytest
from pydantic import ValidationError

from deep_research.planner import Plan, make_plan


class FakeLLM:
    def with_structured_output(self, schema):
        self.schema = schema
        return self

    def invoke(self, messages):
        self.messages = messages
        return self.schema(sub_questions=["a?", "b?", "criticism of c?"])


def test_plan_prompt_has_date_and_counter_evidence_rule():
    llm = FakeLLM()
    plan = make_plan("my question", llm=llm)
    system, human = llm.messages
    assert len(plan.sub_questions) == 3
    assert date.today().isoformat() in system[1]
    assert "counter-evidence" in system[1]
    assert human == ("human", "my question")


@pytest.mark.parametrize("n", [2, 6])
def test_plan_rejects_wrong_count(n):
    with pytest.raises(ValidationError):
        Plan(sub_questions=["q?"] * n)
