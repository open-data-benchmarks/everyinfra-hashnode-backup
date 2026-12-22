---
title: "Google News API Alternatives: Search, Editions & Python Cost Guide"
slug: google-news-api-alternatives-search-editions-python
canonical_url: https://everyinfra.com/en/blog/google-news-api-alternatives-search-editions-python
hashnode_url: https://everyinfra.hashnode.dev/google-news-api-alternatives-search-editions-python
synced_at: 2026-12-23T03:10:36+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Google News API Alternatives: Search, Editions & Python Cost Guide](https://everyinfra.com/en/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **中文完整版:** [everyinfra.com/blog/google-news-api-alternatives-search-editions-python](https://everyinfra.com/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/google-news-api-alternatives-search-editions-python](https://everyinfra.com/es/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/google-news-api-alternatives-search-editions-python](https://everyinfra.com/ja/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **Free Zero-Login Utility:** [SerpApi-to-EveryInfra Drop-In Migrator](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-hashnode-c-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)

> **Dec 22, 2026 Verified Pricing & Live OVH Gateway Summary (SGT)**
>
> - **US Search Demand (`DataForSEO`, `2026-12-22 13:41 SGT`)**: `google news api` registers **`480` searches/mo** (`KD=17`, **`$6.27` CPC**, 12-month peak `880` in `2026-03`), while `google news scraper` records **`140` searches/mo** (`KD=3`, **`$1.29` CPC**), showing steady buyer demand for programmable news feeds without monthly subscription lock-in.
> - **Verified OVH Production Receipts (`2026-12-22 13:41 SGT`)**: On `https://api.everyinfra.com/api/v1/social`, `google_news.search` (`req_592791526972495f`, `HTTP 200`, `3,644.9 ms`) returned **`20` resolved direct publisher articles** for **`$0.000792`** (**`$0.792 / 1K` calls**, equivalent to **`$0.0396 / 1K` article rows**), including `"https://a16z.com/stripe-the-apis-of-the-future/"` with `title`, `url`, `source`, `text`, `published_at`, and `image_url`; `google_news.editions` (`req_aa1ec9a3d9354346`, `HTTP 200`, `911.0 ms`, **`$0.003`**) enumerated `US:en` edition codes and standard topics; and an empty payload triggered `HTTP 422 missing_param` (`req_add5614666c14873`, `150.7 ms`, **`$0.00`**) before billing.
> - **Five-Vendor Unit Pricing Gap (`2026-12-22`)**: SerpApi bills `$75/mo` Developer (`$15.00 / 1K`) and `$150/mo` Production (`$10.00 / 1K`); GNews.io bills `$49/mo` Essential (`1,000 req/day`) and `$99/mo` Business (free tier carries a `12h` delay and `250`-char truncation); NewsAPI.org restricts its free Developer tier to non-production environments and omits full article bodies across every plan (`$449/mo` Business); HasData prices Google News between `$0.69` and `$0.83 / 1K` requests with monthly expiration; EveryInfra [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) bills **`$0.792 / 1K` calls** (`$10` non-expiring balance).

Engineering teams building market-intelligence trackers, media monitoring alerts, competitor PR digests, or Retrieval-Augmented Generation (RAG) pipelines face a sharp gap between headline API rates and real production constraints. **EveryInfra** exposes [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [`google_news/search`](https://everyinfra.com/en/google-news-api/search?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) behind a single `POST /api/v1/social` contract backed by a `$10` non-expiring balance—following its `2026-11-30` billing standardization—alongside [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`web/search` at `$0.001389` per call) when workflows need broader web enrichment. Google itself does not offer an official public JSON feed API for Google News; publishers manage eligibility through [Google News Publisher Center](https://support.google.com/news/publisher-center/answer/9607025) and [Google News Sitemaps](https://support.google.com/news/publisher-center/answer/9606710), while downstream consumers rely on third-party REST APIs or search scrapers.

Live gateway telemetry checked at `13:41 SGT` on `2026-12-22` via [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) shows **`145` platforms**, **`1,274` data capabilities**, and **`17` search tools** served under one Bearer credential. Checking DataForSEO search demand on the same afternoon (`req_4ede487e937945a4` and `req_6316aa8f8edd429c`, backed by `2026-12-14` keyword index updates) confirmed `480` monthly US searches for `google news api` (`KD=17`, `$6.27` CPC) and `140` for `google news scraper` (`KD=3`, `$1.29` CPC). Teams already orchestrating multi-engine failover—such as the `2026-12-21` architecture benchmarked in our [SerpAPI failover benchmark](https://everyinfra.com/en/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) or listed on [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [`/docs#quickstart`](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4#quickstart)—can evaluate exact per-call USD billing, latency, and edition discovery before committing monthly fixed fees.

![Horizontal bar chart comparing USD cost per 1,000 Google News API requests verified Dec 22, 2026: SerpApi Developer at $15.00 per 1K ($75/mo for 5,000 searches), SerpApi Production at $10.00 per 1K ($150/mo for 15,000 searches), GNews.io Essential at $1.63 per 1K ($49/mo at 1,000 req/day max saturation), HasData Google News API at $0.83 per 1K calls, and EveryInfra google_news.search at $0.792 per 1K calls ($0.0396 per 1K resolved article rows across 20 articles per call).](https://everyinfra.com/articles/google-news-api-alternatives-search-editions-python/fig-01-google-news-api-pricing-per-1k.light.svg)

*Dec 22, 2026 Google News API pricing benchmark (USD per 1K calls): EveryInfra google_news.search delivers 20 direct publisher URLs per call at $0.792/1K calls ($0.04/1K rows).*

![Screenshot of four live OVH production receipts recorded Dec 22, 2026 at 13:41 SGT on api.everyinfra.com: panel 1 shows google_news/search HTTP 200 in 3,644.9 ms returning 20 resolved articles at $0.000792 (req_592791526972495f) including Andreessen Horowitz direct publisher URL; panel 2 shows google_news/editions HTTP 200 in 911.0 ms returning 10 edition tuples including US:en at $0.003 (req_aa1ec9a3d9354346); panel 3 lists verified schema keys rank, title, url, source, text, published_at, image_url; panel 4 shows HTTP 422 missing_param pre-billing validation in 150.7 ms at $0.00 (req_add5614666c14873).](https://everyinfra.com/articles/google-news-api-alternatives-search-editions-python/img-01-google-news-live-receipts.webp)

*Dec 22, 2026 13:41 SGT OVH production gateway receipts verifying google_news.search direct publisher URLs, google_news.editions CEID discovery, and zero-cost HTTP 422 validation guards.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)

## Pricing, Latency, and Payload Comparison Across Five News APIs

When comparing **SerpApi Google News API**, **GNews.io**, **NewsAPI.org**, **HasData**, and **EveryInfra [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)**, headline per-request pricing tells only half the story. Operational cost depends on four structural levers: whether unused monthly volume rolls over, whether the response resolves direct publisher URLs rather than forcing extra redirects, how many structured articles arrive per billed request, and whether daily rate caps block breaking-news bursts.

| Provider (`2026-12-22` Verified) | Published Pricing & Tiers | Effective Rate / `1K` Calls | Articles / Call & Output Shape | Rollover, Licensing & Key Constraints |
| --- | --- | --- | --- | --- |
| **SerpApi Google News API** ([Spec](https://serpapi.com/google-news-api) / [Pricing](https://serpapi.com/pricing)) | `$25/mo` (`1K`), Developer **`$75/mo`** (`5K`), Production **`$150/mo`** (`15K`), Big Data `$275/mo` (`30K`) | **`$15.00 / 1K`** (Dev) / **`$10.00 / 1K`** (Prod) | Up to `~100` nested `news_results` / `stories[]` items | Monthly quota resets without rollover; `topic_token`, `story_token`, `publication_token` routing |
| **GNews.io** ([Pricing](https://gnews.io/pricing) / [Docs](https://gnews.io/docs/v4)) | Free (`100 req/day`), Essential **`$49/mo`** (`1K/day`), Business **`$99/mo`** (`5K/day`), Enterprise `$249/mo` (`25K/day`) | **`$1.63 / 1K`** at max `30K/mo` Essential saturation (`$9.80/1K` at `5K/mo`) | Free `10`, Essential `25`, Business `50`, Enterprise `100` articles/req | Free plan adds **`12`-hour delay**, `250`-char cut, `30`-day history, localhost CORS only; strict daily quota ceiling |
| **NewsAPI.org** ([Pricing](https://newsapi.org/pricing) / [Terms](https://newsapi.org/terms)) | Developer **`$0`** (`100 req/day`), Business **`$449/mo`** (`250K/mo` commercial tiers) | `$0` (dev only) / **`~$1.80 / 1K`** (`$449/mo` base) | Up to `100` articles/page (`/v2/everything`) | Developer tier **non-production only**; **omits full article body** on all plans (`content` cut to `200` chars) |
| **HasData Google News API** ([Pricing](https://docs.hasdata.com/basics/pricing) / [Docs](https://docs.hasdata.com/apis/google-serp/news)) | Plan-dependent (`20K`–`300K+` monthly bundles; `10` units per successful call) | **`$0.69–$0.83 / 1K`** requests (higher `$2.46/1K` on small bundles) | Structured JSON news results via `/scrape/google/news` | Unused monthly balance **expires at cycle end** with zero rollover; failed calls uncharged |
| **EveryInfra `/google-news-api`** ([Catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=google_news) / [Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)) | Pay-as-you-go **`$10` min top-up**, `$0/mo` base (`10%/20%/30%` off at `$500/$1K/$2K` monthly deposits) | **`$0.792 / 1K`** (`google_news.search` `$0.000792`) · `$3.00 / 1K` (`editions`) | **`20` resolved articles/call** (`$0.0396 / 1K` article rows) | USD balance **never expires**; `HTTP 422 missing_param` stops pre-billing (`$0.00`); single key across `145` platforms |

### 1. SerpApi Google News API: Rich Topic Graphs vs. `$10–$15 / 1K` Subscription Tiers

Verified against [SerpApi's Google News API reference](https://serpapi.com/google-news-api), [Google News Light API](https://serpapi.com/google-news-light-api), and [Plans & Pricing](https://serpapi.com/pricing) on `2026-12-22`, SerpApi models `news.google.com` as a hierarchical graph using `engine=google_news` with optional `gl`, `hl`, `topic_token`, `publication_token`, `story_token`, and sort flag `so`. Responses return nested `stories[]` clusters containing `link`, `source.name`, `source.authors`, `thumbnail`, `iso_date`, and a follow-up `serpapi_link` per story token, while [the official `serpapi-python` library](https://github.com/serpapi/serpapi-python) wraps both synchronous calls and `AsyncClient` execution.

The budget friction comes strictly from SerpApi's monthly subscription structure and unit multiplier. Under [SerpApi's pricing FAQ](https://serpapi.com/pricing) and [Legal Terms](https://serpapi.com/legal), cached and failed searches do not consume monthly quota, yet every unused search expires at renewal unless you downgrade before billing. At **`$75/mo` (`Developer`, `5,000` searches)** you pay **`$15.00 / 1K` requests**, and at **`$150/mo` (`Production`, `15,000` searches)** you pay **`$10.00 / 1K`**—respectively **`18.9x`** and **`12.6x`** above EveryInfra's `$0.792 / 1K` call rate for `google_news.search`. Teams tracking live Google News release quirks documented in [SerpApi's Google News release notes](https://serpapi.com/google-news-api/release-notes) or balancing search engines alongside e-commerce feeds often review [SerpAPI alternatives](https://everyinfra.com/en/alternatives/serpapi?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [failover patterns](https://everyinfra.com/en/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) to keep single-query search costs low.

### 2. GNews.io: Daily Quotas, Free `12`-Hour Delay, and `250`-Char Truncation

Checking [GNews.io Pricing](https://gnews.io/pricing) and [GNews API v4 Documentation](https://gnews.io/docs/v4) on `2026-12-22` shows a clean two-endpoint REST architecture covering `80,000+` news sources across `41` languages and `71` countries, where `/api/v4/top-headlines` tracks Google News category rankings (`general`, `world`, `nation`, `business`, `technology`, `entertainment`, `sports`, `science`, `health`) and `/api/v4/search` supports `AND`/`OR`/`NOT` boolean queries.

However, the free tier imposes four blockers that disqualify it from live production pipelines: strictly non-commercial usage, a **`12`-hour publication delay**, article bodies truncated at **`250` characters**, a `30`-day historical ceiling, and CORS locked to `localhost`. Moving to **Essential (`$49/mo`)** unlocks real-time articles, history since `2020`, full text, and `25` articles per call, yet caps volume at **`1,000` requests/day** (`30,000/mo` theoretical max). If your scraper runs steady uniform polling across all `30` days, `$49 / 30K = $1.63 / 1K`; if your team runs `5,000` burst searches per month around earnings or product launches, daily `1,000/day` ceilings block bursts while unused daily quota vanishes every midnight, lifting effective spend to `$9.80 / 1K`. Scaling to `5,000` req/day (`50` articles/req) requires **Business (`$99/mo`)**, and `25,000` req/day requires **Enterprise (`$249/mo`)**.

### 3. NewsAPI.org: Non-Production Developer Gate and Missing Article Content

Examining [NewsAPI.org Pricing](https://newsapi.org/pricing), [`/v2/everything`](https://newsapi.org/docs/endpoints/everything), [`/v2/top-headlines`](https://newsapi.org/docs/endpoints/top-headlines), and [NewsAPI Terms](https://newsapi.org/terms) reveals two structural constraints teams often discover mid-integration. First, the pricing FAQ explicitly prohibits deploying the **`Developer` (`$0`)** tier (`100` req/day) in *staging or production environments (including internally)*—commercial apps must upgrade to **Business (`$449/mo`)**. Second, NewsAPI.org's FAQ confirms: *"No, unfortunately we cannot provide the full content with our search results"* on **any** plan; `/v2/top-headlines` truncates `content` to `200` characters, requiring engineers to scrape the returned article URLs separately (for example via [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) or custom fetchers), while [NewsAPI Terms](https://newsapi.org/terms) forbid registering multiple API keys or building a competing news database.

### 4. HasData Google News API: `$0.69–$0.83 / 1K` Volume Tiers With Monthly Expiry

Auditing [HasData Pricing](https://docs.hasdata.com/basics/pricing) and [HasData Google News API Docs](https://docs.hasdata.com/apis/google-serp/news) shows competitive per-call economics: each call to `https://api.hasdata.com/scrape/google/news` costs `10` usage units, translating to **`$0.69 / 1K` requests** on high-volume (`300K/mo`) plans and **`$0.83 / 1K`** across public Google News volume listings (`$0.99/1K` at `100K` and `$2.46/1K` at `20K` monthly tiers), with failed requests uncharged. The primary operational catch appears directly in HasData's documentation warning: **unused monthly balances expire at the end of the current billing period** with zero rollover. Teams with seasonal news traffic (such as quarterly financial coverage or irregular PR spikes) pay for unconsumed capacity every month.

### 5. EveryInfra `/google-news-api`: `$0.792 / 1K` Calls and `$0.0396 / 1K` Article Rows

EveryInfra aligns pricing with pay-as-you-go REST engineering: [`google_news/search`](https://everyinfra.com/en/google-news-api/search?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) runs synchronously at **`$0.000792` per call (`$0.792 / 1K` calls)** returning `20` resolved publisher articles per request—just **`$0.0396 / 1K` article rows**—while `google_news.editions` runs at **`$0.003` per call** to discover valid `country_code`, `language`, `ceid`, and `topics[]` combinations. Accounts open at **`$10` minimum top-up** with zero monthly seats and **non-expiring USD funds**, plus automatic monthly deposit discounts on [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`10%` at `$500/mo`, `20%` at `$1,000/mo`, `30%` at `$2,000/mo` measured in `America/Denver` calendar months), lowering high-volume `google_news.search` costs to an estimated `$0.713`, `$0.634`, or `$0.554` per `1K` calls (`$0.792 × (1 - discount)`). Before writing Python orchestration, run these zero-cost catalog checks and a live search request:

```bash
# 1. Inspect live platform totals (145 platforms / 1,274 capabilities / 17 search tools) at $0.00
curl -fsS "https://api.everyinfra.com/api/v1/stats.json" | python3 -m json.tool

# 2. Inspect public Google News parameter schemas & USD rates at $0.00
curl -fsS "https://api.everyinfra.com/api/v1/social/catalog?platform=google_news" | head -c 600

# 3. Discover valid country/language pairs & CEIDs via google_news.editions ($0.003/call)
curl -fsS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"google_news","action":"editions","params":{"limit":10}}'

# 4. Run google_news.search for direct publisher URLs ($0.000792/call = $0.792/1K calls)
curl -fsS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"google_news","action":"search","params":{"keyword":"developer API","country":"us","language":"en","time_window":"week"}}'
```

## Live OVH Gateway Receipts and Runnable Python 3 Collector

To verify live latency, publisher-URL resolution, and pre-billing error enforcement directly on production infrastructure, we executed live requests against `https://api.everyinfra.com/api/v1/social` on **`2026-12-22` at `13:41` Singapore time (`SGT`)** and cross-checked every field against the [`google_news` catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=google_news) and [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json).

| OVH Live Probe (`2026-12-22 13:41 SGT`) | Request ID | HTTP Status & Latency | Billed USD | Observed Payload & Schema Proof |
| --- | --- | --- | --- | --- |
| **`google_news.search`** (`keyword="developer API"`, `country="us"`, `language="en"`, `time_window="week"`) | `req_592791526972495f` | `HTTP 200` · `3,644.9 ms` | **`$0.000792`** (`$0.792 / 1K` calls) | **`20` articles** (`$0.0396 / 1K` rows); rank `1` returned `"Stripe & the APIs of the Future"` from `"Andreessen Horowitz"` (published `2026-12-17`), direct URL `"https://a16z.com/stripe-the-apis-of-the-future/"`, `published_at: "2026-12-17T20:45:26Z"`, plus `text` & CloudFront `image_url` |
| **`google_news.editions`** (`limit=10`) | `req_aa1ec9a3d9354346` | `HTTP 200` · `911.0 ms` | **`$0.003`** | **`10` edition tuples**; row `0` returned `country_code: "US"`, `country_name: "United States"`, `language: "en-US"`, `ceid: "US:en"`, and `8` standard `topics` (`world`, `nation`, `business`, `technology`, `entertainment`, `sports`, `science`, `health`) |
| **`google_news.search`** (missing `keyword` guard, `params={}`) | `req_add5614666c14873` | `HTTP 422` · `150.7 ms` | **`$0.00`** | Pre-billing [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) rejection (`code: "missing_param"`, `param: "keyword"`, `fault: "request"`, `retryable: false`) including a working `example` payload (`{"keyword": "coffee"}`) |

Two architectural findings jump straight out of those live OVH payloads. First, **`google_news.search` resolves direct publisher URLs (`https://a16z.com/stripe-the-apis-of-the-future/`) alongside `title`, `source`, `text`, `published_at`, and `image_url` inside one `$0.000792` HTTP 200 response**—eliminating extra link-decoding hops on resolved records while also supporting `publisher_url`, `source_url`, `source_domain`, `related_count`, and `related_articles` when returned by Google News. Because the catalog explicitly notes that occasional items may carry a Google News redirect URL or `null` snippet/image fields, production parsers should read `row.get("publisher_url") or row.get("url")` and enrich priority URLs via [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`web/search` at `$0.001389`/call).

Second, **combining `google_news.editions` with `HTTP 422` guards prevents wasted batch loops across multi-country deployments**. In addition to `google_news.search` and `google_news.editions`, the public catalog (`https://api.everyinfra.com/api/v1/social/catalog?platform=google_news`) also documents `top_headlines`, `topic_news`, `topics`, `story_coverage`, `publication_news`, `breaking_news`, and `local_news` discovery workflows where edition `(country, language)` pairs from `editions` prevent malformed locale combinations. Meanwhile, omitting required parameters such as `keyword` stops in **`150.7 ms`** (`req_add5614666c14873`) at **`$0.00`** rather than draining balance on silent failures.

The runnable Python 3 script below uses strictly standard-library modules—[`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html), [`json`](https://docs.python.org/3/library/json.html), and [`csv`](https://docs.python.org/3/library/csv.html)—to validate edition metadata via `google_news.editions`, execute boolean keyword searches via `google_news.search`, enforce [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) retry separation (`422` halts immediately; `429` honors `Retry-After`), strip tracking parameters for URL deduplication, and write clean UTF-8 CSV output:

```text
#!/usr/bin/env python3
"""Production Google News editions + search collector using Python 3 stdlib only."""
import csv
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_URL = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def call_gateway(platform: str, action: str, params: dict, max_retries: int = 3) -> dict:
    """POST to EveryInfra sync endpoint with RFC 9110 error separation."""
    payload = json.dumps({"platform": platform, "action": action, "params": params}).encode("utf-8")
    for attempt in range(max_retries):
        req = urllib.request.Request(
            API_URL,
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "everyinfra-gnews-collector/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            # 422 pre-billing validation (e.g. req_add5614666c14873, $0.00): fix payload, never retry
            if exc.code in (400, 401, 402, 422):
                raise ValueError(f"Unretryable HTTP {exc.code} on {platform}.{action}: {body}") from exc
            if attempt == max_retries - 1:
                raise RuntimeError(f"Retries exhausted HTTP {exc.code} on {platform}.{action}: {body}") from exc
            retry_after = exc.headers.get("Retry-After")
            wait_s = float(retry_after) if retry_after and retry_after.isdigit() else 2.0 * (2 ** attempt)
            time.sleep(wait_s)
    raise RuntimeError("Unexpected termination of retry loop")


def canonicalize_url(raw_url: str) -> str:
    """Normalize direct publisher URLs by stripping common analytics query keys."""
    if not raw_url:
        return ""
    parsed = urllib.parse.urlsplit(raw_url)
    drop_keys = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "oc"}
    kept = [(k, v) for k, v in urllib.parse.parse_qsl(parsed.query) if k.lower() not in drop_keys]
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc.lower(), parsed.path, urllib.parse.urlencode(kept), ""))


def resolve_edition(country_code: str = "US", limit: int = 50) -> dict:
    """Fetch official country/language CEID and supported topics via google_news.editions."""
    res = call_gateway("google_news", "editions", {"limit": limit})
    rows = res.get("results") or []
    target = country_code.upper()
    for ed in rows:
        if (ed.get("country_code") or "").upper() == target:
            return ed
    raise LookupError(f"Edition not found for country_code={target}")


def collect_news(queries: list[str], country: str = "us", language: str = "en", time_window: str = "week") -> list[dict]:
    """Run google_news.search across boolean queries and deduplicate resolved publisher URLs."""
    seen_urls: set[str] = set()
    articles: list[dict] = []
    for kw in queries:
        res = call_gateway(
            "google_news",
            "search",
            {"keyword": kw, "country": country, "language": language, "time_window": time_window},
        )
        billing = res.get("billing") or {}
        for row in res.get("results") or []:
            best_url = canonicalize_url(row.get("publisher_url") or row.get("url") or "")
            if not best_url or best_url in seen_urls:
                continue
            seen_urls.add(best_url)
            articles.append({
                "query": kw,
                "rank": row.get("rank"),
                "title": (row.get("title") or "").strip(),
                "source": (row.get("source") or "").strip(),
                "published_at": row.get("published_at") or "",
                "url": best_url,
                "image_url": row.get("image_url") or "",
                "text": (row.get("text") or "").strip(),
                "charged_usd": billing.get("charged_usd"),
            })
    return articles


def export_csv(rows: list[dict], out_file: Path) -> None:
    out_file.parent.mkdir(parents=True, exist_ok=True)
    cols = ["query", "rank", "title", "source", "published_at", "url", "image_url", "text", "charged_usd"]
    with out_file.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    us_ed = resolve_edition("US")
    lang_short = (us_ed.get("language") or "en-US").split("-")[0].lower()
    print(f"Verified edition ceid={us_ed.get('ceid')} topics={len(us_ed.get('topics') or [])}")
    items = collect_news(
        ["developer API", "cloud infrastructure OR fintech API -jobs"],
        country=(us_ed.get("country_code") or "US").lower(),
        language=lang_short,
        time_window="week",
    )
    export_csv(items, Path("./google_news_articles.csv"))
    print(f"Exported {len(items)} deduplicated direct publisher articles.")
```

## Production Pipeline TCO and Multi-Region Edition Architecture

Translating per-call rates and daily caps into real monthly call budgets clarifies why subscription ceilings create hidden overage costs. Consider three realistic engineering workloads: a lean startup monitor executing **`5,000` searches/mo** (~`167`/day), a growth PR and competitive tracker executing **`15,000` searches/mo** (`500`/day), and a multi-country financial/AI signal pipeline running **`30,000` searches/mo** (`1,000`/day).

| Monthly Workload (`google_news.search` Equiv.) | SerpApi (`Monthly Tiers`) | GNews.io (`Daily Caps`) | NewsAPI.org (`Commercial Tier`) | HasData (`Monthly Bundles`) | EveryInfra [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.792 / 1K`) |
| --- | --- | --- | --- | --- | --- |
| **`5,000` calls/mo** (`~100K` articles on EveryInfra) | **`$75.00/mo`** (`Developer` `5K` cap; `$15.00/1K`) | **`$49.00/mo`** (`Essential`; `$9.80/1K` effective; `1K/day` burst limit) | **`$449.00/mo`** (`Business` commercial gate; no full text) | **`Est. $12.30/mo`** (`20K` tier floor at `$2.46/1K`; expires monthly) | **`$3.96/mo`** (`5 × $0.792`; `$10` top-up lasts `2.5` months) |
| **`15,000` calls/mo** (`~300K` articles on EveryInfra) | **`$150.00/mo`** (`Production` `15K` cap; `$10.00/1K`) | **`$49.00/mo`** if `<=1K/day`; **`$99.00/mo`** for `5K/day` bursts | **`$449.00/mo`** (`Business` plan + external web scraper cost) | **`Est. $14.85/mo`** (`100K` bundle rate `$0.99/1K`; expires monthly) | **`$11.88/mo`** (`15 × $0.792`; zero monthly lock-in) |
| **`30,000` calls/mo** (`~600K` articles on EveryInfra) | **`$275.00/mo`** (`Big Data` `30K` cap; `$9.17/1K`) | **`$49.00–$99.00/mo`** (`$49` requires zero spikes `>1K/day`) | **`$449.00/mo`** (plus scraping body cost via [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)) | **`Est. $24.90/mo`** (`$0.83/1K` rate; `$20.70` at `300K` rate) | **`$23.76/mo`** (`30 × $0.792`; `10%` off at `$500` monthly deposit = est. `$21.38`) |

*Note: Figures labeled "Est." project usage against published vendor bundle rates checked Dec 22, 2026; refer to each provider's official pricing page for current published rates and terms.*

Two operational optimizations further reduce billable calls in production without sacrificing recall. First, **exploit `google_news.search` boolean operators inside the `500`-character `keyword` budget**: combining `"brand A" OR "brand B" -press-release` or filtering publications via `site:reuters.com` (per the catalog parameter spec) packs multiple watchlist queries into a single `$0.000792` request returning `20` items (`$0.0396 / 1K` rows). Second, **cache `google_news.editions` mappings weekly**: because Google News country/language `ceid` pairs and `topics` (`world`, `nation`, `business`, `technology`, `entertainment`, `sports`, `science`, `health`) change rarely, fetching `editions` once per week (`$0.003` per check) keeps ongoing recurring pipelines almost exclusively on `$0.000792` search calls.

For publishers and SEO teams cross-referencing news visibility with owned media properties, pairing API monitoring with Google's official indexing specifications ensures clean attribution. Following [Google News Crawl Discovery guidelines](https://support.google.com/news/publisher-center/answer/9606634), [Google News Ranking factors](https://support.google.com/news/publisher-center/answer/9606702), [News Sitemap XML schemas](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap) (`<news:news>` entries covering the most recent two days, up to `1,000` URLs per sitemap), [robots/meta blocking directives](https://support.google.com/news/publisher-center/answer/9605477), and the [Search Console Google News Performance report](https://support.google.com/webmasters/answer/10083653) clarifies how articles surface on `news.google.com` vs. Google Search's News tab—and why direct publisher URL resolution matters when matching press coverage against Search Console click logs.

## Engineering Selection Boundaries & Constraints

Choosing between **SerpApi**, **GNews.io**, **NewsAPI.org**, **HasData**, and **EveryInfra [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)** comes down to concrete architectural trade-offs rather than generic feature checklists.

| Decision Scenario | Recommended Vendor | Architectural Reason & Trade-Off |
| --- | --- | --- |
| **Pay-as-you-go Google News search with direct publisher URLs & multi-platform consolidation** | **EveryInfra [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)** | **`$0.792 / 1K` calls** (`$0.0396 / 1K` rows at `20` items/call), `$10` non-expiring balance, `HTTP 422` pre-billing guard (`$0.00`), unified key with [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and `144` other platforms |
| **Hierarchical `story_token` cluster drilling inside existing SerpApi pipelines** | **SerpApi Google News API** | Native `topic_token` / `story_token` / `publication_token` graph & `google_news_light`; higher `$10.00–$15.00 / 1K` subscription cost with monthly quota reset |
| **Flat `$49/mo` steady `<=1K/day` polling with pre-parsed full article body since `2020`** | **GNews.io Essential / Business** | Real-time indexed `80,000+` catalog and `99.95%` Business SLA; avoid the `12`-hour delayed `250`-char free tier for live workflows |
| **Massive `300K+/mo` uniform monthly scraping with predictable non-burst saturation** | **HasData Google News API** | Reaches `$0.69 / 1K` at `300K` tier volume (`10` units/req); unused monthly balance expires at cycle close |
| **Prototyping inside non-production dev environments only** | **NewsAPI.org Developer** | Zero spend up to `100` req/day for local tests; production requires `$449/mo` Business and separate URL body extraction |

Three implementation boundaries apply cleanly to EveryInfra's `google_news` contract before deploying to production:

1. **Expect sparse optional fields and fallback URL forms**: While our `2026-12-22 13:41 SGT` live receipt (`req_592791526972495f`) returned direct publisher URLs (`https://a16z.com/stripe-the-apis-of-the-future/`, published `2026-12-17`) plus `text` and `image_url`, the [catalog `field_note`](https://api.everyinfra.com/api/v1/social/catalog?platform=google_news) states that certain news responses emit a Google News redirect `url` or `null` values for `text` and `image_url`, while optional fields like `id`, `publisher_url`, `source_url`, `source_domain`, `related_count`, and `related_articles` appear when supplied by the publisher. Always coalesce `publisher_url` before `url` and guard optional keys with `.get()`.
1. **Respect `20`-row search caps and `time_window` enums**: `google_news.search` caps each request at `20` items (`default_limit=20`, `max_limit=20`) and accepts `time_window` values strictly from `hour`, `day`, `week`, `month`, and `year`, with `keyword` lengths up to `500` characters. Combine `time_window="day"` with deduplicated `canonicalize_url()` storage in scheduled cron jobs so rolling stories are never missed beyond the `20`-row window.
1. **Separate request faults (`HTTP 422`) from transient network retries**: Following [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), never retry `HTTP 400`, `401`, `402`, or `422` responses—`req_add5614666c14873` verified that invalid payloads halt in `150.7 ms` at `$0.00`—and honor `Retry-After` headers on `HTTP 429`. Full billing rules, deposit tiers, and acceptable-use policies live on [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [`/terms`](https://everyinfra.com/en/terms?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), while token generation starts at [`/docs#quickstart`](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4#quickstart); for broader search failover architecture, cross-read our [SerpAPI failover benchmark](https://everyinfra.com/en/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), or route directly through [`/google-news-api`](https://everyinfra.com/en/google-news-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4). Always refer to each provider's official pricing page for current published rates and terms.

Verification note: This comparison was drafted with AI assistance and verified by engineering staff on `2026-12-22 13:41–14:00 SGT`. Live OVH gateway telemetry (`145` platforms, `1,274` capabilities, `17` search tools), `google_news.search` (`req_592791526972495f`, `3,644.9 ms`, `20` articles, `$0.000792`), `google_news.editions` (`req_aa1ec9a3d9354346`, `911.0 ms`, `10` tuples, `$0.003`), `HTTP 422` pre-billing guard (`req_add5614666c14873`, `150.7 ms`, `$0.00`), and DataForSEO US demand (`google news api` `480/mo` `KD=17` `$6.27` CPC; `google news scraper` `140/mo` `KD=3` `$1.29` CPC) were captured directly on `2026-12-22`; third-party plans remain governed by each vendor's official pricing page.

## References

1. EveryInfra, "Google News API Live Parameter Catalog (`search` & `editions`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=google_news
1. EveryInfra, "Web Search API Catalog (`web/search`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=web
1. EveryInfra, "Keywords Data API Catalog", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=keywords
1. EveryInfra, "Live Platform Stats JSON (`145` platforms / `1,274` capabilities / `17` search tools)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. SerpApi, "Google News API Documentation", accessed December 22, 2026, https://serpapi.com/google-news-api
1. SerpApi, "Google News Light API Documentation", accessed December 22, 2026, https://serpapi.com/google-news-light-api
1. SerpApi, "Plans and Pricing", accessed December 22, 2026, https://serpapi.com/pricing
1. SerpApi, "Legal & Terms of Service", accessed December 22, 2026, https://serpapi.com/legal
1. SerpApi, "Google News API Release Notes", accessed December 22, 2026, https://serpapi.com/google-news-api/release-notes
1. SerpApi GitHub, "`serpapi/serpapi-python` Official Python Client", accessed December 22, 2026, https://github.com/serpapi/serpapi-python
1. GNews.io, "GNews API Pricing", accessed December 22, 2026, https://gnews.io/pricing
1. GNews.io, "Get Started with GNews API v4", accessed December 22, 2026, https://gnews.io/docs/v4
1. NewsAPI.org, "Plans and Pricing (Developer & Business)", accessed December 22, 2026, https://newsapi.org/pricing
1. NewsAPI.org, "`/v2/everything` Endpoint Documentation", accessed December 22, 2026, https://newsapi.org/docs/endpoints/everything
1. NewsAPI.org, "`/v2/top-headlines` Endpoint Documentation", accessed December 22, 2026, https://newsapi.org/docs/endpoints/top-headlines
1. NewsAPI.org, "Terms of Service", accessed December 22, 2026, https://newsapi.org/terms
1. HasData Documentation, "API Pricing Schedule", accessed December 22, 2026, https://docs.hasdata.com/basics/pricing
1. HasData Documentation, "Google News API Reference", accessed December 22, 2026, https://docs.hasdata.com/apis/google-serp/news
1. Google News Publisher Center, "News content across Google", accessed December 22, 2026, https://support.google.com/news/publisher-center/answer/9607025
1. Google News Publisher Center, "Create a News Sitemap", accessed December 22, 2026, https://support.google.com/news/publisher-center/answer/9606710
1. Google News Publisher Center, "Help Google News discover your web crawled content", accessed December 22, 2026, https://support.google.com/news/publisher-center/answer/9606634
1. Google News Publisher Center, "Ranking within Google News", accessed December 22, 2026, https://support.google.com/news/publisher-center/answer/9606702
1. Google News Publisher Center, "Block access to content on your site", accessed December 22, 2026, https://support.google.com/news/publisher-center/answer/9605477
1. Google Search Console Help, "Performance report (Google News)", accessed December 22, 2026, https://support.google.com/webmasters/answer/10083653
1. Google Search Central, "Google News Sitemaps Technical Guidelines", accessed December 22, 2026, https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap
1. DataForSEO Documentation, "Google Ads Search Volume Live API", verified December 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`urllib.parse` — Parse URLs into components", https://docs.python.org/3/library/urllib.parse.html
1. Python 3 Standard Library, "`json` — JSON encoder and decoder", https://docs.python.org/3/library/json.html
1. Python 3 Standard Library, "`csv` — CSV File Reading and Writing", https://docs.python.org/3/library/csv.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [中文版](https://everyinfra.com/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [Español](https://everyinfra.com/es/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [日本語](https://everyinfra.com/ja/blog/google-news-api-alternatives-search-editions-python?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
- [Free Companion Tool: SerpApi-to-EveryInfra Drop-In Migrator](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-hashnode-c-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-c-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
