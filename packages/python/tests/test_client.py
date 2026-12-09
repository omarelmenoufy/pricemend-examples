from __future__ import annotations

import json
import urllib.request
from pricemend import Pricemend


class _FakeResp:
    def __init__(self, payload: dict) -> None:
        self._raw = json.dumps(payload).encode()

    def read(self) -> bytes:
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def test_client_paths_and_auth(monkeypatch):
    seen = []

    def fake_urlopen(req, timeout=None):
        seen.append((req.full_url, req.get_header("Authorization")))
        return _FakeResp({"ok": True})

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    pm = Pricemend(api_key="pm_live_test", base_url="https://example.test")
    pm.eligibility("best_buy", "2026-12-01", item_category="Cameras", condition="opened")
    assert seen[0][0].startswith("https://example.test/v1/eligibility?")
    assert "store=best_buy" in seen[0][0]
    assert seen[0][1] == "Bearer pm_live_test"

    pm.retailer_ucp("best_buy")
    assert seen[1][0] == "https://example.test/v1/retailers/best_buy?format=ucp"
