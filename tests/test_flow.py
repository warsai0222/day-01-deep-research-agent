from deep_research.flow import Flow, esc
from deep_research.state import Finding


def found(question: str, n: int = 2) -> dict:
    return {"findings": [Finding(sub_question=question, claim="c", url=f"https://x/{i}", snippet="s") for i in range(n)]}


def test_one_pass_with_no_repair():
    flow = Flow("What?")
    assert flow.status["planner"] == "active"
    flow.apply("planner", {"sub_questions": ["a?", "b?"]})
    assert flow.status["research"] == "active" and [c["q"] for c in flow.rounds[0]] == ["a?", "b?"]
    flow.apply("research", found("b?"))
    assert flow.rounds[0][1]["status"] == "done" and flow.status["research"] == "active"
    flow.apply("research", {"findings": []})                       # a branch that kept nothing
    assert flow.status["research"] == "done" and flow.status["reflect"] == "active"
    flow.apply("reflect", {"sub_questions": []})
    flow.apply("write", {"report": "One two three four five six words here. [1]"})
    flow.apply("trim", {"trimmed": 0})
    flow.apply("verify", {"verdict": "pass", "errors": [], "metrics": {"sampled": 5}})
    flow.finish()
    assert flow.status["repair"] == flow.status["recheck"] == "skipped"
    assert "5 sentences spot-checked" in flow.detail["verify"] and "Finished in" in flow.html()


def test_second_round_and_repair_path():
    flow = Flow("q")
    flow.apply("planner", {"sub_questions": ["a?"]})
    flow.apply("research", found("a?"))
    flow.apply("reflect", {"sub_questions": ["gap?"]})
    assert len(flow.rounds) == 2 and flow.status["research"] == "active" and flow.status["reflect"] == "done"
    flow.apply("research", found("gap?"))
    assert flow.detail["research"] == "2 rounds done, 4 claims kept in total"
    flow.apply("reflect", {"sub_questions": []})
    flow.apply("write", {"report": "word " * 10})
    flow.apply("trim", {"trimmed": 3})
    assert "cut 3 sentences" in flow.detail["trim"]
    flow.apply("verify", {"verdict": "fail", "errors": ["x", "y"], "metrics": {}})
    assert flow.status["repair"] == "active"
    flow.apply("repair", {"repaired": ["s"], "repairs": 1})
    assert flow.status["recheck"] == "active"
    flow.apply("verify", {"verdict": "fail", "errors": ["x"], "metrics": {}})
    assert flow.status["recheck"] == "warn" and "remain" in flow.detail["recheck"]


def test_html_is_escaped_and_has_no_blank_lines():
    flow = Flow("<script>alert(1)</script> costs $5")
    page = flow.html()
    assert "<script>" not in page and "&lt;script&gt;" in page and "&#36;5" in page
    assert "\n\n" not in page and "\n" not in page
    assert esc("$") == "&#36;"
