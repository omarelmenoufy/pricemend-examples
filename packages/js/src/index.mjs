export class PricemendError extends Error {
  constructor(status, detail) {
    super(`Pricemend HTTP ${status}: ${detail}`);
    this.name = "PricemendError";
    this.status = status;
    this.detail = detail;
  }
}

export class Pricemend {
  constructor(options = {}) {
    this.apiKey = options.apiKey ?? (typeof process !== "undefined" ? process.env?.PRICEMEND_API_KEY : undefined);
    this.baseUrl = (options.baseUrl ?? "https://pricemend.com").replace(/\/$/, "");
    this.fetchImpl = options.fetch ?? fetch;
  }

  async _get(path, params = {}) {
    const url = new URL(`${this.baseUrl}${path}`);
    for (const [k, v] of Object.entries(params)) {
      if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
    }
    const headers = { Accept: "application/json", "User-Agent": "pricemend-js/0.1.0" };
    if (this.apiKey) headers.Authorization = `Bearer ${this.apiKey}`;
    const res = await this.fetchImpl(url, { headers });
    if (!res.ok) {
      const text = await res.text();
      let detail = text;
      try {
        detail = JSON.parse(text).detail ?? text;
      } catch (_) {}
      throw new PricemendError(res.status, String(detail));
    }
    return res.json();
  }

  search(query, country) {
    return this._get("/v1/search", { q: query, country });
  }

  retailer(storeId, opts = {}) {
    return this._get(`/v1/retailers/${encodeURIComponent(storeId)}`, {
      category: opts.category,
      categories: opts.categories ? "true" : undefined,
      format: opts.format,
    });
  }

  retailerUcp(storeId, opts = {}) {
    return this.retailer(storeId, { ...opts, format: "ucp" });
  }

  retailers(opts = {}) {
    return this._get("/v1/retailers", {
      country: opts.country,
      remedy: opts.remedy,
      confidence: opts.confidence,
      price_checkable: opts.price_checkable === undefined ? undefined : String(Boolean(opts.price_checkable)),
    });
  }

  deadline(opts) {
    return this._get("/v1/deadline", {
      store: opts.store,
      purchased: opts.purchased,
      channel: opts.channel ?? "online",
      member: opts.member === undefined ? undefined : String(Boolean(opts.member)),
    });
  }

  eligibility(opts) {
    return this._get("/v1/eligibility", opts);
  }

  priceAdjustment(opts = {}) {
    return this._get("/v1/price-adjustment", opts);
  }

  countries() {
    return this._get("/v1/countries");
  }

  examples() {
    return this._get("/v1/examples");
  }

  coverage() {
    return this._get("/v1/coverage");
  }

  changelog(limit = 50) {
    return this._get("/v1/changelog", { limit });
  }

  dataset(country) {
    return this._get("/v1/dataset", { country });
  }
}
