---
title: "SEO API Pricing Guide: Keywords, Domain Endpoints & Live Rate Math"
slug: seo-api-keywords-domains-endpoints-pricing-guide
canonical_url: https://everyinfra.com/en/blog/seo-api-keywords-domains-endpoints-pricing-guide
hashnode_url: https://everyinfra.hashnode.dev/seo-api-keywords-domains-endpoints-pricing-guide
synced_at: 2026-12-23T03:10:21+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [SEO API Pricing Guide: Keywords, Domain Endpoints & Live Rate Math](https://everyinfra.com/en/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **中文完整版:** [everyinfra.com/blog/seo-api-keywords-domains-endpoints-pricing-guide](https://everyinfra.com/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/seo-api-keywords-domains-endpoints-pricing-guide](https://everyinfra.com/es/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/seo-api-keywords-domains-endpoints-pricing-guide](https://everyinfra.com/ja/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **Free Zero-Login Utility:** [Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-a-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)

Engineering teams building rank trackers, programmatic content planners, keyword gap matrices, or automated agency audit pipelines hit a structural pricing divide before parsing their first JSON array. **EveryInfra** groups `9` synchronous REST endpoints across [`/keywords-api`](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`5` actions) and [`/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`4` actions) behind one unified contract at [`https://api.everyinfra.com/api/v1/social`](https://api.everyinfra.com/api/v1/social), funded by a `$10` non-expiring USD deposit without seat licenses or monthly minimum commitments. Pair those `9` endpoints with [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) under the same Bearer key and developers avoid juggling separate upfront deposits, asynchronous task polling queues, or subscription-gated unit buckets when prototyping or running variable workloads.

Commercial demand for programmatic search intelligence remains concentrated around core keyword and domain endpoints, as measured on `2026-12-22` across US search data (`seo api` records `210` monthly searches at a **`$29.58` CPC** and `KD=26`; `backlink api` logs `110` monthly searches at **`$23.22` CPC** and `KD=37`; `dataforseo alternative` draws `50` monthly searches at **`$19.62` CPC** and `KD=16`; `keyword research api` records `50` monthly searches with `KD=10`; and `domain authority api` shows `10` monthly searches at `KD=23`). Verified at `13:47` Singapore time (`SGT`) on `2026-12-22` via [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json), the EveryInfra gateway serves `145` live platforms, `1,274` data capabilities, and `17` search tools with single top-up bonus tiers (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`; calls bill at catalog list price and balances never expire) visible on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) and key creation instructions in the [API quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4#quickstart). For teams also evaluating raw SERP retrieval, our [DataForSEO alternatives comparison](https://everyinfra.com/en/blog/dataforseo-alternatives?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) breaks down live web search rates alongside these keyword and domain endpoints.

Comparing primary vendor pricing pages side by side shows why entry gates and billing units dictate real project economics more than headline per-row estimates. According to [DataForSEO's pricing overview](https://dataforseo.com/pricing), DataForSEO requires no monthly subscription and holds balances indefinitely, yet enforces a **`$50` minimum account top-up** (following a `$1` new-account trial balance) while pricing [Keywords Data API](https://dataforseo.com/pricing/keywords-data) from `$1.20 / 1K` tasks and [DataForSEO Labs](https://dataforseo.com/pricing/dataforseo-labs) at `$0.012 / task + $0.00012 / item` in Live mode. Meanwhile, [Semrush's API access specification](https://developer.semrush.com/api/v4/get-started/api-access/) gates SEO API v4 behind an eligible plan (`SEO API` subscription including `1M` API units/month, `SEO Classic Business` with separately purchased units, or `Semrush One Advanced`), and [Semrush's API unit balance guide](https://developer.semrush.com/api/v4/get-started/api-units-balance/) demonstrates how a single sweep of `500` organic keywords across `50` domains at `10` units per keyword consumes **`250,000` API units** out of a non-rollover monthly allotment.

| SEO API Provider (`2026-12-22` Verified) | Minimum Entry & Subscription Gate | Keyword Volume, Difficulty & Intent Rates | Domain Overview, Rankings & Gap Rates | Queue Model, Speed & Validation Guard |
| --- | --- | --- | --- | --- |
| **EveryInfra `/keywords-api` & `/seo-domains-api`** ([Catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=keywords)) | **`$10` min USD top-up**, `$0/mo` fixed fee; balance never expires | `search_volume` **`$0.153`** (`<=1K` kw); `overview` **`$0.163208`** (`<=700` kw); `difficulty`/`intent` **`$0.224403`** (`<=1K` kw); `ideas` **`$0.040806`** (`100` rows) | `overview` **`$0.020611`** (`1` domain); `ranked_keywords`, `competitors`, `keyword_intersection` **`$0.040806`** (`100` rows/unit) | `100%` synchronous `POST` (`776.9–9,128.6 ms` live); **`HTTP 422` rejected `<190 ms` at `$0.00`** |
| **DataForSEO** ([Pricing](https://dataforseo.com/pricing) / [Labs](https://dataforseo.com/pricing/dataforseo-labs)) | **`$50` min top-up** (`$1` trial); `$0/mo` sub; balance never expires | `Keywords Data` from `$1.20/1K` tasks; Google Ads **`$0.06`** Standard (`1–3h`) / **`$0.09`** Live (`<=7s`, `12` req/min) | `Labs` Live **`$0.012/task + $0.00012/item`** (`$0.132` for `1K` rows; historical `$0.12 + $0.0012`; clickstream `2x`) | Standard (`POST+GET` queue) vs Live (`POST`); error tasks handled in task status payloads |
| **Semrush SEO API v4** ([Access](https://developer.semrush.com/api/v4/get-started/api-access/) / [Pricing](https://www.semrush.com/pricing/)) | Requires **`SEO API`** sub (`1M` API units/mo), `Classic Business`, or `Semrush One Advanced` | Unit cost varies by endpoint and returned rows; unused monthly units do not roll over | Per-line or per-request unit pricing (e.g., `500` kw × `10` units × `50` domains = **`250,000` units**) | Synchronous `Authorization: Apikey` JSON/CSV; `error.retryable` flags retry eligibility |

![Horizontal bar chart comparing Dec 22, 2026 verified OVH production USD cost per call across EveryInfra keyword and domain REST endpoints: keywords/difficulty up to 1,000 keywords at $0.2244, keywords/intent up to 1,000 keywords at $0.2244, keywords/overview up to 700 keywords at $0.1632, keywords/search_volume up to 1,000 keywords with 4-year history at $0.1530, keywords/ideas and seo_domains ranked_keywords, competitors, and keyword_intersection at $0.0408 per 100 rows, and seo_domains/overview at $0.0206 per domain call.](https://everyinfra.com/articles/seo-api-keywords-domains-endpoints-pricing-guide/fig-01-seo-keywords-domains-per-call-usd.light.svg)

*Verified Dec 22, 2026 OVH live per-call pricing (bar chart) across all 9 EveryInfra keyword and domain endpoints with zero monthly subscriptions.*

## Unified Python 3 REST Pipeline for All 9 Keyword and Domain Endpoints

Wiring keyword intelligence and domain competitive discovery into one automated script removes the boilerplate mismatch between Google Ads task queues, proprietary Labs endpoints, and plan-locked reporting APIs. EveryInfra routes all `9` capabilities—[`keywords/search_volume`](https://everyinfra.com/en/keywords-api/search_volume?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`keywords/ideas`](https://everyinfra.com/en/keywords-api/ideas?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`keywords/difficulty`](https://everyinfra.com/en/keywords-api/difficulty?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`keywords/intent`](https://everyinfra.com/en/keywords-api/intent?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`keywords/overview`](https://everyinfra.com/en/keywords-api/overview?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`seo_domains/overview`](https://everyinfra.com/en/seo-domains-api/overview?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`seo_domains/ranked_keywords`](https://everyinfra.com/en/seo-domains-api/ranked_keywords?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), [`seo_domains/competitors`](https://everyinfra.com/en/seo-domains-api/competitors?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), and [`seo_domains/keyword_intersection`](https://everyinfra.com/en/seo-domains-api/keyword_intersection?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)—through `POST https://api.everyinfra.com/api/v1/social` using a single `Bearer` header and identical JSON wrapper (`{"platform": ..., "action": ..., "params": ...}`). Because each response returns normalized top-level `billing.charged_usd`, `quota.remaining.amount`, and `next_page_token` metadata, production collectors can log exact dollar spend per step instead of translating proprietary unit conversions after month-end.

Robust client code should strictly separate non-retryable validation errors from transient rate or capacity responses in line with [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) Problem Details semantics. Whenever a caller forgets a required field such as `keywords` or `target`, EveryInfra intercepts the malformed payload before execution and returns `HTTP 422 missing_param` with `fault: "request"`, `retryable: false`, and a working `example` payload at `$0.00` spent. By relying solely on Python 3 standard library modules—[`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`json`](https://docs.python.org/3/library/json.html), and [`csv`](https://docs.python.org/3/library/csv.html)—the pipeline below queries batch keyword search volume with four-year monthly trends, fetches keyword overview metrics with SERP signals, inspects a target domain overview, paginates ranked keywords via `next_page_token`, computes competitor keyword gaps, and exports two normalized CSV files while auditing total USD spent:

```text
#!/usr/bin/env python3
"""Sync SEO keyword and domain collector using Python 3 standard library only."""
import csv
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def call_seo_api(platform: str, action: str, params: dict, max_retries: int = 3) -> dict:
    """Execute sync POST; stop immediately on 4xx validation/auth errors, backoff on 429/503."""
    payload = json.dumps({"platform": platform, "action": action, "params": params}).encode("utf-8")
    for attempt in range(max_retries):
        req = urllib.request.Request(
            API_URL,
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "everyinfra-seo-pipeline/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", "replace")
            if exc.code in (400, 401, 402, 422):
                raise RuntimeError(f"Non-retryable HTTP {exc.code}: {err_body}") from exc
            if exc.code in (429, 503) and attempt + 1 < max_retries:
                wait_s = int(exc.headers.get("Retry-After") or (2 ** (attempt + 1)))
                time.sleep(min(wait_s, 30))
                continue
            raise RuntimeError(f"Gateway HTTP {exc.code}: {err_body}") from exc
    raise RuntimeError("Exceeded retry budget")


def fetch_paginated(platform: str, action: str, params: dict, max_pages: int = 2) -> tuple[list[dict], float]:
    """Iterate page_token within its 24-hour TTL and track cumulative USD charges."""
    rows: list[dict] = []
    spent = 0.0
    token = None
    for _ in range(max_pages):
        req_params = dict(params)
        if token:
            req_params["page_token"] = token
        res = call_seo_api(platform, action, req_params)
        spent += float((res.get("billing") or {}).get("charged_usd") or 0.0)
        rows.extend(res.get("results") or [])
        token = res.get("next_page_token")
        if not token:
            break
    return rows, spent


def run_seo_audit(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    total_usd = 0.0

    # 1. Batch search volume (up to 1,000 keywords per call, up to 4 years history)
    vol_res = call_seo_api(
        "keywords",
        "search_volume",
        {
            "keywords": ["seo api", "keyword research api", "backlink api", "dataforseo alternative"],
            "country": "us",
            "language": "en",
            "date_from": "2024-01-01",
        },
    )
    total_usd += float((vol_res.get("billing") or {}).get("charged_usd") or 0.0)

    # 2. Combined overview (volume + KD + intent + SERP item types, up to 700 keywords)
    ov_res = call_seo_api(
        "keywords",
        "overview",
        {"keywords": ["seo api", "backlink api"], "country": "us", "language": "en", "include_serp_info": True},
    )
    total_usd += float((ov_res.get("billing") or {}).get("charged_usd") or 0.0)

    # 3. Domain rank overview + paginated ranked keywords + keyword gap intersection
    dom_res = call_seo_api("seo_domains", "overview", {"target": "ahrefs.com", "country": "us", "language": "en"})
    total_usd += float((dom_res.get("billing") or {}).get("charged_usd") or 0.0)

    ranked_rows, ranked_usd = fetch_paginated(
        "seo_domains",
        "ranked_keywords",
        {"target": "everyinfra.com", "country": "us", "language": "en", "status": "live"},
        max_pages=1,
    )
    total_usd += ranked_usd

    gap_rows, gap_usd = fetch_paginated(
        "seo_domains",
        "keyword_intersection",
        {"target": "everyinfra.com", "competitor": "dataforseo.com", "country": "us", "language": "en", "match": "both"},
        max_pages=1,
    )
    total_usd += gap_usd

    with (out_dir / "seo_keywords.csv").open("w", newline="", encoding="utf-8") as kf:
        kw_writer = csv.writer(kf)
        kw_writer.writerow(["keyword", "search_volume", "cpc", "competition", "competition_index", "top_bid_high"])
        for row in vol_res.get("results") or []:
            kw_writer.writerow([
                row.get("keyword", ""),
                row.get("search_volume", ""),
                row.get("cpc", ""),
                row.get("competition", ""),
                row.get("competition_index", ""),
                row.get("top_of_page_bid_high", ""),
            ])

    with (out_dir / "seo_domain_rankings.csv").open("w", newline="", encoding="utf-8") as df:
        dom_writer = csv.writer(df)
        dom_writer.writerow(["keyword", "search_volume", "position", "absolute_position", "est_traffic", "ranking_url"])
        for item in ranked_rows:
            kd = item.get("keyword_data") or {}
            ki = kd.get("keyword_info") or {}
            serp = ((item.get("ranking") or {}).get("serp_item") or {})
            dom_writer.writerow([
                kd.get("keyword", ""),
                ki.get("search_volume", ""),
                serp.get("position", ""),
                serp.get("absolute_position", ""),
                serp.get("est_traffic", ""),
                serp.get("url", ""),
            ])

    org = (((dom_res.get("results") or {}).get("metrics") or {}).get("organic") or {})
    print(f"ahrefs.com organic keywords={org.get('count')} est_traffic={org.get('est_traffic')}")
    print(f"Saved {len(vol_res.get('results') or [])} keyword rows, {len(ranked_rows)} ranked rows, {len(gap_rows)} gap rows | spent=${total_usd:.6f}")


if __name__ == "__main__":
    run_seo_audit(Path("./seo_exports"))
```

Inspecting the execution flow above shows why synchronous orchestration slashes integration complexity across multi-stage workflows. Because `keywords/overview` bundles Google Ads volume, estimated keyword difficulty, intent classification, top-10 average backlinks (`avg_backlinks_info`), and SERP feature presence (`serp_item_types`) in a single sub-second response (`776.9 ms` in live production), scripts no longer need to reconcile separate asynchronous job IDs before scoring target keywords. Meanwhile, adding `"mode": "async"` to any request body immediately returns a `job_id` retrievable via `GET /api/v1/jobs/{job_id}` whenever pipelines scale into massive multi-thousand-row sweeps.

![Screenshot of four live OVH production API response cards captured Dec 22, 2026 at 13:41 SGT for EveryInfra keywords and seo_domains endpoints: keywords/search_volume HTTP 200 in 4,389.9 ms at $0.153 (req_4ede487e937945a4), keywords/difficulty and intent HTTP 200 in 2,706.8 ms at $0.2244 (req_6316aa8f8edd429c), seo_domains/overview for ahrefs.com HTTP 200 in 815.5 ms at $0.0206 (req_230872d5951049fc), and empty keywords array HTTP 422 missing_param guard in 127.2 ms at $0.0000 (req_bb23ef452ed748a0).](https://everyinfra.com/articles/seo-api-keywords-domains-endpoints-pricing-guide/img-01-keywords-domains-live-receipts.webp)

*Dec 22, 2026 13:41 SGT live OVH receipt snapshot verifying sub-second overview latency, batch keyword pricing, and $0.00 HTTP 422 parameter rejection.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)

## Live OVH Gateway Receipts and Endpoint Parameter Rules

Every figure cited for EveryInfra in this benchmark comes directly from live production probes executed against `POST https://api.everyinfra.com/api/v1/social` on **`2026-12-22` at `13:41` SGT**, cross-checked against the unauthenticated [Keywords catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=keywords), [SEO Domains catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains), and [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json). All `9` functional calls completed with `HTTP 200` on the first synchronous round-trip in `776.9 ms` to `9,128.6 ms`, while both intentionally invalid payloads triggered `HTTP 422 missing_param` in `127.2 ms` and `182.5 ms` with **`$0.00`** billed.

| Live OVH Probe (`2026-12-22 13:41 SGT`) | Submitted Parameters | HTTP & Latency | Request ID & Charged USD | Verified Returned Values & Schema Notes |
| --- | --- | --- | --- | --- |
| [`keywords/search_volume`](https://everyinfra.com/en/keywords-api/search_volume?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `keywords=["google news api","seo api","trendyol api"]`, `country="us"`, `limit=10` | `HTTP 200` · `4,389.9 ms` | `req_4ede487e937945a4` · **`$0.153`** | `3` rows; `"google news api"` `vol=480`, `cpc=$6.27`, `comp_idx=34`, `12` monthly slices |
| [`keywords/ideas`](https://everyinfra.com/en/keywords-api/ideas?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `keywords=["google news api"]`, `phrase_match=true` | `HTTP 200` · `1,627.5 ms` | `req_ee9dfdcffd3a4db7` · **`$0.040806`** | `100` rows + `next_page_token`; `"news"` `vol=20,400,000`, `KD=100`, `22,496.2` ref domains |
| [`keywords/difficulty`](https://everyinfra.com/en/keywords-api/difficulty?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `keywords=["google news api","seo api","dataforseo alternative"]` | `HTTP 200` · `2,706.8 ms` | `req_6316aa8f8edd429c` · **`$0.224403`** | `3` rows; `"google news api"` `KD=17`, `"seo api"` `KD=26`, `"dataforseo alternative"` `KD=16` |
| [`keywords/intent`](https://everyinfra.com/en/keywords-api/intent?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `keywords=["google news api","seo api","backlink api"]` | `HTTP 200` · `2,707.6 ms` | `req_93cbe0d06b8a4bb5` · **`$0.224403`** | `3` rows; `intent.label="informational"` plus `secondary_intents` array |
| [`keywords/overview`](https://everyinfra.com/en/keywords-api/overview?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `keywords=["seo api","backlink api"]`, `include_serp_info=true` | `HTTP 200` · `776.9 ms` | `req_1f196d46bb914c81` · **`$0.163208`** | `2` rows; `"backlink api"` `vol=110`, `cpc=$23.22`, `KD=37`, `ai_overview` SERP flag, `2018-10` history |
| `keywords/search_volume` guard | `keywords=[]` (empty array) | `HTTP 422` · `127.2 ms` | `req_bb23ef452ed748a0` · **`$0.00`** | `code="missing_param"`, `param="keywords"`, `retryable=false` |
| [`seo_domains/overview`](https://everyinfra.com/en/seo-domains-api/overview?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `target="ahrefs.com"`, `country="us"`, `language="en"` | `HTTP 200` · `815.5 ms` | `req_230872d5951049fc` · **`$0.020611`** | `ahrefs.com`: `38,628` organic kw (`1,758` `#1`), `237,651.86` est_traffic, `$1,818,297.23` ETV cost |
| [`seo_domains/ranked_keywords`](https://everyinfra.com/en/seo-domains-api/ranked_keywords?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `target="everyinfra.com"`, `country="us"`, `language="en"` | `HTTP 200` · `1,839.7 ms` | `req_15fe3a849fb6437e` · **`$0.040806`** | `46` rows + `domain_metrics`; `"zlogin"` `vol=320`, `pos=6`, `abs_pos=7` |
| [`seo_domains/competitors`](https://everyinfra.com/en/seo-domains-api/competitors?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `target="dataforseo.com"`, `exclude_top_domains=true` | `HTTP 200` · `9,128.6 ms` | `req_787352c34c5541b1` · **`$0.040806`** | `100` rows; `dataforseo.com` `1,726` shared kw, `avg_pos=23.38`, `est_traffic=2,242.75` |
| [`seo_domains/keyword_intersection`](https://everyinfra.com/en/seo-domains-api/keyword_intersection?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `target="everyinfra.com"` vs competing marketplace domain | `HTTP 200` · `2,580.4 ms` | `req_f7c229e2b3c44ee6` · **`$0.040806`** | `19` shared rows; `"yahoo stock api"` `vol=2,400`, `cpc=$16.79`, `KD=24`, pos `33` vs `14` |
| `seo_domains/overview` guard | `{}` (missing `target`) | `HTTP 422` · `182.5 ms` | `req_484722006bb84c14` · **`$0.00`** | `code="missing_param"`, `param="target"`, working `example` object returned |

Six operational parameter boundaries govern clean deployment across these `9` endpoints, and ignoring them is the primary source of wasted rows or truncated batches in production scripts. First, maximize batch sizes up to the hard keyword ceiling: `keywords/search_volume`, `keywords/difficulty`, and `keywords/intent` charge a flat per-call rate (`$0.153`, `$0.224403`, and `$0.224403`) regardless of whether your `keywords` array contains `3` terms or `1,000` terms (each max `80` characters and `10` words), while `keywords/overview` accepts up to `700` keywords for `$0.163208`. Sending `1` keyword per request instead of batching `700–1,000` multiplies unit cost by up to `1,000×`. Second, distinguish per-call endpoints from paginated units: whereas `search_volume`, `difficulty`, `intent`, `overview`, and `seo_domains/overview` bill once per request, `keywords/ideas`, `seo_domains/ranked_keywords`, `seo_domains/competitors`, and `seo_domains/keyword_intersection` bill **`$0.040806` per started block of `100` rows** (`whole_pages_of=100`, default `100`, `max_limit=1000`, total pagination cap `10,000` rows across `24`-hour `next_page_token` cursors), so avoid requesting `limit=1000` unless your database actually consumes all `1,000` rows.

Next, control historical depth and noise filters directly inside request parameters. By default, `keywords/search_volume` returns the trailing `12` monthly entries (`2025-12` through `2026-11` in our probe), yet passing `date_from` explicitly pulls up to `4` years of monthly Google Ads demand in the same `$0.153` call without surcharges—while `keywords/overview` already exposed monthly series reaching back to `2018-10` on `"backlink api"`. On `seo_domains/competitors`, setting `exclude_top_domains: true` strips mega-sites (`wikipedia.org`, `amazon.com`, `youtube.com`) so your `100`-row billing unit surfaces true niche software competitors; on `seo_domains/keyword_intersection`, `match="both"` compares head-to-head rankings while `match="target_only"` isolates exclusive coverage; and on `ranked_keywords`, `result_types` accepts `["organic", "paid", "featured_snippet", "local_pack", "ai_overview_reference"]` to isolate AI Overview citations or organic spots separately.

Finally, normalize locale codes and sparse nulls before downstream aggregation. Pass two-letter lowercase ISO codes across `country` (`44` markets such as `us`, `gb`, `de`, `es`, `jp`, `br`, `sg`, `tr`, `id`) and `language` (`26` codes), omitting `https://` and `www.` on `target` domains (while noting `ranked_keywords` also accepts a full page URL for single-URL audits). Because Google Ads Keyword Planner suppresses search volume or CPC on restricted or ultra-low-volume queries (`cpc: null` appeared on `"zlogin"` in `ranked_keywords`) and `keywords/intent` may return `"probability": null` as observed on `"google news api"`, guard numeric averages against `None` before persisting reports.

## DataForSEO Pricing Structure vs. Semrush API Units Explained

Understanding how DataForSEO and Semrush meter identical SEO intelligence workloads explains why teams often split workloads or migrate smaller-to-mid-sized workflows onto unified pay-as-you-go APIs. On DataForSEO, zero monthly fee does not mean zero capital lock-in: both the [pricing overview](https://dataforseo.com/pricing) and the [minimum payment policy](https://dataforseo.com/help-center/minimum-payment) enforce a **`$50` minimum account deposit** (which never expires once topped up, alongside a `$1` new-user trial balance and free Sandbox testing), while pricing splits across queuing modes and rate limits.

Under **Keywords Data API (`Google Ads`)**, [DataForSEO's Keywords Data pricing](https://dataforseo.com/pricing/keywords-data) and [Google Ads API pricing breakdown](https://dataforseo.com/pricing/keywords-data/google-ads) start at `$1.20 / 1K` tasks for Trends (`$0.0012` explore tasks), while `/keywords_data/google_ads/*` charges **`$0.06` per task** (`$60 / 1M` keywords at `1,000` keywords/task) in **Standard queue** (`POST + GET` polling with `1–3` hour turnaround) versus **`$0.09` per task** (`$90 / 1M` keywords) in **Live mode** (single `POST`, up to `7` seconds average turnaround, capped at **`12` requests per minute** per account). As detailed in the [Google Ads Search Volume Live reference](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/), every task returns Google Ads data up to `1,000` keywords, billed purely per submitted task regardless of matched count.

Under **DataForSEO Labs (`Google` endpoints)**, [DataForSEO Labs pricing](https://dataforseo.com/pricing/dataforseo-labs) and the [Labs Google API fee table](https://dataforseo.com/pricing/dataforseo-labs/dataforseo-google-api) run proprietary endpoints like [Domain Rank Overview Live](https://docs.dataforseo.com/v3/dataforseo_labs/google/domain_rank_overview/live/) and [Ranked Keywords Live](https://docs.dataforseo.com/v3/dataforseo_labs/google/ranked_keywords/live/) strictly in Live mode (`~2` seconds average, up to `10,000` calls/minute and `30` concurrent requests) at **`$0.012 per task + $0.00012 per item`** (`$132 / 1M` items at `1,000` items/task). Exceptions apply—such as Historical Rank Overview and Historical Bulk Traffic Estimation at **`$0.12 + $0.0012`** per item—and enabling `include_clickstream_data=true` **doubles** the request charge.

Semrush structures API v4 access entirely around subscription eligibility and a monthly **API unit** quota rather than unbundled per-request USD charges. According to [Semrush API v4 Access Docs](https://developer.semrush.com/api/v4/get-started/api-access/) and the [SEO API v4 Overview](https://developer.semrush.com/api/v4/seo/overview/) (updated December 17–21, 2026), developers can only call the SEO API under three eligible subscription paths: the dedicated **SEO API subscription** (which [Semrush API Plans and Pricing](https://www.semrush.com/pricing/semrush-api/) specifies includes **`1M` API units per month** alongside an SEO Business plan), **SEO Classic Business** (requiring separate API unit package purchases), or **Semrush One Advanced** (listed on [Semrush's main pricing page](https://www.semrush.com/pricing/) for `40` tracked websites, `5,000` daily tracked keywords, and API data integration). Requests authenticate via `Authorization: Apikey YOUR_API_KEY` ([v4 Quick Start](https://developer.semrush.com/api/v4/get-started/quick-start/)), return JSON (`meta` + `data`) or optional `format=csv` on keyword/backlink reports, and meter consumption per request or per returned line—where unused monthly API units **do not roll over** at cycle reset. Crucially, per [Semrush's API units balance documentation](https://developer.semrush.com/api/v4/get-started/api-units-balance/) and official cost calculation guidance, unit burn scales multiplicatively: analyzing `500` organic keywords across `50` domains at `10` units per keyword consumes **`500 × 10 × 50 = 250,000` API units**—`25%` of a `1M`-unit monthly allowance in a single sweep before pulling historical months, competitors, or backlink rows.

## Monthly TCO Modeling Across Real SEO Workloads

Comparing raw sticker rates without modeling actual payload sizes obscures where each platform wins or loses on cost. Below we calculate transparent monthly totals across two realistic production workloads—using only verified `2026-12-22` rates and explicit batch assumptions (`0` invented pricing for Semrush, citing only its documented unit consumption math).

First, take a **startup or product team running a modest monthly audit (`$10` budget ceiling)**: auditing `20` competitor domains (`overview`), collecting top `100` ranked keywords per domain (`20` calls), pulling `10` seed keyword expansions (`100` rows each), and scoring `500` target keywords across `search_volume`, `difficulty`, and `intent` (`1` batched call each). On **EveryInfra**, `20 × $0.020611` (`seo_domains/overview` = `$0.4122`) plus `20 × $0.040806` (`seo_domains/ranked_keywords` = `$0.8161`) plus `10 × $0.040806` (`keywords/ideas` = `$0.4081`) plus `$0.153 + $0.224403 + $0.224403` (`500` batched keywords = `$0.6018`) produces a **total monthly spend of `$2.24`**. That entire monthly workflow fits over four times inside a single `$10` non-expiring deposit with zero unused balance expiration. By contrast, **DataForSEO** requires depositing **`$50` upfront** just to activate live production calls beyond its `$1` trial balance (even though raw API consumption for those exact tasks would compute to roughly `$0.90–$1.20` across Live Labs and Ads calls), while **Semrush** requires holding an eligible `SEO API`, `Classic Business`, or `Semrush One Advanced` subscription before sending request #1.

Second, model a **growth SEO agency executing monthly client benchmarks (`50` domains × `500` ranked keywords + `50` competitor discoveries + `5,000` keyword enrichment lookups)**. On **Semrush**, following the official documentation calculation example verbatim, extracting `500` organic keywords across `50` domains at `10` units per keyword spends **`250,000` API units** (`25%` of the `1M` monthly pool included with an SEO API plan) before factoring in competitor lists or historical trend queries, with unspent monthly units resetting at cycle end. On **EveryInfra** synchronous PAYG, `50` domain overviews (`$1.0306`) + `50 × 5` billing blocks of `ranked_keywords` (`500` rows/domain = `$10.2015`) + `50` competitor lookups (`100` rows each = `$2.0403`) + `5` batches of `1,000`-keyword `search_volume`, `difficulty`, and `intent` (`5 × $0.601806 = $3.0090`)—or `8` batched `keywords/overview` calls (`$1.3057`)—comes to **`$14.58–$16.28` total** for the entire `50`-domain run. Every API call bills cleanly at list rate (`$14.58–$16.28` per `50`-domain sweep), while single top-ups unlock extra non-expiring balance (`+$10` at `$100`, `+$75` at `$500`, `+$200` at `$1,000`, `+$750` at `$3,000`, `+$1,500` at `$5,000`) with zero recurring seat charges when client retainers pause. On **DataForSEO Labs + Google Ads Live** (once past the `$50` entry deposit), `50` `domain_rank_overview` (`50 × $0.01212 = $0.606`) + `50` `ranked_keywords` at `500` items (`50 × ($0.012 + 500 × $0.00012) = $3.60`) + `50` `competitors` at `100` rows (`50 × $0.024 = $1.20`) + `5,000` `search_intent` (`5 × $0.012 + 5,000 × $0.00012 = $0.66`) + `5` Google Ads Live `search_volume` (`5 × $0.09 = $0.45`) equals **`$6.52` in raw task consumption**.

That side-by-side math highlights the honest engineering tradeoff: **DataForSEO** offers lower marginal per-item pricing on massive SEO-only table extractions once you clear the `$50` upfront top-up and build around `POST + GET` queues or `12 req/min` Google Ads Live limits, while **EveryInfra** eliminates the `$50` barrier (`$10` min), unifies `145` total platforms (including [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), SERPs, AI visibility trackers, and commerce feeds) behind one synchronous contract, bundles multi-year monthly history inside `keywords/search_volume` without asynchronous polling, and protects budgets from script typos with `$0.00` `HTTP 422` guards.

```bash
# Quick bash verification against unauthenticated catalogs and OpenAPI spec
curl -fsS "https://api.everyinfra.com/api/v1/social/catalog?platform=keywords" | head -c 400
curl -fsS "https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains" | head -c 400

# Live domain overview check via single Bearer token ($0.020611)
curl -fsS https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"seo_domains","action":"overview","params":{"target":"ahrefs.com","country":"us","language":"en"}}'
```

## Decision Boundaries and Four-Step Rollout Matrix

Selecting the right stack means keeping specialized platforms where their architecture genuinely fits while routing lean, multi-surface automation onto unified REST endpoints. Review the operational boundaries below before locking in vendor dependencies for `2027` pipelines:

| Selection Dimension | EveryInfra `/keywords-api` & `/seo-domains-api` | DataForSEO (`Keywords Data` & `Labs`) | Semrush (`SEO API v4`) |
| --- | --- | --- | --- |
| **Best Fit Workload** | Instant sync keyword + domain pipelines, multi-platform SaaS tools (`145` platforms), low-barrier `$10` pilots | High-volume (`500K+` rows/mo) SEO-only data warehouses comfortable with `$50` top-ups & async queues | Teams already paying for `SEO API` (`1M` units/mo), `Classic Business`, or `Semrush One Advanced` |
| **Upfront Cash & Lock-In** | **`$10` min deposit**, `$0/mo` fee, never expires | **`$50` min deposit**, `$0/mo` fee, never expires | Eligible subscription required; monthly units expire |
| **Error & Validation Safety** | **`HTTP 422` blocked `<190 ms` at `$0.00`** with `example` | Standard `20000` task codes / async job states | `meta.request_id` + `error.retryable` boolean |
| **Cross-Stack Consolidation** | Same Bearer key accesses [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), SERPs & social feeds | Broad SEO/SERP/On-Page/Merchant suite | Tight integration with Semrush Projects & Site Audit |

Follow this four-step sequence to bring EveryInfra keyword and domain pipelines online cleanly:

1. **Audit live schemas without authentication**: Pull the [Keywords JSON catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=keywords), [SEO Domains JSON catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains), and [OpenAPI 3.1 spec](https://api.everyinfra.com/openapi.json) to lock field types (`keyword_info`, `avg_backlinks_info`, `domain_metrics`), then review single top-up bonus tiers on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) and generate `EVERYINFRA_API_KEY` via [`/docs#quickstart`](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4#quickstart).
1. **Batch keywords and verify `HTTP 422` fail-fast behavior**: Group seed terms up to `1,000` per request on [`/keywords-api`](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`search_volume`, `difficulty`, `intent`) or `700` on `overview`, and confirm your wrapper aborts immediately without retry whenever `HTTP 422` fires.
1. **Chain domain discovery into keyword gap audits**: Start with lightweight [`seo_domains/overview`](https://everyinfra.com/en/seo-domains-api/overview?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) checks (`$0.020611`) to qualify domains, pass qualified targets into [`seo_domains/competitors`](https://everyinfra.com/en/seo-domains-api/competitors?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`exclude_top_domains=true`) and `keyword_intersection`, and exhaust `next_page_token` within its `24`-hour validity window.
1. **Extend across backlinks and SERP benchmarks**: Reuse the same Bearer token on [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) to cross-check referring domains against keyword difficulty scores, or pair keyword research with our [DataForSEO alternatives SERP architecture](https://everyinfra.com/en/blog/dataforseo-alternatives?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) for end-to-end rank monitoring.

## FAQ

### How many keywords can I send in one EveryInfra call, and how do `search_volume` and `overview` differ?

[`keywords/search_volume`](https://everyinfra.com/en/keywords-api/search_volume?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), `keywords/difficulty`, and `keywords/intent` accept `1` to `1,000` keywords per synchronous request (`$0.153`, `$0.224403`, and `$0.224403` flat per call), returning Google Ads search volume, CPC, competition index, and monthly history (`date_from` up to `4` years back on `search_volume`). [`keywords/overview`](https://everyinfra.com/en/keywords-api/overview?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) accepts `1` to `700` keywords (`$0.163208` flat per call) and bundles search volume, estimated difficulty, intent, top-10 average backlink stats (`avg_backlinks_info`), and optional SERP feature composition (`include_serp_info=true`) inside one response.

### How does pagination and billing work on `seo_domains` and `keywords/ideas`?

`seo_domains/overview` returns a single domain summary for `$0.020611`. The four list endpoints—`keywords/ideas`, `seo_domains/ranked_keywords`, `seo_domains/competitors`, and `seo_domains/keyword_intersection`—bill **`$0.040806` per started block of `100` rows** (`whole_pages_of=100`, `default_limit=100`, `max_limit=1000`), expose a `next_page_token` valid for `24` hours up to `10,000` total rows, and support `"mode": "async"` if you prefer polling `GET /api/v1/jobs/{job_id}` on deep crawls.

### How do EveryInfra's `$10` minimum and top-up bonuses compare with DataForSEO and Semrush?

EveryInfra requires a **`$10` minimum non-expiring USD top-up** with zero monthly subscription fees; API calls meter at list price, and single top-ups receive non-expiring bonus credit (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`). DataForSEO also has no monthly subscription or expiration, yet enforces a **`$50` minimum top-up** (`$1` trial balance) alongside separate Standard (`1–3h`) and Live (`12` req/min on Google Ads) rates. Semrush SEO API v4 requires an eligible plan (`SEO API` with `1M` monthly API units, `Classic Business` with separately purchased unit packs, or `Semrush One Advanced`) whose unused monthly units expire at renewal. All third-party rates and quotas remain subject to each vendor's official pricing pages.

### Are malformed requests or missing parameters billed on `/keywords-api` and `/seo-domains-api`?

During our `2026-12-22 13:41 SGT` live OVH production verification, sending `{"keywords": []}` to `keywords/search_volume` (`req_bb23ef452ed748a0`) and `{}` to `seo_domains/overview` (`req_484722006bb84c14`) triggered pre-billing `HTTP 422 missing_param` rejections in `127.2 ms` and `182.5 ms` respectively, with **`$0.00`** billed and `retryable: false` in the [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) error payload.

Verification note: Drafted with AI assistance and verified by engineering staff on `2026-12-22` SGT. EveryInfra platform counts (`145` platforms, `1,274` capabilities, `17` search tools) and all `11` live OVH production probes (`req_4ede487e937945a4`, `req_ee9dfdcffd3a4db7`, `req_6316aa8f8edd429c`, `req_93cbe0d06b8a4bb5`, `req_1f196d46bb914c81`, `req_bb23ef452ed748a0`, `req_230872d5951049fc`, `req_15fe3a849fb6437e`, `req_787352c34c5541b1`, `req_f7c229e2b3c44ee6`, and `req_484722006bb84c14`) were captured on `2026-12-22` at `13:41–13:47` SGT. DataForSEO pricing pages, DataForSEO v3 docs, Semrush API v4 docs, and US keyword demand metrics were verified directly on `2026-12-22`; all third-party fees, quotas, and eligibility rules remain subject to each vendor's official pricing pages.

## References

1. EveryInfra, "Unified Social & SEO POST Endpoint", verified December 22, 2026, https://api.everyinfra.com/api/v1/social
1. EveryInfra, "Keywords API Catalog (`search_volume`, `ideas`, `difficulty`, `intent`, `overview`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=keywords
1. EveryInfra, "SEO Domains API Catalog (`overview`, `ranked_keywords`, `competitors`, `keyword_intersection`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=seo_domains
1. EveryInfra, "Live Platform Telemetry (`145` platforms, `1,274` capabilities, `17` search tools)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. DataForSEO, "API Pricing – Pay-As-You-Go Rates ($50 Minimum Top-Up)", accessed December 22, 2026, https://dataforseo.com/pricing
1. DataForSEO, "Keywords Data API Pricing (From $1.20 / 1K Tasks)", accessed December 22, 2026, https://dataforseo.com/pricing/keywords-data
1. DataForSEO, "Google Ads API Pricing ($0.06 Standard / $0.09 Live)", accessed December 22, 2026, https://dataforseo.com/pricing/keywords-data/google-ads
1. DataForSEO, "DataForSEO Labs API Pricing ($0.012 / Task + $0.00012 / Item)", accessed December 22, 2026, https://dataforseo.com/pricing/dataforseo-labs
1. DataForSEO, "DataForSEO Labs Google API Pricing & Exceptions", accessed December 22, 2026, https://dataforseo.com/pricing/dataforseo-labs/dataforseo-google-api
1. DataForSEO Docs, "Google Ads Search Volume Live API (`keywords_data/google_ads/search_volume/live`)", accessed December 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. DataForSEO Docs, "Domain Rank Overview Live API (`dataforseo_labs/google/domain_rank_overview/live`)", accessed December 22, 2026, https://docs.dataforseo.com/v3/dataforseo_labs/google/domain_rank_overview/live/
1. DataForSEO Docs, "Ranked Keywords Live API (`dataforseo_labs/google/ranked_keywords/live`)", accessed December 22, 2026, https://docs.dataforseo.com/v3/dataforseo_labs/google/ranked_keywords/live/
1. Semrush Developer Portal, "API Access (SEO Classic Business, SEO API Plan, Semrush One Advanced)", updated December 17, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/get-started/api-access/
1. Semrush Developer Portal, "API Unit Balance & Corporate Allocations", updated December 9, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/get-started/api-units-balance/
1. Semrush Developer Portal, "SEO API v4 Overview (`Authorization: Apikey` & Error Handling)", updated December 21, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/seo/overview/
1. Semrush Developer Portal, "API v4 Quick Start", updated December 17, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/get-started/quick-start/
1. Semrush, "SEO & AI Search Plans and Pricing", accessed December 22, 2026, https://www.semrush.com/pricing/
1. Semrush, "Semrush API Plans and Pricing (1M API Units/mo SEO API Plan)", accessed December 22, 2026, https://www.semrush.com/pricing/semrush-api/
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`json` — JSON encoder and decoder", https://docs.python.org/3/library/json.html
1. Python 3 Standard Library, "`csv` — CSV File Reading and Writing", https://docs.python.org/3/library/csv.html
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [中文版](https://everyinfra.com/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [Español](https://everyinfra.com/es/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [日本語](https://everyinfra.com/ja/blog/seo-api-keywords-domains-endpoints-pricing-guide?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
- [Free Companion Tool: Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-a-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-a-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
