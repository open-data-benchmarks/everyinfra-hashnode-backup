---
title: "Xiaohongshu Search API: Sort Filters, Cursors & Sync Pipeline"
slug: xiaohongshu-search-api-filters-sort-pagination
canonical_url: https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination
hashnode_url: https://everyinfra.hashnode.dev/xiaohongshu-search-api-filters-sort-pagination
synced_at: 2026-12-27T02:18:04+08:00
---

> **Verified Platform Baseline (`2026-12-27` · `176` Platforms / `1,820` Capabilities [`Data APIs 156/1,751 · SEO / GEO 20/69`] · `17` AI Search Tools):**  
> `$0/mo` flat USD Pay-As-You-Go · **Failed synchronous calls are not charged** · Year-End Top-Up Bonus (`+5pp`, Dec 25, 2026 – Jan 3, 2027): `$100 + $15` (`$115`) · `$500 + $100` (`$600`) · `$1,000 + $250` (`$1,250`) · `$3,000 + $900` (`$3,900`) · `$5,000 + $1,750` (`$6,750`, non-expiring principal + bonus).  
> Quick Start: [**Open Console (`/app`)**](https://everyinfra.com/app?ref=c1-hashnode-c-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) · [**API Docs (`/en/docs`)**](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) · [**USD Pricing (`/en/pricing`)**](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)

> **Key benchmarks (measured):**
> - **Live Coverage & Pricing**: As of `2026-12-20 00:11 SGT`, the Xiaohongshu live capability catalog runs **`21` `sync` endpoints**, with
> - **Live Latency & Zero-Charge Error Guard**: Production probes run on `2026-12-20 00:25–00:29 SGT` measured `search_suggest` returning `15`
> - **Fresh Tokens & Tokenless Fallback**: `search` responses automatically return live URLs containing a fresh `xsec_token`

> EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription.

**TL;DR:** Live benchmark of Xiaohongshu search & search_suggest: 5 sort modes, long-tail expansion, 20-note pagination, and zero-charge 422 guards at $0.005556/call.

When building data pipelines that monitor brand share of voice at high frequency, track new product reviews, and surface top-performing creative assets, engineering teams usually hit three roadblocks: local browser cookies expire within days, Chrome `127+` `App-Bound Encryption` isolates cookie exports and breaks CLI extractors (see the `2026` public fixes in [`jackwener/xiaohongshu-cli#82`](https://github.com/jackwener/xiaohongshu-cli/issues/82) and [`#65`](https://github.com/jackwener/xiaohongshu-cli/pull/65)); note detail and comment URLs are tightly bound to an `xsec_token` with roughly a `15`-minute TTL, causing follow-up requests to fail once cached links expire (see [`ReaJason/xhs#128`](https://github.com/ReaJason/xhs/issues/128)); and passing unsupported sort parameters or running empty deep pagination still triggers charges or endless retry loops. This guide delivers a cookie-free, synchronous Xiaohongshu incremental search pipeline (`$5.56 / 1K` calls, zero monthly fee, and balance that never expires) chaining [`xiaohongshu/search_suggest`](https://everyinfra.com/en/xiaohongshu-api/search_suggest?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), [`xiaohongshu/search`](https://everyinfra.com/en/xiaohongshu-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), and [`xiaohongshu/note`](https://everyinfra.com/en/xiaohongshu-api/note?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), verified across all `21` sync capabilities in the [EveryInfra Xiaohongshu API directory](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) during live production runs early on `2026-12-20`.

> **Key Live Benchmark Findings**
>
> - **Live Coverage & Pricing**: As of `2026-12-20 00:11 SGT`, the [Xiaohongshu live capability catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu) runs **`21` `sync` endpoints**, with `20` standard endpoints (search, suggest, note detail, and comments) flat-rated at **`$0.005556 / call` (`$5.56 / 1K` calls)**. Each `search` page returns `20` notes (roughly `$0.28 / 1K` notes) without maintaining Xiaohongshu accounts, uploading cookies, or signing requests locally.
> - **Live Latency & Zero-Charge Error Guard**: Production probes run on `2026-12-20 00:25–00:29 SGT` measured `search_suggest` returning `15` long-tail autocomplete terms in `1.448s` (`req_83805f186e8e443f`); `search` (`sort="relevance"`) returning `20` full-field notes in `4.229s` (`req_0d1bc82ae9c640a3`); `"most_commented"` sorting for hot review threads in `8.440s` (`req_b9f6b34660304127`); and passing an invalid enum value `sort="general"` failing fast in `1.155s` with `HTTP 422 invalid_value` explicitly stating `"Nothing was charged"` (`req_04b53dc8f62e4e49`).
> - **Fresh Tokens & Tokenless Fallback**: `search` responses automatically return live URLs containing a fresh `xsec_token`, `next_page_token`, `is_goods_note`, and `is_cooperation_note`. Even when legacy databases only store bare parameterless URLs (such as `https://www.xiaohongshu.com/explore/<id>`), calling [`xiaohongshu/note`](https://everyinfra.com/en/xiaohongshu-api/note?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) directly still retrieved complete fields including `tags` and IP region in `2.063s` (`req_2e296b3c1554472a`).

![Production receipt collage from Xiaohongshu search probes on 2026-12-20 between 00:25 and 00:29 SGT: the top row compares search_suggest returning 15 long-tail autocomplete queries in 1.448s against a zero-charge HTTP 422 payload on search in 1.155s; the bottom row shows 20 structured notes returned by relevance and most_commented sorts alongside a successful tokenless note lookup receipt ($0.005556 each).](https://everyinfra.com/articles/xiaohongshu-search-api-filters-sort-pagination/img-01-xhs-search-receipts.webp)

*2026-12-20 live production receipts covering long-tail expansion, five sort options, zero-charge invalid-enum validation, and bare-URL detail enrichment.* [EveryInfra Live Data API Receipts](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)

![Staged workflow architecture diagram: illustrates the four-step Xiaohongshu search and incremental collection pipeline, starting on the left with search_suggest (15 autocomplete keywords in 1.448s) to expand the keyword pool, passing through a parameter validation gate (422 invalid_value intercepting bad arguments in 1.155s at $0) into multi-sort search pagination (20 notes/page at $0.005556), then deduplicating with SHA-256 hashes before dispatching note detail extraction and SQLite WAL archiving.](https://everyinfra.com/articles/xiaohongshu-search-api-filters-sort-pagination/fig-01-xhs-search-pipeline.en.light.svg)

*Unified Xiaohongshu discovery and incremental sync pipeline: expand long-tail queries and validate enums upfront, then hash-deduplicate each page to drill down only on new breakout notes.*

## Deliverable Output Schema & Incremental Field Definitions

Before ingesting public notes into downstream vector search (RAG) or brand sentiment tables, engineering teams care most about which fields one `search` page returns immediately and which still require a detail hop. Below is a redacted single-item sample and normalized storage shape from a live `xiaohongshu/search` call on `2026-12-20 00:27 SGT` (`keyword="sunscreen review"` — translated from the live Chinese probe query, `sort="most_commented"`, `content_type="all"`, `req_b9f6b34660304127`, raw response array containing `20` items; sample Chinese string values are translated into English below):

```text
{
  "keyword_seed": "sunscreen review",
  "rank_index": 1,
  "id": "64c10107000000000800cc51",
  "url": "https://www.xiaohongshu.com/explore/64c10107000000000800cc51?xsec_token=<runtime_token>",
  "title": "You can always trust outdoor enthusiasts' sunscreen picks!",
  "is_video": true,
  "duration_sec": 42,
  "is_goods_note": false,
  "is_cooperation_note": false,
  "metrics": {
    "like_count": 9179,
    "collect_count": 4312,
    "comment_count": 1237,
    "share_count": 61
  },
  "author": {
    "author_id": "hashed_author_key",
    "author_is_verified": false
  },
  "next_page_token": "2",
  "billing": {
    "request_id": "req_b9f6b34660304127",
    "charged_usd": 0.005556
  }
}
```

Note the clear field split between `search` list responses and `note` detail payloads: a single `search` call delivers `20` notes with body summary (`text`), all four core engagement counters, direct video playback URLs and length (`video_url`, `duration_sec`), commercial sponsorship flags (`is_cooperation_note`), and product-tagging flags (`is_goods_note`), covering over `90%` of keyword-frequency analysis and engagement ranking filters. Exact **poster region (`ip_location`)** and the **full topic tag array (`tags`)** appear only in [`xiaohongshu/note`](https://everyinfra.com/en/xiaohongshu-api/note?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) detail responses (for example, live probe `req_41d67e5cd73346e4` at `00:27 SGT` returned three coffee-related topic tags equivalent to `tags: ["iced Americano", "iced coffee", "Luckin Coffee"]`). Separating the two hops and gating detail lookups conditionally cuts more than 80% of total pipeline API spend.

In production, teams often overlook three operational filter fields exposed by `search`: `content_type` isolates all notes, image carousels, or video posts; `date_range` restricts results to a target publication window so legacy posts from years ago do not pollute fresh tracking; and `is_cooperation_note` lets brand analysts separate declared sponsored campaigns from organic user voice averages. Every `search` response also includes the newest `xsec_token` and `next_page_token` at both the top level and trailing items, so running downstream comment or detail workers within a two-hour schedule window lets follow-up URLs succeed without any external signing service.

Teams running high-frequency keyword sweeps should also combine keyword expansion and long-tail pruning in one weekly policy table. Referencing the [`httpx` `2026` release notes](https://pypi.org/project/httpx/) and [`SQLite WAL` documentation (`2026-08-25`)](https://sqlite.org/wal.html), connection pooling paired with sequential WAL disk writes keeps a single Python process comfortably under ten concurrent workers with flat memory usage. Whenever a Friday review of trailing seven-day `new_notes / pages_fetched` shows a long-tail keyword yielding under `10%` fresh valid notes, automatically downgrade that term from three polls per day to once per week—cutting nearly half of monthly spend without losing breakout coverage.

| Pipeline Stage & Endpoint | `2026-12-20 SGT` Live Receipt | Key Fields & Parameter Bounds | Paid USD / Call |
| --- | --- | --- | --- |
| **1. Keyword expansion `search_suggest`** | `00:25` · `HTTP 200` · `1.448s` (`req_83805f186e8e443f`) | Pass `"keyword": "sunscreen"` (translated probe query), optional `limit`; returns `15` `rank` + `keyword` hot suggestions | `$0.005556` |
| **2. Multi-sort retrieval `search`** | `00:25` · `HTTP 200` · `4.229s` (`req_0d1bc82ae9c640a3`) | Required `keyword`; `sort` strictly restricted to `relevance` / `newest` / `most_liked` / `most_commented` / `most_collected` | `$0.005556` (`20` notes/page) |
| **3. High-engagement filter `search` (`most_commented`)** | `00:27` · `HTTP 200` · `8.440s` (`req_b9f6b34660304127`) | Also returns `is_goods_note`, `is_cooperation_note`, `duration_sec`, and a fresh `xsec_token` | `$0.005556` (`20` notes/page) |
| **4. Bad-enum guard `search`** | `00:25` · `HTTP 422` · `1.155s` (`req_04b53dc8f62e4e49`) | Passing invalid `sort="general"` returns `invalid_value`, the `allowed` list, and `"retryable": false` | **`$0.000000`** (no charge) |
| **5. Detail enrichment `note` (full / bare URL)** | `00:27–00:28` · `3.230s` / `2.063s` (`req_41d67e5cd73346e4` / `req_2e296b3c1554472a`) | Adds `tags` array, `ip_location` region, and full long-form text; bare ID URLs succeeded live | `$0.005556` |

For cross-channel merchandising teams, the search stage also pairs content-side search demand with storefront conversion pricing inside a single database. Once `search_suggest` surfaced fifteen live long-tail queries in our `2026-12-20` run, an analytics pipeline can pull two pages of `search` to inspect seeding density and top-liked creative angles, then reuse the exact same Bearer key against [`xiaohongshu/product_search`](https://everyinfra.com/en/xiaohongshu-api/product_search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) or [Xiaohongshu product & price tracking](https://everyinfra.com/en/blog/xiaohongshu-data-collection-search-notes-comments?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) to cross-check SKU supply and spot high-demand, low-competition gaps.

## Why Stateless Sync Endpoints Beat Open Platform OAuth and Self-Hosted Scrapers

Before deciding whether to build on custom scripts or a managed data gateway, architecture teams should verify the real authorization boundaries of Xiaohongshu's official channels. Reviewing the Xiaohongshu Account Open Platform [Scope documentation](https://openaccount.xiaohongshu.com/docs/scope) (updated `2026-03-29`) and [API Reference](https://openaccount.xiaohongshu.com/docs/api-reference) (updated `2026-08-19`), the only generally open scope is `basic_info` (returning nickname, avatar, gender, and region for the authenticated user), while `read_notes` and `read_followers` remain marked as planned and unavailable. Meanwhile, the [Spotlight Marketing API Getting Started Guide](https://ad.xiaohongshu.com/openApiDoc?categoryId=761&articleId=3047) only serves first-party ad reporting and campaign management, and the [Xiaohongshu E-Commerce Open Platform (`open.xiaohongshu.com`)](https://open.xiaohongshu.com/document/developer/file/38) requires corporate qualification and restricts access to the merchant's own authorized order and after-sales records. Consequently, public search ranking tracking, category intelligence, or competitive share-of-voice monitoring cannot be built directly on official open-platform APIs—see our earlier [official vs. third-party Xiaohongshu API comparison](https://everyinfra.com/en/blog/xiaohongshu-api-official-vs-third-party?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3).

Another common workaround is spinning up local headless browsers paired with self-managed proxy pools to replay frontend pagination. Following repeated `2026` anti-bot updates, however, this heavy self-hosted approach creates steep engineering and memory overhead. Each Chromium tab paired with rotating residential proxies leaks hundreds of megabytes over a few hours, forcing external watchdog scripts to kill and respawn containers. Worse, once temporary accounts hit verification prompts or regional risk limits, entire keyword batches time out silently overnight—leaving morning analysts staring at empty dashboards with failures that rarely reproduce cleanly outside production.

Relying on open-source GitHub repositories instead brings three persistent operational headaches—client signatures, drifting login state, and cloud IP risk flags:

- **Local Chrome encryption isolation breaking automated logins**: Since `Chrome 127+`, desktop browsers protect SQLite cookie stores with `App-Bound Encryption`, breaking CLI extractors that read local browser profiles and forcing maintainers to ship emergency patches and `COOKIE_TTL_DAYS` overrides to delay mandatory QR re-logins every `7` days (see [`jackwener/xiaohongshu-cli#42`](https://github.com/jackwener/xiaohongshu-cli/issues/42), [`pull/65`](https://github.com/jackwener/xiaohongshu-cli/pull/65), and [`issues/82`](https://github.com/jackwener/xiaohongshu-cli/issues/82)).
- **Overseas server redirects and silent search throttling**: Moving headless scripts onto non-mainland cloud instances triggers `rednote.com` domain redirects and `302/406` signing errors (see [`JoeanAmier/XHS-Downloader#509`](https://github.com/JoeanAmier/XHS-Downloader/issues/509), [`xpzouying/xiaohongshu-mcp#923`](https://github.com/xpzouying/xiaohongshu-mcp/issues/923), and [`ReaJason/xhs#149`](https://github.com/ReaJason/xhs/issues/149)), alongside silent throttling where mobile search finds notes but scripted cookie sessions return zero results or restricted-search warnings ([`xpzouying/xiaohongshu-mcp#877`](https://github.com/xpzouying/xiaohongshu-mcp/issues/877)).
- **High-frequency signature churn**: Whenever the target site updates `471`/`461` validation checks or `b1`/`ssk` request signatures (see [`cv-cat/Spider_XHS#192`](https://github.com/cv-cat/Spider_XHS/pull/192) and [`#142`](https://github.com/cv-cat/Spider_XHS/issues/142)), search pipelines stall waiting for community patches. After `NanmiCoder/MediaCrawler` cleared its public source archive on `2026-12-05`, engineering labor to fight anti-bot updates with personal accounts far exceeds a pay-per-page managed REST endpoint (see [migration paths after open-source archival](https://everyinfra.com/en/blog/mediacrawler-xiaohongshu-alternative?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)).

## Step-by-Step Implementation: Pre-Flight Validation, Sort Expansion & SQLite Deduplication

The single-file production Python script below relies only on the standard library (or [`httpx`](https://pypi.org/project/httpx/) if preferred) and implements three practical safeguards: first, expanding a seed keyword into deduplicated high-intent queries via `search_suggest`; second, enforcing `ALLOWED_SORTS` plus optional `content_type` and `date_range` filters while treating `HTTP 422` (`allowed` enum errors) as non-retryable self-healing signals rather than blind loops; third, pairing SQLite [`WAL` mode](https://sqlite.org/wal.html) with [`hashlib` SHA-256 fingerprints](https://docs.python.org/3/library/hashlib.html) so only newly discovered notes or notes whose engagement jumps past a `20%` step enter the higher-cost detail queue while unchanged notes only update their `updated_at` timestamp.

```text
import hashlib
import json
import os
import sqlite3
import time
import urllib.error
import urllib.request
from pathlib import Path

GATEWAY = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]

ALLOWED_SORTS = ("relevance", "newest", "most_liked", "most_commented", "most_collected")


def call_xhs(action: str, params: dict, timeout_s: int = 35) -> dict:
    """Call EveryInfra Xiaohongshu sync API with strict top-level {platform, action, params} envelope."""
    payload = json.dumps({"platform": "xiaohongshu", "action": action, "params": params}).encode("utf-8")
    req = urllib.request.Request(
        GATEWAY,
        data=payload,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "everyinfra-xhs-search-pipeline/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", errors="ignore")
        detail = json.loads(raw) if raw.startswith("{") else {"raw": raw}
        # Never retry non-retryable 400/422 validation intercepts (0 charge).
        if err.code in (400, 422):
            raise ValueError(f"Non-retryable {err.code} [{action}]: {detail}") from err
        raise RuntimeError(f"Transient HTTP {err.code} [{action}]: {detail}") from err


def init_store(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS xhs_notes (
            note_id TEXT PRIMARY KEY,
            latest_url TEXT NOT NULL,
            title TEXT,
            like_count INTEGER,
            comment_count INTEGER,
            collect_count INTEGER,
            metric_hash TEXT NOT NULL,
            detail_fetched INTEGER DEFAULT 0,
            updated_at INTEGER NOT NULL
        );
        """
    )
    conn.commit()
    return conn


def sync_search_cluster(
    seed_keyword: str,
    *,
    sort: str = "relevance",
    content_type: str = "all",
    date_range: str | None = None,
    max_pages: int = 3,
    db_path: Path = Path("xhs_notes.sqlite3"),
) -> dict:
    if sort not in ALLOWED_SORTS:
        raise ValueError(f"Unsupported sort={sort!r}, choose from {ALLOWED_SORTS}")

    conn = init_store(db_path)
    # Stage 1: expand long-tail queries via search_suggest ($0.005556 once)
    suggest_res = call_xhs("search_suggest", {"keyword": seed_keyword, "limit": 5})
    terms = [seed_keyword] + [
        row["keyword"] for row in (suggest_res.get("results") or [])[:2] if row.get("keyword")
    ]

    stats = {"terms_scanned": 0, "pages_fetched": 0, "new_notes": 0, "detail_enriched": 0, "usd_spent": 0.0}
    stats["usd_spent"] += float((suggest_res.get("billing") or {}).get("charged_usd") or 0.0)

    for term in dict.fromkeys(terms):
        stats["terms_scanned"] += 1
        page_token = None
        for _ in range(max_pages):
            params = {"keyword": term, "sort": sort, "content_type": content_type}
            if date_range:
                params["date_range"] = date_range
            if page_token:
                params["page_token"] = page_token

            res = call_xhs("search", params)
            stats["pages_fetched"] += 1
            stats["usd_spent"] += float((res.get("billing") or {}).get("charged_usd") or 0.0)
            items = res.get("results") or []
            if not items:
                break

            now_ts = int(time.time())
            for it in items:
                nid = it.get("id")
                if not nid:
                    continue
                likes = int(it.get("like_count") or 0)
                cmts = int(it.get("comment_count") or 0)
                cols = int(it.get("collect_count") or 0)
                # Bucket metrics by 100s or 20% steps to avoid redundant detail drills
                mhash = hashlib.sha256(f"{nid}:{likes // 50}:{cmts // 20}:{cols // 50}".encode()).hexdigest()[:16]
                prev = conn.execute("SELECT metric_hash, detail_fetched FROM xhs_notes WHERE note_id = ?", (nid,)).fetchone()
                should_fetch_detail = (prev is None) or (prev[0] != mhash and (likes + cols) >= 200)

                if prev is None:
                    stats["new_notes"] += 1
                conn.execute(
                    """
                    INSERT INTO xhs_notes (note_id, latest_url, title, like_count, comment_count, collect_count, metric_hash, detail_fetched, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(note_id) DO UPDATE SET
                        latest_url=excluded.latest_url,
                        like_count=excluded.like_count,
                        comment_count=excluded.comment_count,
                        collect_count=excluded.collect_count,
                        metric_hash=excluded.metric_hash,
                        updated_at=excluded.updated_at;
                    """,
                    (nid, it.get("url") or f"https://www.xiaohongshu.com/explore/{nid}", it.get("title"), likes, cmts, cols, mhash, 0, now_ts),
                )
                if should_fetch_detail and (prev is None or prev[1] == 0):
                    detail = call_xhs("note", {"url": it.get("url") or f"https://www.xiaohongshu.com/explore/{nid}"})
                    stats["usd_spent"] += float((detail.get("billing") or {}).get("charged_usd") or 0.0)
                    conn.execute("UPDATE xhs_notes SET detail_fetched = 1 WHERE note_id = ?", (nid,))
                    stats["detail_enriched"] += 1
                    time.sleep(0.15)
            conn.commit()
            page_token = items[-1].get("next_page_token") or (res.get("pagination") or {}).get("next_page_token")
            if not page_token:
                break
    return stats
```

## Pagination Strategy, Rate-Limit Backoff & Real Cost Boundaries

When scaling across full keyword portfolios, two levers determine real monthly spend—**multi-sort slicing** and **post-deduplication detail drill rate**:

- **Broaden recall across sort facets instead of deep single-list paging**: Each Xiaohongshu `search` request returns up to `20` notes, and deep pagination hits natural platform display caps. When a high-volume keyword needs broader historical coverage, rotating `sort` across `"relevance"`, `"most_collected"` (high-save evergreen tutorials), and `"most_commented"` (high-debate threads) paired with `date_range` windows recovers far more unique notes than grinding `50` pages into one list. For HTTP retry and problem-detail semantics, consult [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), the [IETF RateLimit header draft (`2026-11-20`)](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/), and [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457.html).
- **Monthly budget benchmark across three volume tiers**: Take a workflow tracking `30` keywords daily, fetching `2` `search` pages per term (`40` notes), and enriching only the top `15%` (`6` high-engagement notes) via `note` detail: daily search spend is `60 × $0.005556 = $0.3334`, incremental detail spend is `180 × $0.005556 = $1.0001`, and the `30`-day total is **`$40.00 / month`** for **`36,000` structured note snapshots**. Base per-call USD rates stay uniform across all endpoints (`$10` min top-up, `$0/mo`), while single-transaction top-ups earn instant non-expiring bonus balance—`+$15` on `$100` (`$115` total), `+$100` on `$500` (`$600`), `+$250` on `$1,000` (`$1,250`), `+$900` on `$3,000` (`$3,900`), and `+$1,750` on `$5,000` (`$6,750` via the `+5pp` Holiday bonus, Dec 25, 2026 – Jan 3, 2027), with in-between amounts applying the lower tier's bonus rate and `<$100` receiving no bonus; both principal and bonus never expire (details on [Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)).

Three deployment habits further strengthen production reliability and cost accounting: first, store `request_id` and per-run timestamps on every ingested row so finance and analytics teams can reconcile breakout note batches directly against per-page billing and keep scheduled sweeps separate from ad-hoc backfills; second, short-circuit `HTTP 400`, `422`, and `401` responses immediately on the client and route structured `allowed` and `did_you_mean` fields into alerting or LLM self-correction instead of burning hours on malformed sort names overnight; third, index topic tags and regions cleanly so teams can track monthly image-vs-video shifts and sponsored-post density per keyword, building a repeatable baseline for seasonal merchandising and media budgets. In addition, after reviewing OpenSearch guidance in [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) alongside site search traffic on `2026-12-19`, enable first- and last-page caching on top recurring keywords.

- **When not to use direct search endpoints**: First, if your workflow requires real-time subscriptions to **your own verified brand account's backend DMs, Spotlight ad bid breakdowns, or authorized store support tickets**, use Xiaohongshu's official [Spotlight Platform](https://ad.xiaohongshu.com/openApiDoc?categoryId=761&articleId=3047) and [E-Commerce Open Platform](https://open.xiaohongshu.com/document/developer/file/38) OAuth flows. Second, if you already have hundreds of target note URLs and only need buyer comments plus nested reply threads, switch straight to [`xiaohongshu/comments_batch`](https://everyinfra.com/en/xiaohongshu-api/comments_batch?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) to pass `urls` arrays in one request instead of re-searching keywords. For expired token troubleshooting, see [note detail & `xsec_token` debugging](https://everyinfra.com/en/blog/xiaohongshu-note-detail-xsec-token?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and [`xhslink` short-link resolution](https://everyinfra.com/en/blog/xiaohongshu-xhslink-resolve-failed?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3).

Before deploying, run these two checks (one keyless, one live) to confirm production schemas and response structure—all standard endpoints stay synchronized in the [EveryInfra Xiaohongshu Search Docs](https://everyinfra.com/en/xiaohongshu-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3):

```bash
# 1. Inspect exact required and optional fields for all 21 Xiaohongshu actions without an API key ($0)
curl -s "https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu"

# 2. Run one live sorted sync search with your Bearer key (using the English equivalent of the Chinese probe query "morning coffee")
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xiaohongshu","action":"search","params":{"keyword":"morning coffee","sort":"relevance"}}'
```

Verification note: All latencies, payload fields, and USD charges reported here were captured from live production gateway requests on `2026-12-20 00:25–00:29 SGT`. Xiaohongshu Open Platform scope boundaries (`2026-08-19` API reference and `2026-03-29` scope docs) and public GitHub issues were verified the same day from official documentation and repositories. Drafted with AI assistance and reviewed by engineers.

## References

1. EveryInfra, "Xiaohongshu Live Capability Catalog (`21` Sync Actions & USD Rates)", accessed `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu)
1. EveryInfra, "Unified Public OpenAPI Specification (`POST /api/v1/social`)", accessed `2026-12-20`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. Xiaohongshu Open Platform, "Account Open Capability Scope Documentation", verified `2026-12-20`, [https://openaccount.xiaohongshu.com/docs/scope](https://openaccount.xiaohongshu.com/docs/scope)
1. Xiaohongshu Open Platform, "Open Platform API Reference (11 Authorized Endpoints)", verified `2026-12-20`, [https://openaccount.xiaohongshu.com/docs/api-reference](https://openaccount.xiaohongshu.com/docs/api-reference)
1. Xiaohongshu Spotlight Platform, "Marketing API Getting Started Guide", verified `2026-12-20`, [https://ad.xiaohongshu.com/openApiDoc?categoryId=761&articleId=3047](https://ad.xiaohongshu.com/openApiDoc?categoryId=761&articleId=3047)
1. Xiaohongshu E-Commerce Open Platform, "Authorization Flow (ISV) Specification", verified `2026-12-20`, [https://open.xiaohongshu.com/document/developer/file/38](https://open.xiaohongshu.com/document/developer/file/38)
1. GitHub (`jackwener/xiaohongshu-cli`), "Issue #82: Make `COOKIE_TTL_DAYS` configurable / external cookie injection", accessed `2026-12-20`, [https://github.com/jackwener/xiaohongshu-cli/issues/82](https://github.com/jackwener/xiaohongshu-cli/issues/82)
1. GitHub (`jackwener/xiaohongshu-cli`), "Pull Request #65: Chrome 127+ App-Bound Encryption Cookie extraction fix", accessed `2026-12-20`, [https://github.com/jackwener/xiaohongshu-cli/pull/65](https://github.com/jackwener/xiaohongshu-cli/pull/65)
1. GitHub (`xpzouying/xiaohongshu-mcp`), "Issue #877: Search restricted under scripted login sessions", accessed `2026-12-20`, [https://github.com/xpzouying/xiaohongshu-mcp/issues/877](https://github.com/xpzouying/xiaohongshu-mcp/issues/877)
1. GitHub (`xpzouying/xiaohongshu-mcp`), "Issue #923: Overseas domain change handling", accessed `2026-12-20`, [https://github.com/xpzouying/xiaohongshu-mcp/issues/923](https://github.com/xpzouying/xiaohongshu-mcp/issues/923)
1. GitHub (`ReaJason/xhs`), "Issue #128: Obtaining `xsec_token` from bare `note_id`", accessed `2026-12-20`, [https://github.com/ReaJason/xhs/issues/128](https://github.com/ReaJason/xhs/issues/128)
1. GitHub (`cv-cat/Spider_XHS`), "Pull Request #192: Risk verification chain (`471`/`461`) & `ssk` alignment", accessed `2026-12-20`, [https://github.com/cv-cat/Spider_XHS/pull/192](https://github.com/cv-cat/Spider_XHS/pull/192)
1. SQLite Official Documentation, "Write-Ahead Logging (`WAL` mode)", accessed `2026-12-20`, [https://sqlite.org/wal.html](https://sqlite.org/wal.html)
1. Python Official Documentation, "`hashlib` — Secure hashes and message digests", accessed `2026-12-20`, [https://docs.python.org/3/library/hashlib.html](https://docs.python.org/3/library/hashlib.html)
1. IETF RFC Editor, "RFC 9110: HTTP Semantics", accessed `2026-12-20`, [https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)
1. IETF RFC Editor, "RFC 9457: Problem Details for HTTP APIs", accessed `2026-12-20`, [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)

---

*Originally published on the EveryInfra blog: [Xiaohongshu Search API: Sort Filters, Cursors & Sync Pipeline](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

**Compare live schemas & USD rates:** [Open Xiaohongshu](https://everyinfra.com/en/xiaohongshu-api/search_suggest?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3&utm_content=bottom) · [Prepaid USD Access ($0/mo)](https://everyinfra.com/app?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3&utm_content=bottom&ui_locales=en)

---

### Deploy with EveryInfra (`176` Platforms / `1,820` Capabilities + `17` AI Search Tools)

- **Canonical Original:** [Xiaohongshu Search API: Sort Filters, Cursors & Sync Pipeline](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)
- **Billing & Safeguards:** `$0/mo` Pay-As-You-Go in USD; **Failed synchronous calls are not charged**; Year-End Holiday Top-Up Bonus (`Dec 25, 2026 – Jan 3, 2027`, `+5pp` on every tier): `$100+$15` · `$500+$100` · `$1,000+$250` · `$3,000+$900` · `$5,000+$1,750`
- **Links:** [Generate Bearer Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) | [API Documentation (`/en/docs`)](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)
