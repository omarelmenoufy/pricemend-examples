"""Fetch a retailer return policy formatted as UCP dev.ucp.shopping.policy.return."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
from pricemend_client import PricemendClient


if __name__ == "__main__":
    store = sys.argv[1] if len(sys.argv) > 1 else "best_buy"
    print(json.dumps(PricemendClient().retailer_ucp(store), indent=2))
