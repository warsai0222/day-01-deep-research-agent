"""Step 8 tests: broken citations are caught, and a failing report is rewritten once only."""
from deep_research import graph as graph_module
from deep_research import verifier as verifier_module
from deep_research import writer as writer_module
from deep_research.state import Finding
from deep_research.verifier import Judgement, check_citations, verify

FINDINGS = [Finding(sub_question="q", claim="c", url="https://a", snippet="Attackers hide text in pages.")]
GOOD = "# T\n\nAttackers can hide text inside web pages [1].\n\n## What we don\u2019t know\n\nHow often this happens in real systems today.\n\n## Sources\n\n1. A"


class FakeJudge:
    def __init__(self, supported=True):
        self.supported = supported

    def with_structured_output(self, schema):
        return self

    def batch(self, prompts):
        self.prompts = prompts
        return [Judgement(supported=self.supported, reason="r") for _ in prompts]


def test_good_report_passes():
    errors, metrics = verify(GOOD, FINDINGS, llm=FakeJudge())
    assert errors == []
    assert metrics == {"citation_coverage": 1.0, "support_rate": 1.0, "sampled": 1}


def test_deliberately_broken_citation_is_caught():
    errors, _ = verify(GOOD.replace("[1]", "[9]"), FINDINGS, llm=FakeJudge())
    assert "Citation [9] is not in the source list." in errors


def test_uncited_paragraph_and_malformed_citation_are_caught():
    body = "## Summary\n\nAttackers can hide text inside web pages.\n\n- Agents then follow the hidden text [1, 2]."
    errors = check_citations(body, {1, 2})
    assert any("no citation" in e for e in errors) and any("[1, 2]" in e for e in errors)


def test_unsupported_sentence_is_reported():
    errors, metrics = verify(GOOD, FINDINGS, llm=FakeJudge(supported=False))
    assert metrics["support_rate"] == 0.0 and "Not supported" in errors[0]


def test_bad_report_is_rewritten_once_then_made_up_numbers_are_removed(monkeypatch):
    drafts = []

    def fake_write(question, findings, titles, llm=None, draft="", errors=None):
        drafts.append(errors)
        return GOOD.replace("[1]", "[1][9]")  # stays broken

    monkeypatch.setattr(graph_module, "planner", lambda state: {"sub_questions": ["a?"]})
    monkeypatch.setattr(graph_module, "research", lambda task: {"findings": FINDINGS, "sources": {}})
    monkeypatch.setattr(graph_module, "reflector", lambda state: {"sub_questions": []})
    monkeypatch.setattr(writer_module, "write_report", fake_write)
    monkeypatch.setattr(verifier_module, "fast_llm", lambda: FakeJudge())

    out = graph_module.build_graph().invoke({"question": "q"}, {"recursion_limit": 15})
    assert len(drafts) == 2 and drafts[0] is None and "[9]" in drafts[1][0]
    body = out["report"].partition("> **Verification")[0]
    assert "[9]" not in body and "[1]" in body and out["verdict"] == "fail"
