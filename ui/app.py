"""Step 10: the screen. Run from the project folder: uv run streamlit run ui/app.py"""
import os
import re
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deep_research.cost import cost_line, new_tracker  # noqa: E402
from deep_research.guard import DailyBudget, code_ok  # noqa: E402
from deep_research.run import build_graph, new_checkpointer, new_thread_id, run_config, stream_research  # noqa: E402


def safe_markdown(text: str) -> str:
    """The report is built from web pages: never load remote images, and keep $ from turning into maths."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    return text.replace("$", "\\$")


@st.cache_resource
def budget() -> DailyBudget:
    return DailyBudget(int(os.environ.get("MAX_RUNS_PER_DAY", "30")))


st.set_page_config(page_title="Deep Research Agent")
st.title("Deep Research Agent")
st.caption("Cites only pages it fetched. A second model spot-checks a sample of the citations.")

# Hosted mode: setting ACCESS_CODE turns on the code box and the run limits. Locally it is off.
access_code = os.environ.get("ACCESS_CODE", "")
if access_code and not st.session_state.get("unlocked"):
    entered = st.text_input("Access code", type="password")
    if entered and code_ok(entered, access_code):
        st.session_state.unlocked = True
        st.rerun()
    if entered:
        st.error("Wrong access code.")
    st.stop()

with st.form("ask"):
    question = st.text_input("Research question", max_chars=500)
    asked = st.form_submit_button("Research")

blocked = None
if asked and question.strip() and access_code:
    if st.session_state.get("runs", 0) >= int(os.environ.get("MAX_RUNS_PER_SESSION", "3")):
        blocked = "Session limit reached. Reload the page later to continue."
    elif not budget().take():
        blocked = "The daily limit of runs for this demo has been reached. Try again tomorrow."
    else:
        st.session_state.runs = st.session_state.get("runs", 0) + 1
if blocked:
    st.warning(blocked)
elif asked and question.strip():
    st.session_state.pop("result", None)
    tracker = new_tracker()
    graph, thread_id = build_graph(new_checkpointer()), new_thread_id()
    try:
        with st.status("Planning…", expanded=True) as status:
            for message in stream_research(graph, question.strip(), thread_id, tracker):
                st.markdown(safe_markdown(message))
                status.update(label=message.split("\n")[0].rstrip(":"))
            status.update(label="Done", state="complete", expanded=False)
        # Kept in the session: clicking Download reruns the script.
        st.session_state.result = graph.get_state(run_config(thread_id)).values
        st.session_state.cost = cost_line(tracker.usage_metadata, st.session_state.result.get("searches", 0))
    except Exception as e:
        st.error(f"The run failed: {type(e).__name__}: {str(e)[:300]}")

if result := st.session_state.get("result"):
    body, _, sources = result["report"].partition("\n## Sources")
    metrics = result.get("metrics") or {}
    if result.get("verdict") == "pass" and metrics.get("sampled"):
        st.success(f"Verification passed. {metrics['sampled']} cited sentences were spot-checked.")
    elif result.get("verdict") == "fail":
        st.warning("Verification still found problems. They are listed at the end of the report.")
    st.caption(safe_markdown(st.session_state.cost))
    st.markdown(safe_markdown(body))
    if sources:
        with st.expander("Sources"):
            st.markdown(safe_markdown(sources))
    st.download_button("Download .md", result["report"], file_name="research-report.md", mime="text/markdown")
