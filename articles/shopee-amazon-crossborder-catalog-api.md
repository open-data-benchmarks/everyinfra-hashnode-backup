---
title: "Unified Shopee & Amazon SKU Monitoring: Live Prices, Specs & Reviews via One JSON Schema"
slug: shopee-amazon-crossborder-catalog-api
canonical_url: https://everyinfra.com/en/shopee-api?ref=c1-shopee-amz-b1
hashnode_url: https://everyinfra.hashnode.dev/shopee-amazon-crossborder-catalog-api
synced_at: 2026-12-22T03:05:46+08:00
---

**Last verified:** December 22, 2026 (`shopee.product_specs`: **`1,557 ms HTTP 200`**, `$0.556/1K`; `amazon.reviews`: **`$1.389/1K`** across `30` combined endpoints).

Cross-border e-commerce teams and price intelligence engineers usually run two disconnected stacks: one localized mobile/cookie pipeline to read Southeast Asian **Shopee** storefronts without hitting slide-captcha challenges, and a separate headless Chrome cluster rotating proxies across **Amazon** ASIN pages and reviews.

Maintaining two brittle parsers creates three costly failure points:
- Localized anti-bot gates on Shopee (`search` and `product_detail`) trigger silent empty responses or login walls across shared cloud IPs.
- Amazon product HTML shifts between A/B test templates, silently breaking hardcoded XPath price and seller stock selectors.
- Overlapping SaaS vendor plans (`$99–$499/mo` per marketplace connector) trap lean sourcing tools in fixed overhead regardless of seasonal SKU volume.

Routing both marketplaces through a unified REST JSON interface eliminates dual selector maintenance under one non-expiring USD pay-as-you-go balance (`$10` minimum via Card or USDT).

**Quick Reference (`138` Platforms / `1,142` Endpoints · `$0/mo` PAYG USD):** [Shopee API Catalog](https://everyinfra.com/en/shopee-api?ref=c1-shopee-amz-b1) | [Amazon API Catalog](https://everyinfra.com/en/amazon-api?ref=c1-shopee-amz-b1) | [Open Console](https://everyinfra.com/app?ref=c1-shopee-amz-b1)

---

## Shopee (11) & Amazon (19) Endpoint Rates at a Glance

Across **11 Shopee endpoints** and **19 Amazon endpoints**, single-product lookups and reviews run cleanly in `sync` mode with exact USD-per-1K pricing:

| Marketplace Task | Endpoint & Required Parameters | Live Rate (USD / 1K Calls) |
|---|---|---|
| **Shopee Product Detail** | `shopee.product_detail` (`["url"]`) | **`$1.389`** |
| **Shopee Product Specs** | `shopee.product_specs` (`["url"]`) | **`$0.556`** |
| **Shopee Store Catalog** | `shopee.shop` (`["shop"]`) / `shopee.shop_info` (`["shop"]`) | **`$1.389`** / **`$0.556`** |
| **Shopee Keyword Search** | `shopee.search` (`["keyword"]`) | **`$6.403`** |
| **Shopee Reviews** | `shopee.reviews` (`["url"]`) | **`$13.069`** |
| **Amazon Reviews & Bestsellers** | `amazon.reviews` (`["url"]`) / `amazon.bestsellers` (`["keyword"]`) | **`$1.389`** |
| **Amazon Product Profile** | `amazon.profile` (`["url"]`) | **`$1.389`** |
| **Amazon Keyword Search** | `amazon.search` (`["keyword"]`) | **`$2.236`** |
| **Amazon Live Offers & Stock** | `amazon.product_offers` (`["url"]`) / `amazon.product_stock` (`["url"]`) | **`$5.597`** |

Two operational guards keep cross-border unit costs tight:
- **Match endpoints to frequency**: Poll `shopee.product_specs` (`$0.556/1K`) or `shopee.product_detail` (`$1.389/1K`) on tracked URLs instead of re-running heavy `shopee.search` sweeps (`$6.403/1K`) when SKU URLs are already indexed.
- **`HTTP 422` costs `$0.00` USD**: Passing missing keys (`"keyword"` vs `"url"`) aborts cleanly before billing.

---

## Single Python Monitor Pooling Both Marketplaces

Because both Shopee and Amazon sit behind `POST https://api.everyinfra.com/api/v1/social`, one compact client feeds normalized price, offer, and review JSON into the same warehouse table:

```python
import json
import os
import time
import urllib.error
import urllib.request

GATEWAY = "https://api.everyinfra.com/api/v1/social"
RETRY_CODES = {429, 502, 503, 504}


def query_marketplace(api_key: str, platform: str, action: str, params: dict, max_retries: int = 3) -> dict:
    payload = json.dumps({"platform": platform, "action": action, "params": params}).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "crossborder-sku-monitor/1.0",
    }
    for attempt in range(max_retries + 1):
        req = urllib.request.Request(GATEWAY, data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8", errors="replace")
            if err.code == 422:
                raise ValueError(f"Schema error ($0.00 charged): {raw[:240]}") from err
            if err.code in RETRY_CODES and attempt < max_retries:
                time.sleep(min(20.0, 2.0 * (2 ** attempt)))
                continue
            raise RuntimeError(f"HTTP {err.code}: {raw[:300]}") from err
    raise RuntimeError("Retries exhausted")


def snapshot_crossborder_pair(shopee_url: str, amazon_url: str) -> dict:
    key = os.environ["EVERYINFRA_API_KEY"]
    shopee_sku = query_marketplace(key, "shopee", "product_detail", {"url": shopee_url})
    amazon_sku = query_marketplace(key, "amazon", "profile", {"url": amazon_url})
    amazon_rev = query_marketplace(key, "amazon", "reviews", {"url": amazon_url})
    return {
        "shopee_detail": shopee_sku.get("data"),
        "amazon_profile": amazon_sku.get("data"),
        "amazon_reviews": amazon_rev.get("data"),
    }


if __name__ == "__main__":
    print("Configured unified Shopee (11) + Amazon (19) monitor.")
```

Need large multi-thousand SKU refreshes without sitting on an `85s` sync timeout? Pass `"mode": "async"` in the request body to receive `HTTP 202` + `job_id`, then retrieve results cleanly via `GET /api/v1/jobs/{job_id}`.

---

## Summary Checklist

- Replace separate Playwright & mobile proxy clusters across `30` combined commerce endpoints (`11` Shopee + `19` Amazon).
- Inspect `required_params` (`"url"` vs `"shop"` vs `"keyword"`) upfront in [Shopee API Docs](https://everyinfra.com/en/shopee-api?ref=c1-shopee-amz-b1) and [Amazon API Docs](https://everyinfra.com/en/amazon-api?ref=c1-shopee-amz-b1).
- Fund `$10` PAYG via Card or USDT on [everyinfra.com/en/pricing](https://everyinfra.com/en/pricing?ref=c1-shopee-amz-b1) with zero monthly subscription minimums.

### Zero-Login Commerce & Cost Utilities (MIT Open-Source)

Model SKU crawl unit costs and extract nested product fields in-browser with no signup required:
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — benchmark PAYG per-1K spend against fixed monthly plans.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — test JSONPath filters across Shopee, Amazon, TikTok, and X responses.
- **[Social JSON Instant Viewer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — export clean CSV/Markdown tables from raw JSON replies ([6-Tool MIT Hub](https://everyinfra.github.io/everyinfra-browser-extension/)).

---

*Verification note: All `11` Shopee and `19` Amazon endpoints, parameter schemas, and USD-per-1K rates were verified against live `https://api.everyinfra.com/api/v1/social/catalog` telemetry (`138` platforms, `1,142` capabilities) on December 21, 2026.*
