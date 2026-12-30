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

export type DeadlineStatus = "dated" | "no_limit" | "varies_by_category" | "not_on_record" | "not_covered";

export interface CategoryDeadline {
  category: string;
  window_days: number;
  deadline: string;
  days_left: number;
  expired: boolean;
}

/** Fields shared by /v1/deadline and /v1/eligibility. */
export interface ReturnDeadline {
  /** Last day to return (YYYY-MM-DD). Null where there is no single date: see deadline_status. */
  deadline: string | null;
  deadline_status: DeadlineStatus;
  /** True when the shop counts from delivery, so the real date is later than deadline. */
  deadline_is_earliest: boolean;
  category_deadlines: CategoryDeadline[];
  days_left: number | null;
  expired: boolean;
  /** Last day to ask for a price drop. Separate from returns, and can fall after them. */
  price_adjustment_deadline: string | null;
  note: string | null;
  [key: string]: unknown;
}

export class Pricemend {
  constructor(options?: PricemendOptions);
  search(query: string, country?: string): Promise<{ query: string; matches: Array<{ id: string; name: string; country: string; supported_in_app: boolean }> }>;
  retailer(storeId: string, opts?: { category?: string; categories?: boolean; format?: "ucp" }): Promise<Record<string, unknown>>;
  retailerUcp(storeId: string, opts?: { category?: string }): Promise<Record<string, unknown>>;
  retailers(opts?: { country?: string; remedy?: string; confidence?: string; price_checkable?: boolean }): Promise<Record<string, unknown>>;
  deadline(opts: { store: string; purchased: string; channel?: "online" | "in_store"; member?: boolean }): Promise<ReturnDeadline>;
  eligibility(opts: { store: string; purchase_date: string; item_category?: string; condition?: "unopened" | "opened" | "used"; member_tier?: string; channel?: "online" | "in_store" }): Promise<ReturnDeadline>;
  priceAdjustment(opts?: { store?: string; country?: string }): Promise<Record<string, unknown>>;
  countries(): Promise<Record<string, unknown>>;
  examples(): Promise<Record<string, unknown>>;
  coverage(): Promise<Record<string, unknown>>;
  changelog(limit?: number): Promise<Record<string, unknown>>;
  dataset(country?: string): Promise<Record<string, unknown>>;
}
