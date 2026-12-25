---
title: "Douyin Hotspot Billboard API: 8 Redianbao REST Endpoints Audited"
slug: douyin-redianbao-billboard-api-alternative
canonical_url: https://everyinfra.com/en/blog/douyin-redianbao-billboard-api-alternative
hashnode_url: https://everyinfra.hashnode.dev/douyin-redianbao-billboard-api-alternative
synced_at: 2026-12-23T01:23:37+08:00
---

> **Verified Live Benchmark & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,269` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Douyin Hotspot Billboard API: 8 Redianbao REST Endpoints Audited](https://everyinfra.com/en/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **中文完整版:** [everyinfra.com/blog/douyin-redianbao-billboard-api-alternative](https://everyinfra.com/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **Edición en Español:** [everyinfra.com/es/blog/douyin-redianbao-billboard-api-alternative](https://everyinfra.com/es/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **日本語完全版:** [everyinfra.com/ja/blog/douyin-redianbao-billboard-api-alternative](https://everyinfra.com/ja/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **Free Zero-Login Utility:** [Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html?ref=c1-hashnode-d-b3) · [Generate PAYG API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) · [Search & SEO Hub (`94` Capabilities)](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)

> Primary engineering documentation in [`ra1nzzz/stepwork-hotspot-mcp`](https://github.com/ra1nzzz/stepwork-hotspot-mcp) states that Douyin Redianbao (`douhot.douyin.com`) offers no public API—its micro-frontend SPA locks data behind logged-in XHR calls carrying `a_bogus` signatures and enterprise-gated Douyin Open Platform scopes, while unknown SPA routes (such as `/low_fans`) return `HTTP 200` fake-`404` HTML pages loaded with `kura-cloud.zijieapi.com` module manifests that trick shape-based parsers into mistaking package metadata for chart entries. Meanwhile, the official [Douyin Open Platform Service Market](https://developer.open-douyin.com/service-market/market-detail/6987697226332099597) confirms that Douyin Redianbao was rebranded to Local Services Hotspot Center by Beijing Douyin Technology Co., Ltd. as a free creator web utility with no unauthenticated JSON export endpoint.

Keyword tracking shows `515` Bing search impressions alongside `170` monthly searches at zero competition (`KD=0`) in DataForSEO's [Google Ads Search Volume API](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) for Douyin Redianbao tooling, echoed internationally by teams searching for a `Douyin hotspot billboard API`. Most engineering teams hit the same bottleneck: product analysts and AI agents want programmatic access to low-follower viral works, high-completion videos, rising topics, and 14-day search trends, yet browser-based Playwright [CDP](https://playwright.dev/docs/api/class-browsertype) hooks intercepting `/douhot/v1/material/video_billboard` still require manual QR-code login on an open desktop browser and `3-8s` per SPA load, while official Douyin Open Platform endpoints demand enterprise verification and per-creator authorization approval.

At `12:34 SGT` on `December 21, 2026` (`2026-12-21 12:34` Singapore time), we ran live production checks against **EveryInfra** and cross-checked [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) and [`/openapi/douyin.json`](https://api.everyinfra.com/openapi/douyin.json) (`OpenAPI v2.0.0`). Behind one Bearer key covering **`145` platforms, `1,269` data capabilities, and `17` search tools**, [Douyin API](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) exposes `62` endpoints including **`8` dedicated `billboard_*` REST endpoints** at **`$0.000806` per call (`$0.806 / 1K`)** and [`douyin/trending_history`](https://everyinfra.com/en/douyin-api/trending_history?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) at **`$0.000792` per call (`$0.792 / 1K`)**: [`billboard_high_completion`](https://everyinfra.com/en/douyin-api/billboard_high_completion?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) returned `50` rows in `0.755s`, [`billboard_low_fan_explosion`](https://everyinfra.com/en/douyin-api/billboard_low_fan_explosion?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) returned `50` rows in `1.991s` with `play_count`, `like_rate`, `new_follower_count`, and a 24-hour `next_page_token`, [`billboard_search_hot`](https://everyinfra.com/en/douyin-api/billboard_search_hot?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) delivered `50` keywords with 14-day daily `search_trend` arrays, [`billboard_rise_list`](https://everyinfra.com/en/douyin-api/billboard_rise_list?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) exposed hourly `hot_trend` trajectories, and malformed enums triggered `HTTP 422` in `0.162s-0.194s` before billing (`$0.00`). Prepaid balances start at `$10` USD, never expire, share access with [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3), and can be scoped immediately via [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) and [Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3#quickstart).

| Evaluation Dimension (`Dec 21, 2026`) | Douyin Redianbao Web UI (`douhot.douyin.com`) | Douyin Service Market Web Tool (Experience Tier) | Chrome CDP Session Reuse (`Playwright` / `stepwork-hotspot-mcp`) | EveryInfra `8` Douyin Billboard REST + History APIs |
| --- | --- | --- | --- | --- |
| **Official Role & Runtime** | Creator-facing micro-frontend SPA driven by logged-in browser state | Published by Beijing Douyin Technology Co., Ltd.; listed as permanent free Experience web tool | Requires launching `--remote-debugging-port=9222`, manual QR scan, and intercepting `/douhot/v1/material/video_billboard` | Stateless server-side `POST /api/v1/social/douyin/{action}` returning structured JSON |
| **Auth, Signatures & Compliance Gates** | Mandatory Douyin account login plus dynamic `a_bogus` XHR signing | No zero-barrier batch JSON API; Open Platform analytics require enterprise/government registration | Tied to live desktop browser session; unknown SPA routes return `HTTP 200` fake `404` HTML with `kura-cloud.zijieapi.com` payloads | Single `Authorization: Bearer` header; **zero QR logins, zero cookies, zero `a_bogus` maintenance** |
| **Latency & Pagination Depth** | Interactive manual dashboard browsing | Designed for human clicks inside browser workspace | `3-8s` per SPA chart render, sensitive to micro-frontend bundle and network timing | `billboard_high_completion` **`0.755s`** (`50`), `low_fan_explosion` **`1.991s`** (`50`), `trending_history` **`1.011s`**; `next_page_token` paginates up to `~1,000` items/board |
| **Metrics & Time-Series Granularity** | Visualizes play stats, like ratios, search terms, and calendars | Focused on local services creator trend interpretation | Requires custom JSON cleaning and filtering out `api.feelgood.cn` / manifest artifacts | Native `play_count`, `like_rate`, `new_follower_count`, 14-day `search_trend`, hourly `hot_trend`, and 24h snapshot tracking |
| **Pricing & Failure Guardrails** | Free web usage; unsuitable for headless server cron jobs | Listed free in UI; no programmatic API billing surface | OSS code (`AGPL-3.0-or-later`), operational cost in desktop browser uptime and QR re-auth | `8` billboards **`$0.000806`/call (`$0.806/1K`)**; `trending_history` **`$0.000792`/call (`$0.792/1K`)**; `HTTP 422` validation blocks at **`$0.00`** |

> ****Verified `2026-12-21 12:34 SGT` Douyin Billboard REST Receipts****
>
> - **Sub-second to 2-second viral & completion charts**: `douyin/billboard_high_completion` (`req_6b0653dec3ae479b`) delivered `50` rows in **`0.755s`** and `douyin/billboard_low_fan_explosion` (`req_3bf64be9463b4242`) delivered `50` rows in **`1.991s`**, each settling at **`$0.000806`** (`$0.806 / 1K`) with `24h` `next_page_token` cursors and real playback figures (`24,509,977` and `17,159,257` views on rank-1 samples).
> - **Built-in 14-day search trends & hourly rising tracks**: `douyin/billboard_search_hot` (`req_267606747d644773`, `17.686s`, `$0.000806`) returned `50` rising keywords with 14-day `search_trend` curves (rank-1 keyword `"Wen Wang"` climbed from `496,750` on `December 7, 2026` to `310,127,830` on `December 20, 2026`), while `douyin/billboard_rise_list` (`req_819360f5c4ad475d`, `8.758s`, `10` rows, `$0.000806`) and `douyin/trending_history` (`req_f723e2fcd2004cae`, `1.011s`, `10` rows, `$0.000792`) delivered hourly `hot_trend` points and `196` historical snapshots.
> - **Unified sub-board toggle on video hot chart**: `douyin/billboard_video_hot` (`req_8c608227a02a46fe`, `12.881s`, `10` rows, `$0.000806`) switches seamlessly across `board="all"`, `follower_growth`, and `like_rate`.
> - **Dual `HTTP 422` pre-billing protection at `$0.00`**: Passing invalid `"time_window": "24h"` (`req_a910d4ae2aaa46a6`, `0.194s`) or an unknown `board` (`req_13dc5f345e1a4aa3`, `0.162s`) returned schema guidance before any balance deduction (`$0.00`).

![Bar chart comparing December 21, 2026 live REST latency in seconds and per-1K USD rates across EveryInfra Douyin billboard endpoints: 422 guard rejects in 0.16s ($0), billboard_high_completion finishes in 0.76s (50 rows at $0.81/1K), trending_history finishes in 1.01s (10 rows at $0.79/1K), billboard_low_fan_explosion finishes in 1.99s (50 rows at $0.81/1K), billboard_rise_list finishes in 8.76s (10 rows at $0.81/1K), and billboard_search_hot finishes in 17.69s (50 rows at $0.81/1K).](https://everyinfra.com/articles/douyin-redianbao-billboard-api-alternative/fig-01-redianbao-billboard-latency-vs-cost.en.light.svg)

*Live December 21, 2026 Douyin billboard REST latency (seconds) and USD rates: 422 guard 0.16s ($0), high_completion 0.76s (50 rows, $0.81/1K), trending_history 1.01s (10 rows, $0.79/1K), low_fan_explosion 1.99s (50 rows, $0.81/1K), rise_list 8.76s (10 rows, $0.81/1K), and search_hot 17.69s (50 rows, $0.81/1K).*

![December 21, 2026 12:34 SGT EveryInfra Douyin billboard live receipt screenshot collage showing HTTP 200 responses for billboard_low_fan_explosion req_3bf64be9463b4242 (1.991s, 50 rows, $0.000806), billboard_high_completion req_6b0653dec3ae479b (0.755s, 50 rows, $0.000806), billboard_search_hot req_267606747d644773 (17.686s, 50 keywords with 14d trend), and trending_history req_f723e2fcd2004cae (1.011s, 196 snapshots, $0.000792), alongside HTTP 422 pre-charge blocks req_13dc5f345e1a4aa3 (0.162s) and req_a910d4ae2aaa46a6 (0.194s, $0.000000).](https://everyinfra.com/articles/douyin-redianbao-billboard-api-alternative/img-01-douyin-billboard-live-receipts.webp)

*Live December 21, 2026 12:34 SGT production receipts: cookie-free Douyin billboard REST calls return HTTP 200 while malformed enums fail pre-billing in 0.16s-0.19s at $0.* [EveryInfra Dec 21, 2026 live receipts and pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)

Replacing Playwright CDP listeners with a stateless REST pipeline comes down to three defensive client habits: validate `time_window` (`1h`, `1d`, `3d`, `7d`) and `board` locally to skip avoidable `422` round trips, chain `next_page_token` unchanged into `page_token` (valid for `24` hours, up to `~1,000` works per board) without mutating other query parameters, and attach an `Idempotency-Key` header so `429`/`503` `Retry-After` retries never double-bill. The [`httpx`](https://pypi.org/project/httpx/) script below runs both paginated low-follower discovery and 14-day `search_trend` mover extraction, with a single-line `curl` check in the header comments:

```text
import os
import time
import uuid
import httpx

# Quick single-call curl verification (low-follower viral 1d chart; $0.000806/call):
# curl -sS -X POST https://api.everyinfra.com/api/v1/social/douyin/billboard_low_fan_explosion \
#   -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
#   -H "Content-Type: application/json" \
#   -d '{"time_window":"1d"}'

GATEWAY = "https://api.everyinfra.com/api/v1/social/douyin"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}
VALID_WINDOWS = {"1h", "1d", "3d", "7d"}
VALID_HISTORY_BOARDS = {"hotspot", "entertainment", "social", "challenge"}


def post_douyin(client: httpx.Client, action: str, payload: dict, retries: int = 3) -> dict:
    window = payload.get("time_window")
    if window is not None and window not in VALID_WINDOWS:
        raise ValueError(f"Invalid time_window={window!r}; expected {sorted(VALID_WINDOWS)} (avoids HTTP 422)")
    if action == "trending_history":
        board = payload.get("board", "hotspot")
        if board not in VALID_HISTORY_BOARDS:
            raise ValueError(f"Invalid board={board!r}; expected {sorted(VALID_HISTORY_BOARDS)}")

    # Reuse Idempotency-Key across retries so timeout replays within 24h never bill twice
    idem_key = str(uuid.uuid4())
    for attempt in range(1, retries + 1):
        resp = client.post(
            f"{GATEWAY}/{action}",
            headers={**HEADERS, "Idempotency-Key": idem_key},
            json=payload,
            timeout=60.0,
        )
        if resp.status_code == 200:
            return resp.json()
        if resp.status_code in (401, 402, 422):
            err = resp.json().get("error", {})
            raise ValueError(f"Non-retryable {resp.status_code} ({err.get('code')}): {err.get('message')}")
        if resp.status_code in (429, 503) and attempt < retries:
            err = resp.json().get("error", {}) if resp.content else {}
            delay = float(resp.headers.get("Retry-After") or err.get("retry_after") or (2 ** attempt))
            time.sleep(min(delay, 15.0))
            continue
        resp.raise_for_status()
    raise RuntimeError(f"Exhausted retries on douyin/{action}")


def fetch_billboard_pages(client: httpx.Client, action: str, base_params: dict, max_pages: int = 3) -> list[dict]:
    rows: list[dict] = []
    params = dict(base_params)
    for _ in range(max_pages):
        data = post_douyin(client, action, params)
        page_rows = data.get("results") or []
        rows.extend(page_rows)
        next_token = data.get("next_page_token") or (page_rows[0].get("next_page_token") if page_rows else None)
        if not next_token:
            break
        # Keep non-cursor parameters identical when passing next_page_token (24h TTL)
        params = {**base_params, "page_token": next_token}
    return rows


def extract_14d_search_movers(client: httpx.Client, min_growth_ratio: float = 5.0) -> list[dict]:
    data = post_douyin(client, "billboard_search_hot", {})
    movers = []
    for row in data.get("results") or []:
        trend = row.get("search_trend") or []
        if len(trend) >= 2 and trend[0].get("value", 0) > 0:
            start_v = float(trend[0]["value"])
            end_v = float(trend[-1]["value"])
            ratio = round(end_v / start_v, 2)
            if ratio >= min_growth_ratio:
                movers.append({
                    "rank": row.get("rank"),
                    "keyword": row.get("keyword"),
                    "start_date": trend[0]["date"],
                    "end_date": trend[-1]["date"],
                    "growth_x": ratio,
                    "hot_value": row.get("hot_value"),
                })
    return sorted(movers, key=lambda x: x["growth_x"], reverse=True)


if __name__ == "__main__":
    with httpx.Client() as client:
        viral = fetch_billboard_pages(client, "billboard_low_fan_explosion", {"time_window": "1d"}, max_pages=2)
        search_movers = extract_14d_search_movers(client)
        hist = post_douyin(client, "trending_history", {"board": "hotspot", "hours": 24, "limit": 10})
        print("low_fan_rows:", len(viral), "movers:", search_movers[:3], "history_rows:", len(hist.get("results", [])))
```

## How Do EveryInfra's 8 Douyin Billboard Endpoints Compare on Params, Page Caps, and Live Receipts?

Inspecting [`openapi/douyin.json`](https://api.everyinfra.com/openapi/douyin.json) (`v2.0.0`, `62` Douyin endpoints) alongside `December 21, 2026` gateway receipts shows how EveryInfra structures the entire Redianbao surface into `8` modular `billboard_*` endpoints plus [`douyin/trending_history`](https://everyinfra.com/en/douyin-api/trending_history?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3). The table below maps every parameter rule, page limit, USD rate, and verified `req_*` receipt from `12:34 SGT` (five billboards, `trending_history`, and two `422` guards were probed directly in this run; the remaining three endpoints are documented verbatim from `OpenAPI v2.0.0` and marked as unprobed in this batch):

| Endpoint (`POST /api/v1/social/douyin/...`) | Required & Optional Params | Page Cap & Pagination Window | Per-Call / Per-1K USD | `2026-12-21 12:34 SGT` Live Receipt & Output Shape |
| --- | --- | --- | --- | --- |
| [`billboard_low_fan_explosion`](https://everyinfra.com/en/douyin-api/billboard_low_fan_explosion?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | Optional: `time_window` (`1h`/`1d` default/`3d`/`7d`), `keyword`, `page_token` | Up to `50` rows/page; `24h` `next_page_token` up to `~1,000` works/board | **`$0.000806`** (**`$0.806 / 1K`**) | `req_3bf64be9463b4242` · `HTTP 200` · **`1.991s`** · `50` rows with `play_count`, `like_rate`, `new_follower_count` |
| [`billboard_high_completion`](https://everyinfra.com/en/douyin-api/billboard_high_completion?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | Optional: `time_window` (`1h`/`1d` default/`3d`/`7d`), `keyword`, `page_token` | Up to `50` rows/page; `24h` `next_page_token` up to `~1,000` works/board | **`$0.000806`** (**`$0.806 / 1K`**) | `req_6b0653dec3ae479b` · `HTTP 200` · **`0.755s`** · `50` rows; top work has `author_follower_count: 8,617`, `24,509,977` plays |
| `billboard_video_hot` | Optional: `board` (`all` default/`follower_growth`/`like_rate`), `time_window`, `keyword`, `page_token` | Up to `50` rows/page; `next_page_token` (may return fewer than `50` after filtering) | **`$0.000806`** (**`$0.806 / 1K`**) | `req_8c608227a02a46fe` · `HTTP 200` · **`12.881s`** · `10` rows covering all-up, follower-growth, and like-rate charts |
| [`billboard_search_hot`](https://everyinfra.com/en/douyin-api/billboard_search_hot?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | Optional: `time_window` (`1h`/`1d` default/`3d`/`7d`), `keyword`, `page_token` | Up to `50` search terms/page; `next_page_token` continuation | **`$0.000806`** (**`$0.806 / 1K`**) | `req_267606747d644773` · `HTTP 200` · **`17.686s`** · `50` rows; includes `14`-day `search_trend` (`496,750` -> `310,127,830` on rank `1`) |
| [`billboard_rise_list`](https://everyinfra.com/en/douyin-api/billboard_rise_list?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | Optional: `keyword`, `page_token` | Up to `50` rising trends/page; `next_page_token` continuation | **`$0.000806`** (**`$0.806 / 1K`**) | `req_819360f5c4ad475d` · `HTTP 200` · **`8.758s`** · `10` rows with `rank_change`, `topic_id`, `category`, hourly `hot_trend` |
| `billboard_topic_hot` | Optional: `time_window` (`1h`/`1d` default/`3d`/`7d`), `keyword`, `page_token` | Up to `50` hashtags/page; `24h` `next_page_token` up to `~1,000` topics | **`$0.000806`** (**`$0.806 / 1K`**) | Verified in `OpenAPI v2.0.0` (`hashtag_id`, `daily_trend` up to 14d, `total_view_count`, `average_view_count`; unprobed in Dec 21 batch) |
| `billboard_challenge_hot` | No parameters required (single-shot board fetch) | Up to `50` trending challenges/call; no pagination | **`$0.000806`** (**`$0.806 / 1K`**) | Verified in `OpenAPI v2.0.0` (`rank`, `title`, `topic_id`, `hot_value`, `video_count`, `hot_trend`; unprobed in Dec 21 batch) |
| `billboard_account_search` | **Required:** `keyword`; optional `page_token` | Up to `30` accounts/page (short pages do not signal end); `24h` cursor | **`$0.000806`** (**`$0.806 / 1K`**) | Verified in `OpenAPI v2.0.0` (`user_id`, `nickname`, `url`, `follower_count`, `like_count`, `video_count`; unprobed in Dec 21 batch) |
| [`trending_history`](https://everyinfra.com/en/douyin-api/trending_history?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | Optional: `board` (`hotspot` default/`entertainment`/`social`/`challenge`), `hours` (`1-168`, default `24`), `limit` | Returns tracked topics for window; `limit` trims output only without lowering per-call fee | **`$0.000792`** (**`$0.792 / 1K`**) | `req_f723e2fcd2004cae` · `HTTP 200` · **`1.011s`** · `10` rows; top keyword spans `196` snapshots (`best_rank: 1`, peak `12,424,282`) |
| Pre-billing validation (`422`) | Invalid `"time_window": "24h"` or invalid `board` string | Rejected immediately with valid enum list and catalog pointer | **`$0.00`** (`$0` deducted) | `req_a910d4ae2aaa46a6` (`0.194s`) & `req_13dc5f345e1a4aa3` (`0.162s`), both returning `invalid_value` and `"Nothing was charged."` |

Two practical scheduling rules stand out when comparing the six latency bars (`0.16s` to `17.69s`). First, `billboard_high_completion` (`0.755s`), `trending_history` (`1.011s`), and `billboard_low_fan_explosion` (`1.991s`) respond fast enough for synchronous UI dashboards and 15-minute cron jobs. Second, `billboard_search_hot` (`17.686s`) and `billboard_video_hot` (`12.881s`) assemble `14`-day nested arrays or multi-metric video rows in a single shot, so clients should maintain a `30s-60s` read timeout instead of aggressive `5s` defaults that drop healthy responses.

## Why Do `douhot.douyin.com` Scrapers and CDP Browser Hooks Break in Automated Pipelines?

Engineers looking for a `Douyin hotspot billboard API` typically exhaust three dead ends before settling on managed REST endpoints. Direct HTTP requests to `douhot.douyin.com` stall immediately on dynamic `a_bogus` XHR signatures and QR-authenticated session cookies. Checking the official [Douyin Open Platform](https://open.douyin.com/) reveals the second wall: the [Service Market listing](https://developer.open-douyin.com/service-market/market-detail/6987697226332099597) rebranded Redianbao into the Local Services Hotspot Center (`4.9` rating, `999+` reviews, permanent free Experience tier), which remains a browser UI for creators rather than an automated JSON service. Digging further into Douyin's [Developer Type & Permission Guide](https://open.douyin.com/platform/resource/docs/accession-guide/type-and-permission), [app-scoped token auth Login Rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/sdk/mobile-app/permission/overall-permission), and [User Interaction Data](https://developer.open-douyin.com/capacity-center-page/capacity-detail/7180284622729658424) capability shows that official data scopes limit eligibility to registered enterprises and public institutions, prohibit building external data-analytics services, enforce `15`-day `access_token` / `30`-day `refresh_token` lifecycles, and only return stats for creators who individually authorize your app.

That gap pushed open-source tools like [`ra1nzzz/stepwork-hotspot-mcp`](https://github.com/ra1nzzz/stepwork-hotspot-mcp) toward [Chrome DevTools Protocol (CDP)](https://chromedevtools.github.io/devtools-protocol/) session hooking: launching Chrome or Edge with `--remote-debugging-port=9222`, manually scanning the QR code, and attaching [Playwright](https://playwright.dev/docs/api/class-browsertype) `connect_over_cdp` to sniff `/douhot/v1/material/video_billboard`. While clever for local desktop use, four structural flaws prevent CDP hooking from scaling in backend production:

1. **HTTP `200` fake-`404` SPA responses and manifest contamination**: As documented in `stepwork-hotspot-mcp`, unknown Redianbao SPA routes (such as `/low_fans`) still answer with `HTTP 200` while triggering fetches to `kura-cloud.zijieapi.com` (micro-frontend registry) and `api.feelgood.cn` (survey JSON). Because both contain lists of dictionaries with a `name` key, naive JSON shape checks ingest registry payloads as trending topics.
1. **Manual QR session dependency and tab-hijacking risk**: CDP reuse cannot self-heal inside headless Linux workers once a cookie expires, and attaching to `context.pages[0]` risks overwriting active user tabs unless isolated pages are opened and torn down carefully.
1. **`3-8s` SPA render overhead and UI churn**: Aggregated views such as `/square/hotspot?active_tab=hotspot_all` wait on client-side rendering across three parallel XHRs (`3-8s`), making headless automation brittle whenever byte-dance frontend bundles reorganize route query keys.
1. **Disconnected creator & video follow-up workflows**: Trend discovery rarely stops at the chart row—analysts quickly need creator profiles, full post histories, and comments. For deeper account and legacy scraper migration patterns, check our audits on [Douyin user profile & video detail APIs](https://everyinfra.com/en/blog/douyin-user-profile-video-detail-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) and [f2 & MediaCrawler Douyin alternatives](https://everyinfra.com/en/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3).

## How Can You Combine `play_count`, 14-Day `search_trend`, and Hourly `hot_trend` Signals?

Unlike generic Douyin keyword search—where [EveryInfra's Douyin catalog](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) explicitly warns that `view_count` is typically null or `0`—the Redianbao video chart endpoints expose platform-verified playback and follower conversion metrics directly in every row:

- **Spot breakout creative formats with low follower ceilings**: On `December 21, 2026`, row `1` of `billboard_low_fan_explosion` (`req_3bf64be9463b4242`, `id=7717938755751363706`, posted `December 11, 2026`) belonged to an account with only **`10,588` followers**, yet accumulated **`17,159,257` plays**, **`1,343,941` likes** (`like_rate: 0.078322` = **`7.83%`**), and **`4,906` new followers** (`follower_growth_rate: 0.000285`). Similarly, rank `1` of `billboard_high_completion` (`req_6b0653dec3ae479b`, `id=7718341949442396155`, posted `December 12, 2026`) came from an **`8,617`-follower** creator pulling **`24,509,977` plays**, **`1,315,801` likes** (`like_rate: 0.053684`), and **`4,074` new followers**. Ranking rows by `like_rate` and `new_follower_count / author_follower_count` pinpoints viral hooks independent of account authority, while downloading `video_url` and `cover_image_url` promptly avoids CDN signature expiration.
- **Separate 14-day compounding search demand from one-day noise**: In `req_267606747d644773` (`billboard_search_hot`), rank `1` term `"Wen Wang"` delivered a `14`-day daily `search_trend` array spanning `December 7, 2026` through `December 20, 2026`, climbing from **`496,750`** to `3,799,126` (`December 12, 2026`), jumping to `144,136,048` (`December 13, 2026`), and peaking at **`310,127,830`** (`December 20, 2026`)—a **`~624x` expansion** in two weeks.
- **Track intraday pulse speed vs multi-day staying power**: In `req_819360f5c4ad475d` (`billboard_rise_list`), rank `1` (`topic_id: "2822527"`, `category: "Sports"`, `rank_change: 0.5`, `video_count: 5`) logged hourly `hot_trend` progression on `December 21, 2026` from `4,823,533` (`00:00Z`) to `9,398,438` (`02:00Z`) and `8,601,590` (`04:00Z`). Pairing that with `trending_history` (`req_f723e2fcd2004cae`, `hours=24`) revealed `"Where to watch New Year's Eve fireworks"` holding `is_on_board: true` across **`196` snapshots** between `December 20, 2026 04:38Z` and `December 21, 2026 04:33Z` with `best_rank: 1` and `peak_hot_value: 12,424,282`—separating durable campaign topics from 2-hour spikes.

## What Does Monthly Spend Look Like at `10K`, `100K`, and `1M` Calls, and When Should You Keep Official Tools?

EveryInfra bills strictly in prepaid USD starting at **`$10` USD** with zero monthly subscriptions and non-expiring balances. API calls bill at flat catalog list price, while single top-ups add non-expiring bonus credit (**`$100 -> +$10`**, **`$500 -> +$75`**, **`$1,000 -> +$200`**, **`$3,000 -> +$750`**, and **`$5,000 -> +$1,500`**), and error payloads follow [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) and [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) (`HTTP 422` & `429` `Retry-After`) so failed parameter validation costs `$0.00`. Modeling an `80%` billboard (`$0.000806`/call) plus `20%` `trending_history` (`$0.000792`/call) mix (**all monthly figures marked `est.`**):

| Monthly Volume (`80%` Billboard `$0.806/1K` + `20%` History `$0.792/1K`) | EveryInfra Blended Spend (USD, Est.) | Max Output Capacity (Est.) | Self-Hosted Chrome CDP + QR Login Overhead (Est.) | Operational Takeaway |
| --- | --- | --- | --- | --- |
| **Starter (`10,000` calls/mo)** | `8,000×$0.000806 + 2,000×$0.000792` = **`$8.03`** (`$10` leaves `$1.97` permanently, est.) | Up to `~400K` ranked videos/terms + history rows (est.) | Requires `1` persistent desktop browser instance plus manual QR recovery on session drops (est.) | Single `$10` deposit covers month 1 monitoring |
| **Growth BI (`100,000` calls/mo)** | `80,000×$0.000806 + 20,000×$0.000792` = **`$80.32`** (zero seat or monthly fees, est.) | Up to `~4M` ranked videos/terms with 14-day series (est.) | High-click loops risk multi-device logout prompts and manual account rotation (est.) | Sub-`$100`/mo automation without browser daemon maintenance |
| **Data Warehouse (`1,000,000` calls/mo)** | **`$803.20`** list spend (`$1,000` single top-up yields `$1,200` balance w/ `+$200` bonus, est.) | Up to `~40M` multi-chart & snapshot records (est.) | Demands ongoing anti-bot engineering for `a_bogus` and SPA DOM shifts (est.) | Single top-up bonus credit (`$100->+$10` to `$5K->+$1,500`) across `145` platforms |

Two practical workflows should stay on first-party Douyin surfaces: solo creators checking trends manually once a week can browse the free Local Services Hotspot Center web UI with zero code, and agencies managing authorized first-party brand accounts should integrate [Douyin Open Platform's official app-scoped token auth APIs](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/common-solution) for private conversion stats and comment replies. Whenever your stack feeds automated dashboards, warehouses, or multi-platform agents across [Douyin API](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) and [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3), review [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) and mint a spending-capped Bearer key in [Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3#quickstart).

## FAQ

### Does Douyin Redianbao (Local Services Hotspot Center) offer an official REST API?

No public unauthenticated REST API exists for external developers. As verified on the [Douyin Service Market](https://developer.open-douyin.com/service-market/market-detail/6987697226332099597) and [`ra1nzzz/stepwork-hotspot-mcp`](https://github.com/ra1nzzz/stepwork-hotspot-mcp), the free Experience tier is a creator-facing browser SPA protected by `a_bogus` signatures, while official Open Platform [User Interaction Data](https://developer.open-douyin.com/capacity-center-page/capacity-detail/7180284622729658424) requires enterprise status, per-user app-scoped token auth consent, and prohibits commercial analytics services.

### How many items do EveryInfra's 8 Douyin billboard endpoints return per call, and how does pagination work?

`billboard_challenge_hot` returns up to `50` challenges in one non-paginated call and `billboard_account_search` returns up to `30` accounts per page, while `billboard_low_fan_explosion`, `billboard_high_completion`, `billboard_video_hot`, `billboard_search_hot`, `billboard_rise_list`, and `billboard_topic_hot` return up to `50` rows per page (short pages can occur when Douyin filters works and do not indicate end-of-list). Pass `next_page_token` into `page_token` unchanged within `24` hours to page up to `~1,000` works per chart.

### Do invalid `time_window` values like `"24h"` consume balance when returning `HTTP 422`?

No. Video, search, and topic billboard endpoints strictly accept `1h`, `1d` (default), `3d`, or `7d`. Both `December 21, 2026` live probes sending invalid enums (`req_a910d4ae2aaa46a6` in `0.194s` and `req_13dc5f345e1a4aa3` in `0.162s`) were rejected pre-billing with `invalid_value`, schema examples, and `$0.00` deducted.

### Why use `billboard_*` video charts alongside standard `douyin/search`?

Standard Douyin search results omit real play counts (`view_count` is generally null or `0`), whereas `billboard_low_fan_explosion`, `billboard_high_completion`, and `billboard_video_hot` return platform-reported `play_count`, `like_rate`, `new_follower_count`, and `follower_growth_rate`. Combining chart discovery with [Douyin API](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) video details and transcripts builds a complete creative intelligence loop.

Third-party pricing, repository status, and open-platform eligibility terms remain subject to each vendor's official pricing and documentation pages.

Verification note: Drafted with AI assistance and verified line by line by engineering against primary sources and live production logs. Douyin Redianbao's lack of a public API, `a_bogus` XHR signing, Playwright CDP `/douhot/v1/material/video_billboard` interception, and fake `200`/`404` SPA payloads (`kura-cloud.zijieapi.com` and `api.feelgood.cn`) were verified in `ra1nzzz/stepwork-hotspot-mcp`; the Local Services Hotspot Center rebrand and free Experience tier were verified on `developer.open-douyin.com`; enterprise restrictions and app-scoped token auth token lifetimes (`15d`/`30d`) were verified on `open.douyin.com` and `developer.open-douyin.com`; keyword demand (`515` Bing impressions, `170` DataForSEO monthly searches, `KD=0`) reflects primary search tracking; EveryInfra's platform stats (`145` platforms, `1,269` capabilities, `17` search tools), `OpenAPI v2.0.0` `8`-billboard specs, and all `8` production receipts (`req_3bf64be9463b4242`, `req_6b0653dec3ae479b`, `req_267606747d644773`, `req_8c608227a02a46fe`, `req_819360f5c4ad475d`, `req_f723e2fcd2004cae`, `req_a910d4ae2aaa46a6`, `req_13dc5f345e1a4aa3`) were captured at `2026-12-21 12:34 SGT`; monthly TCO columns are estimates (`est.`).

## References

1. GitHub `ra1nzzz/stepwork-hotspot-mcp`, "STEPWORK Hotspot MCP Server (Douyin Redianbao `douhot.douyin.com` no public API, `a_bogus` XHR & CDP workflow)", verified `2026-12-21`, [https://github.com/ra1nzzz/stepwork-hotspot-mcp](https://github.com/ra1nzzz/stepwork-hotspot-mcp)
1. Douyin Open Platform Service Market, "Local Services Hotspot Center (formerly Douyin Redianbao, Experience tier free, Beijing Douyin Technology Co., Ltd.)", verified `2026-12-21`, [https://developer.open-douyin.com/service-market/market-detail/6987697226332099597](https://developer.open-douyin.com/service-market/market-detail/6987697226332099597)
1. Douyin Open Platform, "Developer Portal & Capability Directory", verified `2026-12-21`, [https://open.douyin.com/](https://open.douyin.com/)
1. Douyin Open Platform Docs, "User Types and Permission Rules (Self-developed, Service Providers & Enterprise Accounts)", verified `2026-12-21`, [https://open.douyin.com/platform/resource/docs/accession-guide/type-and-permission](https://open.douyin.com/platform/resource/docs/accession-guide/type-and-permission)
1. Douyin Open Platform Docs, "Login & Authorization (app-scoped token auth `15`-day `access_token` & `30`-day `refresh_token`)", verified `2026-12-21`, [https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/sdk/mobile-app/permission/overall-permission](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/sdk/mobile-app/permission/overall-permission)
1. Douyin Open Platform Capability Center, "User Interaction Data (Enterprise/Institution Eligibility & Data-Service Prohibition)", verified `2026-12-21`, [https://developer.open-douyin.com/capacity-center-page/capacity-detail/7180284622729658424](https://developer.open-douyin.com/capacity-center-page/capacity-detail/7180284622729658424)
1. Douyin Open Platform Docs, "Capability Overview (App Permissions & Capability Lab)", verified `2026-12-21`, [https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/common-solution](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/common-solution)
1. EveryInfra OpenAPI, "Douyin API OpenAPI `v2.0.0` Specification (`/openapi/douyin.json`: `62` Endpoints)", verified `2026-12-21`, [https://api.everyinfra.com/openapi/douyin.json](https://api.everyinfra.com/openapi/douyin.json)
1. EveryInfra Catalog API, "Douyin Live Parameter & Field Reference (`/api/v1/social/catalog?platform=douyin`)", verified `2026-12-21`, [https://api.everyinfra.com/api/v1/social/catalog?platform=douyin](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin)
1. EveryInfra Platform Stats, "`/api/v1/stats.json` (`145` Platforms, `1,269` Data Capabilities, `17` Search Tools)", verified `2026-12-21`, [https://api.everyinfra.com/api/v1/stats.json](https://api.everyinfra.com/api/v1/stats.json)
1. EveryInfra Root OpenAPI, "Unified OpenAPI 3.1 Specification (`/openapi.json`)", verified `2026-12-21`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. IETF RFC 9457, "Problem Details for HTTP APIs", verified `2026-12-21`, [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)
1. IETF RFC 9110, "HTTP Semantics (`Content Semantics` & `Retry-After`)", verified `2026-12-21`, [https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)
1. MDN Web Docs, "HTTP `422 Unprocessable Content` & `429 Too Many Requests`", verified `2026-12-21`, [https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422)
1. PyPI & Playwright Docs, "`httpx` Python HTTP Client & Playwright `BrowserType` Reference", verified `2026-12-21`, [https://pypi.org/project/httpx/](https://pypi.org/project/httpx/)
1. DataForSEO Docs, "Google Ads Search Volume Live API (`170` Monthly Searches, `KD=0`)", verified `2026-12-21`, [https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/)

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Read the complete interactive charts and test live endpoints across **`145` platforms (`1,269` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [中文版](https://everyinfra.com/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [Español](https://everyinfra.com/es/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [日本語](https://everyinfra.com/ja/blog/douyin-redianbao-billboard-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
- [Free Companion Tool: Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html?ref=c1-hashnode-d-b3)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [Get API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
