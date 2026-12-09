# pricemend (Python SDK)

Python client for the [Pricemend Return Policies API](https://pricemend.com/return-policy-api) — return windows, eligibility, price-adjustment rules, UCP payloads (`dev.ucp.shopping.policy.return`), and statutory consumer rights across 20 countries.

- **API Documentation:** https://pricemend.com/docs
- **AI Agent Guide:** https://pricemend.com/ai-agent-return-policies
- **Agentic Commerce (UCP):** https://pricemend.com/agentic-commerce
- **Remote MCP Server:** https://pricemend.com/mcp
- **Free Trial Key (200 calls, no card):** https://pricemend.com/dashboard

## Install

```bash
pip install pricemend
```

## Quickstart

```python
from pricemend import Pricemend

pm = Pricemend()  # Optional: Pricemend(api_key="pm_live_...")
hit = pm.search("best buy")["matches"][0]
res = pm.eligibility(hit["id"], "2026-12-01", condition="opened", member_tier="Total")
print(res["eligible"], res["deadline"], res["remedy"], res["fees"])

# Universal Commerce Protocol (dev.ucp.shopping.policy.return)
ucp = pm.retailer_ucp("best_buy")
print(ucp["policy"], ucp["pricemend"])
```
