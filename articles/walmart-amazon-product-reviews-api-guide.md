---
title: "Walmart & Amazon Product and Reviews API Guide (2026 Live Tests)"
slug: walmart-amazon-product-reviews-api-guide
canonical_url: https://everyinfra.com/en/blog/walmart-amazon-product-reviews-api-guide
hashnode_url: https://everyinfra.hashnode.dev/walmart-amazon-product-reviews-api-guide
synced_at: 2026-12-27T02:18:04+08:00
---

> **Verified Platform Baseline (`2026-12-26` · `176` Platforms / `1,820` Capabilities [`Data APIs 156/1,751 · SEO / GEO 20/69`] · `17` AI Search Tools):**  
> `$0/mo` flat USD Pay-As-You-Go · **Failed synchronous calls are not charged** · Year-End Top-Up Bonus (`+5pp`, Dec 25, 2026 – Jan 3, 2027): `$100 + $15` · `$500 + $100` · `$1,000 + $250` · `$3,000 + $900` · `$5,000 + $1,750` (non-expiring principal + bonus).  
> Quick Start: [**Open Console (`/app`)**](https://everyinfra.com/app?ref=c1-hashnode-c-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) · [**API Docs (`/en/docs`)**](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) · [**USD Pricing (`/en/pricing`)**](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)

> EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription.

**TL;DR:** Live Dec 2026 tests of Walmart and Amazon product, search suggest, async 202 detail, and verified review APIs from $0.0695/1K.

> Live production gateway probes executed on `2026-12-20` (`02:23–02:39 SGT`) against `POST https://api.everyinfra.com/api/v1/social` confirmed `walmart/search` returning `20` SKUs for `$0.001389` (`$0.0695` per `1,000` items) and `amazon/reviews` returning `10` verified customer reviews for `$0.001389` (`$0.1389` per `1,000` reviews), while `walmart/product_detail` switched cleanly from a `60s` sync client timeout to an `HTTP 202` async dispatch in `147ms` using [EveryInfra Walmart API](https://everyinfra.com/walmart-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and [Amazon API](https://everyinfra.com/amazon-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3).

Ecommerce analytics teams, dynamic repricing pipelines, and brand intelligence engineers regularly need product catalogs, seller offers, autocomplete terms, and verified buyer reviews across both **Walmart** and **Amazon** simultaneously. On paper, both retail ecosystems publish developer portals, yet real-world onboarding stops almost every third-party market intelligence team at the gate. [Walmart I/O](https://walmart.io/) locks its Affiliate Marketing and Marketplace APIs behind approved partner credentials and PKCE or public-key application vetting, preventing arbitrary competitor SKU or review tracking. On the Amazon side, official docs verified `2026-12-15` confirm [PA-API 5.0 is officially deprecated](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation) (`HTTP 403`), its replacement [Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) demands at least `10` qualified affiliate sales in the trailing `30` days, and [Amazon SP-API](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api) binds private seller apps to a `$39.99/month` Professional selling plan ([Amazon pricing](https://sell.amazon.com/pricing)) while exposing zero public endpoints for arbitrary buyer review text—findings fully aligned with our internal [Amazon data API comparison](https://everyinfra.com/blog/amazon-data-api-recommendation?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3).

Because official retail portals restrict external cross-brand monitoring, engineering teams end up choosing among three commercial models: per-page stateless REST endpoints on EveryInfra ([`walmart/search`](https://everyinfra.com/walmart-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), [`walmart/search_suggest`](https://everyinfra.com/walmart-api/search_suggest?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), [`walmart/product_detail`](https://everyinfra.com/walmart-api/product_detail?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), [`amazon/search`](https://everyinfra.com/amazon-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), and [`amazon/reviews`](https://everyinfra.com/amazon-api/reviews?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)), per-record marketplace components such as **Apify** [`panix/walmart-scraper`](https://apify.com/panix/walmart-scraper) (from `$2.00` per `1,000` products and variants), or enterprise dataset pipelines such as **Bright Data** [Walmart Scraper API](https://brightdata.com/products/web-scraper/walmart) (`$1.50` per `1,000` PAYG, or `$499/month` Scale for `384K` records with `$1.30/1K` overage). You can compare exact USD unit math on our [transparent pricing schedule](https://everyinfra.com/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) or inspect request templates in the [quickstart documentation](https://everyinfra.com/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3#quickstart).

![Horizontal bar chart comparing USD cost per 1,000 Walmart or Amazon items and reviews on Dec 20, 2026: EveryInfra walmart/search ($0.0695/1K), amazon/reviews ($0.1389/1K), and amazon/search ($0.2236/1K) versus Bright Data Scale ($1.30/1K), Bright Data PAYG ($1.50/1K), and Apify panix/walmart-scraper ($2.00/1K).](https://everyinfra.com/articles/walmart-amazon-product-reviews-api-guide/fig-01-walmart-amazon-cost-bar.en.light.svg)

*Effective Dec 20, 2026 USD cost per 1,000 records across Walmart and Amazon: returning 10 to 20 structured rows per call lowers extraction costs by 6x to 28.8x compared with per-item metering.*

## Why Do Official Walmart & Amazon APIs Block Competitor Tracking—and When Should You Keep Apify or Bright Data?

> [!KEY] **60-Second Architecture Verdict (`Verified: 2026-12-20 02:39 SGT`)**: Use EveryInfra's stateless REST endpoints when you need cross-storefront price tracking, autocomplete discovery, and verified customer review text without seller accounts or affiliate quotas (`walmart/search` `$0.0695/1K`, `amazon/reviews` `$0.1389/1K`, `amazon/search` `$0.2236/1K`). Always pass `{"mode": "async"}` for `walmart/product_detail` (`147ms` `HTTP 202` dispatch instead of risking a `60s` client read timeout). **When NOT to switch**: (1) if you are syncing orders, inventory, or ad spend for your own first-party seller catalog via [Walmart I/O](https://walmart.io/) or [SP-API](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api); (2) if your warehouse team already operates inside an annual `$499/mo` **Bright Data** Scale commit; or (3) if a low-frequency script already depends on **Apify** `panix/walmart-scraper` within starter credits.

Understanding why official APIs fail competitor research saves weeks of wasted partner applications. On Walmart, [Walmart I/O](https://walmart.io/) separates capabilities into Affiliate Marketing APIs and Marketplace Seller APIs. Neither grants unapproved analytics teams open search access across competing sellers or full review text exports for arbitrary `/ip/<item_id>` pages, and both enforce strict PKCE or public-key onboarding workflows tied to commercial partner standing. Amazon enforces a parallel boundary. Legacy PA-API 5.0 calls now fail with `HTTP 403` ([deprecation notice](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation)), while [Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) revokes access whenever trailing `30`-day qualified affiliate sales fall below `10` conversions. Meanwhile, SP-API requires a `$39.99/month` Professional Seller account ([Amazon Seller pricing](https://sell.amazon.com/pricing)); although [`Product Pricing API`](https://developer-docs.amazon.com/sp-api/docs/product-pricing-api) supports seller repricing lookups and [`Customer Feedback API`](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api-v2024-06-01-use-case-guide) summarizes weekly topics, neither provides arbitrary public buyer review text per ASIN.

Equally important is recognizing when keeping an existing commercial scraping stack makes sound engineering sense. First, if your procurement team already carries a `$499/month` **Bright Data** Scale contract (`384,000` records included, `$1.30/1K` overage) wired directly into cloud storage buckets via [Bright Data Walmart Scraper](https://brightdata.com/products/web-scraper/walmart), maintaining those existing delivery connectors avoids migration labor unless unit-cost reduction becomes urgent. Second, if an analyst only runs occasional small pulls on Walmart variants using **Apify** [`panix/walmart-scraper`](https://apify.com/panix/walmart-scraper) (`$2.00` per `1,000` products and variants) and already parses its specific JSON schema, rewriting working code for tiny monthly volumes adds little ROI. Third, first-party merchants managing fulfillment, returns, or sponsored campaign bids must stay on official Walmart I/O or Amazon SP-API routes because public storefront APIs cannot write to private seller ledgers.

| Evaluation Axis (`2026-12-20`) | EveryInfra (Walmart + Amazon) | [Apify `panix/walmart-scraper`](https://apify.com/panix/walmart-scraper) | [Bright Data Walmart Scraper](https://brightdata.com/products/web-scraper/walmart) | Official [Walmart I/O](https://walmart.io/) & Amazon SP-API |
| --- | --- | --- | --- | --- |
| **Credential & Plan Gate** | Bearer token, zero monthly minimum, non-expiring balance | Platform account plus compute and event usage | PAYG or `$499/mo` Scale (`384K` records) | Approved affiliate/seller PKCE or `$39.99/mo` Pro Seller |
| **Effective Price per 1,000 Rows** | **`$0.0695/1K`** (Walmart search) · **`$0.1389/1K`** (Amazon reviews) · **`$0.2236/1K`** (Amazon search) | **From `$2.00/1K`** products and variants | **`$1.50/1K`** PAYG · **`$1.30/1K`** Scale overage | Free API quota once qualified; `>=10` sales/30d for Creators |
| **Cross-Platform Coverage** | Single API key spans `walmart/*` and `amazon/*` endpoints | Separate store tools and schemas per retailer | Separate dataset triggers per retailer | Completely separate OAuth/PKCE stacks & schemas |
| **Timeout & Bad-Param Handling** | `{"mode": "async"}` `HTTP 202` in `147ms`; `422` bills `$0` | Cloud container spin-up & run timeout tuning | Batch asynchronous dataset snapshot delivery | Strictly blocked for unapproved competitor review scraping |

Once daily tracking scales past occasional pulls into multi-category repricing, keyword autocomplete mining, and review sentiment analysis, billing granularity drives total cost. Returning `20` Walmart SKUs for `$0.001389` yields `$0.0695` per `1,000` products—a **`21.6×` to `28.8×` unit reduction** compared with `$1.50–$2.00` per `1,000` records, subject to each vendor's official pricing page. Production ingestion should follow [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) atop [`httpx` `v0.29.0`](https://pypi.org/project/httpx/) (`2026-11-26`) and [`tenacity` `v9.2.1`](https://pypi.org/project/tenacity/) (`2026-10-07`), failing fast on `422` schema mistakes while backing off cleanly on transient `429` or `503` responses.

```text
import os
import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

API_URL = "https://api.everyinfra.com/api/v1/social"
HEADERS = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"}


class TransientRetailError(Exception):
    pass


@retry(
    retry=retry_if_exception_type(TransientRetailError),
    wait=wait_exponential(multiplier=1, min=2, max=16),
    stop=stop_after_attempt(3),
)
def call_retail_gateway(client: httpx.Client, platform: str, action: str, params: dict) -> dict:
    resp = client.post(API_URL, headers=HEADERS, json={"platform": platform, "action": action, "params": params})
    if resp.status_code in (429, 502, 503):
        raise TransientRetailError(f"Transient HTTP {resp.status_code}: {resp.text[:160]}")
    if resp.status_code in (400, 422):
        # RFC 9457 compliant validation guard: billed $0.000000, never retry
        raise ValueError(f"Invalid parameters ($0 billed): {resp.json()}")
    resp.raise_for_status()
    return resp.json()


def run_marketplace_snapshot() -> dict:
    with httpx.Client(timeout=httpx.Timeout(90.0, connect=10.0)) as client:
        wm = call_retail_gateway(client, "walmart", "search", {"keyword": "wireless earbuds"})
        suggest = call_retail_gateway(client, "walmart", "search_suggest", {"keyword": "laptop"})
        amz = call_retail_gateway(client, "amazon", "search", {"keyword": "wireless earbuds", "domain": "amazon.com"})
        rev = call_retail_gateway(client, "amazon", "reviews", {"url": "https://www.amazon.com/dp/B0D1XD1ZV3"})
        return {
            "walmart_items": len(wm.get("results") or []),
            "walmart_keywords": len(suggest.get("results") or []),
            "amazon_items": len(amz.get("results") or []),
            "amazon_reviews": len(rev.get("results") or []),
        }
```

## Live Production Probes (`2026-12-20 02:23–02:39 SGT`): Sync Latencies, Async `202` Dispatch, and `422` Guardrails

Between **`02:23` and `02:39 SGT` on `2026-12-20`**, we executed live probes against `POST https://api.everyinfra.com/api/v1/social` aligned with [`openapi.json`](https://api.everyinfra.com/openapi.json) and the public [Walmart catalog endpoint](https://api.everyinfra.com/api/v1/social/catalog?platform=walmart). Rather than running idealized happy-path snippets, we deliberately exercised fast keyword lookup (`walmart/search_suggest`), heavy multi-SKU search across both retailers (`walmart/search` and `amazon/search`), product detail retrieval (`walmart/product_detail`) under both synchronous and asynchronous modes, verified buyer reviews (`amazon/reviews`), and an intentional parameter mismatch passing `asin` without `url`.

![Four-panel production verification screenshot recorded 2026-12-20 02:23–02:39 SGT showing walmart/search (HTTP 200, 31.096s, 20 SKUs), walmart/search_suggest (1.941s, 10 terms), amazon/search (40.15s) and amazon/reviews (12.98s, 10 verified reviews), and walmart/product_detail HTTP 202 async dispatch in 0.147s.](https://everyinfra.com/articles/walmart-amazon-product-reviews-api-guide/img-01-walmart-amazon-live-receipts.webp)

*Live gateway receipts captured 2026-12-20 02:23–02:39 SGT documenting HTTP 200 response fields, latency behavior, and HTTP 202 async queuing for heavy product pages.* [EveryInfra live audit and official vendor pricing](https://everyinfra.com/walmart-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)

Two operational findings stood out immediately from the wall-clock logs. First, **client timeout configuration determines whether `walmart/product_detail` succeeds or drops**: when requesting `https://www.walmart.com/ip/19628271754` synchronously, our `60s` client read timeout tripped before the gateway's `85s` sync execution cap completed (`60025ms` read timeout). Switching the exact same request payload to `{"mode": "async"}` resolved the bottleneck completely: the gateway accepted the job and returned **`HTTP 202`** in **`147ms`** with `job_id: "job_e1128d232ceecb7a04cfd7a6893b15d1"` and `poll_url: "/api/v1/jobs/..."`, settling cleanly at **`status: "succeeded"`** for `$0.001389`. Second, **schema errors reject instantly at zero cost**: calling `amazon/reviews` with `asin` while omitting `url` returned **`HTTP 422 missing_param`** in **`156ms`** (`req_53c2d404b6a6486a`) and billed **`$0.000000`**.

| Live Endpoint (`2026-12-20 02:23–02:39 SGT`) | Payload Summary | Status & Latency | Output Count & Settled USD | Verified Field Sample |
| --- | --- | --- | --- | --- |
| **[`walmart/search`](https://everyinfra.com/walmart-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)** | `{"keyword": "wireless earbuds"}` | **`HTTP 200`** · `31.096s` (`31096ms`) | `20` SKUs · **`$0.001389`** (`$0.0695/1K`) | `item_id: "19628271754"`, `price: 16.59`, `currency: "USD"`, `rating: 4.4`, `review_count: 2500`, `in_stock: true`, `seller_name: "Cillso Store"` |
| **[`walmart/search_suggest`](https://everyinfra.com/walmart-api/search_suggest?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)** | `{"keyword": "laptop"}` | **`HTTP 200`** · `1.941s` (`1941ms`) | `10` keywords · **`$0.000556`** | `keyword: "laptop"`, `rank: 1`, `collected_at: "2026-12-19T18:24:54+00:00"`, `platform: "walmart"` |
| **[`walmart/product_detail`](https://everyinfra.com/walmart-api/product_detail?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)** | `url=".../ip/19628271754"` + `{"mode": "async"}` | Sync hit `60s` client timeout (`85s` cap); Async **`HTTP 202`** · **`147ms`** | `status: "succeeded"` · **`$0.001389`** | `job_id: "job_e1128d232ceecb7a04cfd7a6893b15d1"`, `poll_url: "/api/v1/jobs/..."` |
| **[`amazon/search`](https://everyinfra.com/amazon-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)** | `{"keyword": "wireless earbuds", "domain": "amazon.com"}` | **`HTTP 200`** · `40.153s` (`40153ms`) | `10` items · **`$0.002236`** (`$0.2236/1K`) | `asin: "B0HNJSCS5B"`, `price`, `list_price`, `rating`, `in_stock`, `category`, `is_amazon_choice`, `seller_name`, `bestseller_ranks` |
| **[`amazon/reviews`](https://everyinfra.com/amazon-api/reviews?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)** | `{"url": "https://www.amazon.com/dp/B0D1XD1ZV3"}` | **`HTTP 200`** · `12.982s` | `10` reviews · **`$0.001389`** (`$0.1389/1K`) | `review_id: "R4XCIYHY9MEZY"`, `title`, `text`, `rating: 5`, `posted_at`, `helpful_count: 882`, `is_verified_purchase: true`, `variant`, `author_name` |
| `amazon/reviews` (bad param guard) | `asin` passed without `url` | **`HTTP 422`** · `156ms` | `0` rows · **`$0.000000`** | `code: "missing_param"`, `request_id: "req_53c2d404b6a6486a"` |

Inspecting the returned JSON objects reveals how downstream analytics schemas should unify both marketplaces cleanly. On `walmart/search`, every SKU exposes `item_id`, `price`, `currency`, `rating`, `review_count`, `in_stock`, and third-party `seller_name` (`"Cillso Store"` on item `"19628271754"`), while `walmart/search_suggest` stamps `collected_at` (`2026-12-19` UTC) alongside rank order. On `amazon/search`, products key on `asin` (`"B0HNJSCS5B"`), pair active `price` with `list_price` for discount tracking, and expose `category`, `is_amazon_choice`, `seller_name`, and hierarchical `bestseller_ranks` (`#25046` in Electronics and `#191` in Sleep Earbuds). For buyer sentiment pipelines, `amazon/reviews` returns verified-purchase attribution (`is_verified_purchase: true`), `helpful_count` (`882` on `R4XCIYHY9MEZY`), exact SKU `variant` (`"Style: Without AppleCare+"`), `posted_at`, and `author_name`. All probe metrics are archived in [Zenodo benchmark DOI `10.5281/zenodo.25394511`](https://doi.org/10.5281/zenodo.25394511).

Because `walmart/search` (`31.096s`) and `amazon/search` (`40.153s`) take tens of seconds synchronously and `walmart/product_detail` can exceed `60s`, avoid running heavy detail fetches on short synchronous timeouts. Keep fast autocomplete lookups (`walmart/search_suggest` at `1.941s`) synchronous, enforce `90s` client read timeouts for synchronous search, and dispatch `walmart/product_detail` asynchronously with [`Pydantic` v2](https://pypi.org/project/pydantic/) schema validation:

```text
import os
import time
import httpx
from pydantic import BaseModel

API_BASE = "https://api.everyinfra.com"
HEADERS = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"}


class NormalizedListing(BaseModel):
    marketplace: str
    product_id: str
    price: float | None = None
    currency: str = "USD"
    rating: float | None = None
    in_stock: bool | None = None
    seller_name: str | None = None


def dispatch_walmart_detail(url: str, timeout_s: float = 120.0) -> dict:
    with httpx.Client(timeout=httpx.Timeout(30.0, connect=10.0)) as client:
        ack = client.post(
            f"{API_BASE}/api/v1/social",
            headers=HEADERS,
            json={"platform": "walmart", "action": "product_detail", "mode": "async", "params": {"url": url}},
        )
        ack.raise_for_status()
        ticket = ack.json()
        poll_url = ticket.get("poll_url") or f"/api/v1/jobs/{ticket['job_id']}"
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline:
            res = client.get(f"{API_BASE}{poll_url}", headers=HEADERS)
            res.raise_for_status()
            payload = res.json()
            if payload.get("status") in ("succeeded", "failed"):
                return payload
            time.sleep(2.5)
    raise TimeoutError(f"Async detail polling timed out for {url}")


def to_unified_listing(marketplace: str, raw: dict) -> NormalizedListing:
    return NormalizedListing(
        marketplace=marketplace,
        product_id=str(raw.get("item_id") or raw.get("asin") or ""),
        price=raw.get("price"),
        currency=raw.get("currency") or "USD",
        rating=raw.get("rating"),
        in_stock=raw.get("in_stock"),
        seller_name=raw.get("seller_name"),
    )
```

## Monthly TCO Math, Keyword Discovery Pipelines, and MCP Orchestration (`2025-11-25`)

Translating per-call probes into a realistic monthly operating budget clarifies where per-page pricing compounds. Consider a daily cross-marketplace merchandising monitor running `20` [`walmart/search`](https://everyinfra.com/walmart-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) queries (`400` SKU snapshots/day at `$0.02778`), `10` [`walmart/search_suggest`](https://everyinfra.com/walmart-api/search_suggest?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) autocomplete checks (`100` keywords/day at `$0.00556`), `50` async [`walmart/product_detail`](https://everyinfra.com/walmart-api/product_detail?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) refreshes (`$0.06945`), `20` [`amazon/search`](https://everyinfra.com/amazon-api/search?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) calls (`200` ASINs/day at `$0.04472`), and `40` [`amazon/reviews`](https://everyinfra.com/amazon-api/reviews?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) requests (`400` verified buyer reviews/day at `$0.05556`). That `140`-call daily pipeline totals `4,200` monthly calls over `30` days for **`$6.09/month`** (`$6.0921` USD exact), with zero monthly platform fee and zero balance expiration.

Scaling the benchmark to **`100,000` extracted items per endpoint** illustrates the structural gap even more sharply. Pulling `100,000` Walmart search products requires `5,000` calls (`$6.95`), `100,000` Amazon verified reviews requires `10,000` calls (`$13.89`), and `100,000` Amazon search items requires `10,000` calls (`$22.36`)—totalling **`$43.20`** for **`300,000` marketplace rows**. By comparison, harvesting `300,000` rows on per-record meters costs **`$450.00`** at Bright Data's `$1.50/1K` PAYG tier or **`$600.00+`** at Apify `panix/walmart-scraper` pricing starting from `$2.00/1K` (all third-party figures checked `2026-12-20` and subject to each provider's official pricing page). Pairing sub-2-second `walmart/search_suggest` runs at the front of the funnel lets teams discover emerging shopper terms cheaply before routing high-priority URLs into async product detail and Amazon review extraction.

For AI agent pipelines implementing the [`2025-11-25` MCP specification](https://modelcontextprotocol.io/specification/2025-11-25), the same single credential powers automated SKU matching and review clustering inside Claude, Cursor, or scheduled webhooks: query Walmart autocomplete trends first, cross-reference ASIN matches via `amazon/search`, and pull verified buyer feedback via `amazon/reviews` only on winning candidates. Engineers can review full schemas on the [Walmart API platform page](https://everyinfra.com/walmart-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and [Amazon API platform page](https://everyinfra.com/amazon-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), check [Amazon API comparisons](https://everyinfra.com/blog/amazon-data-api-recommendation?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), model quarterly budgets on the [pricing calculator](https://everyinfra.com/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), and run their first key-authenticated call in minutes via the [quickstart guide](https://everyinfra.com/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3#quickstart).

Verification note: Drafted with AI assistance and manually audited by the EveryInfra engineering team; all gateway latencies, HTTP status codes, JSON samples, and USD billing figures reflect live probes executed on `2026-12-20 02:23–02:39 SGT`, while third-party pricing and official API policies reflect documentation verified on `2026-12-20`.

## References

1. EveryInfra, "Walmart API Catalog & Schema Specification", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=walmart](https://api.everyinfra.com/api/v1/social/catalog?platform=walmart)
1. EveryInfra, "Amazon API Catalog & Schema Specification", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=amazon](https://api.everyinfra.com/api/v1/social/catalog?platform=amazon)
1. EveryInfra, "OpenAPI 3.1 Public Specification", verified `2026-12-20`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. Zenodo Archive, "EveryInfra Cross-Platform API Benchmark Dataset (`DOI 10.5281/zenodo.25394511`)", verified `2026-12-20`, [https://doi.org/10.5281/zenodo.25394511](https://doi.org/10.5281/zenodo.25394511)
1. Walmart I/O, "Walmart Developer Portal (Affiliate & Marketplace APIs)", verified `2026-12-20`, [https://walmart.io/](https://walmart.io/)
1. Amazon Associates Central, "PA-API 5 Deprecation Notice (`HTTP 403`)", verified `2026-12-15`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation)
1. Amazon Associates Central, "Creators API Introduction & 10 Qualified Sales Requirement", verified `2026-12-15`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction)
1. Amazon Developer Docs, "What is the Selling Partner API (SP-API)", verified `2026-12-15`, [https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api)
1. Amazon Developer Docs, "Customer Feedback API v2024-06-01 Use Case Guide", verified `2026-12-15`, [https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api-v2024-06-01-use-case-guide](https://developer-docs.amazon.com/sp-api/docs/customer-feedback-api-v2024-06-01-use-case-guide)
1. Amazon Developer Docs, "Product Pricing API Reference", verified `2026-12-15`, [https://developer-docs.amazon.com/sp-api/docs/product-pricing-api](https://developer-docs.amazon.com/sp-api/docs/product-pricing-api)
1. Amazon Seller Central, "Sell on Amazon Pricing (`$39.99/mo` Professional Plan)", verified `2026-12-15`, [https://sell.amazon.com/pricing](https://sell.amazon.com/pricing)
1. Apify Store, "`panix/walmart-scraper` Public Pricing (from `$2.00/1K`)", verified `2026-12-20`, [https://apify.com/panix/walmart-scraper](https://apify.com/panix/walmart-scraper)
1. Bright Data, "Walmart Web Scraper API Pricing (`$1.50/1K` PAYG & `$499/mo` Scale)", verified `2026-12-20`, [https://brightdata.com/products/web-scraper/walmart](https://brightdata.com/products/web-scraper/walmart)
1. PyPI `httpx`, "`httpx` v0.29.0 Release (`2026-11-26`)", [https://pypi.org/project/httpx/](https://pypi.org/project/httpx/)
1. PyPI `tenacity`, "`tenacity` v9.2.1 Release (`2026-10-07`)", [https://pypi.org/project/tenacity/](https://pypi.org/project/tenacity/)
1. PyPI `pydantic`, "Pydantic v2 Schema Validation", [https://pypi.org/project/pydantic/](https://pypi.org/project/pydantic/)
1. IETF RFC 9110 & RFC 9457, "HTTP Semantics & Problem Details for HTTP APIs", [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)
1. Model Context Protocol, "MCP Specification (`2025-11-25`)", [https://modelcontextprotocol.io/specification/2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)

---

*Originally published on the EveryInfra blog: [Walmart & Amazon Product and Reviews API Guide (2026 Live Tests)](https://everyinfra.com/en/blog/walmart-amazon-product-reviews-api-guide). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

**Compare live schemas & USD rates:** [Open Amazon](https://everyinfra.com/walmart-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3&utm_content=bottom) · [Prepaid USD Access ($0/mo)](https://everyinfra.com/en/prepaid?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3&utm_content=bottom)

---

### Deploy with EveryInfra (`176` Platforms / `1,820` Capabilities + `17` AI Search Tools)

- **Canonical Original:** [Walmart & Amazon Product and Reviews API Guide (2026 Live Tests)](https://everyinfra.com/en/blog/walmart-amazon-product-reviews-api-guide?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)
- **Billing & Safeguards:** `$0/mo` Pay-As-You-Go in USD; **Failed synchronous calls are not charged**; Year-End Holiday Top-Up Bonus (`Dec 25, 2026 – Jan 3, 2027`, `+5pp` on every tier): `$100+$15` · `$500+$100` · `$1,000+$250` · `$3,000+$900` · `$5,000+$1,750`
- **Links:** [Generate Bearer Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) | [API Documentation (`/en/docs`)](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)
