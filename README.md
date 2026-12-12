# Pricemend: Return Policies API, MCP Server & Agentic Commerce Examples

Lightweight Python, TypeScript, MCP, and UCP (`dev.ucp.shopping.policy.return`) examples for [Pricemend](https://pricemend.com/), the return policies API, comprehensive retailer dataset, and remote MCP server for AI agents, agentic commerce, fintech dispute deflection, and post-purchase apps.

- **API Documentation:** https://pricemend.com/docs
- **Return Policies API:** https://pricemend.com/return-policy-api
- **AI Agent Return Policies Guide:** https://pricemend.com/ai-agent-return-policies
- **Agentic Commerce & UCP Guide:** https://pricemend.com/agentic-commerce
- **Shopping API Guide:** https://pricemend.com/shopping-api
- **E-Commerce & Marketplace APIs:** https://pricemend.com/ecommerce-api
- **Which Retailers Have APIs?:** https://pricemend.com/retailer-apis
- **Retail API Guide:** https://pricemend.com/retail-api
- **Developer Use Cases:** https://pricemend.com/use-cases
- **Remote MCP Server:** `https://pricemend.com/mcp`
- **OpenAPI 3.1 Spec:** https://pricemend.com/openapi.json
- **LLM Summary (`llms.txt`):** https://pricemend.com/llms.txt · [`llms-full.txt`](https://pricemend.com/llms-full.txt)
- **Covered Retailers:** https://pricemend.com/retailers

> No API key is needed to try the 50 open example stores (`GET /v1/examples`, `GET /v1/deadline`, `GET /v1/eligibility`, `GET /v1/retailers/{id}?format=ucp`). Create a free 14-day trial key (200 calls, email only) at https://pricemend.com/dashboard.

## Try it now (no key, no signup)

```bash
curl "https://pricemend.com/v1/deadline?store=target&purchased=2026-12-01"
curl "https://pricemend.com/v1/retailers/best_buy"
```

Both return real JSON on the first call: the last day to return or claim a price adjustment, the retailer's own wording, the source URL and the date it was read.

## Publisher

Built and maintained by [Omar ElMenoufy](https://www.linkedin.com/in/omar-elmenoufy-09335614a/), previously Product Operations for iPhone and AirTag at Apple and a Solutions Engineer at Okta. The MCP server is listed in the official MCP registry as `io.github.omarelmenoufy/pricemend`. Questions and missing retailers: api@pricemend.com.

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

Exposes 9 read-only tools: `find_store`, `store_policy`, `return_deadline`, `eligibility`, `price_adjustment_rules`, `statutory_rights`, `check_price`, `price_history`, and `coverage`.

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
