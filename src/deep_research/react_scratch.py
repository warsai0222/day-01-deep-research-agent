"""Step 2: a ReAct loop with NO framework. Model <-> tool round-trips, by hand."""
import json
import os
import sys

import anthropic
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()
client = anthropic.Anthropic()
tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
MODEL = os.environ.get("FAST_MODEL", "claude-haiku-5-5")
MAX_STEPS = 6

TOOLS = [{
    "name": "web_search",
    "description": "Search the web for current information. Returns titles, URLs and snippets.",
    "input_schema": {
        "type": "object",
        "properties": {"query": {"type": "string", "description": "Search query"}},
        "required": ["query"],
    },
}]


def web_search(query: str) -> str:
    res = tavily.search(query=query, max_results=5)
    return json.dumps([{"title": r["title"], "url": r["url"], "snippet": r["content"][:400]}
                       for r in res["results"]])


def run(question: str) -> str:
    messages = [{"role": "user", "content": question}]
    for step in range(1, MAX_STEPS + 1):
        resp = client.messages.create(model=MODEL, max_tokens=1500, tools=TOOLS, messages=messages)
        messages.append({"role": "assistant", "content": resp.content})
        calls = [b for b in resp.content if b.type == "tool_use"]
        if not calls:  # final answer
            text = "".join(b.text for b in resp.content if b.type == "text")
            print(f"[step {step}] FINAL ANSWER")
            return text
        results = []
        for c in calls:
            print(f"[step {step}] tool call: {c.name}({c.input})")
            results.append({"type": "tool_result", "tool_use_id": c.id, "content": web_search(**c.input)})
        messages.append({"role": "user", "content": results})
    return "Stopped: hit the step limit."


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "What are the latest developments in agentic AI this month?"
    print(run(q))
