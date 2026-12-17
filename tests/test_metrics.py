import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))

from make_rating_pack import blind  # noqa: E402
from metrics import body_of, measure, split  # noqa: E402


def test_body_stops_at_any_sources_heading():
    for heading in ("## Sources", "### Sources:", "**Sources**", "**Sources:**", "Sources", "## 3. References"):
        assert body_of(f"Text here.\n\n{heading}\n\n1. https://a.test") .strip() == "Text here."
    assert "bias" in body_of("## Sources of bias\n\nbias")


def test_table_rows_are_separate_sentences():
    table = "| Model type | Accuracy measured in studies |\n|---|---|\n| Gradient boosting | higher than the scorecard baseline |"
    assert len(split(table)) == 2


def test_measure_counts_citations_and_unretrieved_urls():
    run = {"report": "Body text [1] [9].\n\n## Sources\n\n1. https://a.test/x\n2. https://made.up",
           "findings": [{"url": "https://a.test/x"}], "seconds": 1.0, "llm_cost_usd": 0.0, "searches": 1}
    detail = {"sentences": [{"text": "A cited fact [1].", "factual": True},
                            {"text": "An uncited fact.", "factual": True},
                            {"text": "An opinion.", "factual": False}], "judged": []}
    m = measure(run, detail)
    assert (m["factual"], m["cited"], m["invalid_markers"], m["markers"]) == (2, 1, 1, 2)
    assert (m["sources"], m["unretrieved_urls"]) == (1, 1)


def test_blind_removes_what_identifies_the_agent():
    text = blind("## Summary\n\nFact [1] [2], see [this](https://a.test).\n\n## Sources\n\n1. https://a.test")
    assert text == "#### Summary\n\nFact, see this."
