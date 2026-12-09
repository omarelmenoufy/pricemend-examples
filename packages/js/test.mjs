import assert from "node:assert/strict";
import { Pricemend } from "./src/index.mjs";

const seen = [];
const pm = new Pricemend({
  apiKey: "pm_live_test",
  baseUrl: "https://example.test",
  fetch: async (url, init) => {
    seen.push({ url: String(url), headers: init.headers });
    return new Response(JSON.stringify({ ok: true }), { status: 200 });
  },
});

await pm.eligibility({ store: "best_buy", purchase_date: "2026-12-01", condition: "opened" });
assert.match(seen[0].url, /\/v1\/eligibility\?store=best_buy/);
assert.equal(seen[0].headers.Authorization, "Bearer pm_live_test");

await pm.retailerUcp("best_buy");
assert.equal(seen[1].url, "https://example.test/v1/retailers/best_buy?format=ucp");
console.log("JS SDK tests passed!");
