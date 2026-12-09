export interface PricemendOptions {
  apiKey?: string;
  baseUrl?: string;
  fetch?: typeof fetch;
}

export class PricemendError extends Error {
  readonly status: number;
  readonly detail: string;
  constructor(status: number, detail: string);
}

export class Pricemend {
  constructor(options?: PricemendOptions);
  search(query: string, country?: string): Promise<{ query: string; matches: Array<{ id: string; name: string; country: string; supported_in_app: boolean }> }>;
  retailer(storeId: string, opts?: { category?: string; categories?: boolean; format?: "ucp" }): Promise<Record<string, unknown>>;
  retailerUcp(storeId: string, opts?: { category?: string }): Promise<Record<string, unknown>>;
  retailers(opts?: { country?: string; remedy?: string; confidence?: string; price_checkable?: boolean }): Promise<Record<string, unknown>>;
  deadline(opts: { store: string; purchased: string; channel?: "online" | "in_store"; member?: boolean }): Promise<Record<string, unknown>>;
  eligibility(opts: { store: string; purchase_date: string; item_category?: string; condition?: "unopened" | "opened" | "used"; member_tier?: string; channel?: "online" | "in_store" }): Promise<Record<string, unknown>>;
  priceAdjustment(opts?: { store?: string; country?: string }): Promise<Record<string, unknown>>;
  countries(): Promise<Record<string, unknown>>;
  examples(): Promise<Record<string, unknown>>;
  coverage(): Promise<Record<string, unknown>>;
  changelog(limit?: number): Promise<Record<string, unknown>>;
  dataset(country?: string): Promise<Record<string, unknown>>;
}
