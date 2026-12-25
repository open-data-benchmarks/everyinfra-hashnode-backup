---
title: "Mine RedNote Notes and Export Comments at Scale in Python"
slug: rednote-comment-sentiment-python-pipeline
canonical_url: https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide
hashnode_url: https://everyinfra.hashnode.dev/rednote-comment-sentiment-python-pipeline
synced_at: 2026-12-22T00:13:38+08:00
---

**TL;DR:** Build a stateless Python pipeline that searches RedNote (Xiaohongshu) posts, refreshes missing `xsec_token` URLs via `note`, paginates deterministic `comments` + nested `sub_comments`, and exports clean comment sentiment JSON—at **`$5.56 / 1K` calls** (`$0/mo` subscription, no cookies).

![Stateless Python Worker for RedNote Comment Sentiment & Analytics Export](https://social.everyinfra.com/uploads/2026/12/19/fe578fb5e13b3ecb7f11025388f748b15.jpg)

Using the [EveryInfra Xiaohongshu Data API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1), developers get `$0/mo` pay-as-you-go billing starting at `$10` non-expiring prepaid USD, with `20` core social & e-commerce endpoints at **`$5.56 / 1K`** (`$0.005556`) and creator-square search (`pgy_content_square`) at **`$16.00 / 1K`** (`$0.016`).

## Why `default` Sort Causes Missing Comments During Pagination

Reading the live `GET /api/v1/social/catalog?platform=xiaohongshu` spec reveals a subtle bug trap in RedNote comment scrapers:

- **`sort="default"` re-ranks dynamically between requests**: Because default ordering uses live recommendation heuristics, passing `next_page_token` on a slowly shifting hot post can skip or duplicate comments across pages.
- **`sort="newest"` guarantees stable cursor progression**: When archiving time-series customer feedback or exporting RAG chunks, lock `sort="newest"`, preserve the exact `next_page_token` string between pages, and keep `dedup` on comment `id`.
- **Expanding replies (`sub_comments`)**: Any top-level row with `sub_comment_count > 0` can be expanded cleanly by passing `{"url": note_url, "comment_id": row["id"]}` to `sub_comments` (`$0.005556 / page`).

## Stateless Python Comment & Sub-Comment Crawler

```python
import json, os, urllib.error, urllib.request

GATEWAY = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]

def call_api(action: str, params: dict) -> dict:
    req = urllib.request.Request(
        GATEWAY,
        data=json.dumps({"platform": "xiaohongshu", "action": action, "params": params}).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=35) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        if exc.code == 422:
            raise ValueError(f"Zero-charge 422 validation error: {exc.read().decode()}") from exc
        raise

def collect_note_discussion(note_id_or_url: str, max_pages: int = 3, expand_replies: bool = True) -> list[dict]:
    # Ensure URL contains fresh xsec_token when starting from note ID or user_posts row
    if "xsec_token=" not in note_id_or_url:
        n = call_api("note", {"url": note_id_or_url})
        note_url = (n.get("results") or {}).get("url") or note_id_or_url
    else:
        note_url = note_id_or_url

    collected = {}
    token = None
    for _ in range(max_pages):
        params = {"url": note_url, "sort": "newest"}
        if token:
            params["page_token"] = token
        res = call_api("comments", params)
        rows = res.get("results") or []
        for row in rows:
            cid = row.get("id")
            if not cid:
                continue
            row["replies"] = []
            if expand_replies and int(row.get("sub_comment_count") or 0) > 0:
                sub = call_api("sub_comments", {"url": note_url, "comment_id": cid})
                row["replies"] = sub.get("results") or []
            collected[cid] = row
        token = (res.get("pagination") or {}).get("next_page_token") or (rows[-1].get("next_page_token") if rows else None)
        if not token:
            break
    return list(collected.values())
```

### Related Xiaohongshu Engineering Guides

- [Comments Batch Export (`comments_batch`) Multi-URL & Replies](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=c1-xhs-hashnode-b3)
- [Search API Filters, Sort & Cursor Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=c1-xhs-hashnode-b3)
- [Brand Sentiment & Crisis Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=c1-xhs-hashnode-b3)
- [Competitor Tracking (`user_posts`)](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=c1-xhs-hashnode-b3) · [E-Commerce Product Reviews](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=c1-xhs-hashnode-b3)

Want multi-note batching in a single call? Swap single-note `comments` loops for `comments_batch` (`urls`: up to `20` tokenized note URLs per slice, `$5.56 / 1K` target notes). Check full parameter schemas and interactive testing on the [EveryInfra Xiaohongshu API page](https://everyinfra.com/en/xiaohongshu-api?ref=c1-xhs-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-xhs-b1).

---

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

**Start Live (`$0/mo` USD PAYG):** [Get Your API Key in Console](https://everyinfra.com/app?ref=c1-xhs-hashnode-b3) · [Browse No-Login API Docs (`176` platforms /`1,784` Endpoints)](https://everyinfra.com/en/docs?ref=c1-xhs-hashnode-b3)