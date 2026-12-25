---
title: "MediaCrawler & f2 Douyin API Alternatives (62 Endpoints)"
slug: f2-mediacrawler-douyin-api-alternative
canonical_url: https://everyinfra.com/en/blog/f2-mediacrawler-douyin-api-alternative
hashnode_url: https://everyinfra.hashnode.dev/f2-mediacrawler-douyin-api-alternative
synced_at: 2026-12-23T01:22:35+08:00
---

> **Verified Live Benchmark & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,269` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [MediaCrawler & f2 Douyin API Alternatives (62 Endpoints)](https://everyinfra.com/en/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **中文完整版:** [everyinfra.com/blog/f2-mediacrawler-douyin-api-alternative](https://everyinfra.com/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **Edición en Español:** [everyinfra.com/es/blog/f2-mediacrawler-douyin-api-alternative](https://everyinfra.com/es/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **日本語完全版:** [everyinfra.com/ja/blog/f2-mediacrawler-douyin-api-alternative](https://everyinfra.com/ja/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
> - **Free Zero-Login Utility:** [cURL to EveryInfra REST & MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html?ref=c1-hashnode-d-b3) · [Generate PAYG API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) · [Search & SEO Hub (`94` Capabilities)](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)

Data teams running Douyin extraction scripts in production hit two hard breaks by `December 2026`: `NanmiCoder/MediaCrawler` (`71,849` GitHub stars) initiated an archival takedown on `2026-12-05` and finalized orphan commit [`f5a0e810`](https://github.com/NanmiCoder/MediaCrawler/commit/f5a0e810) on `2026-12-08` after a compliance notice, **deleting all historical source code, scripts, and documentation** from its repository (detailed in our [MediaCrawler takedown and replacement audit](https://everyinfra.com/en/blog/mediacrawler-xiaohongshu-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)), leaving zero runnable files upstream; meanwhile, `Johnserf-Seed/f2` (`2,776` stars, Apache-2.0) has had its latest tagged release stuck on [`v0.0.1.7`](https://github.com/Johnserf-Seed/f2/releases/tag/v0.0.1.7) since `2024-12-31`. GitHub Issue `#443` documents `f2.exceptions.api_exceptions.APIResponseError: 403 Forbidden` after fetching just two pages of liked videos, Issue `#435` confirms guest cookies only return page `1` (`20` items), and the project FAQ requires manually copying a full `60+`-key HTTPOnly web Cookie string plus `X-Csrf-Token` from browser DevTools Network headers.

Live production probes recorded on `December 21, 2026` between `12:10 SGT` and `12:18 SGT` alongside the `12:17 SGT` catalog snapshot ([`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json)) show **EveryInfra** consolidating **`145` platforms, `1,269` data capabilities, and `17` search tools** behind a single non-expiring `$10` USD minimum Bearer key. On [Douyin API](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3), **`62` cookie-free endpoints** cover [video details](https://everyinfra.com/en/douyin-api/video?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`douyin/video`), [comments](https://everyinfra.com/en/douyin-api/comments?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`douyin/comments`), [trending charts](https://everyinfra.com/en/douyin-api/trending?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`douyin/trending`), creator analytics, and search: those core endpoints settle at **`$0.000556` per call (`$0.56 / 1K`)**, [Douyin search](https://everyinfra.com/en/douyin-api/search?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`douyin/search`) settles at **`$0.008333` per call (`$8.33 / 1K`)**, and unavailable videos or `HTTP 422` validation errors settle at **`$0.000`**. For a full comparison with Douyin's official developer rules, see our [Douyin Python API paths benchmark](https://everyinfra.com/en/blog/douyin-api-python?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3); teams replacing multi-platform scrapers can also run [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`23` capabilities) on the same key—review USD tiers on [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) and [Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3#quickstart).

![Bar chart comparing December 21, 2026 verified USD cost per 1,000 calls across EveryInfra cookie-free Douyin endpoints: HTTP 422 missing_param and post_unavailable empty refunds sit at $0.000 (0.0), douyin/video sits at $0.56/1K (0.56), douyin/comments sits at $0.56/1K (0.56), douyin/trending sits at $0.56/1K (0.56), and douyin/search sits at $8.33/1K (8.33).](https://everyinfra.com/articles/f2-mediacrawler-douyin-api-alternative/fig-01-douyin-endpoints-per-1k.en.light.svg)

*Verified December 21, 2026 USD cost per 1,000 Douyin calls: $0.000 (0.0) on 422/post_unavailable refunds, $0.56/1K (0.56) on video/comments/trending, and $8.33/1K (8.33) on search.*

1. **MediaCrawler removed 100% of upstream source files**: Only the `README.md` compliance notice and sponsor acknowledgements remain in `NanmiCoder/MediaCrawler`, breaking reproducible `git clone` pipelines and discouraging public forks.
1. **f2 froze at `v0.0.1.7` (`2024-12-31`) with `60+`-key Cookie and `403` walls**: `f2.wiki/faq` requires copying over `60` keys from DevTools Network headers alongside `X-Csrf-Token`, Issue `#435` caps guest sessions at `1` page (`20` videos), and Issue `#443` logs `403 Forbidden` after `2` pages due to edge header checks (`uifid` / `x-tt-argus`).
1. **EveryInfra verified `62` cookie-free Douyin endpoints on `2026-12-21`**: Live receipts recorded `douyin/video` (`req_b19a96d4ace04ac9`, `16.789s`, `$0.000556`), `douyin/comments` (`req_577fc2f3eb31486c`, `10.974s`, `20` rows, `$0.000556`), `douyin/trending` (`req_e4da374d1b5b40fb`, `10.769s`, `rows_per_unit=60`, `$0.000556`), and `douyin/search` (`req_5c551eff32c2474d`, `5.391s`, `10` rows, `$0.008333` = `$8.33/1K`), with `47` of `62` endpoints priced between `$0.56` and `$0.81 / 1K`.
1. **Zero-cost handling for unavailable videos and invalid parameters**: Unavailable Douyin URLs returned `empty_reason: post_unavailable` with `non_billed_empty_response` (`req_87f0c34000314655`, `$0.000`), and missing parameters tripped `HTTP 422 missing_param` in `0.112s` (`req_eac44779d14d4b0d`, `$0.000`), backed by 24-hour `Idempotency-Key` deduplication.

![Production evidence comparison from December 21, 2026: left panels show NanmiCoder/MediaCrawler deleted-code notice and Johnserf-Seed/f2 v0.0.1.7 Issue #443 403 Forbidden errors plus 60+ Cookie key requirement; right panels display EveryInfra live Douyin receipts douyin/video req_b19a96d4ace04ac9 (16.789s, $0.000556), douyin/comments req_577fc2f3eb31486c (10.974s, 20 rows, $0.000556), douyin/trending req_e4da374d1b5b40fb (10.769s, rows_per_unit=60, $0.000556), douyin/search req_5c551eff32c2474d (5.391s, 10 rows, $0.008333), post_unavailable req_87f0c34000314655 ($0.000), and HTTP 422 req_eac44779d14d4b0d (0.112s, $0.000).](https://everyinfra.com/articles/f2-mediacrawler-douyin-api-alternative/img-01-douyin-f2-vs-everyinfra-receipts.webp)

*Primary December 21, 2026 verification collage: MediaCrawler shutdown and f2 403 bottlenecks versus 62-endpoint EveryInfra Douyin REST receipts.* [EveryInfra Dec 21, 2026 live probes & pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)

## MediaCrawler, f2, and EveryInfra 62-Endpoint Architecture & Pricing Matrix

Moving away from local browser automation or brittle Cookie scripts requires auditing source availability, authentication surface, cursor pagination, and full-catalog unit pricing side by side. The matrix below summarizes verified findings across GitHub repositories and EveryInfra's `62`-endpoint [`openapi/douyin.json`](https://api.everyinfra.com/openapi/douyin.json) specification on `December 21, 2026`:

| Dimension (Verified Dec 21, 2026) | EveryInfra (62 Cookie-Free Douyin Endpoints) | Johnserf-Seed/f2 (`v0.0.1.7`) | NanmiCoder/MediaCrawler | Engineering Migration Impact |
| --- | --- | --- | --- | --- |
| **Upstream Source & Maintenance** | Managed REST API with public OpenAPI 3.0 spec (`62` Douyin endpoints) and `/api/v1/stats.json` | Latest release `v0.0.1.7` tagged `2024-12-31`; nearly 2 years without a new release | Discontinued permanently; **all historical code deleted** after compliance notice | Eliminates broken source pulls and unmaintained signers |
| **Authentication & Cookie Ops** | Single `Authorization: Bearer` header; **zero cookies**, no browser runtime, no `X-Csrf-Token` | Manual copy of **`60+` HTTPOnly keys** from DevTools Network headers + `X-Csrf-Token` | Required live QR login / browser session pools and interactive risk checks | Removes DevTools cookie harvesting and session bans |
| **Pagination & `403` Limits** | Server-side `next_page_token` across `user_posts` (`<=100` rows), `comments` (`20` rows), `search` | Issue `#435` caps guest cookies at page `1` (`20` rows); Issue `#443` hits **`403 Forbidden`** after `2` pages | Source removed; no maintained edge-plugin adaptation | Prevents silent 2-page cutoff on scheduled batch jobs |
| **Core Video, Comments & Trending (`26` endpoints)** | **`$0.56 / 1K`** (`$0.000556`/call): `video`, `comments`, `comment_replies`, `trending`, `user_posts`, `profile`, `transcript`, `media_links`, `danmaku`, `feed`, `xingtu_rate_card`, etc. | Local CLI handlers (`handle_one_video`, `handle_user_post`) plus DIY proxies/accounts | Offline | Caps high-frequency core Douyin collection at `$0.56 / 1K` |
| **Live, Collections & Billboards (`21` endpoints)** | `$0.79 / 1K` (`12` endpoints: `live_room`, `post_history`, `resolve_links`) + `$0.81 / 1K` (`9` endpoints: `8` `billboard_*` charts, `music_detail`) | Basic live stream and mix handlers; lacks structured billboard ranking metrics | Offline | **`47 / 62` endpoints (`75.8%`)** stay within `$0.56–$0.81 / 1K` |
| **Search, Commerce & Xingtu Deep Tier (`15` endpoints)** | `$1.60/1K` (`3`), `$8.00/1K` (`5` product/music endpoints), `search` **`$8.33/1K`**, `video_stats` `$10.00/1K`, `hashtag_*` `$15.56/1K`, `xingtu_*` `$16.00/1K` | Lacks structured Xingtu touch/link distributions and Douyin Shop product JSON feeds | Offline | Pay higher rates only when invoking specialized search/commerce endpoints |
| **Empty & Invalid Input Billing** | `post_unavailable` (`req_87f0c34000314655`) refunded **`$0.000`**; `422 missing_param` (`req_eac44779d14d4b0d`) blocked in `0.112s` (**`$0.000`**) | Empty `HTTP 200` retries exhaust `5` attempts (`APIRetryExhaustedError`) or trigger `403` | N/A | Prevents silent budget drain on deleted videos or malformed calls |
| **Multi-Platform Continuity** | Same key accesses **`145` platforms / `1,269` capabilities**, including [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`23`) & X (`30`) | Covers Douyin/TikTok/X/Weibo; no Xiaohongshu or e-commerce catalog support | Offline | Consolidates Chinese and global social scrapers behind one client |

Replacing `f2` CLI or deleted `MediaCrawler` jobs with EveryInfra requires only [`httpx`](https://pypi.org/project/httpx/) (`0.29.0`) or Python's built-in [`urllib.request`](https://docs.python.org/3/library/urllib.request.html). The client below sets a `24`-hour `Idempotency-Key`, halts immediately on `HTTP 422`, backs off via `Retry-After` on `429`/`503`, and chains `next_page_token` through `page_token` on `douyin/comments`:

```text
import os
import time
import uuid
import httpx

GATEWAY = "https://api.everyinfra.com/api/v1/social/douyin"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}

def call_douyin(client: httpx.Client, action: str, payload: dict, retries: int = 3) -> dict:
    # Reuse the same Idempotency-Key across retries to prevent double billing within 24h
    idem_key = str(uuid.uuid4())
    for attempt in range(1, retries + 1):
        resp = client.post(
            f"{GATEWAY}/{action}",
            headers={**HEADERS, "Idempotency-Key": idem_key},
            json=payload,
            timeout=60.0,
        )
        if resp.status_code == 200:
            data = resp.json()
            if data.get("empty_reason") == "post_unavailable":
                # Unavailable posts trigger non_billed_empty_response at $0.000
                return data
            return data
        if resp.status_code in (401, 402, 422):
            # HTTP 422 missing_param fails pre-billing ($0.000) with schema hints
            err = resp.json().get("error", {})
            raise ValueError(f"Non-retryable {resp.status_code} ({err.get('code')}): {err.get('message')}")
        if resp.status_code in (429, 503) and attempt < retries:
            err = resp.json().get("error", {}) if resp.content else {}
            delay = float(resp.headers.get("Retry-After") or err.get("retry_after") or (2 ** attempt))
            time.sleep(min(delay, 15.0))
            continue
        resp.raise_for_status()
    raise RuntimeError(f"Retries exhausted on douyin/{action}")

with httpx.Client() as client:
    video = call_douyin(client, "video", {"url": "https://www.douyin.com/video/7400000000000000000"})
    trending = call_douyin(client, "trending", {"boards": ["hotspot"]})
    search_hits = call_douyin(client, "search", {"keyword": "latte art", "page_token": ""})

    page_1 = call_douyin(client, "comments", {"url": "https://www.douyin.com/video/7400000000000000000", "page_token": ""})
    token = page_1.get("next_page_token")
    if token:
        page_2 = call_douyin(client, "comments", {"url": "https://www.douyin.com/video/7400000000000000000", "page_token": token})
    print(video.get("billing", {}).get("charged_usd"), len(trending.get("results", [])), len(search_hits.get("results", [])))
```

When scaling from single-video scripts to tens of thousands of daily runs, engineering teams can move the synchronous loop above onto Python's standard [`asyncio`](https://docs.python.org/3/library/asyncio.html) event loop paired with `httpx.AsyncClient` and an `asyncio.Semaphore` concurrency cap, removing single-browser session locks while overlapping network I/O wait times. For deep creator backfills, pass `next_page_token` sequentially to [`douyin/user_posts`](https://everyinfra.com/en/douyin-api/user_posts?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`20` to `100` rows per call)—as demonstrated in our [34-page Douyin profile pagination test](https://everyinfra.com/en/blog/douyin-user-profile-video-detail-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)—while honoring [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) `Retry-After` headers on `429`/`503` and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) problem responses for `HTTP 422` fast failures.

## Forensic Breakdown of MediaCrawler Deletion and f2 v0.0.1.7 403 Failures

Open-source scrapers carry structural fragility whenever platform compliance pressure or edge security headers shift faster than volunteer maintenance. Inspecting [`NanmiCoder/MediaCrawler`](https://github.com/NanmiCoder/MediaCrawler) (`71,849` stars, archived read-only after initial `2026-12-05` deletion and finalized via orphan commit [`f5a0e810`](https://github.com/NanmiCoder/MediaCrawler/commit/f5a0e810) on `2026-12-08`) shows the default branch renamed to `deprecated`, `LICENSE` deleted (`license: null`), and the documentation site returning `404`. Its root `README.md` carries a bilingual shutdown notice stating the project received a compliance takedown request, resulting in permanent discontinuation and complete removal of all historical code, scripts, docs, and commit history while explicitly discouraging public forks or redistribution. Any CI/CD or Docker pipeline pulling upstream Git refs now fetches zero crawler modules.

After a scraper repository disappears, teams routinely evaluate whether the [Douyin Open Platform](https://open.douyin.com/) can replace it directly. Checking official authorization rules and the [Server OpenAPI SDK Overview](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/sdk-overview) reveals strict boundaries: user-authorized capabilities require a `15`-day `access_token`, `2`-hour `client_token`, or `30`-day `refresh_token` (capped at `5` renewals / `195` days total), limit data scopes to enterprise, government, or public institutions displaying an authorized user's own metrics, and prohibit external commercial data aggregation services. Furthermore, official server SDKs only cover Java, NodeJS, and Go—with no official Python SDK—while keyword video search returns only the past `1` day of content or requires closed beta approval.

Meanwhile, teams turning to `Johnserf-Seed/f2` (`2,776` stars, Python `>=3.10`) hit three documented bottlenecks backed directly by [`f2.wiki/faq`](https://f2.wiki/faq) and open GitHub issues:

- **60+ HTTPOnly Cookie keys and `X-Csrf-Token` churn**: `f2`'s FAQ states that a valid Douyin web Cookie requires **over `60` keys** (`TikTok` requires under `30`). Because `HttpOnly` session cookies are invisible to `document.cookie`, engineers must manually inspect browser DevTools Network request headers to extract the full `Cookie` string without line breaks or encoding mistakes, alongside `X-Csrf-Token` configuration in `conf.yaml`, while QR-code logins frequently trigger multi-device session logouts.
- **Guest Cookie hard ceiling at page 1 (`Issue #435`)**: In [Issue #435](https://github.com/Johnserf-Seed/f2/issues/435), after downloads stalled around `20` videos, maintainer `Johnserf-Seed` confirmed that unauthenticated guest cookies can only retrieve the **first page** of profile posts before Douyin returns an empty array on page `2`.
- **Edge `403 Forbidden` after two pages (`Issue #443`)**: Opened on `2026-08-17` and active through `2026-12-06`, [Issue #443](https://github.com/Johnserf-Seed/f2/issues/443) documents `f2.exceptions.api_exceptions.APIResponseError: 403 Forbidden` after downloading two pages of Douyin liked posts—even after refreshing cookies. Community debugging traced the failure to Douyin's edge gateway (`Server: TLB`) introducing `ArgusSecurityPlugin` checks (`uifid` and `x-tt-argus` headers) on authenticated list routes, breaking static `v0.0.1.7` (`2024-12-31`) request signers.

Reviewing late-`2026` activity on [`Johnserf-Seed/f2`](https://github.com/Johnserf-Seed/f2) highlights the gap between open pull requests and tagged releases: although PyPI and GitHub Releases remain frozen at `v0.0.1.7` (`2024-12-31`), development branch `v0.0.1.8-pw3` continued accumulating unmerged patches in December `2026`. For example, [PR `#475`](https://github.com/Johnserf-Seed/f2/pull/475) (`2026-12-09`) addresses `get_content_length()` failing to pass caller `headers` and `Cookie`, [PR `#478`](https://github.com/Johnserf-Seed/f2/pull/478) (`2026-12-17`) patches pagination logs printing raw cursor timestamps instead of sequential page numbers across Douyin, TikTok, and X, and [Issue `#476`](https://github.com/Johnserf-Seed/f2/issues/476) (`2026-12-17`) documents a `2,109`-item truncation limit when archiving liked Douyin metadata. Relying on unreleased dev branches plus manual cookie extraction leaves unattended jobs brittle.

## December 21, 2026 Live Receipts, 62-Endpoint Pricing Tiers, and Scale TCO

EveryInfra's production gateway was probed live on `December 21, 2026` at `12:10 SGT` (`douyin/search` and `HTTP 422` parameter validation), `12:13 SGT` (`douyin/video` and `douyin/trending`), and `12:15 SGT` (`douyin/comments`), and cross-checked at `12:17 SGT`–`12:18 SGT` against [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json), [`/api/v1/social/catalog?platform=douyin`](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin), and [`/api/v1/availability/summary`](https://api.everyinfra.com/api/v1/availability/summary):

| Live Probe (Dec 21, 2026) | Endpoint (`POST /api/v1/social/...`) | Status & Latency | Request ID & Verified Output | Billed USD (Call / 1K) |
| --- | --- | --- | --- | --- |
| **Video metadata** | [`douyin/video`](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | **`HTTP 200`** · `16.789s` | `req_b19a96d4ace04ac9` · Returns post text, engagement metrics, and author fields | **`$0.000556`** (**`$0.56 / 1K`**) |
| **Comment pagination** | [`douyin/comments`](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | **`HTTP 200`** · `10.974s` | `req_577fc2f3eb31486c` · `20` rows (`rows_per_unit=20`) with `next_page_token` | **`$0.000556`** (**`$0.56 / 1K`**) |
| **Trending boards** | [`douyin/trending`](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | **`HTTP 200`** · `10.769s` | `req_e4da374d1b5b40fb` · `rows_per_unit=60` ranked topics with hot values | **`$0.000556`** (**`$0.56 / 1K`**) |
| **Keyword video search** | [`douyin/search`](https://everyinfra.com/en/douyin-api/search?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | **`HTTP 200`** · `5.391s` | `req_5c551eff32c2474d` · `10` video hits plus pagination cursor | **`$0.008333`** (**`$8.33 / 1K`**) |
| **Unavailable video refund** | [`douyin/video`](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | **`HTTP 200`** · Refunded | `req_87f0c34000314655` · `empty_reason: post_unavailable` (`non_billed_empty_response`) | **`$0.000`** (`$0` charge) |
| **Missing parameter block** | `douyin` missing param | **`HTTP 422`** · `0.112s` | `req_eac44779d14d4b0d` · `code: missing_param` with schema example | **`$0.000`** (pre-billing guard) |

Those five chart values—**`0.0`** (`422` / `post_unavailable` refunds at `$0.000`), **`0.56`** (`douyin/video`), **`0.56`** (`douyin/comments`), **`0.56`** (`douyin/trending`), and **`8.33`** (`douyin/search`)—anchor cost modeling across the entire `62`-endpoint catalog. Since EveryInfra standardized list capabilities on per-page billing and deprecated legacy compatibility fields on `2026-11-30`, parsing [`openapi/douyin.json`](https://api.everyinfra.com/openapi/douyin.json) (`2.0.0`) and the [Douyin catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin) highlights exact operational rules: `douyin/video` caches identical URLs for `1` hour and refunds `post_unavailable` empty responses; `douyin/profile` caches `account_unavailable` shell accounts for `24` hours; `douyin/trending` caches board snapshots for `15` minutes (`60` rows per call); `douyin/user_posts` paginates in whole pages of `20` up to `100` rows/call and `douyin/search` in whole pages of `10` up to `50` rows/call; while `douyin/comments` returns up to `150` top-level comments/call (`1` unit per `20` rows), routes nested threads to `comment_replies`, and bills `1` call when a video legitimately has zero comments (`empty_reason: no_comments`). All **`62`** Douyin endpoints fall into nine exact USD tiers:

| USD / 1K Tier | Per-Call USD | Count | Complete Endpoint List (`62` Endpoints Total in `openapi/douyin.json`) |
| --- | --- | --- | --- |
| **`$0.56 / 1K`** | `$0.000556` | **`26`** | `video`, `comments`, `comment_replies`, `trending`, `user_posts`, `profile`, `profile_by_id`, `profiles_batch`, `posts_batch`, `transcript`, `media_links`, `danmaku`, `feed`, `related_posts`, `mix_detail`, `series_feed`, `live_product_search`, `live_viewers`, `creator_search`, `creator_audience`, `creator_benchmark`, `creator_trend`, `xingtu_creator_analytics`, `xingtu_creator_rankings`, `xingtu_creator_search`, `xingtu_rate_card` |
| **`$0.79 / 1K`** | `$0.000792` | **`12`** | `live_room`, `live_session`, `mix_posts`, `music_posts`, `post_history`, `resolve_links`, `series_detail`, `series_posts`, `trending_history`, `user_live`, `user_mixes`, `user_series` |
| **`$0.81 / 1K`** | `$0.000806` | **`9`** | `billboard_account_search`, `billboard_challenge_hot`, `billboard_high_completion`, `billboard_low_fan_explosion`, `billboard_rise_list`, `billboard_search_hot`, `billboard_topic_hot`, `billboard_video_hot`, `music_detail` |
| **`$1.60 / 1K`** | `$0.001597` | **`3`** | `user_overview`, `xingtu_conversion_ability`, `xingtu_recommended_videos` |
| **`$8.00 / 1K`** | `$0.008000` | **`5`** | `music_search`, `product_detail`, `product_search`, `search_suggest`, `shop_products` |
| **`$8.33 / 1K`** | `$0.008333` | **`1`** | `search` |
| **`$10.00 / 1K`** | `$0.010000` | **`1`** | `video_stats` |
| **`$15.56 / 1K`** | `$0.015556` | **`2`** | `hashtag_detail`, `hashtag_search` |
| **`$16.00 / 1K`** | `$0.016000` | **`3`** | `xingtu_link_structure`, `xingtu_touch_distribution`, `xingtu_video_performance` |

The same key also bridges multi-platform workloads formerly split across `MediaCrawler` and `f2`: live probes on `December 21, 2026` confirmed [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) (`23` endpoints, e.g., `xiaohongshu/search` `req_dcaedb2cf0d04b29` with `20` rows at `$0.005556` and `xiaohongshu/note` `req_ff611d3791fc45f0` at `$0.005556`) and X/Twitter (`30` endpoints, e.g., `twitter/search` `req_d890bb5a183c46cc` with `20` rows at `$0.000792` and `twitter/profile` `req_9e3d26da45194eff` at `$0.000556`). EveryInfra operates under **EveryInfra LLC** (`30 N Gould St, Ste N, Sheridan, WY 82801`). Balances start at `$10` USD without expiration, calls bill at catalog list price while single top-ups add non-expiring bonus credit (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`), and error envelopes follow [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) and [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) ([`HTTP 429`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429) `Retry-After`).

Projecting monthly spend at `10K`, `100K`, and `1M` requests (**all volume projections marked `est.`**) for a mixed Douyin pipeline (`85%` core calls at `$0.000556` + `10%` keyword `search` at `$0.008333` + `5%` `post_unavailable`/`422` at `$0.000`) versus a pure `$0.56/1K` feed pipeline yields:

| Monthly Request Volume | Mixed Douyin Monitoring (`85%` `$0.56/1K` + `10%` `$8.33/1K` + `5%` Empty, est.) | Pure Core Feed/Comments/Trending (`100%` `$0.56/1K`, est.) | Self-Hosted `f2` Operational Cost (est.) |
| --- | --- | --- | --- |
| **`10,000` calls/mo** | `8,500×$0.000556 + 1,000×$0.008333` = **`$13.06`** (est.) | `10,000×$0.000556` = **`$5.56`** (`$4.44` remains on `$10` balance, est.) | Zero license fee, offset by manual `60+`-key Cookie updates & `403` breaks (est.) |
| **`100,000` calls/mo** | `85,000×$0.000556 + 10,000×$0.008333` = **`$130.59`** (est.) | `100,000×$0.000556` = **`$55.60`** (est.) | Residential proxy traffic + account rotation + debugging hours (est.) |
| **`1,000,000` calls/mo** | **`$1,305.90`** list spend (`$1,000` top-up gives `$1,200` balance w/ `+$200` bonus, est.) | **`$556.00`** list spend (`$500` top-up gives `$575` balance w/ `+$75` bonus, est.) | Requires dedicated anti-bot engineering to patch edge header checks (est.) |

## Practical Boundaries for Local CLI Tools vs REST Migration

Keeping `f2 v0.0.1.7` around for narrow ad-hoc tasks can still be pragmatic: if an analyst occasionally downloads a handful of public Douyin videos (`<20` items on page 1) from an interactive desktop session where refreshing a logged-in browser Cookie takes thirty seconds, local CLI execution costs nothing beyond developer time. Once pipelines require multi-page comment extraction, `user_posts` history beyond page `1`, keyword discovery, `billboard_*` or `xingtu_*` analytics, unattended cron reliability, or unified [Xiaohongshu](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) + Douyin ingestion, migrating to cookie-free REST removes the brittle session tier permanently.

Browse all `62` endpoint schemas on the [Douyin API hub](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3), review single top-up bonus tiers on [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3), verify parameters in [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3), and issue a spend-capped key with a `$10` non-expiring balance via [Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3#quickstart) to test `douyin/video`, `douyin/comments`, and [Douyin search](https://everyinfra.com/en/douyin-api/search?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) in parallel.

## Engineering Migration Checklist

- [ ] Remove legacy `MediaCrawler` Git dependencies and plaintext `f2` `Cookie` / `X-Csrf-Token` config files; inject `EVERYINFRA_API_KEY` via secret manager or environment variables.
- [ ] Provision a spend-capped API key through [Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3#quickstart) and verify initial `$10` USD non-expiring balance behavior against [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3).
- [ ] Map existing handlers (`handle_one_video`, `handle_user_post`, comments, trending) against the [Douyin API](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) specs (`POST /api/v1/social/douyin/{video,user_posts,comments,trending}`) and thread `next_page_token` into subsequent `page_token` calls.
- [ ] Attach a deterministic or per-job UUID `Idempotency-Key` header so client timeouts or transient retries never trigger duplicate charges within `24` hours.
- [ ] Treat `HTTP 401`, `402`, and `422` (`missing_param`) as non-retryable client failures (`$0.000`) and respect `Retry-After` headers on `429` and `503` responses.
- [ ] Handle `empty_reason: post_unavailable` (`non_billed_empty_response` `$0.000`) gracefully as terminal post-state metadata without endless retry loops.
- [ ] Route adjacent [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) or X extraction tasks through the same Bearer client and size single top-ups cleanly (`$100 -> +$10` up to `$5,000 -> +$1,500`) across your unified non-expiring wallet.

Third-party repository statuses, platform API limits, and commercial terms remain subject to each vendor's and platform's official pricing pages and developer documentation.

Verification note: Drafted with AI assistance and verified word-for-word against live repositories, official documentation, and gateway receipts on December 21, 2026. Repository metrics for `NanmiCoder/MediaCrawler` (`71,849` stars, `2026-12-08` push, permanent code deletion notice) and `Johnserf-Seed/f2` (`2,776` stars, `v0.0.1.7` on `2024-12-31`, Issue `#443` `403 Forbidden`, Issue `#435` guest page-1 cap, `f2.wiki/faq` `60+` cookie keys & `X-Csrf-Token`) come directly from GitHub and `f2.wiki`; EveryInfra catalog counts (`145` platforms, `1,269` capabilities, `17` search tools), all `62` Douyin OpenAPI pricing tiers (`openapi/douyin.json`), and live probes (`req_b19a96d4ace04ac9`, `req_577fc2f3eb31486c`, `req_e4da374d1b5b40fb`, `req_5c551eff32c2474d`, `req_87f0c34000314655`, `req_eac44779d14d4b0d`), plus `MediaCrawler` (`2026-12-05` / `2026-12-08` `f5a0e810`), `f2` `PR #475` (`2026-12-09`), `PR #478` / `Issue #476` (`2026-12-17`), `open.douyin.com` SDK limits, and `2026-11-30` per-page billing rules were captured and verified live on December 21, 2026 between `12:10 SGT` and `12:18 SGT`; monthly scale projections are marked `est.`.

## References

1. NanmiCoder, "MediaCrawler Discontinuation & Source Deletion Notice (`71,849` Stars)", verified `2026-12-21`, [https://github.com/NanmiCoder/MediaCrawler](https://github.com/NanmiCoder/MediaCrawler)
1. Johnserf-Seed, "f2 Release `v0.0.1.7` (`2024-12-31`)", verified `2026-12-21`, [https://github.com/Johnserf-Seed/f2/releases/tag/v0.0.1.7](https://github.com/Johnserf-Seed/f2/releases/tag/v0.0.1.7)
1. Johnserf-Seed/f2 Issue `#443`, "[BUG] Douyin Client error `'403 Forbidden'` after two pages", verified `2026-12-21`, [https://github.com/Johnserf-Seed/f2/issues/443](https://github.com/Johnserf-Seed/f2/issues/443)
1. Johnserf-Seed/f2 Issue `#435`, "Guest cookie 1-page / 20-item limit confirmation", verified `2026-12-21`, [https://github.com/Johnserf-Seed/f2/issues/435](https://github.com/Johnserf-Seed/f2/issues/435)
1. F2 Official FAQ, "Common Issues and Solutions (`60+` Douyin cookie keys & `X-Csrf-Token`)", verified `2026-12-21`, [https://f2.wiki/faq](https://f2.wiki/faq)
1. EveryInfra, "Platform Coverage (`/api/v1/stats.json`: `145` Platforms, `1,269` Capabilities)", verified `2026-12-21`, [https://api.everyinfra.com/api/v1/stats.json](https://api.everyinfra.com/api/v1/stats.json)
1. EveryInfra OpenAPI, "Douyin API OpenAPI 3.0 Specification (`/openapi/douyin.json`: `62` Endpoints)", verified `2026-12-21`, [https://api.everyinfra.com/openapi/douyin.json](https://api.everyinfra.com/openapi/douyin.json)
1. EveryInfra OpenAPI, "Xiaohongshu API OpenAPI 3.0 Specification (`/openapi/xiaohongshu.json`: `23` Endpoints)", verified `2026-12-21`, [https://api.everyinfra.com/openapi/xiaohongshu.json](https://api.everyinfra.com/openapi/xiaohongshu.json)
1. EveryInfra, "Live Availability Summary (`/api/v1/availability/summary`)", verified `2026-12-21`, [https://api.everyinfra.com/api/v1/availability/summary](https://api.everyinfra.com/api/v1/availability/summary)
1. IETF RFC 9110 & RFC 9457, "HTTP Semantics (`Retry-After`) & Problem Details for HTTP APIs", verified `2026-12-21`, [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)
1. MDN Web Docs, "HTTP `429 Too Many Requests` & `Retry-After`", verified `2026-12-21`, [https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429)
1. PyPI, "`httpx` HTTP Client (`0.29.0`)", verified `2026-12-21`, [https://pypi.org/project/httpx/](https://pypi.org/project/httpx/)
1. NanmiCoder/MediaCrawler Commit `f5a0e810`, "`chore: remove source code and publish discontinuation notice` (`2026-12-08`)", verified `2026-12-21`, [https://github.com/NanmiCoder/MediaCrawler/commit/f5a0e810](https://github.com/NanmiCoder/MediaCrawler/commit/f5a0e810)
1. Johnserf-Seed/f2 `PR #475`, "`fix: get_content_length` missing caller headers & Cookie (`2026-12-09`)", verified `2026-12-21`, [https://github.com/Johnserf-Seed/f2/pull/475](https://github.com/Johnserf-Seed/f2/pull/475)
1. Johnserf-Seed/f2 `PR #478`, "`fix(handler): log sequential page numbers instead of cursors` (`2026-12-17`)", verified `2026-12-21`, [https://github.com/Johnserf-Seed/f2/pull/478](https://github.com/Johnserf-Seed/f2/pull/478)
1. Douyin Open Platform Docs, "Server OpenAPI SDK Overview (`Java / NodeJS / Go`) & Authorization Rules", verified `2026-12-21`, [https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/sdk-overview](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/sdk-overview)
1. EveryInfra Social Catalog, "Douyin Capability Catalog (`/api/v1/social/catalog?platform=douyin`)", verified `2026-12-21`, [https://api.everyinfra.com/api/v1/social/catalog?platform=douyin](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin)
1. Python Standard Library Docs, "`asyncio` Asynchronous I/O & `urllib.request`", verified `2026-12-21`, [https://docs.python.org/3/library/asyncio.html](https://docs.python.org/3/library/asyncio.html)
1. IETF RFC 9110, "HTTP Semantics (`Retry-After` & Status Codes)", verified `2026-12-21`, [https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Read the complete interactive charts and test live endpoints across **`145` platforms (`1,269` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [中文版](https://everyinfra.com/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [Español](https://everyinfra.com/es/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [日本語](https://everyinfra.com/ja/blog/f2-mediacrawler-douyin-api-alternative?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
- [Free Companion Tool: cURL to EveryInfra REST & MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html?ref=c1-hashnode-d-b3)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3) | [Get API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b3)
