# pricemend (JavaScript / TypeScript SDK)

Official zero-dependency JS/TS client for the [Pricemend Return Policies API](https://pricemend.com/return-policy-api) — return windows, eligibility, price-adjustment rules, UCP payloads (`dev.ucp.shopping.policy.return`), and statutory consumer rights across 20 countries.

- **API Documentation:** https://pricemend.com/docs
- **Agentic Commerce (UCP):** https://pricemend.com/agentic-commerce
- **AI Agent Return Policies:** https://pricemend.com/ai-agent-return-policies
- **Remote MCP Server:** https://pricemend.com/mcp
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
console.log(eligibility.eligible, eligibility.deadline, eligibility.remedy, eligibility.fees);

// Universal Commerce Protocol (dev.ucp.shopping.policy.return)
const ucp = await pm.retailerUcp("best_buy");
console.log(ucp.policy, ucp.pricemend);
```
