"""Minimal zero-dependency Python client for the Pricemend Return Policies API."""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any, Optional


class PricemendClient:
    def __init__(self, api_key: Optional[str] = None, base_url: str = "https://pricemend.com") -> None:
        self.api_key = api_key or os.getenv("PRICEMEND_API_KEY")
        self.base_url = base_url.rstrip("/")

    def _get(self, path: str, params: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        clean = {k: v for k, v in (params or {}).items() if v is not None}
        qs = f"?{urllib.parse.urlencode(clean)}" if clean else ""
        headers = {"Accept": "application/json", "User-Agent": "pricemend-examples/1.0"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        req = urllib.request.Request(f"{self.base_url}{path}{qs}", headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def search_retailers(self, query: str, country: Optional[str] = None) -> dict[str, Any]:
        return self._get("/v1/search", {"q": query, "country": country})

    def return_deadline(self, store: str, purchased: str, channel: str = "online", member: bool = False) -> dict[str, Any]:
        return self._get("/v1/deadline", {
            "store": store,
            "purchased": purchased,
            "channel": channel,
            "member": "true" if member else "false",
        })

    def eligibility(
        self,
        store: str,
        purchase_date: str,
        *,
        item_category: Optional[str] = None,
        condition: Optional[str] = None,
        member_tier: Optional[str] = None,
        channel: str = "online",
    ) -> dict[str, Any]:
        return self._get("/v1/eligibility", {
            "store": store,
            "purchase_date": purchase_date,
            "item_category": item_category,
            "condition": condition,
            "member_tier": member_tier,
            "channel": channel,
        })

    def retailer_ucp(self, store: str) -> dict[str, Any]:
        return self._get(f"/v1/retailers/{urllib.parse.quote(store)}", {"format": "ucp"})

    def price_adjustment(self, store: Optional[str] = None, country: Optional[str] = None) -> dict[str, Any]:
        return self._get("/v1/price-adjustment", {"store": store, "country": country})

    def countries(self) -> dict[str, Any]:
        return self._get("/v1/countries")


if __name__ == "__main__":
    pm = PricemendClient()
    hit = pm.search_retailers("best buy")["matches"][0]
    res = pm.eligibility(hit["id"], "2026-12-01", condition="opened", member_tier="Total")
    print(json.dumps({
        "store": res["store"],
        "eligible": res["eligible"],
        # deadline is null where the shop sets no single date; deadline_status says why.
        "deadline": res["deadline"],
        "deadline_status": res.get("deadline_status"),
        "category_deadlines": res.get("category_deadlines"),
        "remedy": res["remedy"],
        "fees": res["fees"],
        "confidence": res["source"]["confidence"],
    }, indent=2))
