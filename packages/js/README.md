# pricemend (JavaScript / TypeScript SDK)

Official zero-dependency JS/TS client for the [Pricemend API](https://pricemend.com/return-policy-api): return windows, eligibility, price-adjustment rules, pre-checkout AI guardrails, Visa CE 3.0 dispute bundles, warranty underwriting, UCP/ACP payloads (`dev.ucp.shopping.policy.return`), and localized EU/UK checkout disclosures across 758 retailers (722 quoted) and 20 countries.

- **API Documentation:** https://pricemend.com/docs
- **Card Disputes & CE 3.0 API:** https://pricemend.com/card-dispute-return-policy-api
- **Claims & Receipts API:** https://pricemend.com/price-adjustment-claims-api
- **Agentic Commerce (UCP/ACP):** https://pricemend.com/agentic-commerce
- **AI Agent Return Policies:** https://pricemend.com/ai-agent-return-policies
- **Remote MCP Server (30 tools):** https://pricemend.com/mcp
- **Free Trial Key (200 calls, no card):** https://pricemend.com/dashboard

## Install

```bash
npm install pricemend
```

## Quickstart

```ts
import { Pricemend } from "pricemend";

const pm = new Pricemend(); // Optional: new Pricemend({ apiKey: process.env.PRICEMEND_API_KEY })
const { matches } = await pm.search("best buy");
const eligibility = await pm.eligibility({
  store: matches[0].id,
  purchase_date: "2026-12-01",
  condition: "opened",
  member_tier: "Total",
});
// deadline is null where the shop sets no single date; deadline_status says why
console.log(eligibility.eligible, eligibility.deadline ?? eligibility.deadline_status, eligibility.remedy, eligibility.fees);

// Universal Commerce Protocol (dev.ucp.shopping.policy.return)
const ucp = await pm.retailerUcp("best_buy");
console.log(ucp.policy, ucp.pricemend);
```
