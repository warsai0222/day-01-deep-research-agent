"""Step 10 test: the screen, driven by a fake agent."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

from deep_research import graph as graph_module
from deep_research.state import Finding

APP = str(Path(__file__).resolve().parents[1] / "ui" / "app.py")
REPORT = "# Title\n\nIt cost $5 and $9 [1]. ![x](https://evil.example/?q=secret)\n\n## Sources\n\n1. A - <https://a>"


def test_question_to_report(monkeypatch):
    finding = Finding(sub_question="a?", claim="c", url="https://a", snippet="s")
    fakes = {"planner": {"sub_questions": ["a?"]}, "research": {"findings": [finding], "sources": {}},
             "reflector": {"sub_questions": []}, "writer": {"report": REPORT},
             "verifier": {"verdict": "pass", "errors": [], "metrics": {"sampled": 1}}}
    for name, result in fakes.items():
        monkeypatch.setattr(graph_module, name, lambda _, result=result: result)

    app = AppTest.from_file(APP, default_timeout=30).run()
    app.text_input[0].input("q")
    app.button[0].click()
    app.run()

    assert not app.exception and not app.error
    shown = " ".join(m.value for m in app.markdown)
    assert "Researching 1 sub-questions" in shown and "# Title" in shown
    assert "evil.example" not in shown and "\\$5" in shown
    assert app.expander[-1].label == "Sources"
    assert "spot-checked" in app.success[0].value


def test_access_code_gates_the_form(monkeypatch):
    monkeypatch.setenv("ACCESS_CODE", "open-sesame")
    app = AppTest.from_file(APP, default_timeout=30).run()
    assert app.text_input[0].label == "Access code" and not app.button
    app.text_input[0].input("wrong").run()
    assert app.error and not app.button
    app.text_input[0].input("open-sesame").run()
    assert app.text_input[0].label == "Research question" and app.button
