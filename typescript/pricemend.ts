export interface PricemendOptions {
  apiKey?: string;
  baseUrl?: string;
}

export class PricemendClient {
  private readonly apiKey?: string;
  private readonly baseUrl: string;

  constructor(opts: PricemendOptions = {}) {
    this.apiKey = opts.apiKey ?? process.env.PRICEMEND_API_KEY;
    this.baseUrl = (opts.baseUrl ?? "https://pricemend.com").replace(/\/$/, "");
  }

  private async get<T>(path: string, params: Record<string, string | undefined> = {}): Promise<T> {
    const url = new URL(`${this.baseUrl}${path}`);
    for (const [k, v] of Object.entries(params)) {
      if (v !== undefined) url.searchParams.set(k, v);
    }
    const headers: Record<string, string> = { Accept: "application/json" };
    if (this.apiKey) headers.Authorization = `Bearer ${this.apiKey}`;
    const res = await fetch(url, { headers });
    if (!res.ok) throw new Error(`Pricemend HTTP ${res.status}: ${await res.text()}`);
    return res.json() as Promise<T>;
  }

  searchRetailers(q: string, country?: string) {
    return this.get<{ query: string; matches: Array<{ id: string; name: string; country: string }> }>(
      "/v1/search",
      { q, country },
    );
  }

  eligibility(params: {
    store: string;
    purchase_date: string;
    item_category?: string;
    condition?: "unopened" | "opened" | "used";
    member_tier?: string;
    channel?: "online" | "in_store";
  }) {
    return this.get<Record<string, unknown>>("/v1/eligibility", params);
  }

  retailerUcp(storeId: string) {
    return this.get<Record<string, unknown>>(`/v1/retailers/${encodeURIComponent(storeId)}`, {
      format: "ucp",
    });
  }
}
