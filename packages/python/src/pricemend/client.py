"""Zero-dependency client for the Pricemend Return Policies API (https://pricemend.com/docs)."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Optional


class PricemendError(RuntimeError):
    """Raised when the Pricemend API returns an HTTP error status."""

    def __init__(self, status: int, detail: str) -> None:
        super().__init__(f"Pricemend HTTP {status}: {detail}")
        self.status = status
        self.detail = detail


class Pricemend:
    """Client for https://pricemend.com/v1 endpoints."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = "https://pricemend.com",
        timeout: float = 15.0,
    ) -> None:
        self.api_key = api_key or os.getenv("PRICEMEND_API_KEY")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method: str, path: str, params: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        clean = {k: v for k, v in (params or {}).items() if v is not None}
        qs = f"?{urllib.parse.urlencode(clean)}" if clean else ""
        headers = {"Accept": "application/json", "User-Agent": "pricemend-python/0.1.0"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        req = urllib.request.Request(f"{self.base_url}{path}{qs}", headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")
            try:
                detail = json.loads(body).get("detail", body)
            except Exception:
                detail = body
            raise PricemendError(exc.code, str(detail)) from exc

    def search(self, query: str, country: Optional[str] = None) -> dict[str, Any]:
        return self._request("GET", "/v1/search", {"q": query, "country": country})

    def retailer(
        self,
        store_id: str,
        *,
        category: Optional[str] = None,
        categories: bool = False,
        format: Optional[str] = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {"category": category, "format": format}
        if categories:
            params["categories"] = "true"
        return self._request("GET", f"/v1/retailers/{urllib.parse.quote(store_id)}", params)

    def retailer_ucp(self, store_id: str, *, category: Optional[str] = None) -> dict[str, Any]:
        return self.retailer(store_id, category=category, format="ucp")

    def retailers(
        self,
        *,
        country: Optional[str] = None,
        remedy: Optional[str] = None,
        confidence: Optional[str] = None,
        price_checkable: Optional[bool] = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {"country": country, "remedy": remedy, "confidence": confidence}
        if price_checkable is not None:
            params["price_checkable"] = "true" if price_checkable else "false"
        return self._request("GET", "/v1/retailers", params)

    def deadline(
        self,
        store: str,
        purchased: str,
        *,
        channel: str = "online",
        member: bool = False,
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/v1/deadline",
            {"store": store, "purchased": purchased, "channel": channel, "member": "true" if member else "false"},
        )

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
        return self._request(
            "GET",
            "/v1/eligibility",
            {
                "store": store,
                "purchase_date": purchase_date,
                "item_category": item_category,
                "condition": condition,
                "member_tier": member_tier,
                "channel": channel,
            },
        )

    def price_adjustment(self, *, store: Optional[str] = None, country: Optional[str] = None) -> dict[str, Any]:
        return self._request("GET", "/v1/price-adjustment", {"store": store, "country": country})

    def countries(self) -> dict[str, Any]:
        return self._request("GET", "/v1/countries")

    def examples(self) -> dict[str, Any]:
        return self._request("GET", "/v1/examples")

    def coverage(self) -> dict[str, Any]:
        return self._request("GET", "/v1/coverage")

    def changelog(self, limit: int = 50) -> dict[str, Any]:
        return self._request("GET", "/v1/changelog", {"limit": limit})

    def dataset(self, country: Optional[str] = None) -> dict[str, Any]:
        return self._request("GET", "/v1/dataset", {"country": country})
