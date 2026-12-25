---
title: "Xiaohongshu Sentiment & Pugongying Creator API Guide"
slug: xiaohongshu-brand-sentiment-pgy-discovery
canonical_url: https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api
hashnode_url: https://everyinfra.hashnode.dev/xiaohongshu-brand-sentiment-pgy-discovery
synced_at: 2026-12-22T00:13:40+08:00
---

**TL;DR:** Combine organic RedNote keyword monitoring (`search` + `comments_batch`), e-commerce store signals (`product_search` + `product_detail` + `reviews`) at **`$5.56 / 1K`**, and Pugongying creator square benchmarking (`pgy_content_square` at **`$16.00 / 1K`**) inside one stateless USD workflow.

![Xiaohongshu Brand Sentiment & Pugongying Creator Discovery Architecture](https://social.everyinfra.com/uploads/2026/12/19/667aa8fd9182ae615ac82e4c969213bd.jpg)

EveryInfra ([everyinfra.com](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1)) provides pay-as-you-go access in USD (`$0/mo` subscription, starting at `$10` non-expiring balance) across `21` Xiaohongshu (RedNote) endpoints—`20` social & commerce endpoints priced uniformly at **`$5.56 / 1K`** (`$0.005556`) and **`pgy_content_square`** priced at **`$16.00 / 1K`** (`$0.016`).

## Connecting Social Sentiment With E-Commerce & Creator Performance

Brand marketing and cross-border retail teams rarely need organic notes alone—they need three linked layers:

1. **Organic Note Share-of-Voice & Comment Sentiment (`search` + `comments_batch`, `$5.56 / 1K`)**: Track weekly share-of-voice across category keywords (`sort: "most_commented"` or `"newest"`, `date_range: "last_7_days"`), then run `comments_batch` across up to `20` note URLs per slice to measure buyer objections (`ip_location`, `like_count`, `sub_comment_count`).
2. **Xiaohongshu Mall Product & Verified Buyer Reviews (`product_search` + `product_detail` + `reviews`, `$5.56 / 1K`)**: Note that `product_search` queries SKUs rather than content notes (~`18–20` products per page; deduplicate by `id` across pages because storefront ranking fluctuates). Feed returned `product_id` values into `product_detail` (returning `price`, `original_price`, `sold_count`, `in_stock`, `shop_rating`, `shop_sold_count`) and `reviews` (up to `20` buyer reviews per page with `rating`, `service_rating`, and `logistics_rating`).
3. **Creator Content Square Screening (`pgy_content_square`, `$16.00 / 1K`)**: Query Pugongying keyword rankings (`20` notes per page, up to `100` rows across `5` pages, sorted by popularity). Each row exposes `rank`, `is_ad`, `view_count`, `collect_count`, `is_video`, `author_id`, `author_name`, and `author_follower_count`. Because `pgy_content_square` URLs omit `xsec_token`, follow up selectively with `note` (`$5.56 / 1K`) only on shortlisted candidate notes.

## Unified Python Brand Intelligence Workflow

```python
import json, os, urllib.request

GATEWAY = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]

def xhs_post(action: str, params: dict) -> dict:
    req = urllib.request.Request(
        GATEWAY,
        data=json.dumps({"platform": "xiaohongshu", "action": action, "params": params}).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=35) as resp:
        return json.loads(resp.read().decode())

def collect_category_intel(brand_keyword: str, sku_keyword: str) -> dict:
    # 1) Pugongying creator benchmarking ($0.016/call -> 20 ranked creator notes)
    pgy = xhs_post("pgy_content_square", {"keyword": brand_keyword})
    creator_rows = pgy.get("results") or []
    creators = [
        {
            "rank": r.get("rank"),
            "author": r.get("author_name"),
            "followers": r.get("author_follower_count"),
            "views": r.get("view_count"),
            "collects": r.get("collect_count"),
            "is_ad": r.get("is_ad"),
            "note_id": r.get("id"),
        }
        for r in creator_rows
    ]

    # 2) Mall SKU discovery + top SKU buyer reviews ($0.005556 each)
    prod = xhs_post("product_search", {"keyword": sku_keyword})
    skus = prod.get("results") or []
    reviews_out = []
    if skus and skus[0].get("id"):
        rev = xhs_post("reviews", {"product_id": skus[0]["id"], "sort": "newest"})
        reviews_out = rev.get("results") or []

    return {"pgy_candidates": creators, "sku_count": len(skus), "latest_reviews": reviews_out[:10]}
```

### Related Xiaohongshu Technical Deep Dives

- [Pugongying Creator Square Screening & Vetting Guide](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=c1-xhs-hashnode-b2)
- [Brand Sentiment & Hashtag Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=c1-xhs-hashnode-b2)
- [E-Commerce Product Search, Reviews & Refunds](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=c1-xhs-hashnode-b2)
- [Competitor Account Tracking (`user_posts`)](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=c1-xhs-hashnode-b2)
- [Search API Filters, Sort & Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=c1-xhs-hashnode-b2) · [Comments Batch Export](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=c1-xhs-hashnode-b2)

Explore live fields, sample payloads, and transparent per-call rates on the [EveryInfra Xiaohongshu API page](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1) (or use `?ref=c1-xhs-devto-b1` / `?ref=c1-xhs-substack-b1` when testing Dev.to & Substack cohorts).

---

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

**Start Live (`$0/mo` USD PAYG):** [Get Your API Key in Console](https://everyinfra.com/app?ref=c1-xhs-hashnode-b2) · [Browse No-Login API Docs (`176` platforms /`1,784` Endpoints)](https://everyinfra.com/en/docs?ref=c1-xhs-hashnode-b2)