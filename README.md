# Pricemend: Import Duty & HTS, Product Recall, Return Policy & Chargeback API (REST + MCP)

Python, TypeScript, MCP and UCP examples for [Pricemend](https://pricemend.com/). One API key calculates **official-schedule import duties for the US, the UK, and all 27 EU countries** (with Section 301/232, MPF/HMF, trade preferences, and import VAT), checks products for **CPSC, FDA, and NHTSA recalls** by UPC, model number, listing title, or receipt line, and answers return eligibility and chargeback decisions across **758 retailers on file (722 primary-source quoted) in 20 countries**.

**Who it is for:** importers and customs/logistics platforms · resellers, liquidators and marketplaces · card issuers, BNPL and dispute ops · AI shopping and support agents (MCP, UCP/ACP) · cashback and receipt apps · warranty insurtechs · cross-border commerce.

- **Tariffs, import duty & HTS API:** https://pricemend.com/hts-code-api · lookup: https://pricemend.com/hts-code-lookup · calculator: https://pricemend.com/tariff-calculator (plus `/uk-import-duty-calculator`, `/eu-import-duty-calculator`)
- **Product recall API:** https://pricemend.com/product-recall-api · free search: https://pricemend.com/recalls
- **Recall checks for resellers:** https://pricemend.com/recall-check-for-resellers
- **CPSC / FDA / NHTSA recall APIs:** https://pricemend.com/cpsc-recall-api · https://pricemend.com/fda-recall-api · https://pricemend.com/nhtsa-recall-api
- **Recall APIs compared (2026):** https://pricemend.com/recall-api-comparison
- **Chargeback decision API (Visa CE 3.0):** https://pricemend.com/chargeback-decision-api · https://pricemend.com/card-dispute-return-policy-api
- **Warranty claims API:** https://pricemend.com/warranty-claims-api
- **EU withdrawal notice API:** https://pricemend.com/eu-withdrawal-notice-api
- **AI agent return policies & agentic commerce:** https://pricemend.com/ai-agent-return-policies · https://pricemend.com/agentic-commerce
- **Return policy API & dataset:** https://pricemend.com/return-policy-api · https://pricemend.com/return-policy-dataset
- **API docs:** https://pricemend.com/docs · **OpenAPI 3.1:** https://pricemend.com/openapi.json · **llms.txt:** https://pricemend.com/llms.txt
- **Remote MCP server:** `https://pricemend.com/mcp` (30 read-only tools including `import_duty`, `import_check`, `lookup_hts_code`, `search_hts_codes`, `check_recall`, `decide_dispute`, `checkout_guardrail`, `store_policy`, `return_deadline`)
- **Pricing:** free 14-day trial (200 calls, 10 receipt scans, no card), then Starter $15/month (10,000 calls, 2,000/day) through Claims $252/month (1,000,000 calls + email claim filing); 20% off the first 3 months on monthly plans, or 2 months free yearly: https://pricemend.com/pricing

## Try it now (no key, no signup)

```bash
# US, UK, or 27 EU import duty (works without a key)
curl -X POST https://pricemend.com/v1/tariff/duty \
  -H "Content-Type: application/json" \
  -d '{"hts_code":"6109.10.00.04","origin":"CN","value":1000}'

# Is this product recalled?
curl -X POST https://pricemend.com/v1/recalls/check \
  -H "Content-Type: application/json" \
  -d '{"title":"Graco Extend2Fit convertible car seat"}'

# When can it still go back to the store?
curl "https://pricemend.com/v1/deadline?store=target&purchased=2026-12-01"
# deadline is null at shops with no single date; deadline_status and category_deadlines say what to show
```

`POST /v1/tariff/duty` returns official schedule rates, Section 301/232 tariffs, MPF/HMF, trade preferences, and UK/EU import VAT. `POST /v1/recalls/check` returns `recalled`, graded `best_match` (`exact`, `strong`, or `possible`), resale verdict (`do_not_sell`, `verify`, `no_recall_found`), and remedy. A few calls a day work without a key; a free 14-day trial key at https://pricemend.com/dashboard opens all 758 stores and batches of 100.

## Core Workflows

- **Importers, Customs & Cross-Border Checkout:** `POST /v1/tariff/duty` (US Section 301/232, MPF/HMF; UK and all 27 EU countries with preferences and import VAT), `POST /v1/import/check` (duty + recall check), `POST /v1/tariff/invoice` (up to 100 lines), `GET /v1/hts/{code}`, `GET /v1/hts/search`, `POST /v1/tariff/compare`.
- **Resellers, Marketplaces & Liquidators:** `POST /v1/recalls/check` and `/v1/recalls/check/batch` (100 items: UPC, model, title or receipt line against CPSC, FDA food/drug/device and NHTSA recalls), `GET /v1/recalls/latest`.
- **Card Issuers, BNPL & Dispute Ops:** `POST /v1/disputes/assess-and-build`, `POST /v1/transactions/resolve` (statement descriptors + MCC defaults + on-demand fallback), `POST /v1/disputes/assess`, `POST /v1/disputes/evidence-bundle` and `.pdf` (Visa CE 3.0, Mastercard FPT, Amex, Discover), `POST /v1/disputes/pre-dispute-response` (Verifi OI/RDR, Ethoca, Stripe, Adyen).
- **AI Shopping Agents & Agentic Commerce:** `POST /v1/checkout/guardrail` (pre-buy SKU/cart `safe_to_buy` vs `high_return_risk`), `POST /v1/ucp/actions` (standardized UCP/ACP post-purchase actions), `GET /v1/retailers/{id}?format=ucp`, and 30 MCP tools.
- **Cashback, Deal & Receipt Apps:** `POST /v1/receipts/parse` & `/v1/receipts/batch-parse` (deterministic raw Gmail/Outlook HTML parsing), `POST /v1/claims/prepare`, `POST /v1/claims` & `/{id}/file` (email filing or portal handoff).
- **Extended Warranty & Insurtechs:** `POST /v1/underwriting/quote` & `/batch-quote` (merchant + statutory defect overlap in 20 countries), `POST /v1/underwriting/route-claim` (automatic merchant deflection).
- **Cross-Border Disclosures & Landed Return Cost:** `GET /widget/disclosure.js` (`<script src="https://pricemend.com/widget/disclosure.js" data-country="FR">`), `GET/POST /v1/disclosures/checkout` (prevents 12-month EU/UK extensions), `POST /v1/cross-border/landed-return-cost`.

## Publisher

Built and maintained by [Omar ElMenoufy](https://www.linkedin.com/in/omar-elmenoufy-09335614a/), previously Product Operations for iPhone and AirTag at Apple and a Solutions Engineer at Okta. The MCP server is listed in the official MCP registry as `io.github.omarelmenoufy/pricemend` and on Glama. Questions and missing retailers: api@pricemend.com.

## SDK Packages (`packages/python` & `packages/js`)

- **Python SDK (`packages/python`):** zero-dependency `Pricemend` client covering `/v1/search`, `/v1/deadline`, `/v1/eligibility`, `/v1/retailers`, `/v1/retailers/{id}?format=ucp`, `/v1/price-adjustment`, `/v1/countries`, `/v1/changelog`, and `/v1/dataset`.
  - Install from source right now: `pip install "git+https://github.com/omarelmenoufy/pricemend-examples.git#subdirectory=packages/python"` (or `pip install pricemend` from `packages/python` once published to PyPI).
- **JavaScript / TypeScript SDK (`packages/js`):** zero-dependency ESM + `.d.ts` `Pricemend` client for Node 18+, edge runtimes, and browsers (`npm install pricemend` once published to npm).

## Quickstart

### 1. Remote MCP Server (Claude, Cursor, ChatGPT, OpenAI Agents SDK)

```json
{
  "mcpServers": {
    "pricemend": {
      "url": "https://pricemend.com/mcp"
    }
  }
}
```

Exposes 30 read-only tools:
- **Tariffs, HTS & Recalls:** `lookup_hts_code`, `search_hts_codes`, `import_duty`, `import_check`, `check_recall`
- **Lookups & Price Tracking:** `find_store`, `store_policy`, `return_deadline`, `eligibility`, `price_adjustment_rules`, `statutory_rights`, `check_price`, `price_history`, `coverage`
- **Checkout Guardrails & UCP/ACP:** `checkout_guardrail`, `ucp_actions`, `merchant_score`, `compare_offers`
- **Receipts & Recovery:** `parse_receipt`, `prepare_claim`, `start_return`, `draft_statutory_notice`
- **Disputes, Underwriting & Cross-Border:** `decide_dispute`, `match_transactions`, `assess_dispute`, `evidence_bundle`, `underwriting_quote`, `route_claim`, `checkout_disclosure`, `landed_return_cost`

### 2. Python (`python/pricemend_client.py`)

```bash
python3 python/pricemend_client.py
```

### 3. OpenAI / Anthropic Function-Calling Agent (`python/openai_agent_example.py`)

Includes ready-to-paste JSON tool schemas for `search_retailers`, `check_return_eligibility`, `get_price_adjustment_rules`, and `get_statutory_rights`.

### 4. TypeScript / Node (`typescript/pricemend.ts`)

Zero-dependency `fetch` client for `GET /v1/search`, `GET /v1/deadline`, `GET /v1/eligibility`, `GET /v1/price-adjustment`, and `GET /v1/retailers/{id}?format=ucp`.

### 5. UCP (`dev.ucp.shopping.policy.return`) (`ucp/fetch_ucp_policy.py`)

Fetches any covered retailer formatted as the Universal Commerce Protocol return extension alongside Pricemend's `confidence`, `read_on`, and `anchor` provenance.

### 6. Postman Collection (`postman/Pricemend_Policy_API.postman_collection.json`)

Import [Pricemend_Policy_API.postman_collection.json](./postman/Pricemend_Policy_API.postman_collection.json) directly into Postman (covers all `/v1` endpoints including `/v1/eligibility`, `/v1/deadline`, `/v1/purchases/evaluate`, `/v1/price-check`, `/v1/policy-benchmark`, `/v1/policy-generator`, `/v1/price-adjustment`, `/v1/countries`, `/v1/retailers/{id}?format=ucp`, and `/v1/webhooks`).
