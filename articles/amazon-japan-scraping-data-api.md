---
title: "Amazon Japan Data API: Async 202 Queue & Live Test"
slug: amazon-japan-scraping-data-api
canonical_url: https://everyinfra.com/en/blog/amazon-japan-scraping-data-api
hashnode_url: https://everyinfra.hashnode.dev/amazon-japan-scraping-data-api
synced_at: 2026-12-27T02:18:04+08:00
---

> **Verified Platform Baseline (`2026-12-26` · `176` Platforms / `1,820` Capabilities [`Data APIs 156/1,751 · SEO / GEO 20/69`] · `17` AI Search Tools):**  
> `$0/mo` flat USD Pay-As-You-Go · **Failed synchronous calls are not charged** · Year-End Top-Up Bonus (`+5pp`, Dec 25, 2026 – Jan 3, 2027): `$100 + $15` · `$500 + $100` · `$1,000 + $250` · `$3,000 + $900` · `$5,000 + $1,750` (non-expiring principal + bonus).  
> Quick Start: [**Open Console (`/app`)**](https://everyinfra.com/app?ref=c1-hashnode-b-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) · [**API Docs (`/en/docs`)**](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) · [**USD Pricing (`/en/pricing`)**](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)

> **Skip boilerplate:** EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription. Test live endpoints and inspect JSON schemas in the [Amazon API Explorer](https://everyinfra.com/en/amazon-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3&utm_content=top).

> **Key finding:** Live amazon.co.jp search and reviews telemetry comparing Creators API 10-sale gates, HTTP 202 async queues, and runnable Python workers.

For Japan e-commerce analytics and cross-border product sourcing pipelines, cramming `amazon.co.jp` keyword searches, item profiles, and buyer reviews inside a synchronous `30`-second HTTP call almost guarantees socket read timeouts and duplicate billing during peak crawl windows. On the official integration side, Amazon deprecated legacy PA-API 5.0 in 2026 (clients hitting old endpoints now receive `HTTP 403 AccessDeniedException`) and moved affiliates to Creators API, which demands at least `10` qualifying shipped orders within `30` days per marketplace and omits full review text. Meanwhile, running self-hosted headless browsers forces engineering teams to keep Chromium render containers and Japanese residential proxy rotation alive around the clock. During dual live benchmarks on `2026-12-19` at `22:39` and `23:11 SGT` against the [EveryInfra Amazon Data API](https://everyinfra.com/en/amazon-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) targeting `domain="amazon.co.jp"`, switching [`amazon/search`](https://everyinfra.com/en/amazon-api/search?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) to `mode="async"` returned `HTTP 202 Accepted` with a `job_id` in **`3.526s`** and **`2.965s`** (`$0.002236` per call, or `$2.24 / 1K`), resolved cleanly to `succeeded` with `10` structured Japanese catalog items (`B0HC61B6NJ` and `B0FCSRFQBJ`), and paired cleanly with zero-fee polling via `GET /api/v1/jobs/{job_id}` (`0.11-0.21s`) plus synchronous [`amazon/reviews`](https://everyinfra.com/en/amazon-api/reviews?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) returning `8` Japanese reviews (`9.82s` and `13.311s`, `$0.001389`). Decoupling collection from open HTTP connections keeps worker threads free from timeout cascades.

![Amazon Japan HTTP 202 async queue state machine flowchart: on the left, client sends amazon/search with Idempotency-Key and mode=async to POST /api/v1/social; upper branch A shows the 422 missing_param entry guard (0.238s, runnable example template, $0.0000 charged); lower branch B shows the HTTP 202 queue receipt (2.97s to 3.53s returning job_id and poll_url, freeing the worker thread); on the right, zero-fee GET /api/v1/jobs/{job_id} polls in 0.11s to 0.21s until status reaches succeeded (10 Amazon Japan items) or safely retries under the same idempotency key.](https://everyinfra.com/articles/amazon-japan-scraping-data-api/fig-03-amz-202-async-state-machine.en.light.svg)

*Async HTTP 202 state-machine decoupling: separating 20-60s Japan storefront rendering from client request lifecycles stops read-timeout replay loops.*

## How Synchronous Long Polling Breaks: Why a 30-Second Timeout Doubles Spend

Engineering teams starting out on external scraping workflows often fire plain synchronous `POST` calls through `requests` or `httpx` with a default `25`- or `30`-second client timeout. Testing a handful of US ASINs sequentially on a laptop hides the problem completely, but scaling up to thousands of `amazon.co.jp` queries and multi-page review sweeps per hour exposes three structural failure modes at once.

The first failure mode is **false client timeouts triggering un-idempotent replay spend**. Cross-region fetches against Amazon Japan category pages and paginated search queries routinely take `30-65` seconds to finish rendering; earlier synchronous telemetry probes recorded a `25.055`-second client read abort while the request was still in flight. Once your HTTP client snaps the socket at `25` seconds, the upstream fetch finishes anyway, while naive retry wrappers such as `urllib3 Retry` or `tenacity` immediately dispatch a second and third identical request without waiting. Without `Idempotency-Key` enforcement, a single read abort turns a `$0.002236` search job into `$0.0067` or more, and blocks every thread in the worker pool on stalled sockets until the queue piles up.

A deeper pitfall hides inside Amazon Japan's regional storefront markup and variant layout. Search result pages on `amazon.co.jp` interleave first-party listings, Marketplace sellers, and sponsored slots alongside dynamically loaded Amazon Points cashback badges, Subscribe & Save discounts, and collapsed color or wattage variants. Headless browsers burn ten or more seconds just waiting for the base DOM plus XHR price blocks to settle; during traffic spikes or anti-bot throttling, browser containers stall indefinitely on `networkidle` and exhaust connection pools within minutes.

The second failure mode is **treating official APIs as drop-in replacements for public competitor crawling**. On `2026-12-19`, we verified the [Amazon PA-API 5 Deprecation Notice](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation) and [Creators API Onboarding Requirements](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction): Amazon retired PA-API 5.0 and migrated associates to **Creators API** (`creatorsapi.amazon/catalog/v1/...`, authenticated via `OAuth 2.0` Bearer tokens valid for `3,600` seconds). Requests still aimed at `webservices.amazon.com/paapi5/...` now receive `HTTP 403 AccessDenied`. Crucially, **Creators API credentials are isolated per marketplace**: qualifying on US `amazon.com` does not unlock Far East `3.3` credentials for `www.amazon.co.jp`. You must hold an approved Amazon Japan associate account with at least **`10` qualifying shipped orders over the trailing `30` days**, and `30` consecutive days without qualifying sales revokes access until new orders ship. Similarly, [Selling Partner API (SP-API)](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api) is strictly scoped to brand owners and sellers managing their own catalog, orders, and inventory rather than cross-store public price research.

When operations span multiple countries (for example, aligning Japan electronics accessories with US and EU pricing), the [Creators API Registration Rules](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/onboarding/register-for-creators-api) specify that only the primary associate account holder can provision apps in Associates Central, capped at two apps per marketplace and two credentials per app, with the `Credential Secret` shown only once at creation. PA-API 5.0 deprecation in `2026` also enforced migrating `Offers` objects to `OffersV2` and converting payload keys from `PascalCase` to `lowerCamelCase` (per the [Creators API Migration Guide](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/migrating-to-creatorsapi-from-paapi)), breaking legacy signing wrappers overnight.

The third failure mode is **passing bare `asin` strings where full `url` parameters are required**. EveryInfra's live [Amazon Catalog Metadata](https://api.everyinfra.com/api/v1/social/catalog?platform=amazon) exposes **`17` endpoints** (including `search`, `profile`, `reviews`, `bestsellers`, `sellers`, `product_offers`, and `product_stock`), yet input contracts differ across actions: `amazon/search` requires `keyword` (plus optional `domain`, `page_token`, `fast`, `lang`), whereas `amazon/reviews` and [`amazon/profile`](https://everyinfra.com/en/amazon-api/profile?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) require a complete product `url` such as `https://www.amazon.co.jp/dp/B0HC61B6NJ` rather than an orphan `asin`. Retrying `4xx` parameter errors blindly wastes queue cycles without producing data.

Teams also run into subtle UTF-8 encoding and region-fallback issues on Japanese queries. Retail searches on Amazon Japan combine full-width katakana, kanji, and half-width alphanumeric tokens (such as USB-C chargers or PSE power banks). If a client forgets strict UTF-8 encoding or omits `domain="amazon.co.jp"`, requests silently fall back to US `amazon.com` and bill for mismatched English catalog items. Synchronous responses also emit an `async_hint` flag advising workers to pass `"mode": "async"` on slow pages, turning guesswork timeouts into deterministic polling.

| Collection Path (Verified `2026-12-19`) | Access Gate & Auth Model | JP Search / Profile Per-1K Rate | Buyer Review Body Support | Rate Limits & Slow-Page Isolation | Caching & Infrastructure Overhead |
| --- | --- | --- | --- | --- | --- |
| **[EveryInfra `amazon/*`](https://everyinfra.com/en/amazon-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3)** (`17` endpoints) | Single Bearer API key, **`$10` min top-up (never expires)**, zero sales quota | `search` **`$2.24 / 1K`** (`10` items); `profile` **`$1.39 / 1K`** | **Native `amazon/reviews`** (`$1.39 / 1K` calls, up to `20` JP reviews/call) | Up to `5,000 RPM`; native `mode="async"` + `HTTP 202` queue & zero-fee poll | Zero residential proxies or Chromium; flat `13-15` field JSON output |
| **[Amazon Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates)** (replaces PA-API 5) | Approved JP associate + **>= `10` qualifying sales in `30` days** | `$0` per call; strictly tied to affiliate link conversion | **No customer review text endpoint**; catalog metadata & `OffersV2` only | Initial **`1 TPS / 8,640 TPD`** for first `30` days; scales dynamically with shipped revenue | `24`-hour max cache on non-ASIN payloads; local image storage prohibited |
| **[Amazon SP-API Catalog Items](https://developer-docs.amazon.com/sp-api/docs/catalog-items-api-v2022-04-01-reference)** | Registered JP Professional Seller or seller-authorized OAuth app | Free seller quota scoped to own catalog maintenance | **No cross-competitor review crawl API** | Per-operation token buckets ([Usage Plans](https://developer-docs.amazon.com/sp-api/docs/usage-plans-and-rate-limits)) | Restricted against scraping unrelated marketplace catalogs |
| **Self-hosted [Playwright `v1.66.1`](https://github.com/microsoft/playwright/releases) + Proxies (Est.)** | MIT OSS license; requires self-managed JP residential proxy pool | Compute + proxy bandwidth est. **`$4.90-$6.80 / 1K`** (varies with challenge rate) | Custom DOM selectors & anti-bot modal handling required | RAM/CPU bound per container; high concurrency triggers IP bans | Manual selector fixes after UI changes or browser releases (`v1.66.1` on `2026-12-18`) |

![Grouped bar chart comparing per-1,000 request spend in USD across Amazon Japan data collection methods: across keyword search (10 items), product profile, buyer reviews (20 items), and a 1,000-SKU combined flow, EveryInfra amazon/* measures $2.24, $1.39, $1.39, and $5.01, whereas estimated self-hosted Playwright plus Japanese residential proxies and compute reaches $6.80, $4.90, $5.40, and $17.10 excluding engineering maintenance hours.](https://everyinfra.com/articles/amazon-japan-scraping-data-api/fig-01-amz-jp-cost-per-1k.en.light.svg)

*Per-1,000 call cost comparison: EveryInfra transparent USD pay-per-use vs. estimated self-hosted headless Playwright with Japanese residential proxies (Creators API omitted from review bars due to the 10-sale gate and absent review endpoint).*

## Benchmarking `mode="async"` `202` Queues and `$0` `422` Guardrails

To keep slow page loads outside application request threads, we ran two live verification rounds on `2026-12-19` at `22:39` and `23:11-23:14 SGT` against `https://api.everyinfra.com/api/v1/social` targeting `amazon.co.jp`, cross-checking every state transition and ledger entry against the [Public OpenAPI Spec](https://api.everyinfra.com/openapi.json) and IETF [`Idempotency-Key` draft `09`](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) (updated `2026-11-21`).

![Production gateway receipt board captured 2026-12-19 22:38-23:14 SGT on Amazon Japan: four live JSON receipts showing async amazon/search returning HTTP 202 with job_id in 2.965s and 3.526s ($0.002236); zero-fee GET /api/v1/jobs/{job_id} resolving to succeeded with 10 Japanese catalog items (B0FCSRFQBJ and B0HC61B6NJ); synchronous amazon/reviews returning 8 Japanese verified reviews including posted_at 2026-12-14 ($0.001389); and an intentional missing-param call stopped at 422 in 0.238s with $0.000000 charged.](https://everyinfra.com/articles/amazon-japan-scraping-data-api/img-01-amazon-jp-async-receipt.webp)

*2026-12-19 Amazon Japan four-panel receipt: sub-3.6s HTTP 202 async queueing, zero-fee job polling, and 422 schema guardrails lock down spend.* [EveryInfra Amazon Japan Live Telemetry Receipts](https://everyinfra.com/amazon-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3)

In the first synchronous control probe, we intentionally passed a bad payload to [`amazon/reviews`](https://everyinfra.com/en/amazon-api/reviews?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) without `url`. Following [RFC 9110 HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110), the gateway rejected the malformed call in **`0.238s`** with `HTTP 422 missing_param` (`req_c3b31b9d337a485a`), returning the exact fix `"Add the required url (asin is not a parameter here); Nothing was charged"` alongside a runnable `"example"` JSON payload. Next, we supplied the real Amazon Japan URL `https://www.amazon.co.jp/dp/B0HC61B6NJ` with `domain="amazon.co.jp"`: round one (`22:39 SGT`) completed in **`9.82s`** and round two (`23:12 SGT`, `req_f3142cdbc7cc4762`) completed in **`13.311s`**, returning **`8` Japanese reviews** (led by `R3ADT18725EMVI` posted `2026-12-14`, structured across `13` keys including `title`, `text`, `rating`, `helpful_count`, `is_verified_purchase`, and `country: "Japan"`) with `billing.charged_usd` billed at **`$0.001389`**.

> Note: Effective `2026-11-30`, EveryInfra list endpoints switched to fixed per-page/per-unit pricing (for example, `amazon/search` at `$0.002236` per `10`-item unit and `amazon/reviews` at `$0.001389` per `20`-review unit). All USD figures here reflect live production charges measured on `2026-12-19`.

In the second round, we submitted `amazon/search` with `domain="amazon.co.jp"` and `"mode": "async"`:

1. **Queue enqueue (`HTTP 202 Accepted`)**: Round one (`22:40 SGT`) returned `202` in **`3.526s`**; round two (`23:11 SGT`, `req_dc316d18378f48c4`, Japanese USB-C charger keyword query) returned `status: "running"`, `job_id: "job_960448f1d6b6768312aa630c5aa5d33d"`, and `poll_url` in **`2.965s`**. Instead of tying up a socket for `30-55s`, your worker releases in under `3.6s`.
1. **Zero-fee status polling (`GET /api/v1/jobs/{job_id}`)**: Across roughly `45` seconds of follow-up checks, each `GET /api/v1/jobs/{job_id}` call finished in **`0.109s` to `0.218s`** (median **`0.158s`**) at **`$0.000000` charge**.
1. **Terminal completion (`succeeded`)**: Both async jobs transitioned cleanly to `status: "succeeded"`, delivering **`10` structured Amazon Japan items** each (`asin: B0HC61B6NJ` in round one and `asin: B0FCSRFQBJ` in round two, containing `15` normalized fields spanning `title`, `brand`, `rating`, `rating_count`, `in_stock`, `category`, `bestseller_ranks`, and high-res image URLs).

![Horizontal bar chart comparing measured latencies in seconds across Amazon.co.jp API calls: zero-fee status polling GET /jobs/{id} averages 0.158s ($0); the 422 missing-parameter guard fires in 0.238s ($0); async 202 amazon/search enqueue returns a job_id in 2.965s and 3.526s ($0.002236); synchronous amazon/reviews takes 9.82s and 13.311s ($0.001389).](https://everyinfra.com/articles/amazon-japan-scraping-data-api/fig-02-amz-jp-latency-and-guards.en.light.svg)

*Latency tier breakdown: keeping caller-facing enqueue latency under 3.6s while isolating slow storefront rendering inside background async jobs.*

Inspecting both JSON payloads reveals two schema details tailored specifically for Japan retail analytics. First, `amazon/search` already surfaces **`bestseller_ranks`**, **`in_stock`**, and **`rating_count`** inside the `$0.002236` search unit: sourcing filters can discard out-of-stock or unranked items immediately without paying for a second `profile` request. Second, `amazon/reviews` returns **`is_verified_purchase`**, **`helpful_count`**, and **`country`** for every item: because Amazon Japan pages frequently append international reviews from US or European marketplaces at the bottom, filtering strictly on `country == "Japan"` and `is_verified_purchase == true` cleans Japanese sentiment corpora before they ever touch your downstream model.

| Live Probe Call (`2026-12-19 SGT`) | HTTP Status | Measured Latency | Payload & Record Count | `billing.charged_usd` | Production Engineering Value |
| --- | --- | --- | --- | --- | --- |
| `amazon/reviews` (missing `url`) | **`422`** | **`0.238s`** | `missing_param` + runnable `example` | **`$0.000000`** | Stops schema typos sub-second at zero cost |
| `GET /api/v1/jobs/{job_id}` (poll) | **`200`** | **`0.109-0.218s`** | `running` or full `results` array | **`$0.000000`** | Enables safe exponential backoff without spend |
| `amazon/search` (`amazon.co.jp`, `async`) | **`202`** | **`2.965s` / `3.526s`** | `job_id` -> `succeeded` (`10` JP items) | **`$0.002236`** | Detaches caller in `<3.6s`, immune to `30s` timeouts |
| `amazon/reviews` (`B0HC61B6NJ` sync) | **`200`** | **`9.82s` / `13.311s`** | `8` JP reviews (`13` fields each) | **`$0.001389`** | Pre-parsed verified-purchase & country fields |

## Production Async Worker With `Idempotency-Key` and Exponential Backoff

Putting `amazon/search` and `amazon/reviews` into production requires three guardrails: first, attach a deterministic **`Idempotency-Key`** (such as a truncated SHA-256 hash of `amazon:search:amazon.co.jp:<keyword>:<page_token>:<batch_hour>`) to every `mode="async"` submission so worker restarts never double-bill; second, separate retryable errors (`503`, `429`) from non-retryable client mistakes (`400`, `422`), never looping on `422 missing_param` (see the [422 missing_param troubleshooting guide](https://everyinfra.com/en/blog/missing-param-422-error?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3)); and third, pair `next_page_token` with price-delta filtering (detailed in [Amazon price tracking for comparable offers](https://everyinfra.com/en/blog/amazon-price-tracking-comparable-offers?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) and [proxy traffic cost analysis on Amazon pages](https://everyinfra.com/en/blog/proxy-traffic-cost-amazon-product-pages?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3)).

Never generate a random `uuid4()` inside your retry helper for the `Idempotency-Key` header: if the first submission suffers a socket read blip, the second attempt would carry a fresh key and bypass deduplication entirely. Derive the hash once from business attributes (batch tag, domain, normalized query, cursor) before entering the retry loop so every replay sends the exact same key. Likewise, when `poll_job_until_done` reports `status == "failed"` during temporary upstream storefront throttling, record a scheduled `not_before` timestamp on the job row instead of hammering the worker pool immediately.

Both Python modules below rely purely on the standard library plus [`httpx v0.29.0`](https://github.com/encode/httpx/releases) (`2026-11-26`) and [`concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html), with all JSON keys matched against live receipts:

```text
import hashlib
import json
import os
import time
import urllib.error
import urllib.request

GATEWAY = "https://api.everyinfra.com"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def make_idempotency_key(platform: str, action: str, params: dict, batch_tag: str) -> str:
    raw = json.dumps({"p": platform, "a": action, "params": params, "tag": batch_tag}, sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:32]


def submit_async_social(platform: str, action: str, params: dict, batch_tag: str) -> dict:
    """Submit a non-blocking mode=async job with Idempotency-Key protection."""
    idem_key = make_idempotency_key(platform, action, params, batch_tag)
    payload = {"platform": platform, "action": action, "params": params, "mode": "async"}
    req = urllib.request.Request(
        f"{GATEWAY}/api/v1/social",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "Idempotency-Key": idem_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return {"http_status": resp.status, "body": json.loads(resp.read().decode("utf-8"))}
    except urllib.error.HTTPError as exc:
        err = json.loads(exc.read().decode("utf-8")).get("error", {})
        # 400 / 422 / 403 cost $0 and must fail fast instead of retrying blindly
        return {"http_status": exc.code, "error": err, "retryable": bool(err.get("retryable"))}


def poll_job_until_done(job_id: str, max_wait_s: float = 90.0) -> dict:
    """Free GET /api/v1/jobs/{job_id} poller with capped exponential backoff."""
    deadline = time.monotonic() + max_wait_s
    delay = 2.0
    while time.monotonic() < deadline:
        req = urllib.request.Request(
            f"{GATEWAY}/api/v1/jobs/{job_id}",
            headers={"Authorization": f"Bearer {API_KEY}"},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        status = data.get("status")
        if status in ("succeeded", "failed", "expired"):
            return data
        time.sleep(delay)
        delay = min(delay * 1.35, 6.0)
    return {"status": "poll_timeout", "job_id": job_id}
```

Once `amazon/search` returns candidate `asin` and `url` fields, fan out `amazon/reviews` or `amazon/profile` only for SKUs meeting your threshold: skipping items where `rating_count == 0` or unchanged since the last snapshot slashes total batch cost by more than half. The runner below connects async Japanese catalog searches with filtered review ingestion:

```text
import concurrent.futures
import httpx

def fetch_jp_catalog_and_reviews(keywords: list[str], batch_tag: str, workers: int = 4) -> list[dict]:
    submitted = []
    for kw in keywords:
        res = submit_async_social(
            "amazon",
            "search",
            {"keyword": kw, "domain": "amazon.co.jp"},
            batch_tag=batch_tag,
        )
        if res["http_status"] == 202 and res["body"].get("job_id"):
            submitted.append((kw, res["body"]["job_id"]))

    products = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for kw, job in zip([k for k, _ in submitted], pool.map(poll_job_until_done, [j for _, j in submitted])):
            if job.get("status") == "succeeded":
                for item in job.get("results") or []:
                    if item.get("url") and (item.get("rating_count") or 0) >= 10:
                        products.append({"keyword": kw, "item": item})

    # Fetch Japanese buyer reviews concurrently for filtered products only
    def _pull_reviews(entry: dict) -> dict:
        with httpx.Client(timeout=45.0) as client:
            r = client.post(
                f"{GATEWAY}/api/v1/social",
                headers={"Authorization": f"Bearer {API_KEY}"},
                json={
                    "platform": "amazon",
                    "action": "reviews",
                    "params": {"url": entry["item"]["url"], "domain": "amazon.co.jp"},
                },
            )
            body = r.json()
            return {"asin": entry["item"].get("asin"), "status": r.status_code, "reviews": body.get("results", [])}

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(_pull_reviews, products[:20]))
```

## 1,000-SKU Monthly TCO Math and Production Tuning Matrix

Before scaling to thousands of Amazon Japan SKUs, finance and engineering teams need transparent monthly total cost of ownership (TCO) arithmetic plus exact worker parameters. Below is a concrete comparison for monitoring **`1,000` Amazon Japan SKUs monthly (`100` discovery keyword searches + `1,000` profile refreshes + `500` changed SKUs pulling up to `20` Japanese reviews)**. Self-hosted figures are marked **`Est.`** with explicit assumptions; all external provider terms remain subject to their official pages:

1. **EveryInfra Pay-Per-Use USD Math**:

- `100` `amazon/search` calls (`$0.002236 / call`, `10` items/page) = **`$0.22`**;
- `1,000` `amazon/profile` calls (`$0.001389 / call`) = **`$1.39`**;
- `500` `amazon/reviews` calls (`$0.001389 / call`, `20` reviews/page) = **`$0.69`**;
- Total monthly data spend = **`$2.30`** (with zero-fee `GET /api/v1/jobs/{job_id}` polling `$0` and validation guardrails `$0`; minimum account top-up is `$10` with non-expiring USD balance, [public `stats.json`](https://api.everyinfra.com/api/v1/stats.json) exposes live catalog rates, base per-call USD prices stay uniform platform-wide, and single-transaction top-ups add instant non-expiring bonus balance from `$100` `+$15` up to `$5,000` `+$1,750` (`+5pp` Holiday bonus Dec 25, 2026 – Jan 3, 2027)).

1. **Self-Hosted Playwright + Japanese Residential Proxies (`Est.`)**:

- Japanese residential proxy bandwidth (`Est.`: `~1.8 MB` per search page and `~1.2 MB` per profile/review load across `1,600` hits = `~2.1 GB`, plus `15%` challenge retries = `~2.4 GB` x `$3.50/GB` standard rate) = **`$8.40`**;
- Cloud VM hosting headless Chromium (`Est.`: `2 vCPU / 4 GB` node amortized at `$24.00/mo`, before engineer hours spent fixing selectors) -> raw infrastructure alone hits **`$32.40 / mo`**, over **`14x`** higher than stateless API calls.

The matrix below translates those verified boundaries into production defaults you can paste straight into service configs; review full status codes and limits in the [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3) and [Amazon Data API overview](https://everyinfra.com/en/amazon-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3):

| Tuning Parameter | `amazon/search` (Discovery) | `amazon/reviews` (JP Buyer Text) | `amazon/profile` / `product_offers` | Engineering Rationale & Guardrail |
| --- | --- | --- | --- | --- |
| **Execution mode** | Enforce **`"async"`** | `"async"` above `10` workers | Sync for singletons; `"async"` in batch | Keeps slow `amazon.co.jp` loads clear of `25-30s` timeouts |
| **Client timeout** | Submit `15s`; poll `10s` | Sync **`45-60s`**; async submit `15s` | Sync `35s`; async submit `15s` | Gives real render tasks headroom and kills false retries |
| **Polling cadence** | `2.0s` x `1.35` cap `6.0s`, `90s` max | `2.0s` cap `5.0s`, `90s` max | `1.5s` cap `5.0s`, `60s` max | Job status checks are `$0`; backoff smooths gateway load |
| **Required keys & site** | `keyword` + `domain="amazon.co.jp"` | Full product `url` + `domain="amazon.co.jp"` | Full product `url` | Never pass raw `asin` to `reviews` (triggers `422 missing_param`) |
| **Dedupe & cost guard** | Deterministic `Idempotency-Key` | Trigger only on `rating_count` delta | Fetch only when price or stock flips | Stops replay billing and skips dormant zero-change SKUs |

### When Official Creators API or SP-API Still Belongs in Your Stack

Good architecture starts by naming where an external gateway is the wrong fit. If you operate your own Amazon Japan brand storefront and mainly need order fulfillment, FBA inventory, or ad campaign automation, wire official SP-API (Seller Central OAuth) and Amazon Ads API directly for native account authority. Likewise, if your Japanese content site comfortably clears `10` qualifying affiliate sales every `30` days and only renders product images, titles, and tracked affiliate buttons without competitor review corpora or deep category pagination, Creators API's free tier (starting at `8,640` requests/day) makes complete sense. Stateless pay-per-use USD queues shine specifically when you lack prior affiliate volume, need verified Japanese review text at scale, or want zero residential proxy upkeep.

Subject to the official websites: Amazon Creators API and SP-API sales gates, rate quotas, and terms remain governed by Amazon's live developer documentation, and OSS browser update cycles follow their respective GitHub releases.

Verification note: Amazon Creators API and SP-API rules in this guide were verified against Amazon official developer documentation on `2026-12-19`, while EveryInfra `amazon.co.jp` async `202` enqueue latency, job polling times, and USD billing receipts were captured live at `2026-12-19 22:38-23:14 SGT`, reviewed by human editors with AI-assisted formatting.

## References

1. Amazon Associates Central, "PA-API 5 Deprecation Notice (`HTTP 403 AccessDeniedException`)", `2026`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation)
1. Amazon Associates Central, "Welcome to Creators API (10 Qualifying Sales Prerequisite)", `2026`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction)
1. Amazon Associates Central, "Creators API Rates (`1 TPS / 8,640 TPD` & Revenue Scaling)", `2026`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates)
1. Amazon Associates Central, "Migrating to Creators API from Product Advertising API", `2026`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/migrating-to-creatorsapi-from-paapi](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/migrating-to-creatorsapi-from-paapi)
1. Amazon Associates Central, "Register for Creators API (Primary Account Restriction)", `2026`, [https://affiliate-program.amazon.com/creatorsapi/docs/en-us/onboarding/register-for-creators-api](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/onboarding/register-for-creators-api)
1. Amazon Developer Docs, "What is the Selling Partner API (SP-API)", `2026`, [https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api](https://developer-docs.amazon.com/sp-api/docs/what-is-the-selling-partner-api)
1. Amazon Developer Docs, "SP-API Usage Plans and Rate Limits", `2026`, [https://developer-docs.amazon.com/sp-api/docs/usage-plans-and-rate-limits](https://developer-docs.amazon.com/sp-api/docs/usage-plans-and-rate-limits)
1. Amazon Developer Docs, "Catalog Items API v2022-04-01 Reference", `2026`, [https://developer-docs.amazon.com/sp-api/docs/catalog-items-api-v2022-04-01-reference](https://developer-docs.amazon.com/sp-api/docs/catalog-items-api-v2022-04-01-reference)
1. IETF HTTPAPI Working Group, "The `Idempotency-Key` HTTP Header Field (`draft-ietf-httpapi-idempotency-key-header-09`)", `2026-11-21`, [https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)
1. IETF, "RFC 9110: HTTP Semantics (`202 Accepted`, `422`, `503`)", `2022`, [https://datatracker.ietf.org/doc/html/rfc9110](https://datatracker.ietf.org/doc/html/rfc9110)
1. EveryInfra, "Amazon Live Capability Catalog (`17` Endpoints & Pricing)", `2026-12-19`, [https://api.everyinfra.com/api/v1/social/catalog?platform=amazon](https://api.everyinfra.com/api/v1/social/catalog?platform=amazon)
1. EveryInfra, "Public OpenAPI Specification (`mode=async` & Jobs Schema)", `2026-12-19`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. EveryInfra, "Platform Stats & Top-Up Bonus Policy (`GET /api/v1/stats.json`)", `2026-12-19`, [https://api.everyinfra.com/api/v1/stats.json](https://api.everyinfra.com/api/v1/stats.json)
1. Microsoft Playwright, "Releases (`v1.66.1`)", `2026-12-18`, [https://github.com/microsoft/playwright/releases](https://github.com/microsoft/playwright/releases)
1. Encode HTTPX, "Releases (`v0.29.0`)", `2026-11-26`, [https://github.com/encode/httpx/releases](https://github.com/encode/httpx/releases)
1. Python Software Foundation, "`concurrent.futures` — Launching parallel tasks", `2026`, [https://docs.python.org/3/library/concurrent.futures.html](https://docs.python.org/3/library/concurrent.futures.html)

---

*Originally published on the EveryInfra blog: [Amazon Japan Data API: Async 202 Queue & Live Test](https://everyinfra.com/en/blog/amazon-japan-scraping-data-api). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

Prepaid pay-per-call USD access ($0/mo): [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b3&utm_content=bottom).

---

### Deploy with EveryInfra (`176` Platforms / `1,820` Capabilities + `17` AI Search Tools)

- **Canonical Original:** [Amazon Japan Data API: Async 202 Queue & Live Test](https://everyinfra.com/en/blog/amazon-japan-scraping-data-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
- **Billing & Safeguards:** `$0/mo` Pay-As-You-Go in USD; **Failed synchronous calls are not charged**; Year-End Holiday Top-Up Bonus (`Dec 25, 2026 – Jan 3, 2027`, `+5pp` on every tier): `$100+$15` · `$500+$100` · `$1,000+$250` · `$3,000+$900` · `$5,000+$1,750`
- **Links:** [Generate Bearer Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [API Documentation (`/en/docs`)](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
