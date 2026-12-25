---
title: "RedNote (Xiaohongshu) 21-Endpoint Data API: Bulk Notes & `comments_batch` Export in Python"
slug: rednote-21-endpoint-data-api-comments-batch
canonical_url: https://everyinfra.com/en/xiaohongshu-api
hashnode_url: https://everyinfra.hashnode.dev/rednote-21-endpoint-data-api-comments-batch
synced_at: 2026-12-22T00:13:43+08:00
---

**TL;DR:** Collect public Xiaohongshu (RedNote) notes, `xsec_token` share links, batch comments across up to `20` notes per call (`comments_batch`), and e-commerce product reviews via stateless HTTPS calls—`20` sync endpoints at **`$5.56 / 1K`** (`$0.005556`) and creator-square discovery (`pgy_content_square`) at **`$16.00 / 1K`** (`$0.016`), with `$0/mo` subscription and zero login cookies.


EveryInfra ([everyinfra.com](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1)) operates strictly on pure USD pay-as-you-go billing (`$0/mo` subscription, minimum `$10` prepaid USD with non-expiring balance list-price API billing, and non-expiring single top-up bonuses from `$100 -> +$10` up to `$5,000 -> +$1,500`). All endpoint capabilities, required fields, and unit rates below were verified directly against `GET https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu` on December 20, 2026 (Singapore Time, SGT).

## Complete 21-Endpoint Xiaohongshu Sync Matrix

Unlike cookie-based browser scripts that break on sliding session tokens or device fingerprints, the stateless gateway (`POST https://api.everyinfra.com/api/v1/social`) exposes **`21` live sync endpoints** under one Bearer API key:

| Category | Live Actions | Public Price (`USD / 1K`) | Key Inputs & Pagination Notes |
|---|---|---|---|
| **Search & Discovery** | `search`, `search_suggest`, `trending`, `feed_categories`, `hashtag`, `hashtag_detail` | **`$5.56 / 1K`** (`$0.005556`) | `search` accepts `keyword`, `sort` (`relevance`, `newest`, `most_liked`, `most_commented`, `most_collected`), `date_range` (`any_time`, `last_24_hours`, `last_7_days`, `last_30_days`, `last_6_months`, `last_1_year`), `content_type` (`all`, `image`, `video`) |
| **Notes & Media** | `note`, `video`, `note_location` | **`$5.56 / 1K`** (`$0.005556`) | Pass `/explore/<id>`, `/discovery/item/<id>`, short share link, or 24-char note ID; preserves fresh `xsec_token` URLs for browser playback |
| **Comments Mining** | `comments`, `comments_batch`, `sub_comments` | **`$5.56 / 1K`** (`$0.005556`) | `comments_batch` processes **`1–20` note URLs** in one request (`page_size: 15`, billed per target URL; check `partial` / `missed`) |
| **Creators & Profiles** | `profile`, `user_posts`, `search_users`, `followers_list`, `following_list` | **`$5.56 / 1K`** (`$0.005556`) | `search_users` supports `keyword`, `user_type`, `follower_range`, and cursor pagination via `page_token` |
| **Social Commerce** | `product_search`, `product_detail`, `reviews` | **`$5.56 / 1K`** (`$0.005556`) | `product_search` returns ~`18–20` SKUs/page; `reviews` returns up to `20` buyer reviews/page with `rating`, `service_rating`, `logistics_rating` |
| **Pugongying Creator Square** | `pgy_content_square` | **`$16.00 / 1K`** (`$0.016`) | `keyword` + `page_token`; `20` notes/page up to `100` rows (`5` pages) sorted by popularity, including `view_count`, `is_ad`, and `author_follower_count` |

Check live parameter enums and response schemas interactively in the [Xiaohongshu Data API explorer](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1).

## Critical Architecture Rules: `xsec_token` & `comments_batch`

Before deploying a high-volume RedNote ingestion pipeline, design around three documented catalog behaviors:

1. **Preserve `xsec_token` from `search` or refresh via `note`**: Search results intermittently omit `xsec_token`, and `user_posts` / `pgy_content_square` URLs omit access tokens by design. Whenever `comments` or `comments_batch` needs an unexpired token—or an operator wants to open the note cleanly in a browser—call `note` (`$0.005556`) with the 24-character note ID first to fetch a tokenized URL.
2. **Understand `comments_batch` billing & `partial` / `missed` semantics**: Passing an array of `1–20` URLs in `urls` bills per target note (`billed_by: "urls"`). If part of a batch fails transiently, read `partial` and `missed` in the response envelope rather than assuming missing entries have zero comments. Also remember that `no_comments` (`note_unavailable` on `note`) is a valid upstream state where `charged_empty_reasons` lists the attempt as billed upstream work—pre-filter notes using `comment_count > 0` from `search` or `note` before fanning out comments.
3. **Choose `sort="newest"` for deterministic pagination vs. `sort="default"` for top consensus**: Under `default`, platform ranking can shift between cursor pages and skip or duplicate items; under `newest`, ordering stays stable across `next_page_token` calls. Always deduplicate collected comment objects by `id`.

## Production Python Exporter (`search` -> `note` -> `comments_batch`)

The script below uses only Python's standard library (`urllib.request`) to discover recent brand notes, ensure valid URLs, batch-fetch up to `20` note comment feeds per slice, and track exact per-call USD spend from `billing.charged_usd`:

```python
import json, os, urllib.error, urllib.request

GATEWAY = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]

def call_xhs(action: str, params: dict, timeout: int = 35) -> dict:
    payload = json.dumps({"platform": "xiaohongshu", "action": action, "params": params}).encode()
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

def export_brand_notes_and_comments(keyword: str, max_notes: int = 20) -> dict:
    search_resp = call_xhs("search", {
        "keyword": keyword,
        "sort": "most_commented",
        "date_range": "last_7_days",
        "content_type": "all",
    })
    notes = search_resp.get("results") or []
    total_usd = float((search_resp.get("billing") or {}).get("charged_usd") or 0.0)

    # Filter notes that actually have comments before spending on comments_batch
    candidate_urls = []
    for n in notes[:max_notes]:
        if int(n.get("comment_count") or 0) <= 0:
            continue
        url = n.get("url") or ""
        if "xsec_token=" not in url and n.get("id"):
            note_resp = call_xhs("note", {"url": n["id"]})
            total_usd += float((note_resp.get("billing") or {}).get("charged_usd") or 0.0)
            url = (note_resp.get("results") or {}).get("url") or url
        if "xsec_token=" in url:
            candidate_urls.append(url)

    comments_by_id = {}
    for idx in range(0, len(candidate_urls), 20):
        batch = candidate_urls[idx : idx + 20]
        c_resp = call_xhs("comments_batch", {"urls": batch, "sort": "newest"})
        total_usd += float((c_resp.get("billing") or {}).get("charged_usd") or 0.0)
        for c in c_resp.get("results") or []:
            if c.get("id"):
                comments_by_id[c["id"]] = c

    return {
        "notes_scanned": len(notes),
        "comment_batches": (len(candidate_urls) + 19) // 20,
        "unique_comments": len(comments_by_id),
        "total_usd": round(total_usd, 6),
        "comments": list(comments_by_id.values()),
    }
```

## Budget Scenarios & Next Steps

- **Weekly Brand Listening Run**: `1` keyword `search` (`$0.005556`) + `20` filtered notes batched through `comments_batch` (`20 × $0.005556 = $0.11112`) = **`$0.1167` per weekly sweep** (assuming all `20` notes already carry `xsec_token` in search results).
- **MCP Integration**: All `21` Xiaohongshu endpoints are simultaneously callable from Claude Code, Cursor, or ChatGPT via the single remote MCP gateway `https://api.everyinfra.com/mcp`.

Inspect full parameter schemas, response examples, and live USD pricing tiers on the [EveryInfra Xiaohongshu API page](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1).

### Deep-Dive Xiaohongshu (RedNote) Engineering Guides (Live Endpoints & Cost Telemetry)

- [Search API: Filters, Sort & Cursor Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=c1-xhs-hashnode-b1) — `keyword`, `sort`, `date_range`, `content_type`, and `xsec_token` retention
- [Comments Batch Export (`comments_batch`) Guide](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=c1-xhs-hashnode-b1) — 1–20 URLs/call, `billed_by: "urls"`, `partial`/`missed`, and nested `sub_comments`
- [Pugongying Creator Square API (`pgy_content_square`)](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=c1-xhs-hashnode-b1) — screening creator `view_count`, `is_ad`, and follower tiers at `$16.00/1K`
- [Brand Sentiment & Hashtag Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=c1-xhs-hashnode-b1) — crisis alerting & deduplicated comment ingest
- [Competitor Tracking (`user_posts`) API](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=c1-xhs-hashnode-b1) — cursor pagination & content delta diffs
- [E-Commerce Product Search & Buyer Reviews API](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=c1-xhs-hashnode-b1) — `product_search`, `product_detail`, and `reviews` (`rating`, `service_rating`, `logistics_rating`)
- [10-Provider Cost Benchmark (100K/1M calls/mo)](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=c1-xhs-hashnode-b1) & [Qovia Xiaohongshu API Alternative](https://everyinfra.com/en/blog/qovia-xiaohongshu-api-alternative?ref=c1-xhs-hashnode-b1)

---

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

> **Try EveryInfra Live (`176` platforms /`1,784` Endpoints · `$0/mo` USD PAYG):** [Get API Key in Console](https://everyinfra.com/app?ref=c1-xhs-hashnode-b1&utm_source=hashnode&utm_medium=syndication) · [Browse No-Login API Docs](https://everyinfra.com/en/docs?ref=c1-xhs-hashnode-b1&utm_source=hashnode&utm_medium=syndication)
