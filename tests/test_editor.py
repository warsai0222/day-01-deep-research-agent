"""Trim and repair change only the sentences they target (fake model, no API calls)."""
from deep_research.editor import Cuts, Fix, Fixes, repair_report, trim_body
from deep_research.state import Finding

FINDINGS = [Finding(sub_question="q", claim="c", url="https://a", snippet="Models can hide bias.")]
REPORT = ("# Title\n\n## Summary\n\nModels can hide bias [1]. They also show age bias in one study [1]. "
          "This worries lenders a lot [1].\n\n## Detail\n\n- **Label.** A made up extra bullet claim [1].\n\n"
          "## Sources\n\n1. A - <https://a>")


class Fake:
    def __init__(self, result):
        self.result = result

    def with_structured_output(self, schema, method=None):
        assert method == "json_schema"  # Sonnet rejects forced tool calls
        return self

    def invoke(self, messages):
        return self.result


def _problem(text):
    return {"text": text, "reason": "Not supported."}


def test_repair_changes_only_the_flagged_sentence_and_its_neighbour():
    fixes = Fixes(fixes=[
        Fix(id=1, replacement="Bias can go unnoticed [1].", next_sentence="That worries lenders a lot [1]."),
        Fix(id=2, replacement="", next_sentence=""),
    ])
    new, changed = repair_report(REPORT, FINDINGS, [_problem("They also show age bias in one study [1]."),
                                                    _problem("A made up extra bullet claim [1].")], llm=Fake(fixes))
    assert "Models can hide bias [1]. Bias can go unnoticed [1]. That worries lenders a lot [1]." in new
    assert "age bias" not in new and "Label" not in new and "## Detail" not in new  # emptied section removed
    assert new.endswith("## Sources\n\n1. A - <https://a>")
    assert changed == ["Bias can go unnoticed [1].", "That worries lenders a lot [1]."]


def test_repair_refuses_a_made_up_citation():
    fixes = Fixes(fixes=[Fix(id=1, replacement="Something else entirely [7].", next_sentence="")])
    new, changed = repair_report(REPORT, FINDINGS, [_problem("They also show age bias in one study [1].")], llm=Fake(fixes))
    assert "age bias" in new and "[7]" not in new and changed == []


def test_trim_cuts_in_the_order_given_until_under_the_limit():
    sentences = [f"Sentence {i} " + "word " * 97 + "end [1]." for i in range(12)]  # 101 words each
    body = "## A\n\n" + " ".join(sentences)
    new, removed = trim_body(body, llm=Fake(Cuts(delete=[2, 3, 4, 5, 6])))
    assert removed == 3 and len(new.split()) <= 950
    assert "Sentence 0 " in new and "Sentence 1 " not in new and "Sentence 4 " in new


def test_short_report_is_not_touched_and_no_model_is_called():
    assert trim_body("A short report [1].", llm=None) == ("A short report [1].", 0)
