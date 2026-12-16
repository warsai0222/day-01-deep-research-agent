"""Cost per run: tokens per model (collected by a callback) times list price, plus search calls."""
from langchain_core.callbacks import UsageMetadataCallbackHandler

# USD per million tokens (input, output). Anthropic list prices as cached 2026-11-03; re-check before quoting.
# Haiku 5.5's rate is for prompts up to 100K tokens. Thinking tokens are counted as output.
PRICES = {"claude-sonnet-5-5": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50)}


def new_tracker() -> UsageMetadataCallbackHandler:
    return UsageMetadataCallbackHandler()


def llm_cost(usage_by_model: dict) -> float:
    total = 0.0
    for model, usage in usage_by_model.items():
        price = next((p for name, p in PRICES.items() if model.startswith(name)), None)
        if price is None:  # better to fail than to report a cost that silently leaves a model out
            raise KeyError(f"no price for model {model!r}; add it to PRICES")
        total += (usage["input_tokens"] * price[0] + usage["output_tokens"] * price[1]) / 1_000_000
    return total


def cost_line(usage_by_model: dict, searches: int) -> str:
    tokens = ", ".join(f"{m}: {u['input_tokens']} in / {u['output_tokens']} out"
                       for m, u in sorted(usage_by_model.items()))
    return f"LLM cost ${llm_cost(usage_by_model):.4f} ({tokens or 'no model calls'}); Tavily searches: {searches}"
