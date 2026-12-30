"""OpenAI / Anthropic function-calling tool definitions & dispatcher for Pricemend."""
from __future__ import annotations

import json
from typing import Any
from pricemend_client import PricemendClient

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_retailers",
            "description": "Resolve a human retailer name (e.g. 'best buy', 'old navy') to a Pricemend store id.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "country": {"type": "string", "description": "Optional ISO-2 country code, e.g. US, GB, AE"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_return_eligibility",
            "description": (
                "Check return deadline, eligibility, fees, price-adjustment rules, and statutory rights. "
                "deadline is null where the shop has no single date: read deadline_status and "
                "category_deadlines, and never tell a shopper that null means expired."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "store": {"type": "string", "description": "Pricemend retailer id"},
                    "purchase_date": {"type": "string", "description": "YYYY-MM-DD"},
                    "item_category": {"type": "string"},
                    "condition": {"type": "string", "enum": ["unopened", "opened", "used"]},
                    "member_tier": {"type": "string"},
                    "channel": {"type": "string", "enum": ["online", "in_store"]},
                },
                "required": ["store", "purchase_date"],
            },
        },
    },
]


def dispatch(tool_name: str, args: dict[str, Any]) -> dict[str, Any]:
    pm = PricemendClient()
    if tool_name == "search_retailers":
        return pm.search_retailers(**args)
    if tool_name == "check_return_eligibility":
        return pm.eligibility(**args)
    raise ValueError(f"Unknown tool: {tool_name}")


if __name__ == "__main__":
    print(json.dumps(dispatch("search_retailers", {"query": "target"}), indent=2))
