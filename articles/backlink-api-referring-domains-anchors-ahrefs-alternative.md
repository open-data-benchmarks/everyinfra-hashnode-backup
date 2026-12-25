---
title: "Backlink API Comparison: Referring Domains, Anchors, and Bulk Counts vs. Ahrefs & DataForSEO"
slug: backlink-api-referring-domains-anchors-ahrefs-alternative
canonical_url: https://everyinfra.com/en/blog/backlink-api-referring-domains-anchors-ahrefs-alternative
hashnode_url: https://everyinfra.hashnode.dev/backlink-api-referring-domains-anchors-ahrefs-alternative
synced_at: 2026-12-23T03:10:29+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Backlink API Comparison: Referring Domains, Anchors, and Bulk Counts vs. Ahrefs & DataForSEO](https://everyinfra.com/en/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **中文完整版:** [everyinfra.com/blog/backlink-api-referring-domains-anchors-ahrefs-alternative](https://everyinfra.com/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/backlink-api-referring-domains-anchors-ahrefs-alternative](https://everyinfra.com/es/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/backlink-api-referring-domains-anchors-ahrefs-alternative](https://everyinfra.com/ja/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **Free Zero-Login Utility:** [Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)

| Provider / Endpoint (`2026-12-22` Verified) | Access Gate & Minimum Top-Up | Published Billing Formula | Unit Expiration & Refund Rules | Throughput & Endpoint Scope |
| --- | --- | --- | --- | --- |
| **EveryInfra [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)** | Instant Bearer token; `$10` min top-up, `$0/mo` recurring | Flat USD (`$0.040875` summary; `$0.046931`/100 rows; `$0.048153` history; `$0.102` bulk up to `1,000` domains) | Balance never expires; `HTTP 422` pre-billing check bills `$0.00` | `8` sync backlinks endpoints + `144` other platforms under one key |
| **Ahrefs API v3** ([`ahrefs.com/pricing`](https://ahrefs.com/pricing)) | Eligible paid plans; Traffic Explorer API `$299/mo` add-on | `max(50, per_row_cost × rows)` API units (`50`-unit call floor; `1`–`10` units/field) | PAYG API units expire after `3` billing months; consumed units non-refundable | `60 req/min` default rate limit; Site Explorer + Brand Radar + SERP |
| **Semrush SEO API v4** ([`api-access`](https://developer.semrush.com/api/v4/get-started/api-access/)) | `SEO Classic Business` + units, `SEO API` (`1M` units/mo), or `Semrush One Advanced` | Per-line API units (`45` units/row on Backlinks; `10` units/row on many SEO tables) | Unused monthly API units do not roll over at cycle reset | JSON/CSV v4 endpoints; Traffic & Market API starts at `$2,000/mo` annual |
| **DataForSEO Backlinks** ([`pricing/backlinks`](https://dataforseo.com/pricing/backlinks)) | Self-serve signup + `$1` trial; **`$50` min account top-up** | `$0.024` per task + `$0.000036` per returned row (`$0.024036` summary; `$0.06` per `1K` rows) | Prepaid balance never expires; no monthly subscription | Live-only (`~2 s` avg), `10,000 req/min`, up to `30` concurrent requests |

> **Dec 22, 2026 Primary Vendor Audit, Keyword Demand & Live OVH Receipts (`13:41 SGT`)**
>
> - **Commercial US Search Demand (`DataForSEO`, `2026-12-10`–`2026-12-22`)**: `backlink api` records `110` monthly US searches with `KD=37` and a **`$23.22 CPC`** (top-of-page bids `$10.25–$22.11`), paired with `seo api` (`210/mo`, `KD=26`, `$29.58 CPC`) and `dataforseo alternative` (`50/mo`, `KD=16`, `$19.62 CPC`).
> - **Enterprise Suite Floor vs. Pay-As-You-Go Entry**: Primary `2026-12-22` vendor docs show Ahrefs API v3 gating production usage behind eligible plans with a `50`-unit call minimum, `60 req/min` throttle, `3`-month expiry on additional PAYG API units, and a `$299/mo` Traffic Explorer API add-on; Semrush SEO API v4 restricts backlink endpoints to `SEO Classic Business`, `SEO API`, or `Semrush One Advanced` with `45` units per backlink row and zero monthly rollover; DataForSEO removes monthly subscriptions at `$0.024/task + $0.000036/row` yet enforces a `$50` minimum account deposit.
> - **Live OVH Gateway Receipts (`2026-12-22 13:41 SGT`)**: Across `145` platforms, `1,274` data capabilities, and `17` search tools verified via [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json), **EveryInfra** executed `backlinks/summary` (`1,546.3 ms`, `$0.040875`, `req_7fbb6531a39f42c0` returning `177,188` backlinks and `6,081` referring domains for `dataforseo.com`), `backlinks/referring_domains` (`1,283.7 ms`, `$0.046931`, `req_8372e235ab8e4235`, `100` rows), `backlinks/anchors` (`1,274.1 ms`, `$0.046931`, `req_e2c526825b664901`, `100` rows), `backlinks/bulk_counts` (`901.3 ms`, `$0.102`, `req_542e557b298848ff`), and `HTTP 422 missing_param` pre-billing protection (`143.0 ms`, `req_6e8d318c83624c6d`, `$0.00`).

Engineering teams building link-prospecting crawlers, toxic-anchor monitors, digital PR attribution tables, or automated SEO audits typically hit a steep pricing cliff when selecting a **backlink api** because UI-first suites gate exports behind workspace subscriptions, per-call unit floors, expiration timers, or high enterprise deposits. **EveryInfra** bridges that operational gap through [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), exposing `8` synchronous REST capabilities behind `POST /api/v1/social` with a `$10` non-expiring minimum top-up and predictable flat USD per-request or per-100-row pricing.

Rather than locking link profiles into a siloed billing wallet, the same Bearer key connects directly to [SEO Domains API](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`4` domain ranking and competitor intersection actions) and [Keywords API](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`5` search volume, keyword ideas, difficulty, intent, and overview actions). Teams designing multi-endpoint SEO stacks can review transparent single top-up bonus tiers on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), generate tokens inside the [API quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4#quickstart), and cross-check SERP-level trade-offs in our [DataForSEO alternatives benchmark](https://everyinfra.com/en/blog/dataforseo-alternatives?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4). All third-party rates and quotas cited here were verified directly against official vendor documentation on `2026-12-22` and remain subject to each vendor's official pricing pages.

![Four live OVH production gateway receipts captured Dec 22, 2026 13:41 SGT for EveryInfra Backlinks API: backlinks/summary HTTP 200 in 1,546.3 ms at $0.040875 (req_7fbb6531a39f42c0 returning dataforseo.com with 177,188 backlinks and 6,081 referring domains), backlinks/referring_domains HTTP 200 in 1,283.7 ms at $0.046931 (req_8372e235ab8e4235 returning 100 rows), backlinks/bulk_counts HTTP 200 in 901.3 ms at $0.102 (req_542e557b298848ff), and HTTP 422 missing_param guard in 143.0 ms at $0.00 (req_6e8d318c83624c6d).](https://everyinfra.com/articles/backlink-api-referring-domains-anchors-ahrefs-alternative/img-01-backlinks-8-endpoints-receipts.webp)

*Live Dec 22, 2026 13:41 SGT OVH production gateway receipts across EveryInfra backlinks/summary, referring_domains, bulk_counts, and pre-billing HTTP 422 validation.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)

## Live OVH Gateway Receipts, 8 Backlinks Capabilities, and Runnable Python 3 Collector

Verifying live execution metrics matters far more than copying static schema tables, because real pipelines fail on pagination drift, domain-normalization mismatches, and unbilled vs. billed validation errors. At `13:41` Singapore time (`SGT`) on `2026-12-22`, our engineering team executed five live requests against `https://api.everyinfra.com/api/v1/social` across `backlinks` endpoints and inspected the raw JSON envelopes alongside the live [Backlinks API catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks) and [OpenAPI 3.1 specification](https://api.everyinfra.com/openapi.json).

First, calling [`/backlinks-api/summary`](https://everyinfra.com/en/backlinks-api/summary?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`backlinks/summary`) with `{"target": "dataforseo.com"}` completed synchronously in **`1,546.3 ms`** with **`HTTP 200`** (`req_7fbb6531a39f42c0`), billing **`$0.040875`**. The single summary object returned `first_seen: "2019-01-15T23:54:14+00:00"`, `rank: 60`, `backlinks: 177,188`, `spam_score: 20`, `broken_backlinks: 4,628`, `broken_pages: 209`, `referring_domains: 6,081` (`1,907` nofollow), `referring_main_domains: 5,616`, `referring_ips: 4,203`, `referring_subnets: 2,134`, `referring_pages: 149,072`, and `crawled_pages: 282,254`, alongside six rich breakdown dictionaries (`by_tld` led by `de: 64,910`, `ai: 25,802`, `com: 20,652`; `by_link_type` with `127,309` anchor links, `12,970` image links, `8,790` redirects, and `3` canonicals; `by_attribute`; `by_platform_type`; `by_page_location`; and `by_country`) plus `site_info` (`server: "cloudflare"`, `cms: "wordpress"`, `country: "US"`, `spam_score: 17`).

Second, calling [`/backlinks-api/referring_domains`](https://everyinfra.com/en/backlinks-api/referring_domains?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`backlinks/referring_domains`) with `{"target": "everyinfra.com", "breakdown_limit": 10}` returned **`100` referring domain rows** in **`1,283.7 ms`** (`req_8372e235ab8e4235`, **`$0.046931`**). Row `0` reported `domain: "datacircle.dev"`, `first_seen: "2026-11-07T19:29:26+00:00"`, `rank: 34`, `backlinks: 1,097`, `spam_score: 0`, `referring_pages: 759`, and `by_page_location: {"section": 538, "aside": 138, "main": 83}`. Third, calling [`/backlinks-api/anchors`](https://everyinfra.com/en/backlinks-api/anchors?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`backlinks/anchors`) for `everyinfra.com` returned **`100` anchor distributions** in **`1,274.1 ms`** (`req_e2c526825b664901`, **`$0.046931`**), including exact anchor string `"study of proxy traffic for Amazon product pages"` (`rank: 25`, `backlinks: 16`, `spam_score: 5`, `by_country: {"US": 12, "WW": 4}`). Fourth, [`/backlinks-api/bulk_counts`](https://everyinfra.com/en/backlinks-api/bulk_counts?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`backlinks/bulk_counts`) evaluated a `3`-domain batch (`everyinfra.com`, `dataforseo.com`, and one benchmark peer) in **`901.3 ms`** (`req_542e557b298848ff`, **`$0.102`** flat for up to `1,000` domains or full URLs), returning `3,503` backlinks for `everyinfra.com`. Fifth, omitting `target` on `summary` fired a pre-billing **`HTTP 422 missing_param`** guard formatted per [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) in **`143.0 ms`** (`req_6e8d318c83624c6d`, `fault: "request"`, `retryable: false`, **`$0.00`** billed) with a ready-to-run `example` JSON block.

Four parameter rules documented in the live [Backlinks catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks) keep production runs deterministic across all `8` capabilities (`summary`, `list`, `referring_domains`, `anchors`, `top_pages`, `competitors`, `history`, and `bulk_counts`):

- **Strip protocols and `www.` for domain targets**: Pass bare root domains like `example.com` (not `https://www.example.com`) unless targeting a specific page URL on actions that accept page-level queries (`top_pages` requires a domain or subdomain only, while `history` requires a domain only with `date_from >= "2019-01-01"`).
- **Respect `100`-row billing blocks and `24`-hour `page_token` TTL**: Paginated endpoints (`list`, `referring_domains`, `anchors`, `top_pages`, `competitors`) default to `100` rows per page (`max_limit: 1000`, `max_rows: 10000`) and bill per started block of `100` requested rows; always pass `next_page_token` back unchanged within `24` hours.
- **Filter noise with `group`, `dofollow_only`, and `exclude_large_domains`**: On [`backlinks/list`](https://everyinfra.com/en/backlinks-api/list?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), setting `group: "one_per_domain"` prevents sitewide footer links from flooding your `100`-row page, while [`backlinks/competitors`](https://everyinfra.com/en/backlinks-api/competitors?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) defaults `exclude_large_domains: true` so mega-platforms (`google.com`, `amazon.com`) do not drown out niche rivals.
- **Enforce RFC 9110 status handling**: Per [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), halt immediately on `HTTP 400`, `401`, `402`, or `422` (`retryable: false`) and apply exponential `Retry-After` backoff strictly to `HTTP 429` or `503`.

The runnable Python 3 script below uses only standard library modules—[`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`json`](https://docs.python.org/3/library/json.html), and [`csv`](https://docs.python.org/3/library/csv.html)—to pull a domain's backlink summary, paginate referring domains and anchor distributions via `next_page_token`, run a multi-domain `bulk_counts` check, stop cleanly on `HTTP 422`, and export CSV files ready for BI or SQLite ingestion:

```text
#!/usr/bin/env python3
"""Self-serve Backlinks API collector (summary, referring_domains, anchors, bulk_counts)."""
import csv
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def call_backlinks(action: str, params: dict, max_retries: int = 3) -> dict:
    """Invoke EveryInfra backlinks endpoint with RFC 9110 retry split (422 stops; 429/503 backs off)."""
    payload = json.dumps({"platform": "backlinks", "action": action, "params": params}).encode("utf-8")
    for attempt in range(max_retries):
        req = urllib.request.Request(
            API_URL,
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "everyinfra-backlinks-collector/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            err_raw = exc.read().decode("utf-8", errors="replace")
            if exc.code in (400, 401, 402, 422):
                raise RuntimeError(f"Non-retryable HTTP {exc.code} on backlinks/{action}: {err_raw}") from exc
            if attempt == max_retries - 1:
                raise RuntimeError(f"Exhausted retries HTTP {exc.code} on backlinks/{action}: {err_raw}") from exc
            retry_after = exc.headers.get("Retry-After")
            delay = float(retry_after) if retry_after and retry_after.isdigit() else 2.0 * (2**attempt)
            time.sleep(delay)
    raise RuntimeError("Unexpected retry termination")


def fetch_paginated(action: str, base_params: dict, max_pages: int = 2) -> list[dict]:
    """Iterate up to max_pages (100 rows/page default) preserving 24-hour next_page_token."""
    rows: list[dict] = []
    params = dict(base_params)
    for _ in range(max_pages):
        res = call_backlinks(action, params)
        rows.extend(res.get("results") or [])
        token = res.get("next_page_token")
        if not token:
            break
        params["page_token"] = token
    return rows


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    target = "everyinfra.com"
    summary_res = call_backlinks("summary", {"target": target, "breakdown_limit": 10})
    summary = summary_res.get("results") or {}
    print(f"[summary] {target}: backlinks={summary.get('backlinks')} ref_domains={summary.get('referring_domains')} rank={summary.get('rank')}")

    ref_domains = fetch_paginated("referring_domains", {"target": target, "breakdown_limit": 10}, max_pages=1)
    write_csv(
        Path("out/referring_domains.csv"),
        ["domain", "rank", "backlinks", "spam_score", "referring_pages", "first_seen", "lost_at"],
        ref_domains,
    )

    anchors = fetch_paginated("anchors", {"target": target, "breakdown_limit": 10}, max_pages=1)
    write_csv(
        Path("out/anchors.csv"),
        ["anchor", "rank", "backlinks", "referring_domains", "spam_score", "first_seen"],
        anchors,
    )

    bulk_res = call_backlinks("bulk_counts", {"domains": ["everyinfra.com", "dataforseo.com"]})
    for row in bulk_res.get("results") or []:
        print(f"[bulk_counts] {row.get('target')}: backlinks={row.get('backlinks')}")


if __name__ == "__main__":
    main()
```

Mapping all `8` synchronous Backlinks capabilities onto a single horizontal cost scale makes unit trade-offs transparent before provisioning a pipeline. Whether running a single-domain health snapshot (`summary` at `$0.040875`), extracting `100`-row referring domain or anchor tables (`$0.046931`), pulling monthly gain/loss curves (`history` at `$0.048153`), or screening up to `1,000` prospect domains in one shot (`bulk_counts` at `$0.102`), every endpoint executes synchronously with zero recurring monthly seat commitment.

![Horizontal bar chart comparing Dec 22, 2026 OVH production USD cost per request across all eight EveryInfra Backlinks API capabilities: backlinks/summary at $0.0409 per target, backlinks/list, backlinks/referring_domains, backlinks/anchors, backlinks/top_pages, and backlinks/competitors at $0.0469 per 100 rows, backlinks/history at $0.0482 per call (100 rows), and backlinks/bulk_counts at $0.1020 per call for up to 1,000 domains.](https://everyinfra.com/articles/backlink-api-referring-domains-anchors-ahrefs-alternative/fig-01-backlink-api-8-endpoints-cost.light.svg)

*Dec 22, 2026 verified OVH unit cost bar chart across all eight synchronous EveryInfra Backlinks REST endpoints ($0.0409 to $0.1020 per request with zero monthly lock-in).*

## Pricing Mechanics and TCO Across Ahrefs API v3, Semrush API v4, DataForSEO, and EveryInfra

Evaluating a **backlink api** strictly on headline monthly plan prices hides the billing multipliers that determine real engineering spend: minimum unit charges per call, field-level unit surcharges, seat gating, unit expiration windows, and mandatory minimum deposits. Auditing primary developer docs and pricing schedules across **Ahrefs**, **Semrush**, **DataForSEO**, and **EveryInfra** on `2026-12-22` clarifies exactly how each vendor bills at low, medium, and batch scales.

### Ahrefs API v3: Eligible-Plan Gates, `50`-Unit Call Floor, `60 req/min`, and `3`-Month Expiry

According to [Ahrefs' API v3 Reference Introduction](https://docs.ahrefs.com/docs/api/reference/introduction) and [Limits Consumption Guide](https://docs.ahrefs.com/docs/api/docs/limits-consumption), API v3 is gated to [eligible paid plans](https://ahrefs.com/pricing) (all other tiers can run only [complimentary test queries](https://docs.ahrefs.com/docs/api/docs/free-test-queries) restricted exclusively to `ahrefs.com`, `yep.com`, and `firehose.com` with `limit` capped at `100` rows). Every non-free request calculates unit draw via `max(50, per_row_cost × num_rows)`, imposing a hard **`50`-API-unit minimum per request**—meaning even a single-target lookup like `/site-explorer/domain-rating` (`2` field units) still deducts **`50` API units**. Worse for wide table pulls, `per_row_cost` sums every unique field referenced across `select`, `where`, and `order_by`: standard fields cost `1` unit each, while high-weight metrics like `refdomains` on [Site Explorer Anchors](https://docs.ahrefs.com/en/api/reference/site-explorer/get-anchors) cost **`5` units** and `traffic` costs **`10` units** (`500` backlinks × `12` field units = `6,000` units in one call).

Throughput and unit durability create two additional constraints verified directly in [Ahrefs API docs](https://docs.ahrefs.com/en/api/docs/introduction) and [Ahrefs Pricing](https://ahrefs.com/pricing): requests cap at **`60` requests per minute** by default (`HTTP 429` plus dynamic computational throttling), consumed API units are **non-refundable** (and Ahrefs does not issue refunds in general), and additional pay-as-you-go API units **expire after `3` billing months** (including the current billing cycle—for example, PAYG API units purchased October 15 expire December 20 when the reset date falls on the 20th, because prepaid plan limits always drain first). Furthermore, standalone **Traffic Explorer** access including Traffic & Market API data carries a **`$299/mo`** subscription add-on.

### Semrush SEO API v4: Plan Entitlements, `45`-Unit Backlink Rows, and Zero Rollover

Reviewing [Semrush API v4 Access (`2026-12-17`)](https://developer.semrush.com/api/v4/get-started/api-access/), [API Units Balance (`2026-12-09`)](https://developer.semrush.com/api/v4/get-started/api-units-balance/), [SEO API Overview (`2026-12-21`)](https://developer.semrush.com/api/v4/seo/overview/), and [Semrush API Plans](https://www.semrush.com/pricing/semrush-api/), programmatic backlink access requires holding an **SEO Classic Business** subscription (where API units must be purchased separately), a dedicated **SEO API** plan (`1M` API units/month), or **Semrush One Advanced** (`40` monitored websites, `5,000` daily keywords, API integration per [Semrush Pricing](https://www.semrush.com/pricing/)), while full Traffic & Market API coverage sits at **`$2,000/mo`** billed annually. Under the [v4 Quick Start](https://developer.semrush.com/api/v4/get-started/quick-start/), calling the [Backlinks method](https://developer.semrush.com/api/v4/seo/backlinks/) (`/apis/v4/backlinks/v1/links`) charges **`45` API units per returned line** (`limit=10` draws `450` units; `100` rows draw `4,500` units). While operational calls and zero-data responses are free, unused monthly API units **do not roll over** when the billing cycle resets, and cross-domain keyword pulls scale quickly (e.g., `500` keywords × `10` units × `50` domains = `250,000` units).

### DataForSEO Backlinks API vs. EveryInfra `/backlinks-api`: Complete Endpoint and Workload Math

Unlike Ahrefs and Semrush, [DataForSEO Backlinks API Pricing](https://dataforseo.com/pricing/backlinks/backlinks) eliminates recurring monthly seats and expiration dates entirely, running every backlink endpoint in synchronous Live mode (`~2` seconds average turnaround, `10,000` calls/min limit, `30` concurrent requests max) at **`$0.024` per task + `$0.000036` per returned row** (up to `1,000` rows per request). New accounts receive `$1` trial balance plus a free Sandbox, **subject to a `$50` minimum account top-up** per [DataForSEO main pricing](https://dataforseo.com/pricing). EveryInfra exposes all `8` backlinks capabilities behind a **`$10` minimum top-up** (`5x` lower entry cash outlay) with non-expiring single top-up bonus tiers (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`; API calls meter at list price):

| EveryInfra Endpoint | Verified USD Rate | Billing Scope & Page Caps | Verified `2026-12-22 13:41 SGT` Receipt / Key Fields | DataForSEO Equivalent ([Pricing](https://dataforseo.com/pricing/backlinks/backlinks)) |
| --- | --- | --- | --- | --- |
| [`backlinks/summary`](https://everyinfra.com/en/backlinks-api/summary?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.040875` / call** | `1` domain/page; `breakdown_limit` `1–1,000` (default `10`) | `req_7fbb6531a39f42c0` (`1,546.3 ms`): `rank`, `backlinks`, `spam_score`, `referring_domains`, `by_*`, `site_info` | `summary/live`: `$0.024036` (`$0.024 + 1 × $0.000036`) |
| [`backlinks/list`](https://everyinfra.com/en/backlinks-api/list?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.046931` / `100` rows** | `100`/page default (`max_limit: 1,000`, `max_rows: 10,000`) | `47` fields (`source_url`, `anchor`, `dofollow`, `text_before/after`, `is_indirect`, `source_ranked_keywords`) | `backlinks/live`: `$0.0276` (`100` rows) / `$0.06` (`1K` rows) |
| [`backlinks/referring_domains`](https://everyinfra.com/en/backlinks-api/referring_domains?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.046931` / `100` rows** | `24h` `next_page_token`; `status: live/lost/all` | `req_8372e235ab8e4235` (`1,283.7 ms`, `100` rows): `domain`, `rank`, `spam_score`, `referring_pages`, `by_*` | `referring_domains/live`: `$0.0276` (`100` rows) / `$0.06` (`1K` rows) |
| [`backlinks/anchors`](https://everyinfra.com/en/backlinks-api/anchors?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.046931` / `100` rows** | `24h` `next_page_token`; `breakdown_limit` `1–1,000` | `req_e2c526825b664901` (`1,274.1 ms`, `100` rows): `anchor`, `rank`, `backlinks`, `referring_domains`, `by_*` | `anchors/live`: `$0.0276` (`100` rows) / `$0.06` (`1K` rows) |
| [`backlinks/top_pages`](https://everyinfra.com/en/backlinks-api/top_pages?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.046931` / `100` rows** | Domain/subdomain only; `24h` `next_page_token` | `url`, `status_code`, `title`, `canonical`, `words_count`, `technologies`, nested `page_links` profile | `domain_pages/live`: `$0.0276` (`100` rows) / `$0.06` (`1K` rows) |
| [`backlinks/competitors`](https://everyinfra.com/en/backlinks-api/competitors?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.046931` / `100` rows** | `exclude_large_domains` (default `true`), `main_domain` | `domain`, `rank`, `shared_backlinks` (overlap with target referring domains) | `competitors/live`: `$0.0276` (`100` rows) / `$0.06` (`1K` rows) |
| [`backlinks/history`](https://everyinfra.com/en/backlinks-api/history?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.048153` / call** | Monthly series `>= 2019-01-01`; up to `1,000` rows | `date`, `new_backlinks`, `lost_backlinks`, `new_referring_domains`, `lost_referring_domains`, `rank` | `history/live`: `$0.024 + $0.000036 × months` |
| [`backlinks/bulk_counts`](https://everyinfra.com/en/backlinks-api/bulk_counts?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | **`$0.102` / call** | Up to **`1,000` domains or full URLs** in `1` POST | `req_542e557b298848ff` (`901.3 ms`): `target`, `backlinks` (`everyinfra.com`: `3,503`) | `bulk_backlinks/live`: `$0.06` for `1,000` targets |

Running real monthly workloads through both tables highlights the exact financial trade-off. Suppose an agency or SaaS backend runs `100` target domain summaries (`summary`), `50` top-100 referring-domain pulls (`referring_domains`), `50` top-100 anchor audits (`anchors`), and `5` bulk 1,000-domain prospect screens (`bulk_counts`) each month (`205` calls total): on **EveryInfra**, total usage spend is `100 × $0.040875 + 100 × $0.046931 + 5 × $0.102 =` **`$9.29/mo`**—fitting cleanly inside a single **`$10` non-expiring deposit** with `$0.71` left over, while also unlocking [`/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and [`/keywords-api`](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) from the same wallet. On **DataForSEO Backlinks direct**, the identical `205`-call workload computes to `100 × $0.024036 + 100 × $0.0276 + 5 × $0.06 =` **`$5.46/mo`** in raw consumption, **but** requires committing **`$50` upfront** on deposit one (`9.2x` that month's actual spend). Meanwhile, on **Semrush SEO API v4**, `50` domains × `100` backlinks alone consume `225,000` API units on top of an eligible `SEO Classic Business` / `SEO API` / `Semrush One Advanced` subscription. All third-party rates and unit policies remain subject to each vendor's official pricing pages.

## Decision Boundaries: When to Keep Ahrefs or Semrush vs. Switch to Self-Serve REST

Honest architectural selection requires recognizing where legacy enterprise suites and raw wholesale data APIs remain the right fit, rather than forcing every pipeline onto one endpoint. Use the boundary matrix below to decide whether to stay on Ahrefs, Semrush, or DataForSEO direct versus integrating EveryInfra [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4).

| Engineering Criterion | Keep **Ahrefs API v3** | Keep **Semrush SEO API v4** | Use **DataForSEO Direct** | Switch to **EveryInfra `/backlinks-api`** |
| --- | --- | --- | --- | --- |
| **Primary Strength** | Proprietary Ahrefs DR/UR, Site Audit, Brand Radar AI, Content Helper | Bundled `40`-project UI reporting + Position Tracking + v4 SEO API | Lowest raw per-row rate (`$0.06/1K` rows) at multi-million-row scale | **`$10` min entry**, flat USD, `145` platforms + `1,274` capabilities on one key |
| **Subscription / Upfront Gate** | Eligible paid plans + `$299/mo` Traffic Explorer API add-on | `SEO Classic Business` / `SEO API` / `Semrush One Advanced` | `$0/mo` recurring, **`$50` minimum top-up** | **`$0/mo` recurring, `$10` minimum top-up** (never expires) |
| **Unit Expiry & Failure Protection** | PAYG units expire in `3` billing months; non-refundable; `50`-unit floor | Unused monthly API units reset at cycle end; `45` units/backlink row | Balance never expires; JSON `status_code` checks | Balance never expires; **`HTTP 422` pre-billing guard (`$0.00`)** |
| **Multi-Domain Cross-Stack Fit** | Ahrefs-native metrics only (`60 req/min`) | Semrush ecosystem + Looker/BI workflows | Backlinks + Labs + SERP + Keywords in separate task schemas | **Unified `POST /api/v1/social`** across backlinks, SEO domains, keywords, AI & web |

Keep **Ahrefs** if your growth organization already pays for an eligible workspace or Enterprise seat, depends specifically on Ahrefs' proprietary Domain Rating (DR) / URL Rating (UR) time series inside client SLAs, or leverages `Brand Radar` and `Content Helper` alongside API pulls (remembering the `50`-unit call floor, `60 req/min` cap, and `3`-month PAYG expiration). Keep **Semrush** when your SEO team operates daily inside `Semrush One Advanced` or `SEO Classic Business` project dashboards (`5,000` tracked keywords, Position Tracking, Site Audit) and merely exports small `API Query` slices within existing monthly unit allowances.

Choose **DataForSEO Backlinks API directly** when backlink graph ingestion is your sole high-volume workload—for example, pulling `500,000+` raw referring links monthly in `1,000`-row chunks where `$0.06 / 1K` rows outweighs the `$50` deposit floor and per-API schema wiring. Conversely, switch to **EveryInfra [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)** when you want to avoid monthly seat lock-ins and unit expiration, start production testing from a `$10` wallet, normalize backlinks (`8` endpoints), keyword demand ([`/keywords-api`](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)), domain rank footprints ([`/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)), and live AI/web extraction behind one Bearer key, and protect scripts against malformed calls with `HTTP 422` pre-billing guards. Note clearly that EveryInfra surfaces observed backlink index metrics and domain attributes as crawled—it does not guarantee Domain Rating growth, backlink indexation speed, or search ranking outcomes.

## Four-Step Production Rollout Checklist

1. **Inspect Public Catalog Schemas & OpenAPI Contracts**: Pull [`https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks`](https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks) and [`https://api.everyinfra.com/openapi.json`](https://api.everyinfra.com/openapi.json) with zero authentication, verify current per-call USD pricing on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), and create `EVERYINFRA_API_KEY` from the [API quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4#quickstart).
1. **Validate `summary`, `bulk_counts`, and `HTTP 422` Guards via `cURL`**: Confirm domain normalization (stripping `https://` and `www.`), check `billing.charged_usd` in responses, and verify that missing required parameters trigger `HTTP 422 missing_param` at `$0.00` before launching batch loops.
1. **Wire Pagination & Deduplication Invariants**: On `list`, `referring_domains`, `anchors`, `top_pages`, and `competitors`, forward `next_page_token` within `24` hours, cap requests at `max_rows: 10000`, and use `group: "one_per_domain"` on `list` to prevent sitewide blogroll links from exhausting row budgets.
1. **Combine Backlinks With Ranking & Keyword Pipelines**: Join `referring_domains` and `anchors` exports with [`/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`ranked_keywords`, `keyword_intersection`), [`/keywords-api`](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`search_volume`, `difficulty`), and our [DataForSEO alternatives comparison](https://everyinfra.com/en/blog/dataforseo-alternatives?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) using the same `$10` wallet.

```bash
# 1. Inspect public Backlinks catalog (no auth required)
curl -fsS "https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks" | head -c 500

# 2. Live domain summary ($0.040875) + bulk domain counts ($0.102 up to 1,000 domains)
curl -fsS https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"backlinks","action":"summary","params":{"target":"dataforseo.com"}}'

curl -fsS https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"backlinks","action":"bulk_counts","params":{"domains":["everyinfra.com","dataforseo.com"]}}'
```

## FAQ

### How does Ahrefs API v3 calculate unit consumption, and do PAYG units expire?

Per [Ahrefs' Limits Consumption documentation](https://docs.ahrefs.com/docs/api/docs/limits-consumption), every billable API v3 call consumes `max(50, per_row_cost × num_rows)` API units, meaning the minimum charge for any request—even a single-row lookup—is **`50` units**, while fields in `select`, `where`, and `order_by` add `1`, `5` (such as `refdomains`), or `10` (`traffic`) units per returned row. Rate limits default to **`60` requests per minute**, consumed units are non-refundable, and per [`ahrefs.com/pricing`](https://ahrefs.com/pricing), additional PAYG API units **expire after `3` billing months** (including the current billing cycle).

### What does DataForSEO Backlinks API cost per call vs. EveryInfra `/backlinks-api`?

According to [DataForSEO Backlinks API pricing](https://dataforseo.com/pricing/backlinks/backlinks) verified on `2026-12-22`, every Live Backlinks request bills **`$0.024` per task + `$0.000036` per returned row** (`$0.024036` for `summary`, `$0.0276` for `100` rows, and `$0.06` for `1,000` rows or `1,000` bulk targets), backed by a non-expiring wallet with a **`$50` minimum top-up**. EveryInfra [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) charges flat USD per call (`$0.040875` `summary`, `$0.046931` per `100` rows on `list`/`referring_domains`/`anchors`/`top_pages`/`competitors`, `$0.048153` `history`, `$0.102` `bulk_counts` up to `1,000` domains) with a **`$10` non-expiring minimum** (`5x` lower entry deposit) and unified access to `145` platforms. All vendor prices remain subject to each vendor's official pricing page.

### Can you access Semrush Backlinks API without an enterprise contract or monthly unit expiration?

Per [Semrush API v4 Access](https://developer.semrush.com/api/v4/get-started/api-access/) and [API Units Balance](https://developer.semrush.com/api/v4/get-started/api-units-balance/), the SEO API (including Backlinks at **`45` API units per row** per [Quick Start](https://developer.semrush.com/api/v4/get-started/quick-start/)) requires `SEO Classic Business` (plus separate API unit purchases), the dedicated `SEO API` subscription (`1M` units/mo), or `Semrush One Advanced`, and unused monthly API units **do not roll over** across billing cycles. Teams needing pay-as-you-go backlink JSON without monthly seat lock-in or unit expiration can use [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) instead.

### How does pagination and `HTTP 422` validation protection work on EveryInfra Backlinks API?

List endpoints ([`backlinks/list`](https://everyinfra.com/en/backlinks-api/list?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), [`referring_domains`](https://everyinfra.com/en/backlinks-api/referring_domains?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), [`anchors`](https://everyinfra.com/en/backlinks-api/anchors?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), [`top_pages`](https://everyinfra.com/en/backlinks-api/top_pages?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), and [`competitors`](https://everyinfra.com/en/backlinks-api/competitors?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)) return `100` rows per page by default (`max_limit: 1,000`, `max_rows: 10,000`) and emit a `next_page_token` valid for `24` hours; billing runs per started block of `100` requested rows. Missing required fields such as `target` return an [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) `HTTP 422 missing_param` response in under `150 ms` (`req_6e8d318c83624c6d` at `143.0 ms` on `2026-12-22 13:41 SGT`) with **`$0.00`** billed.

### Can one EveryInfra Bearer key pull backlinks, keyword search volume, and competitor rankings together?

Yes. The same API key and `$10` non-expiring balance backing [`/backlinks-api`](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) also execute [`/seo-domains-api`](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`overview`, `ranked_keywords`, `competitors`, `keyword_intersection`), [`/keywords-api`](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`search_volume`, `ideas`, `difficulty`, `intent`, `overview`), and `142` additional web, search, and marketplace platforms under one `POST /api/v1/social` contract.

Verification note: Drafted with AI assistance and verified by engineering staff on `2026-12-22` SGT. EveryInfra catalog totals (`145` platforms, `1,274` capabilities, `17` search tools) and live Backlinks receipts (`req_7fbb6531a39f42c0`, `req_8372e235ab8e4235`, `req_e2c526825b664901`, `req_542e557b298848ff`, `req_6e8d318c83624c6d`) were captured from the OVH production gateway at `13:41 SGT` on `2026-12-22`. Ahrefs pricing & API v3 docs, Semrush API v4 docs & pricing, DataForSEO Backlinks pricing & docs, and US search demand (`backlink api` `110/mo`, `KD=37`, `$23.22 CPC`) were inspected on `2026-12-22`; all third-party fees, unit counts, and plan limits remain subject to each vendor's official pricing pages.

## References

1. EveryInfra, "Backlinks API Catalog (`summary`, `list`, `referring_domains`, `anchors`, `top_pages`, `bulk_counts`, `history`, `competitors`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=backlinks
1. EveryInfra, "Live Platform Stats JSON (`145` platforms, `1,274` capabilities, `17` search tools)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. Ahrefs, "Plans & Pricing (Traffic Explorer `$299/mo` Add-On, 3-Month PAYG Expiry & Refund Policy)", accessed December 22, 2026, https://ahrefs.com/pricing
1. Ahrefs for Developers, "API v3 Reference Introduction (Eligible Plans, `50`-Unit Minimum & Non-Refundable Units)", accessed December 22, 2026, https://docs.ahrefs.com/docs/api/reference/introduction
1. Ahrefs for Developers, "API Introduction & Rate Limiting (`60` requests per minute, HTTP 429)", accessed December 22, 2026, https://docs.ahrefs.com/en/api/docs/introduction
1. Ahrefs for Developers, "Limits Consumption Formula (`max(50, per_row_cost * num_rows)` & Field Weights)", accessed December 22, 2026, https://docs.ahrefs.com/docs/api/docs/limits-consumption
1. Ahrefs for Developers, "Free Test Queries (`ahrefs.com`, `yep.com`, `firehose.com`, `100`-Row Cap)", accessed December 22, 2026, https://docs.ahrefs.com/docs/api/docs/free-test-queries
1. Ahrefs for Developers, "Site Explorer — Refdomains (`GET /v3/site-explorer/refdomains`)", accessed December 22, 2026, https://docs.ahrefs.com/en/api/reference/site-explorer/get-refdomains
1. Ahrefs for Developers, "Site Explorer — Anchors (`GET /v3/site-explorer/anchors`, `refdomains` = `5` units)", accessed December 22, 2026, https://docs.ahrefs.com/en/api/reference/site-explorer/get-anchors
1. Ahrefs, "Ahrefs for Developers Hub", accessed December 22, 2026, https://ahrefs.com/api
1. Semrush Developer Portal, "API Access (SEO Classic Business, SEO API & Semrush One Advanced)", updated December 17, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/get-started/api-access/
1. Semrush Developer Portal, "API Unit Balance & Corporate Reset Rules", updated December 9, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/get-started/api-units-balance/
1. Semrush Developer Portal, "v4 Quick Start (`45` API Units per Backlinks Row)", accessed December 22, 2026, https://developer.semrush.com/api/v4/get-started/quick-start/
1. Semrush Developer Portal, "SEO API Overview", updated December 21, 2026, accessed December 22, 2026, https://developer.semrush.com/api/v4/seo/overview/
1. Semrush Developer Portal, "Backlinks v4 Endpoint Schema", accessed December 22, 2026, https://developer.semrush.com/api/v4/seo/backlinks/
1. Semrush, "SEO & AI Search Plans and Pricing", accessed December 22, 2026, https://www.semrush.com/pricing/
1. Semrush, "Semrush API Plans and Pricing (`1M` API Units/mo & `$2,000/mo` Traffic & Market API)", accessed December 22, 2026, https://www.semrush.com/pricing/semrush-api/
1. DataForSEO, "Backlinks API Pricing (`$0.024` per task + `$0.000036` per row)", accessed December 22, 2026, https://dataforseo.com/pricing/backlinks/backlinks
1. DataForSEO, "Backlinks API Overview", accessed December 22, 2026, https://dataforseo.com/pricing/backlinks
1. DataForSEO, "Pay-As-You-Go API Pricing (`$50` Minimum Non-Expiring Top-Up)", accessed December 22, 2026, https://dataforseo.com/pricing
1. DataForSEO Docs, "Backlinks Summary Live API", accessed December 22, 2026, https://docs.dataforseo.com/v3/backlinks/summary/live/
1. DataForSEO Docs, "Referring Domains Live API", accessed December 22, 2026, https://docs.dataforseo.com/v3/backlinks/referring_domains/live/
1. DataForSEO Docs, "Anchors Live API", accessed December 22, 2026, https://docs.dataforseo.com/v3/backlinks/anchors/live/
1. DataForSEO Docs, "Bulk Backlinks Live API (`1,000` Targets, `10,000` Calls/Min)", accessed December 22, 2026, https://docs.dataforseo.com/v3/backlinks/bulk_backlinks/live/
1. DataForSEO Docs, "Backlinks History Live API", accessed December 22, 2026, https://docs.dataforseo.com/v3/backlinks/history/live/
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`json` — JSON encoder and decoder", https://docs.python.org/3/library/json.html
1. Python 3 Standard Library, "`csv` — CSV File Reading and Writing", https://docs.python.org/3/library/csv.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [中文版](https://everyinfra.com/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [Español](https://everyinfra.com/es/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [日本語](https://everyinfra.com/ja/blog/backlink-api-referring-domains-anchors-ahrefs-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
- [Free Companion Tool: Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-b-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
