---
title: "Google Ads Transparency Center API: 9 Sync Endpoints, $0.681/1K Ad Pulls & AR* Entity Schemas"
slug: google-ads-transparency-center-api
canonical_url: https://everyinfra.com/en/blog/google-ads-transparency-center-api
hashnode_url: https://everyinfra.hashnode.dev/google-ads-transparency-center-api
synced_at: 2026-12-23T03:09:42+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Google Ads Transparency Center API: 9 Sync Endpoints, $0.681/1K Ad Pulls & AR* Entity Schemas](https://everyinfra.com/en/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **中文完整版:** [everyinfra.com/blog/google-ads-transparency-center-api](https://everyinfra.com/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/google-ads-transparency-center-api](https://everyinfra.com/es/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/google-ads-transparency-center-api](https://everyinfra.com/ja/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **Free Zero-Login Utility:** [SERP & JSON-LD Schema Validator](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-hashnode-d-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)

> "Google Ads Transparency Center enforces strict disclosure separation between verified legal-entity advertiser identifiers (`AR*` IDs with disclosed legal name, jurisdiction, and verification status) and domain-level creative queries across `text`, `image`, and `video` ad formats." — Google Ads Transparency Center Policy & Taxonomy (`adstransparency.google.com`, 2026-12-21)

Automating competitive creative monitoring against Google's public ad disclosure archive routinely breaks when scrapers conflate a brand's domain string (such as `openai.com`) with its verified legal-entity primary key (`AR*`). Following the 2026-11-30 cutoff of legacy per-request schedules and the 2026-12-01 rollout of uniform per-item USD billing on the [EveryInfra pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), every synchronous endpoint in the `google_ads_transparency` API runs under a single rate card—from 100-creative `ads` pulls at `$0.000681` (`$0.681/1K` calls, or `$0.00681/1K` creatives). Verified against live production receipts captured on 2026-12-21 (SGT) and reviewed on 2026-12-22, this engineering guide breaks down all 9 endpoints, zero-charge `422` parameter guards, architectural differences versus Apify actors, Bright Data Scraping Browser, and SerpAPI, and a production Python CSV pipeline.

> [!KEY] **Verified Dec 21, 2026 (13:09 SGT) Live Findings** - **100-Creative Batch Density**: `ads` with `advertiser="openai.com"` (`req_fe9d706569fb4bf9`, `1.765s`) returned `100` structured creative rows for `$0.000681` (`$0.681/1K` calls, `rows_per_unit: 100`). - **Entity Disambiguation Proof**: Searching `advertiser_search` for `"OpenAI"` (`req_6e7b9fa45f13411a`, `1.782s`, `$0.000875`) returned Canadian entity `OpenAir Ads` (`AR03525703614943199233`) at rank 1 instead of `OpenAI OpCo, LLC` (`AR02788840342533701633`); domain anchoring via `ads` / `search_suggest` (`req_6bd32a0db58a4c46`) plus `advertiser_detail` (`req_48dd479c112b4eac` on Nike, Inc.) prevents misattribution. - **Zero-Charge 422 Boundaries**: Passing `domain` instead of `advertiser` to `ads` (`req_cd4d219c1b194bd9`, `0.304s`) or passing `advertiser` instead of `advertiser_id` to `advertiser_detail` (`req_603c8f25f52e447c`) fails fast with HTTP `422 missing_param` at `$0.00`.

```text
{
  "live_200_ads": {
    "request_id": "req_fe9d706569fb4bf9",
    "endpoint": "/api/v1/social/google_ads_transparency/ads",
    "payload": { "advertiser": "openai.com" },
    "status": 200,
    "latency_s": 1.765,
    "row_count": 100,
    "billing": {
      "charged": true,
      "charged_usd": 0.000681,
      "per_1k_usd": 0.680556,
      "rows_per_unit": 100,
      "rate_source": "live"
    },
    "sample": {
      "rank": 1,
      "ad_id": "CR09805053038438645761",
      "advertiser_id": "AR02788840342533701633",
      "advertiser_name": "OpenAI OpCo, LLC",
      "domain": "openai.com",
      "format": "text",
      "first_shown_at": "2026-10-27T01:37:26+00:00",
      "last_shown_at": "2026-12-21T04:17:49+00:00",
      "advertiser_ads_estimate": 3000,
      "advertiser_ads_estimate_max": 4000
    }
  },
  "live_422_guard_ads": {
    "request_id": "req_cd4d219c1b194bd9",
    "endpoint": "/api/v1/social/google_ads_transparency/ads",
    "payload": { "domain": "openai.com" },
    "status": 422,
    "latency_s": 0.304,
    "error": {
      "code": "missing_param",
      "message": "missing required param: advertiser",
      "param": "advertiser",
      "fault": "request",
      "retryable": false,
      "example": {
        "platform": "google_ads_transparency",
        "action": "ads",
        "params": { "advertiser": "lululemon.com" }
      }
    },
    "billing": null
  },
  "live_422_guard_advertiser_detail": {
    "request_id": "req_603c8f25f52e447c",
    "endpoint": "/api/v1/social/google_ads_transparency/advertiser_detail",
    "payload": { "advertiser": "openai.com" },
    "status": 422,
    "error": {
      "code": "missing_param",
      "message": "missing required param: advertiser_id",
      "param": "advertiser_id",
      "fault": "request",
      "retryable": false
    },
    "charged_usd": 0.0
  }
}
```

| Action | Price / Call (USD) | Price / 1K Calls (USD) | Mode | Required Params | Optional Params | Dec 21 Live Receipt & Sample Payload |
| --- | --- | --- | --- | --- | --- | --- |
| `ads` | `$0.000681` | `$0.681/1K` | `sync` | `advertiser` | `country`, `end_date`, `format`, `start_date`, `surface` | `req_fe9d706569fb4bf9` (`1.765s`, `100` rows, `OpenAI OpCo, LLC`, `CR09805053038438645761`) |
| `advertiser_search` | `$0.000875` | `$0.875/1K` | `sync` | `keyword` | `advertiser_country`, `country`, `page_token` | `req_6e7b9fa45f13411a` (`1.782s`, `10` rows, Rank 1 `OpenAir Ads` / `AR03525703614943199233`) |
| `ad_detail` | `$0.001597` | `$1.597/1K` | `sync` | `ad_id` | `advertiser_id`, `with_content` | Verified in catalog; retrieves per-creative content and detail metadata by `CR*` |
| `advertiser_detail` | `$0.001597` | `$1.597/1K` | `sync` | `advertiser_id` | None | `req_48dd479c112b4eac` (`2.004s`, `Nike, Inc.` / `AR16735076323512287233`, `duns_number: 50957364`) |
| `search_suggest` | `$0.003` | `$3.00/1K` | `sync` | `keyword` | `advertiser_country`, `country`, `page_token` | `req_6bd32a0db58a4c46` (`1.584s`, `2` rows, `type: domain`, `openai.com`) |
| `political_stats` | `$0.006` | `$6.00/1K` | `sync` | `region` | `advertiser_id`, `shown_end_date`, `shown_start_date` | Verified in catalog; regional political advertising aggregate statistics |
| `political_ads` | `$0.007333` | `$7.333/1K` | `sync` | `region` | `advertiser_id`, `format`, `impressions`, `keyword`, `page_token`, `shown_end_date`, `shown_start_date`, `sort`, `spend` | Verified in catalog; political creatives with spend and impression buckets |
| `removed_ad_detail` | `$0.016667` | `$16.667/1K` | `sync` | `ad_id` | None | Verified in catalog; policy enforcement detail for a single removed `CR*` creative |
| `removed_ads` | `$0.079194` | `$79.194/1K` | `sync` | None | `page_token` | Verified in catalog; paginated enumeration of removed ad disclosures |

![Bar chart of USD pricing spread across all 9 synchronous Google Ads Transparency Center API actions from $0.681/1K ads pulls to $79.194/1K removed_ads enumeration](https://everyinfra.com/articles/google-ads-transparency-center-api/fig-01-gads-transparency-endpoints-usd.en.light.svg)

*Bar chart of USD pricing spread across all 9 synchronous Google Ads Transparency Center API actions from $0.681/1K ads pulls to $79.194/1K removed_ads enumeration*

![Live Dec 21, 2026 verification receipts showing 100-row OpenAI creative pull, Nike AR* legal verification, and zero-charge 422 parameter boundary responses](https://everyinfra.com/articles/google-ads-transparency-center-api/img-01-gads-transparency-live-receipts.webp)

*Live Dec 21, 2026 verification receipts showing 100-row OpenAI creative pull, Nike AR* legal verification, and zero-charge 422 parameter boundary responses*

## Reproducible Creative Monitor & CSV Export Architecture

Engineering teams building ad-creative trackers want deterministic JSON schemas, predictable USD metering per call, and zero headless-browser container churn across Google's ad surfaces (`Search`, `YouTube`, `Shopping`, `Maps`, and `Discover`). EveryInfra exposes all 9 `google_ads_transparency` operations synchronously under `POST /api/v1/social/google_ads_transparency/{action}` (as well as the unified `POST /api/v1/social` gateway) using the exact same API key and USD balance shared across 145 platforms; full authentication and webhook specifications are detailed in the [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) and on the [Google Ads Transparency API overview](https://everyinfra.com/en/google-ads-transparency-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), with per-action field schemas documented on [/en/google-ads-transparency-api/ads](https://everyinfra.com/en/google-ads-transparency-api/ads?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) and [/en/google-ads-transparency-api/advertiser_detail](https://everyinfra.com/en/google-ads-transparency-api/advertiser_detail?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4).

The zero-dependency Python 3 script below implements a production-safe incremental collector: it queries active creatives for a domain via `ads` (`$0.000681` per 100-row call), fails fast on non-retryable `422` contract errors so buggy callers never loop, applies exponential backoff strictly on `429` or `5xx` responses, enriches newly seen `AR*` advertiser IDs once via `advertiser_detail`, and writes normalized creative records with exact billing telemetry into a CSV snapshot.

```text
import csv
import json
import os
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List

BASE_URL = "https://api.everyinfra.com/api/v1/social/google_ads_transparency"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def call_gads_endpoint(action: str, params: Dict[str, Any], max_retries: int = 3) -> Dict[str, Any]:
    url = f"{BASE_URL}/{action}"
    body = json.dumps(params).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    for attempt in range(max_retries):
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8", errors="replace")
            if err.code == 422:
                # 422 missing_param indicates invalid caller schema (retryable=false, $0.00 charged)
                raise ValueError(f"422 Schema Guard on {action}: {raw}") from err
            if err.code in (429, 500, 502, 503, 504) and attempt < max_retries - 1:
                time.sleep(1.5 * (2 ** attempt))
                continue
            raise RuntimeError(f"HTTP {err.code} on {action}: {raw}") from err
    raise RuntimeError(f"Exhausted retries on {action}")


def export_domain_creatives(domain_or_advertiser: str, csv_path: str) -> None:
    # Step 1: Fetch up to 100 creative rows for $0.000681 (parameter must be `advertiser`, not `domain`)
    ads_resp = call_gads_endpoint("ads", {"advertiser": domain_or_advertiser})
    rows: List[Dict[str, Any]] = ads_resp.get("results") or ads_resp.get("data") or []
    charged_usd = ads_resp.get("billing", {}).get("charged_usd", 0.0)

    seen_ar_ids = set()
    fieldnames = [
        "ad_id",
        "advertiser_id",
        "advertiser_name",
        "domain",
        "format",
        "first_shown_at",
        "last_shown_at",
        "advertiser_ads_estimate_max",
        "legal_verified",
        "call_charged_usd",
    ]

    verified_cache: Dict[str, bool] = {}
    for row in rows:
        ar_id = row.get("advertiser_id", "")
        if ar_id and ar_id not in seen_ar_ids:
            seen_ar_ids.add(ar_id)
            # Step 2: Hydrate newly encountered AR* legal entity via `advertiser_id`
            detail = call_gads_endpoint("advertiser_detail", {"advertiser_id": ar_id})
            verified_cache[ar_id] = bool(detail.get("is_verified", False))

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            ar_id = row.get("advertiser_id", "")
            writer.writerow(
                {
                    "ad_id": row.get("ad_id", ""),
                    "advertiser_id": ar_id,
                    "advertiser_name": row.get("advertiser_name", ""),
                    "domain": row.get("domain", ""),
                    "format": row.get("format", ""),
                    "first_shown_at": row.get("first_shown_at", ""),
                    "last_shown_at": row.get("last_shown_at", ""),
                    "advertiser_ads_estimate_max": row.get("advertiser_ads_estimate_max", ""),
                    "legal_verified": verified_cache.get(ar_id, False),
                    "call_charged_usd": charged_usd,
                }
            )


if __name__ == "__main__":
    export_domain_creatives("openai.com", "openai_creatives_delta.csv")
```

Running this pipeline against `openai.com` with one `ads` pull (`$0.000681`) and one first-time `advertiser_detail` lookup (`$0.001597`) costs `$0.002278` total and produces deterministic CSV rows matching the live Dec 21 receipt:

```text
ad_id,advertiser_id,advertiser_name,domain,format,first_shown_at,last_shown_at,advertiser_ads_estimate_max,legal_verified,call_charged_usd
CR09805053038438645761,AR02788840342533701633,"OpenAI OpCo, LLC",openai.com,text,2026-10-27T01:37:26+00:00,2026-12-21T04:17:49+00:00,4000,true,0.000681
```

When evaluating how to operationalize Google Ads Transparency ingestion at scale, teams typically weigh four architectural options: EveryInfra's synchronous JSON gateway (`$0.681/1K` for 100-row creative pulls), Apify store actors, Bright Data Scraping Browser, and SerpAPI. Each model trades off container overhead, bandwidth sensitivity, monthly quota lock-in, and schema consistency differently (detailed vendor pricing teardowns are published in [Apify alternatives analysis](https://everyinfra.com/en/blog/apify-alternatives?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), [Bright Data pricing explained](https://everyinfra.com/en/blog/bright-data-pricing-explained?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), and [SerpAPI pricing explained](https://everyinfra.com/en/blog/serpapi-pricing-explained?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)):

| Dimension | EveryInfra (`google_ads_transparency`) | Apify Actors | Bright Data Scraping Browser | SerpAPI (`google_ads_transparency`) |
| --- | --- | --- | --- | --- |
| Execution Architecture | Synchronous REST JSON (`1.584s–2.004s` live) + unified MCP server | Containerized actor jobs, typically polled asynchronously until run completion | Remote managed Chromium browser controlled via Playwright/Puppeteer | Synchronous REST JSON engine endpoint |
| Metering Model | Per-call transparent USD (`$0.681/1K` for `ads` at 100 rows/call = `$0.00681/1K` ads) | Compute Units (CUs), proxy data transfer, and per-actor run fees layered on plan tiers | Browser session time and GiB bandwidth; ad image/video previews inflate traffic volume | Fixed monthly search-quota tiers where unused monthly capacity expires at cycle end |
| Malformed Input Cost | Gateway schema guard blocks invalid field names with `422` at `$0.00` | Actor container initialization starts billing compute once spawned | Session establishment and initial asset fetches consume traffic before parser validation | Depends on engine request validation rules against monthly allotment |
| Schema Stability | Normalized fields (`AR*`, `CR*`, `duns_number`, `advertiser_ads_estimate_max`) | Varies by third-party actor maintainer after upstream UI changes | Engineering team maintains custom DOM selectors and XHR listeners | Normalized JSON output, isolated from social or e-commerce datasets |
| Cross-Platform Scope | One USD wallet spanning 145 platforms plus SERP, crawl, and AI-answer tools | Requires stitching separate actor schemas and billing rules per source | Transport/unblocking layer only; extraction and enrichment live elsewhere | Search-centric engines; non-SERP social data requires separate vendors |

Using the transparent rate card on the [EveryInfra pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), a competitive intelligence team polling 200 competitor domains once daily (200 `ads` calls/day = 6,000 calls/month, yielding up to 600,000 creative snapshots) spends `6 × $0.681 = $4.086` per month on raw `ads` pulls—without paying for idle browser sessions, container cold starts, or unused monthly quota.

## Entity Resolution & Incremental Delta Tracking

Google Ads Transparency Center organizes disclosures around three distinct identifiers: **Domain Strings**, **Verified Advertiser IDs (`AR*`)**, and **Creative IDs (`CR*`)**. A common production failure occurs when pipelines execute a keyword search for a brand name and blindly promote rank 1 into automated creative harvesting.

Our Dec 21 live test of `advertiser_search` illustrates why substring keyword matching is dangerous in isolation. Querying `{"keyword": "OpenAI"}` (`req_6e7b9fa45f13411a`, `1.782s`, `$0.000875`) returned 10 advertiser records, where rank 1 was **`OpenAir Ads`** (`AR03525703614943199233`, `country_code: "CA"`, `is_verified: true`) rather than OpenAI. Passing that rank-1 ID directly into downstream pipelines would pollute a competitive intelligence database with an unrelated Canadian marketing firm. By contrast, querying `ads` directly with `{"advertiser": "openai.com"}` (`req_fe9d706569fb4bf9`, `$0.000681`) resolved cleanly to `OpenAI OpCo, LLC` (`AR02788840342533701633`, `advertiser_ads_estimate: 3000`, `advertiser_ads_estimate_max: 4000`).

To make entity resolution deterministic across subsidiaries, regional accounts, and brand aliases, enforce this two-stage resolution workflow:

1. **Anchor on Domains First**: Whenever you hold a target website domain, call `ads` with `advertiser="example.com"` at `$0.000681`, or run `search_suggest` (`req_6bd32a0db58a4c46`, `1.584s`, `$0.003`) to verify a `"type": "domain"` match before fanning out across keyword results.
1. **Verify Legal Identity & Subsidiary Trees via `advertiser_detail`**: Whenever a pipeline encounters a new `AR*` string, issue one `$0.001597` call to `advertiser_detail`. As shown in the live Nike verification receipt (`req_48dd479c112b4eac`, `2.004s`, `AR16735076323512287233`), the response exposes `is_verified`, `disclosed_name_type` (`"legal_name"`), `disclosure_country_code` (`"US"`), `duns_number` (`"50957364"`), `name_history`, `related_advertiser_ids`, and `ad_count_min` / `ad_count_max`. Storing `duns_number` and `related_advertiser_ids` lets analysts unify multi-country corporate entities into a single brand graph.

Once entities are locked, structure creative ingestion as a **two-tier incremental delta pipeline** and enforce strict cost guardrails across the 116x price spread in the 9-action catalog:

- **Tier A — High-Frequency Scanning (`ads`, `$0.681/1K`)**: Poll active ads per target domain or `AR*` ID with optional `country`, `format` (`text` / `image` / `video`), `surface`, `start_date`, and `end_date` filters. Upsert `(ad_id, advertiser_id, last_shown_at)` into your database.
- **Tier B — Selective Hydration (`ad_detail`, `$1.597/1K`)**: Trigger `ad_detail` (with optional `with_content`) exclusively for newly discovered `CR*` IDs not yet stored locally. If 95% of returned creatives are recurring runs, selective hydration cuts detail-fetch costs by ~20x.
- **Tier C — Explicit Quota Caps on Compliance Endpoints**: Reserve `political_stats` (`$6.00/1K`) and `political_ads` (`$7.333/1K`, requiring `region` and supporting `impressions` and `spend` filters) for regulated election/public-affairs monitoring, and isolate `removed_ad_detail` (`$16.667/1K`) and `removed_ads` (`$79.194/1K`) behind manual approvals so scheduled commercial jobs never accidentally paginate `$79.194/1K` takedown feeds.

Because every action runs under a single key, creative shifts detected in Google Ads Transparency can immediately trigger downstream enrichment across the same platform: monitor brand visibility across LLM engines via the [AI Answers API](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), inspect unified rate cards on the [pricing schedule](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) for web-search and page-reading tools (`$0.694/1K` for `read`, `crawl`, and `web`), or correlate ad bursts with app release notes, public-company filings, Chinese regional media, and European hiring spikes using the [Google Play API](https://everyinfra.com/en/google-play-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), [Yahoo Finance API](https://everyinfra.com/en/yahoo-finance-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), [Toutiao API](https://everyinfra.com/en/toutiao-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), and [StepStone API](https://everyinfra.com/en/stepstone-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (additional integration guides live on the [EveryInfra Blog](https://everyinfra.com/en/blog?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)).

## Parameter Contracts, 422 Guards & Cost Governance

Predictable production pipelines rely on deterministic error semantics. Two live `422 missing_param` boundary tests on December 21 confirmed that EveryInfra validates required fields at the gateway prior to upstream execution and bills `$0.00` whenever a caller sends a mismatched parameter name:

1. **`ads` Requires `advertiser`, Not `domain` (`req_cd4d219c1b194bd9`)**: Calling `/api/v1/social/google_ads_transparency/ads` with `{"domain": "openai.com"}` returned HTTP `422` in `0.304s` with `"fault": "request"`, `"retryable": false`, `"billing": null`, and a ready-to-run `example` (`{"advertiser": "lululemon.com"}`).
1. **`advertiser_detail` Requires `advertiser_id`, Not `advertiser` (`req_603c8f25f52e447c`)**: Reusing the `advertiser` key on `advertiser_detail` likewise triggers `422 missing_param` at `$0.00` because profile metadata strictly requires an `AR*` identifier (`advertiser_id`).

Always map HTTP `422` (`retryable: false`) to a dead-letter schema alert rather than retry middleware. Teams bootstrapping integrations can retrieve live parameter definitions at zero cost from `/api/v1/social/catalog?platform=google_ads_transparency`, test payloads safely via `POST /api/v1/sandbox/token` (`ei_sbx_*` ephemeral tokens capped at 30 requests or `$0.05` per 24h at 5 RPM, one per `/24` subnet per day SGT), or attach the hosted `/mcp` and `/mcp/all` endpoints directly to Claude, Cursor, or ChatGPT clients.

## Selection Boundaries & Non-Fit Scenarios

Before committing engineering effort to `google_ads_transparency`, validate these hard scope boundaries:

- **No Private Commercial Spend, CPC, or Conversion Metrics**: Google discloses spend and impression intervals (`spend`, `impressions`) strictly for regulated political ads (`political_ads` / `political_stats`). Commercial advertisers only expose verification status, active date windows (`first_shown_at`, `last_shown_at`), format, and `advertiser_ads_estimate` / `advertiser_ads_estimate_max`. If your workflow requires exact auction CPC, ROAS, or conversion attribution, use Google Ads first-party reporting APIs on owned accounts.
- **No Destination Landing-Page DOM or Funnel Extraction**: Transparency endpoints archive the creative snapshot (`tpc.googlesyndication.com` assets, headlines, and advertiser URLs), not the post-click landing page's pricing table, checkout script, or A/B variants. Chain destination URLs into dedicated `read` or `crawl` endpoints (see the [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) for `$0.694/1K` web-reading specs), or use Bright Data Scraping Browser / Apify actors when stateful browser interactions are required.
- **No Live Auction Rank Position Per Keyword**: Transparency listings reflect indexed creative disclosures rather than real-time geo-localized SERP ad slot rank (Top 1 vs Bottom) for a specific search query at a given minute. Combine with `web` search results when monitoring real-time keyword auction placement.
- **Removed-Ad Bulk Sweeps Require Explicit Budget Approval**: Because `removed_ads` bills `$79.194/1K` calls (`~116x` the cost of `ads`), avoid unthrottled pagination jobs outside dedicated brand-safety, policy-compliance, or legal takedown audits (see integration guidelines in [partners](https://everyinfra.com/en/partners?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)).

## FAQ

### Why do `ads` with `domain` and `advertiser_detail` with `advertiser` fail with HTTP 422?

Each action binds to a distinct primary input semantic: `ads` accepts either a domain string (like `openai.com` or `lululemon.com`) or an `AR*` string under the unified key `advertiser`, whereas `advertiser_detail` strictly accepts an `AR*` entity key under `advertiser_id`. When callers pass `domain` or swap keys, the gateway rejects the request with `422 missing_param` (`retryable: false`) before execution, charging `$0.00` (`req_cd4d219c1b194bd9` and `req_603c8f25f52e447c`).

### Why did `advertiser_search` for "OpenAI" return `OpenAir Ads` at rank 1?

`advertiser_search` performs name-based keyword matching across verified advertiser disclosures (`req_6e7b9fa45f13411a`, `$0.000875`), so prefix overlaps can surface unrelated entities such as Canadian advertiser `OpenAir Ads` (`AR03525703614943199233`). When targeting a known brand domain, query `ads` with `advertiser="openai.com"` (`req_fe9d706569fb4bf9` correctly returns `OpenAI OpCo, LLC` / `AR02788840342533701633`) or validate domain suggestions via `search_suggest` (`req_6bd32a0db58a4c46`) and legal records via `advertiser_detail`.

### How many creatives are included in a single `$0.000681` `ads` call?

In the Dec 21 live receipt (`req_fe9d706569fb4bf9`), one synchronous `ads` call returned `100` structured ad creative rows (`rows_per_unit: 100`) in `1.765s` for `$0.000681`—an effective rate of `$0.681/1K` API calls or `$0.00681/1K` creative records. Adding optional `country`, `surface`, `format`, `start_date`, or `end_date` filters narrows snapshots without changing the per-call structure.

### How should teams combine `ads`, `ad_detail`, `political_ads`, and `removed_ads`?

Use `ads` (`$0.681/1K`) as the high-frequency scanner for active creatives, invoke `ad_detail` (`$1.597/1K`) selectively only on newly observed `CR*` IDs, enable `political_stats` (`$6.00/1K`) and `political_ads` (`$7.333/1K`) strictly for election/policy compliance trackers, and gate `removed_ad_detail` (`$16.667/1K`) and `removed_ads` (`$79.194/1K`) behind explicit compliance budgets.

### Does Google Ads Transparency Center API expose commercial CPC, ROAS, or exact ad spend?

No. Commercial advertiser disclosures only include verification status, disclosure jurisdiction, legal name, `duns_number`, creative format (`text`, `image`, `video`), `first_shown_at`, `last_shown_at`, and `advertiser_ads_estimate` / `advertiser_ads_estimate_max`. Spend and impression ranges are restricted by Google policy to `political_ads` and `political_stats`.

### Can AI agents query these 9 endpoints directly without writing custom HTTP wrappers?

Yes. EveryInfra's remote MCP server (`/mcp` and `/mcp/all`) shares the exact same API key and USD wallet, allowing Claude, Cursor, or ChatGPT to inspect the free catalog schema, check parameter requirements against [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), and chain `google_ads_transparency` calls with web search or page crawling automatically.

Verification note: BL-401 / Google Ads Transparency Center was drafted with AI assistance and cross-checked on 2026-12-22 against the 2026-11-30 legacy schedule cutoff, the 2026-12-01 uniform USD billing rollout, and live 2026-12-21 SGT receipts, while Apify, Bright Data, and SerpAPI limits remain subject to each vendor's official pricing page.

## References

1. [EveryInfra Google Ads Transparency Catalog Endpoint](https://api.everyinfra.com/api/v1/social/catalog?platform=google_ads_transparency)
1. [EveryInfra Google Ads Transparency OpenAPI Spec](https://api.everyinfra.com/openapi/google_ads_transparency.json)
1. EveryInfra Google Ads Transparency API (EN): https://everyinfra.com/en/google-ads-transparency-api
1. EveryInfra Google Ads Transparency API (ZH): https://everyinfra.com/google-ads-transparency-api
1. EveryInfra Google Ads Transparency API (ES): https://everyinfra.com/es/google-ads-transparency-api
1. EveryInfra Google Ads Transparency API (JA): https://everyinfra.com/ja/google-ads-transparency-api
1. [Google Ads Transparency Center Portal](https://adstransparency.google.com/)
1. [Google Ads Policy Help — Ads Transparency Center Disclosures](https://support.google.com/adspolicy/answer/13445779)
1. [Live Receipt `req_fe9d706569fb4bf9` (`ads`, 200 OK, 100 rows, `$0.000681`)](https://api.everyinfra.com/portal/api/requests/req_fe9d706569fb4bf9)
1. [Live Receipt `req_cd4d219c1b194bd9` (`ads`, 422 `missing_param`, `$0.00`)](https://api.everyinfra.com/portal/api/requests/req_cd4d219c1b194bd9)
1. [Live Receipt `req_603c8f25f52e447c` (`advertiser_detail`, 422 `missing_param`, `$0.00`)](https://api.everyinfra.com/portal/api/requests/req_603c8f25f52e447c)
1. [Live Receipt `req_6e7b9fa45f13411a` (`advertiser_search`, 200 OK, `$0.000875`)](https://api.everyinfra.com/portal/api/requests/req_6e7b9fa45f13411a)
1. [Live Receipt `req_48dd479c112b4eac` (`advertiser_detail`, 200 OK, `$0.001597`)](https://api.everyinfra.com/portal/api/requests/req_48dd479c112b4eac)
1. [Live Receipt `req_6bd32a0db58a4c46` (`search_suggest`, 200 OK, `$0.003`)](https://api.everyinfra.com/portal/api/requests/req_6bd32a0db58a4c46)
1. [Sample Creative Disclosure `CR09805053038438645761` (`OpenAI OpCo, LLC`)](https://adstransparency.google.com/advertiser/AR02788840342533701633/creative/CR09805053038438645761)
1. [Sample Creative Media URL (`tpc.googlesyndication.com`)](https://tpc.googlesyndication.com/archive/simgad/7745430359109842135)
1. [Sample Advertiser Disclosure `AR16735076323512287233` (`Nike, Inc.`, DUNS `50957364`)](https://adstransparency.google.com/advertiser/AR16735076323512287233)
1. [Sample Advertiser Disclosure `AR03525703614943199233` (`OpenAir Ads`, CA)](https://adstransparency.google.com/advertiser/AR03525703614943199233)
1. [Domain Anchor URL `openai.com`](https://adstransparency.google.com/?domain=openai.com)
1. EveryInfra Documentation (EN): https://everyinfra.com/en/docs
1. EveryInfra Documentation (ZH): https://everyinfra.com/docs
1. EveryInfra Documentation (ES): https://everyinfra.com/es/docs
1. EveryInfra Documentation (JA): https://everyinfra.com/ja/docs
1. EveryInfra Pricing (EN): https://everyinfra.com/en/pricing
1. EveryInfra Pricing (ZH): https://everyinfra.com/pricing
1. [EveryInfra Models Catalog Endpoint](https://api.everyinfra.com/api/v1/models)
1. [EveryInfra SEO Skills Repository](https://github.com/everyinfra/seo-skills)
1. EveryInfra AI Answers API: https://everyinfra.com/ai-answers-api
1. EveryInfra Yahoo Finance API (EN): https://everyinfra.com/en/yahoo-finance-api
1. EveryInfra Google Play API (EN): https://everyinfra.com/en/google-play-api
1. EveryInfra Toutiao API: https://everyinfra.com/toutiao-api
1. EveryInfra StepStone API: https://everyinfra.com/stepstone-api
1. EveryInfra Blog — Apify Alternatives: https://everyinfra.com/blog/apify-alternatives
1. EveryInfra Blog — Bright Data Pricing Explained: https://everyinfra.com/blog/bright-data-pricing-explained
1. EveryInfra Blog — SerpAPI Pricing Explained: https://everyinfra.com/blog/serpapi-pricing-explained
1. [EveryInfra Unified Social Catalog](https://api.everyinfra.com/api/v1/social/catalog)
1. [EveryInfra Platform Stats JSON](https://api.everyinfra.com/api/v1/stats.json)
1. [EveryInfra Search Tools Discovery](https://api.everyinfra.com/api/v1/search/tools)
1. [EveryInfra Sandbox Token Endpoint](https://api.everyinfra.com/api/v1/sandbox/token)
1. [EveryInfra Account Telemetry Endpoint](https://api.everyinfra.com/api/v1/account)
1. [EveryInfra Remote MCP Server](https://api.everyinfra.com/mcp)
1. [EveryInfra Agent Plugins Repository](https://github.com/everyinfra/everyinfra-agent-plugins)
1. [Apify Platform Overview](https://apify.com/)
1. [Bright Data Scraping Browser Overview](https://brightdata.com/)
1. [SerpAPI Platform Overview](https://serpapi.com/)

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [中文版](https://everyinfra.com/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [Español](https://everyinfra.com/es/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [日本語](https://everyinfra.com/ja/blog/google-ads-transparency-center-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
- [Free Companion Tool: SERP & JSON-LD Schema Validator](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-hashnode-d-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-d-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
