---
title: "Xiaohongshu (RedNote) API 3-Minute Quickstart: 23 Sync Endpoints at $5.56/1K"
slug: xiaohongshu-api-3-minute-quickstart-rednote-23-endpoints
canonical_url: https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart
hashnode_url: https://everyinfra.hashnode.dev/xiaohongshu-api-3-minute-quickstart-rednote-23-endpoints
synced_at: 2026-12-23T10:44:33+08:00
---

*Official 4-language quickstart guides (`HTTP 200`): [English](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-c-b5) · [中文](https://everyinfra.com/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-c-b5) · [日本語](https://everyinfra.com/ja/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-c-b5) · [Español](https://everyinfra.com/es/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-c-b5).*

**Summary (Verified `2026-12-23 SGT`):** Consumer research, brand sentiment, and creator sourcing teams often stall on Day 1 trying to keep Xiaohongshu (`RedNote`) headless browsers, residential proxies, rotating cookies, and request-signing scripts alive. EveryInfra exposes **23 live synchronous `xiaohongshu/*` endpoints** behind one stateless `POST` gateway—with **21 core endpoints priced flat at `$0.005556 / call` (`$5.556 / 1K` USD)**, no monthly subscription (`$0/mo`), clean canonical note URLs returned without fragile query tokens, and `HTTP 422` validation guards billed at **`$0.00`**.

## 1. Live Xiaohongshu Catalog Audit (`GET /api/v1/social/catalog?platform=xiaohongshu`)

Verified live against production (`2026-12-23 10:38 SGT`): **23 synchronous endpoints** share one Bearer key alongside **145 total platforms**, **1,274 data capabilities**, and **17 AI search tools**:

| Endpoint Group | Endpoints | Required Params | Live Rate (USD) |
|---|---|---|---|
| **Core Search & Notes** | `search`, `note`, `video`, `search_suggest`, `note_location` | `keyword` / `url` | **`$5.556 / 1K`** (`$0.005556/call`) |
| **Comments & Threads** | `comments`, `comments_batch`, `sub_comments` | `url` / `urls` / `comment_id` | **`$5.556 / 1K`** (`$0.005556/call`) |
| **Creators & Graph** | `profile`, `user_posts`, `search_users`, `followers_list`, `following_list` | `user_id` / `keyword` | **`$5.556 / 1K`** (`$0.005556/call`) |
| **Trends, Topics & Shop** | `hashtag`, `hashtag_detail`, `trending`, `feed_categories`, `hot_list`, `product_search`, `reviews` (+ shop lookup) | `topic_id` / `keyword` / `product_id` / `[]` | **`$5.556 / 1K`** (`$0.005556/call`) |
| **PGY Creator Marketplace** | `pgy_content_square` | `keyword` | **`$16.00 / 1K`** (`$0.016000/call`) |
| **Video Speech-to-Text** | `transcript` | `url` | **`$16.67 / 1K`** (`$0.016667/call`) |

## 2. Live Execution Receipts (`2026-12-23 10:40 SGT`)

Every call below ran uncached against `https://api.everyinfra.com`:

| Test Call | HTTP | Latency | Request ID | Billed (USD) | Output |
|---|---:|---:|---|---:|---|
| `POST /xiaohongshu/search` (`"query"` mistake) | `422` | `<0.2s` | `req_0c44795a2c1343bc` | **`$0.00`** | `missing required param: keyword` |
| `POST /xiaohongshu/search` (`keyword="护肤"`) | `200` | `0.62s` | `req_6aa115d64bf84c1a` | `$0.005556` | `17` structured notes |
| `POST /xiaohongshu/comments` (`url` from step 1) | `200` | `4.86s` | `req_2f8beb6189474927` | `$0.005556` | `15` buyer comments |
| `POST /xiaohongshu/note` (`url` from step 1) | `200` | `1.67s` | `req_846ea96e5ed54a8c` | `$0.005556` | Full structured note JSON |

## 3. Working 3-Minute Python Script (`search` -> `note` -> `comments`)

```python
import os
import requests

BASE = "https://api.everyinfra.com/api/v1/social/xiaohongshu"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}

# Step 1: Search public notes (required param: `keyword`)
search_resp = requests.post(
    f"{BASE}/search",
    headers=HEADERS,
    json={"keyword": "敏感肌防晒", "sort": "most_commented", "date_range": "last_30_days"},
    timeout=45,
)
search_resp.raise_for_status()
notes = search_resp.json().get("results") or []
print(f"Found {len(notes)} notes")

# Step 2: Pull structured comments on top clean note URL
if notes:
    note_url = notes[0]["url"]
    comments_resp = requests.post(
        f"{BASE}/comments",
        headers=HEADERS,
        json={"url": note_url},
        timeout=45,
    )
    comments_resp.raise_for_status()
    comments = comments_resp.json().get("results") or []
    print(f"Fetched {len(comments)} comments from {note_url}")
```

For no-code orchestration, install our official verified **`n8n-nodes-everyinfra@0.2.3`** integration ([video walkthrough](https://www.youtube.com/watch?v=cTf6dlsvXG0)) to chain `xiaohongshu/search` directly into `xiaohongshu/comments_batch` and Google Sheets in 3 minutes.

## 4. Quickstart Links & Console

- **Step-by-Step 3-Min Guide**: [Xiaohongshu API 3-Minute Quickstart](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-c-b5)
- **Xiaohongshu Endpoint Reference**: [everyinfra.com/en/xiaohongshu-api](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-c-b5)
- **Full 145-Platform Docs & Pricing**: [Docs (`1,274` capabilities)](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b5) · [USD Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b5) · [Create API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b5&ui_locales=en)

---

*Canonical guide: [Xiaohongshu API 3-Minute Quickstart](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-c-b5). Verified against live production catalog on Dec 23, 2026.*
