---
title: "Pinduoduo Data API in Python: 16 Sync Endpoints & 50-SKU Check"
slug: pinduoduo-15-endpoint-data-api
canonical_url: https://everyinfra.com/en/pinduoduo-api
hashnode_url: https://everyinfra.hashnode.dev/pinduoduo-15-endpoint-data-api
synced_at: 2026-12-22T00:13:32+08:00
---

**TL;DR:** Pull live Pinduoduo keyword search results, category and shop catalogs (`category_products` / `shop_products`), `50`-SKU Ten Billion Subsidy (`百亿补贴`) batch checks, verified buyer reviews, flash sales, and shop metadata over stateless HTTPS calls—starting at **`$3.00 / 1K`** (`$0.003`) for taxonomy discovery and **`$5.56 / 1K`** (`$0.005556`) for `search`, `category_products`, and `shop_products`, with **`$0/mo`** subscription and zero login cookies.

![Pinduoduo Sync REST Architecture and 50-SKU Subsidy Batching](https://social.everyinfra.com/uploads/2026/12/20/a61313f42dc36c2d7fd0b59fbbe9f525.jpg)

EveryInfra ([everyinfra.com/app](https://everyinfra.com/app?ref=c1-pdd-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-pdd-b1)) operates strictly on pure USD pay-as-you-go billing (`$0/mo` subscription, `$10` minimum non-expiring prepaid wallet, list-price API billing, and non-expiring single top-up bonuses from `$100 -> +$10` up to `$5,000 -> +$1,500`). All `16` endpoint schemas, required inputs, pagination limits, and unit prices below were verified against `GET https://api.everyinfra.com/api/v1/social/catalog?platform=pinduoduo` on December 20, 2026 (`15:23 SGT`).

## Complete 16-Endpoint Pinduoduo Sync Catalog (Pure USD Pricing)

Every endpoint executes synchronously at `POST https://api.everyinfra.com/api/v1/social` under a single Bearer API key (`mode: "sync"`—no async job polling or browser sessions required):

| Tier & Cost (`USD / 1K`) | Per-Call Cost | Live Actions | Key Inputs & Catalog Behavior |
|---|---|---|---|
| **Taxonomy & Discovery (`$3.00 / 1K`)** | `$0.003` | `trending_searches`, `search_suggest`, `categories`, `selection_categories`, `channels` | `categories` (~590 rows; skip virtual `999998`/`999997`), `selection_categories` (~218 rows), `channels` (~320 sections across `subsidy`, `fashion`, `medical`, `women`) |
| **Search & Catalog Listings (`$5.56 / 1K`)** | `$0.005556` | `search`, `category_products`, `shop_products` | `search` (`keyword`, `sort` = `relevance`/`popular`/`price_asc`/`price_desc`, 20/page via `page_token`); `category_products` (`category_id`, 20/page); `shop_products` (`shop_id`, 20/page) |
| **50-SKU Subsidy Batch & Shop (`$6.00 / 1K`)** | `$0.006` | `subsidy_check`, `shop_info` | `subsidy_check` evaluates **`1–50` `product_ids` in ONE `$0.006` call** (`$0.12` per `1,000` products checked); `shop_info` requires numeric `shop_id` (`mall_id`) |
| **Home Recommendation Feed (`$10.00 / 1K`)** | `$0.01` | `home_feed` | Mobile homepage ranking (~20 rows/page, ~80–90 total across `page_token` cursor pages) |
| **Verified Buyer Reviews (`$16.67 / 1K`)** | `$0.016667` | `reviews` | `product_id` (`filter` = `all`/`picture`/`sku`), `10` reviews/page via `page_token` with `rating`, `desc_score`, `logistics_score`, `service_score`, `seller_reply`, `followup_text`, `is_verified_purchase` |
| **Live Promos & Channel Feeds (`$30.00 / 1K`)** | `$0.03` | `subsidy_products`, `flash_sales`, `live_ranking`, `channel_feed` | Ten Billion Subsidy list (~20/call), timed flash-sale stock/windows (~15–20/call), live rooms (~16/call), and section feeds (`channel` from `channels`; ~20/page) |

Launch a live API key with zero monthly subscription at the [EveryInfra Console](https://everyinfra.com/app?ref=c1-pdd-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-pdd-b1) or inspect all `176` platforms (`1,784` capabilities) without signing in via [EveryInfra No-Login API Docs](https://everyinfra.com/en/docs?ref=c1-pdd-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-pdd-b1).

## Four Engineering Guardrails From the Live Pinduoduo Catalog

1. **Map `search.shop_sn` vs. numeric `shop_id` cleanly**: `search` returns `shop_sn` (the platform string shop code), whereas `shop_info` and `shop_products` require the numeric `shop_id` (`mall_id`) returned by `live_ranking` or category listings. Pull category slices (`category_products`, `$0.005556`) or `live_ranking` (`$0.03`) first when pivoting into `shop_products` (`$0.005556`) and `shop_info` (`$0.006`).
2. **Screen subsidies in batches via `subsidy_check` (`1–50` IDs/call)**: Checking whether `50` search or category hits belong to the Ten Billion Subsidy (`百亿补贴`) program costs **`$0.006` total** (`$0.00012` per SKU) before escalating high-interest IDs to `reviews` (`$0.016667`).
3. **Consume `channel_feed` cursors immediately**: `search`, `category_products`, `shop_products`, and `home_feed` retain `page_token` cursors for `24h`, while `channel_feed` explicitly retains only the **last `3` page tokens** per cursor session—advance sequentially without caching stale deep cursors.
4. **Separate `CNY` product currency from `USD` API billing**: Returned `price`, `original_price`, and discount values reflect native Pinduoduo prices in yuan (`currency: "CNY"`), while `billing.charged_usd` settles in pure USD. Also remember shop-wide `sales_count_label` represents seller-wide volume unless scoped by SKU/review timestamps.

## Production Python Pipeline (`search` -> 50-SKU `subsidy_check` -> `reviews`)

```python
import json, os, urllib.error, urllib.request

GATEWAY = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]

def call_pinduoduo(action: str, params: dict, timeout: int = 35) -> dict:
    payload = json.dumps({"platform": "pinduoduo", "action": action, "params": params}).encode()
    req = urllib.request.Request(
        GATEWAY,
        data=payload,
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"HTTP {exc.code} [{action}]: {body}") from exc

def track_subsidy_and_reviews(keyword: str, max_review_calls: int = 3) -> dict:
    search_res = call_pinduoduo("search", {"keyword": keyword, "sort": "popular"})
    hits = search_res.get("results") or []
    spent = float((search_res.get("billing") or {}).get("charged_usd") or 0.0)

    ids = [str(row["id"]) for row in hits if row.get("id")][:50]
    subsidy_ids: set[str] = set()
    if ids:
        sub_res = call_pinduoduo("subsidy_check", {"product_ids": ids})
        spent += float((sub_res.get("billing") or {}).get("charged_usd") or 0.0)
        subsidy_ids = {
            str(item["id"])
            for item in (sub_res.get("results") or [])
            if item.get("is_subsidy") and item.get("id")
        }

    targets = [pid for pid in ids if pid in subsidy_ids][:max_review_calls] or ids[:max_review_calls]
    reviewed = []
    for pid in targets:
        rev_res = call_pinduoduo("reviews", {"product_id": pid, "filter": "all"})
        spent += float((rev_res.get("billing") or {}).get("charged_usd") or 0.0)
        rows = rev_res.get("results") or []
        if rows:
            reviewed.append({
                "id": pid,
                "is_subsidy": pid in subsidy_ids,
                "review_count_page1": len(rows),
                "verified_count": sum(1 for r in rows if r.get("is_verified_purchase")),
                "sample_rating": rows[0].get("rating"),
            })

    return {
        "keyword": keyword,
        "search_hits": len(hits),
        "subsidy_matches": len(subsidy_ids),
        "total_usd": round(spent, 6),
        "items": reviewed,
    }
```

## Example Cost Math & Next Steps

- **Scanning `20–50` keyword results for Ten Billion Subsidy items + fetching buyer reviews on top `3` finalists**: `1` `search` (`$0.005556`) + `1` batched `subsidy_check` (`$0.006`) + `3` `reviews` calls (`$0.0500`) = **`$0.0616` total USD** (`category_products` / `shop_products` sweeps cost just **`$0.005556` per page**).
- **MCP Integration**: All `16` verified Pinduoduo sync actions (`176` platforms /`1,784` capabilities total) are immediately callable from Claude Code, Cursor, Codex, or ChatGPT via `https://api.everyinfra.com/mcp/all`.
- **Start in 30 Seconds (`$0/mo` USD PAYG)**: [Generate Your API Key in EveryInfra Console](https://everyinfra.com/app?ref=c1-pdd-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-pdd-b1) · [Browse Pinduoduo & All 176-platform No-Login Docs](https://everyinfra.com/en/docs?ref=c1-pdd-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-pdd-b1)

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).
