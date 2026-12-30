# pricemend (Python SDK)

Python client for the [Pricemend API](https://pricemend.com/return-policy-api): return windows, eligibility, price-adjustment rules, pre-checkout AI guardrails, Visa CE 3.0 dispute bundles, warranty underwriting, UCP/ACP payloads (`dev.ucp.shopping.policy.return`), and localized EU/UK checkout disclosures across 758 retailers (722 quoted) and 20 countries.

- **API Documentation:** https://pricemend.com/docs
- **Card Disputes & CE 3.0 API:** https://pricemend.com/card-dispute-return-policy-api
- **Claims & Receipts API:** https://pricemend.com/price-adjustment-claims-api
- **AI Agent Guide:** https://pricemend.com/ai-agent-return-policies
- **Agentic Commerce (UCP/ACP):** https://pricemend.com/agentic-commerce
- **Remote MCP Server (30 tools):** https://pricemend.com/mcp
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
# deadline is None where the shop sets no single date; deadline_status says why
print(res["eligible"], res["deadline"] or res["deadline_status"], res["remedy"], res["fees"])

# Universal Commerce Protocol (dev.ucp.shopping.policy.return)
ucp = pm.retailer_ucp("best_buy")
print(ucp["policy"], ucp["pricemend"])
```
