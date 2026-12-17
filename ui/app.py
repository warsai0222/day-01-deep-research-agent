"""Step 10: the screen. Run from the project folder: uv run streamlit run ui/app.py

Settings (environment variables, or Streamlit secrets when hosted):
  PUBLIC_DEMO=1      anyone may run it, with limits: MAX_RUNS_PER_SESSION (default 1), MAX_RUNS_PER_DAY (default 10)
  ACCESS_CODE=...    with PUBLIC_DEMO: entering the code lifts the limits. Without it: the page needs the code.
Neither set (local use): no gate and no limits.
"""
import json
import os
import re
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from deep_research.cost import cost_line, new_tracker  # noqa: E402
from deep_research.flow import Flow  # noqa: E402
from deep_research.guard import DailyBudget, code_ok  # noqa: E402
from deep_research.run import build_graph, new_checkpointer, new_thread_id, run_config, stream_updates  # noqa: E402

EXAMPLES = ROOT / "evals" / "runs" / "ours"


def safe_markdown(text: str) -> str:
    """The report is built from web pages: never load remote images, and keep $ from turning into maths."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    return text.replace("$", "\\$")


@st.cache_resource
def budget() -> DailyBudget:
    return DailyBudget(int(os.environ.get("MAX_RUNS_PER_DAY", "10")))


@st.cache_data
def load_examples() -> list[dict]:
    """The saved reports from the 15-question evaluation: free to show, no model is called."""
    runs = [json.loads(p.read_text()) for p in sorted(EXAMPLES.glob("q*.json"))]
    return [r for r in runs if r.get("report")]


def show_report(report: str, verdict: str | None, metrics: dict, caption: str) -> None:
    body, _, sources = report.partition("\n## Sources")
    if verdict == "pass" and metrics.get("sampled"):
        st.success(f"Verification passed. {metrics['sampled']} cited sentences were spot-checked.")
    elif verdict == "fail":
        st.warning("Verification still found problems. They are listed at the end of the report.")
    st.caption(safe_markdown(caption))
    st.markdown(safe_markdown(body))
    if sources:
        with st.expander("Sources"):
            st.markdown(safe_markdown(sources))


st.set_page_config(page_title="Deep Research Agent")
st.title("Deep Research Agent")
st.caption("Cites only pages it fetched. A second model spot-checks a sample of the citations.")

public = os.environ.get("PUBLIC_DEMO") == "1"
access_code = os.environ.get("ACCESS_CODE", "")
if access_code and not public and not st.session_state.get("unlocked"):  # private mode: the page needs the code
    entered = st.text_input("Access code", type="password")
    if entered and code_ok(entered, access_code):
        st.session_state.unlocked = True
        st.rerun()
    if entered:
        st.error("Wrong access code.")
    st.stop()

run_tab, examples_tab = st.tabs(["Run a question", "Example reports"])

with run_tab:
    limited = (public or bool(access_code)) and not st.session_state.get("unlocked")
    with st.form("ask"):
        question = st.text_input("Research question", max_chars=500)
        asked = st.form_submit_button("Research")
    if public and access_code and not st.session_state.get("unlocked"):
        with st.expander("Have an access code?"):
            entered = st.text_input("Access code", type="password", key="unlock_code")
            if entered and code_ok(entered, access_code):
                st.session_state.unlocked = True
                st.rerun()
            if entered:
                st.error("Wrong access code.")

    blocked = None
    if asked and question.strip() and limited:
        if st.session_state.get("runs", 0) >= int(os.environ.get("MAX_RUNS_PER_SESSION", "1")):
            blocked = "You have used your run for this visit. The Example reports tab shows 15 saved ones."
        elif not budget().take():
            blocked = "This demo's runs for today are used up. The Example reports tab shows 15 saved ones."
        else:
            st.session_state.runs = st.session_state.get("runs", 0) + 1
    if blocked:
        st.warning(blocked)
    elif asked and question.strip():
        st.session_state.pop("result", None)
        st.session_state.pop("flow_html", None)
        tracker, flow = new_tracker(), Flow(question.strip())
        graph, thread_id = build_graph(new_checkpointer()), new_thread_id()
        live = st.empty()
        live.markdown(flow.html(), unsafe_allow_html=True)
        try:
            for node, update in stream_updates(graph, question.strip(), thread_id, tracker):
                flow.apply(node, update)
                live.markdown(flow.html(), unsafe_allow_html=True)
            flow.finish()
            # Kept in the session: clicking Download reruns the script.
            st.session_state.result = graph.get_state(run_config(thread_id)).values
            st.session_state.cost = cost_line(tracker.usage_metadata, st.session_state.result.get("searches", 0))
            st.session_state.flow_html = flow.html()
            live.empty()
        except Exception as e:
            st.error(f"The run failed: {type(e).__name__}: {str(e)[:300]}")

    if result := st.session_state.get("result"):
        if flow_html := st.session_state.get("flow_html"):
            with st.expander("The path the agent took"):
                st.markdown(flow_html, unsafe_allow_html=True)
        show_report(result["report"], result.get("verdict"), result.get("metrics") or {}, st.session_state.cost)
        st.download_button("Download .md", result["report"], file_name="research-report.md", mime="text/markdown")

with examples_tab:
    examples = load_examples()
    if examples:
        st.caption("Saved runs from the 15-question evaluation, so you can see the output without waiting.")
        chosen = st.selectbox("Question", examples, format_func=lambda r: f"{r['id']}: {r['query']}")
        caption = (f"Saved run: {chosen['seconds']} s, ${chosen['llm_cost_usd']:.4f} model cost, "
                   f"{chosen['searches']} searches")
        show_report(chosen["report"], chosen.get("verdict"), chosen.get("metrics") or {}, caption)
