"""Shared model setup for the graph nodes."""
import os
from datetime import date

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()


def fast_llm() -> ChatAnthropic:
    # No temperature: the current Claude models reject it.
    return ChatAnthropic(model=os.environ.get("FAST_MODEL", "claude-haiku-5-5"), max_tokens=4000, max_retries=4)


def today_line() -> str:
    """Computed per call: the model cannot know the date, so searches go stale without it."""
    return f"Today's date is {date.today().isoformat()}."
