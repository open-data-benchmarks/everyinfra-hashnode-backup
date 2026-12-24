---
title: "Coupang API After the Dec 4, 2026 AI Agent Ban: Live KR Price-History ($2.44/1K) & TW Search Python Guide"
slug: coupang-api-ai-agent-policy-partners-alternative-kr-tw
canonical_url: https://everyinfra.com/en/coupang-api
hashnode_url: https://everyinfra.hashnode.dev/coupang-api-ai-agent-policy-partners-alternative-kr-tw
synced_at: 2026-12-25T03:17:33+08:00
---

![171 Platforms Across 11 Categories: E-commerce 293 APIs including Coupang KR and TW](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/18676e47-a7c3-4797-998b-21edf572ece8.jpg)

Engineers querying **Coupang** product data across Korea (`coupang.com`) and Taiwan (`tw.coupang.com`) face three distinct hurdles going into 2027:

1. **Explicit AI Agent & automation ban (`2026-12-04`)**: As reported by Yonhap News on **November 30, 2026** ([`yna.co.kr/view/AKR20261130074900030`](https://www.yna.co.kr/view/AKR20261130074900030)), Coupang updated its AI usage policy effective **December 4, 2026** to prohibit automated agents, AI crawlers, and purchasing bots from accessing or extracting storefront data without prior written authorization.
2. **Coupang Partners API & Open API gatekeeping**: Official Coupang Open APIs target registered marketplace sellers managing their own SKUs, while Coupang Partners API requires affiliate approval and enforces strict referral-link attribution rather than broad price-history research across Korea and Taiwan.
3. **Seller fee pressure (`2027-02-01`)**: Independent seller fee breakdowns ([`marketfee.org/ko/coupang-fees/`](https://marketfee.org/ko/coupang-fees/), updated **December 15, 2026**) highlight Coupang Rocket Growth's move to a mandatory **1-year contract term starting February 1, 2027** alongside ending warehouse and fulfillment discounts, pushing merchants to track competitor margins closely.

On **December 25, 2026 (`03:15 SGT`)**, EveryInfra reached **`171` live API platforms and `1,753` structured endpoints across `11` categories** (`E-commerce: 29` platforms / `293` endpoints + `17` separate AI Search tools; [`everyinfra.com/en/coupang-api`](https://everyinfra.com/en/coupang-api?ref=c1-coupang171-v31-b1)). Here are live probe timings, item counts, price-history fields, and required-parameter rules across **both Coupang Korea (`KRW`) and Coupang Taiwan (`TWD`)**.

![Now at 171 Platforms and 1,753 APIs including Coupang and Wildberries](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/3bca5c84-cb5b-417c-a72c-723e2984c8ed.jpg)

---

## Live Probe Benchmark: Korea vs. Taiwan (`2026-12-25 03:15 SGT`)

All probes ran live via `POST https://api.everyinfra.com/api/v1/social` (`$0/mo` flat pay-as-you-go USD, `$10` non-expiring minimum wallet):

| Action & Market | Request ID | HTTP | Latency | Returned Data | Unit Price (`/ 1K req`) | Notes Observed Live |
|---|---|---|---|---|---|---|
| `coupang / product_detail` (`KR`) | `req_b99c7497113b4077` | `200` | **`1,144.2 ms`** | `29`-key SKU object (`2,212 B`) | **`$2.44 / 1K`** (`$0.002444`) | Includes `all_time_low`, `all_time_high`, `average_price_3_weeks`, `is_rocket`, `reward_points` |
| `coupang / ranking` (`KR`) | `req_26fec5372d514e73` | `200` | **`1,239.1 ms`** | **`20` ranked deals** (`13,731 B`) | **`$29.76 / 1K`** (`$0.029764`) | Returns `discount_pct`, `is_all_time_low`, `is_almost_sold_out` (`field_note` cites up to `~32`/page) |
| `coupang / search` (`TW`, `"USB"`) | `req_94b1e08e4a9e4e7f` | `200` | **`1,942.6 ms`** | **`26` TW products** (`16,420 B`) | **`$25.00 / 1K`** (`$0.025000`) | NT$ pricing, `lowest_price`, `highest_price`, `is_offline`, `next_page_token` cursor |
| `coupang / best_sellers` (`TW`) | Catalog live | `available` | N/A (not probed) | `~30` category best sellers | **`$28.40 / 1K`** (`$0.028403`) | TW instant discount price & sold-out flags |
| `coupang / category_products` (`KR`) | Catalog live | `available` | N/A (not probed) | `~32` items/page (`KRW`) | **`$29.76 / 1K`** (`$0.029764`) | Requires `category_id`, returns `next_page_token` |
| `coupang / product_detail` (empty `{}`) | `req_e773d7f906d64575` | `422` | `178.7 ms` | `missing_param` error (`billing: null`) | Pre-execution schema gate | Flags both `product_id` and paired `item_id` |

---

## Real Payloads & Three Integration Details Caught Live

1. **Korea `product_detail` requires `item_id` alongside `product_id`**:
   Passing `{}` triggered `HTTP 422` (`req_e773d7f906d64575`, `178.7 ms`): `"missing required param: product_id, item_id(the item number that goes with product_id; a product link carries it as itemId)"`. Always forward both `product_id` and `item_id` extracted from `coupang / ranking`, `category_products`, or the Coupang URL query string.
2. **Historical price signals are built straight into `product_detail` (`req_b99c7497113b4077`)**:
   Instead of scraping daily for 30 days before spotting a fake discount, a single `$0.002444` detail call already outputs historical context:

```json
{
  "id": "req_b99c7497113b4077",
  "platform": "coupang",
  "action": "product_detail",
  "results": {
    "product_id": "9668417380",
    "item_id": "28906743025",
    "vendor_item_id": "95839766512",
    "title": "덴티포레 부드러운 이중 미세모 칫솔, 1세트, 21개입",
    "price": 6900,
    "currency": "KRW",
    "stock_status": "in_stock",
    "is_rocket": true,
    "all_time_low": 6900,
    "all_time_high": 11800,
    "average_price_3_weeks": 8663,
    "is_all_time_low": true,
    "reward_points": 345
  },
  "billing": { "charged_usd": 0.002444 }
}
```

3. **Taiwan `search` vs. Korea `ranking` field differences**:
   `coupang / search` (`tw.coupang.com`, `req_94b1e08e4a9e4e7f`) returned **`26` results** in New Taiwan Dollars with `lowest_price`, `highest_price`, `is_offline`, and `next_page_token` pagination (`pass next_page_token back as page_token`). Korea `ranking` (`req_26fec5372d514e73`) returned `20` items (`next_page_token` absent on the unpaginated top snapshot) with `discount_pct`, `has_discount`, and `rating_scale`.

---

## Python Example: Rank Coupang KR Price Drops + Query TW SKUs

```python
import os
import requests

GATEWAY = "https://api.everyinfra.com/api/v1/social"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}


def coupang_call(action: str, params: dict) -> dict:
    resp = requests.post(
        GATEWAY,
        headers=HEADERS,
        json={"platform": "coupang", "action": action, "params": params},
        timeout=45,
    )
    if resp.status_code == 422:
        raise ValueError(f"Missing Coupang parameters: {resp.json()}")
    resp.raise_for_status()
    return resp.json()


def track_kr_price_drops(limit: int = 3) -> list[dict]:
    deals = coupang_call("ranking", {}).get("results") or []
    enriched = []
    for item in deals[:limit]:
        detail = coupang_call(
            "product_detail",
            {"product_id": str(item["product_id"]), "item_id": str(item["item_id"])},
        )["results"]
        enriched.append({
            "product_id": detail["product_id"],
            "title": detail["title"],
            "price_krw": detail.get("price"),
            "all_time_low": detail.get("all_time_low"),
            "avg_3w": detail.get("average_price_3_weeks"),
            "is_rocket": detail.get("is_rocket"),
        })
    return enriched


if __name__ == "__main__":
    print("KR Top Price Drops:", track_kr_price_drops(2))
    tw = coupang_call("search", {"keyword": "USB"})
    print("TW Search count:", len(tw.get("results") or []), "next_token:", bool(tw.get("next_page_token")))
```

Looking to pair **Coupang KR/TW** with **Wildberries**, **Amazon**, **Shopee**, **Tokopedia**, or **Weidian** behind one Bearer token (`auth.md` zero-key agent setup + Remote MCP)? Check [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md), inspect schemas on [`Coupang API`](https://everyinfra.com/en/coupang-api?ref=c1-coupang171-v31-b1) and the [E-commerce Category Hub](https://everyinfra.com/en/market/ecommerce?ref=c1-coupang171-v31-b1), or review [API Docs](https://everyinfra.com/en/docs?ref=c1-coupang171-v31-b1) and [Pricing](https://everyinfra.com/en/pricing?ref=c1-coupang171-v31-b1).
