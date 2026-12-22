---
title: "SerpAPI Alternative: eBay Search 503 & AI Overview 400 Failover Benchmark (2026)"
slug: serpapi-ebay-503-ai-overview-400-failover-api
canonical_url: https://everyinfra.com/en/blog/serpapi-ebay-503-ai-overview-400-failover-api
hashnode_url: https://everyinfra.hashnode.dev/serpapi-ebay-503-ai-overview-400-failover-api
synced_at: 2026-12-23T01:24:16+08:00
---

> **Verified Live Benchmark & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,269` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [SerpAPI Alternative: eBay Search 503 & AI Overview 400 Failover Benchmark (2026)](https://everyinfra.com/en/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
> - **中文完整版:** [everyinfra.com/blog/serpapi-ebay-503-ai-overview-400-failover-api](https://everyinfra.com/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
> - **Edición en Español:** [everyinfra.com/es/blog/serpapi-ebay-503-ai-overview-400-failover-api](https://everyinfra.com/es/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
> - **日本語完全版:** [everyinfra.com/ja/blog/serpapi-ebay-503-ai-overview-400-failover-api](https://everyinfra.com/ja/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
> - **Free Zero-Login Utility:** [SerpApi-to-EveryInfra Drop-In Migrator](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-hashnode-a-b3) · [Generate PAYG API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) · [Search & SEO Hub (`94` Capabilities)](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)

```text
{
  "verified_at_sgt": "2026-12-21T18:20:04+08:00",
  "primary_incidents": {
    "serpapi_ebay_503": {
      "issue": "https://github.com/serpapi/public-roadmap/issues/4880",
      "incident_started_utc": "2026-12-21T01:17:00Z",
      "status_update_utc": "2026-12-21T04:49:00Z",
      "affected_engine": "ebay.com Search API",
      "http_status": 503,
      "observed_timeout_s": 90,
      "error_body": "We couldn't get valid results for this search",
      "five_hour_success_rate": "1.328%",
      "healthy_sibling_domains": {
        "ebay.co.uk": "1.51s",
        "ebay.de": "2.67s"
      }
    },
    "serpapi_ai_overview_400": {
      "issue": "https://github.com/serpapi/public-roadmap/issues/4863",
      "opened_date": "2026-12-19",
      "status_date": "2026-12-21",
      "affected_engine": "Google AI Overview API (related question page_token)",
      "http_status": 400,
      "error_body": "Google hasn't returned any results for this query."
    }
  },
  "everyinfra_live_receipts": {
    "ebay_search_200": {
      "request_id": "req_aaed7f34bdcb448d",
      "endpoint": "POST /api/v1/social/ebay/search",
      "status": 200,
      "latency_ms": 14478.3,
      "count": 20,
      "charged_usd": 0.001389,
      "per_1k_usd": 1.389
    },
    "ebay_sold_200": {
      "request_id": "req_8d19e4f95f364735",
      "endpoint": "POST /api/v1/social/ebay/sold",
      "status": 200,
      "latency_ms": 4475.0,
      "count": 20,
      "charged_usd": 0.001389,
      "per_1k_usd": 1.389
    },
    "ebay_missing_param_422": {
      "request_id": "req_5a2535d326c84cfa",
      "endpoint": "POST /api/v1/social/ebay/search",
      "status": 422,
      "latency_ms": 173.8,
      "code": "missing_param",
      "retryable": false,
      "charged_usd": 0.0
    },
    "google_ai_overview_async_submit": {
      "request_id": "req_299e072a15ab4792",
      "job_id": "job_fc56883e459519511ae0b20c155bf04b",
      "endpoint": "POST /api/v1/social/google_ai_overview/answer",
      "mode": "async",
      "first_minute_status": "submitting",
      "charged_usd": 0.00125,
      "per_1k_usd": 1.25
    }
  }
}
```

Two active production failures documented on December 21, 2026 show why single-provider SERP pipelines break simultaneously across e-commerce pricing and Google AI Overview monitoring. First, SerpAPI status notices and `serpapi/public-roadmap#4880` confirm that starting `01:17 UTC` (`09:17 SGT`), the `ebay.com` Search API degraded into `HTTP 503` responses after roughly `90s` with `"We couldn't get valid results for this search"` and a **`1.328%`** 5-hour average success rate, even while `ebay.co.uk` (`1.51s`) and `ebay.de` (`2.67s`) stayed healthy. Second, `serpapi/public-roadmap#4863` (opened `2026-12-19`, still active `2026-12-21`) confirms that passing a related question `page_token` to Google AI Overview API returns `HTTP 400` from Google (`"Google hasn't returned any results for this query."`). To test deterministic failover routing, we benchmarked the EveryInfra [eBay API](https://everyinfra.com/en/ebay-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) and async AI Overview queue on `2026-12-21` at `18:20` Singapore time; complete parameters and USD schedules are published in the [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) and on the [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) page.

> **Verified Dec 21, 2026 Primary Findings & Live Receipts**
>
> - **SerpAPI Incident Telemetry**: On Dec 21 (`01:17 UTC` start, `04:49 UTC` update), `ebay.com` Search dropped to **`1.328%`** 5-hour success with **`~90s`** failing holds (`#4880`), while Google AI Overview related-question `page_token` lookups returned `HTTP 400` (`#4863`).
> - **EveryInfra eBay Synchronous Receipts**: [eBay Search](https://everyinfra.com/en/ebay-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) (`req_aaed7f34bdcb448d`) returned `20` items in `14,478.3 ms` for **`$0.001389`** (**`$1.39/1K`**); [eBay Sold](https://everyinfra.com/en/ebay-api/sold?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) (`req_8d19e4f95f364735`) returned `20` completed comps in `4,475.0 ms` for **`$0.001389`** (`$1.39/1K`); missing-parameter validation (`req_5a2535d326c84cfa`) rejected in **`173.8 ms`** with `HTTP 422 missing_param` at `$0`.
> - **Cost Spread & Async Queue Caveat**: SerpAPI self-serve plans span **`$9.17-$15.00 / 1K`** (Developer `$75`/5K, Production `$150`/15K, Big Data `$275`/30K) with monthly quota resets, versus **`$0.96-$1.39 / 1K`** (`$0.000958-$0.001389` per call) across all 5 EveryInfra `ebay` endpoints—a **`6.6x-10.8x`** cost reduction on list endpoints. Meanwhile, `google_ai_overview/answer` (`req_299e072a15ab4792`, `job_fc56883e459519511ae0b20c155bf04b`, `$0.00125` / `$1.25/1K`) remained in `submitting` status during the first 60 seconds, requiring non-blocking worker polling.

| Dimension (Verified Dec 21, 2026) | SerpAPI (`#4880` & `#4863` Impact) | EveryInfra eBay 5 Endpoints (Sync) | EveryInfra Async AIO + Sync Search |
| --- | --- | --- | --- |
| **USD Cost per 1K Calls** | `$9.17-$15.00 / 1K` (Developer `$75`, Production `$150`, Big Data `$275`) | **`$0.96-$1.39 / 1K`** (`product_detail` `$0.000958`, 4 list endpoints `$0.001389`) | `google_ai_overview/answer` `$1.25/1K`; `web` `$1.389/1K`, `bing` `$0.556/1K` |
| **Dec 21 `ebay.com` Reliability** | `1.328%` 5h success; **`~90s`** hang before `HTTP 503` (`co.uk` `1.51s` / `de` `2.67s`) | `ebay/search` `14.48s` / 20 rows (`req_aaed7f34bdcb448d`); `ebay/sold` `4.48s` / 20 rows (`req_8d19e4f95f364735`) | Sync `web` / `bing` routes stay isolated from `ebay.com` scraper pressure |
| **AI Overview `page_token` Handling** | Google returns `HTTP 400` on related-question `page_token` (`#4863`) | Dedicated to structured eBay marketplace & seller schemas | `async` job queue (`job_fc56883e459519511ae0b20c155bf04b` stayed `submitting` in minute 1) |
| **Validation & Balance Expiration** | Unused monthly quota expires at cycle end | `422 missing_param` stops in `173.8 ms` (`$0`); `$10` min balance never expires | Shared prepaid USD balance across all APIs with zero monthly seats |

![Horizontal bar chart comparing USD per 1K calls across SerpAPI Big Data ($9.17), Production ($10.00), and Developer ($15.00) tiers against Bright Data ($1.50), EveryInfra eBay search/sold ($1.39), Google AI Overview async ($1.25), and eBay product detail ($0.96)](https://everyinfra.com/articles/serpapi-ebay-503-ai-overview-400-failover-api/fig-01-serpapi-ebay-tco-chart.en.light.svg)

*Effective USD per 1K requests on Dec 21, 2026: SerpAPI self-serve plans cost 6.6x-10.8x more than EveryInfra eBay list endpoints (sources: serpapi.com/pricing and Dec 21 live receipts)*

## Anatomy of SerpAPI #4880 eBay 503 and #4863 AI Overview 400 Failures

When a primary search proxy stalls, the damaging failure mode for production services is rarely an instant error—it is connection exhaustion from long-held failing requests. According to [SerpAPI Public Roadmap #4880](https://github.com/serpapi/public-roadmap/issues/4880) and its status timeline on December 21, 2026, `ebay.com` queries began failing at `01:17 UTC` and remained degraded at the `04:49 UTC` status update, logging a **`1.328%`** 5-hour average success rate. Crucially, each failed `ebay.com` lookup held the HTTP connection open for roughly **`90s`** before terminating with `HTTP 503` and `"We couldn't get valid results for this search"`, while regional siblings `ebay.co.uk` (`1.51s`) and `ebay.de` (`2.67s`) continued serving normal payloads. In any Python worker pool running 100 concurrent tasks with a loose `120s` socket timeout, a 98.6% failure rate at `90s` per call saturates every thread within two minutes, stalling downstream pricing engines, repricers, and inventory alerts.

![Live Dec 21, 2026 verification receipt collage captured at 18:20 SGT showing EveryInfra ebay/search 200 (req_aaed7f34bdcb448d, 14.48s), ebay/sold 200 (req_8d19e4f95f364735, 4.48s), 422 parameter guard (req_5a2535d326c84cfa, 173.8ms), and async google_ai_overview submission (job_fc56883e459519511ae0b20c155bf04b, status submitting)](https://everyinfra.com/articles/serpapi-ebay-503-ai-overview-400-failover-api/img-01-serpapi-ebay-live-receipts.webp)

*Dec 21, 2026 (18:20 SGT) production receipts: synchronous eBay search/sold 200 responses, 173.8 ms 422 pre-billing rejection, and async AI Overview job submission*

That sharp divergence across country domains also underscores why hardcoding `ebay_domain=ebay.com` into a single-vendor scraper creates hidden fragility. North American `ebay.com` edges enforce aggressive bot mitigation and dynamic challenge scripts that break generic HTML parsers far earlier than UK or German storefronts. Separately, [SerpAPI Public Roadmap #4863](https://github.com/serpapi/public-roadmap/issues/4863) (opened `2026-12-19` and still unresolved on `2026-12-21`) shows how fragile stateful SERP tokens can be: sending a related-question `page_token` extracted from a parent Google result into the Google AI Overview endpoint triggers an `HTTP 400` response (`"Google hasn't returned any results for this query."`). Because `400` tokens fail deterministically on replay, naive retry loops waste both wall-clock time and concurrency slots unless wrapped in a domain- and token-aware circuit breaker. Following earlier `2026-12-17` pagination disruptions logged under `#4824`, and as detailed in our [SerpAPI alternatives benchmark](https://everyinfra.com/en/blog/serpapi-alternatives?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3), escaping monthly lock-in becomes twice as effective when paired with structured platform endpoints that bypass generic SERP page parsing altogether.

## Multi-Engine Circuit Breaker and Structured eBay Failover in Python

A resilient migration layer enforces three non-negotiable guardrails. First, **cap primary read timeouts aggressively** (`12.0s` instead of `90s+`) and open a per-domain circuit breaker (`serpapi:ebay.com`) the moment `HTTP 503`, `"couldn't get valid results"`, or a socket timeout appears, leaving healthy domains such as `ebay.co.uk` or `ebay.de` unaffected or routing straight to EveryInfra [eBay Search](https://everyinfra.com/en/ebay-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) and [eBay Sold](https://everyinfra.com/en/ebay-api/sold?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3). Second, **never retry `400` token errors or `422` schema errors**; catch `HTTP 422 missing_param` (`retryable: false`) immediately via `SchemaValidationStop` so malformed payloads stop at `$0` before re-sending. Third, **decouple async AI Overview jobs from synchronous pricing paths** by submitting `google_ai_overview/answer` asynchronously (`202` / `job_id`) to a background poller while serving latency-critical lookups through synchronous `POST /api/v1/search`.

```text
import os
import time
from dataclasses import dataclass, field
from typing import Any, Dict, Optional
import httpx

EVERYINFRA_KEY = os.environ["EVERYINFRA_API_KEY"]
SERPAPI_KEY = os.getenv("SERPAPI_API_KEY", "")
EVERYINFRA_BASE = "https://api.everyinfra.com/api/v1"


class SchemaValidationStop(ValueError):
    """Raised on HTTP 422 missing_param where retryable=false and charged_usd=0.0."""


@dataclass
class EngineCircuitBreaker:
    """Trip primary SERP route on 503/400/timeout so 90s hangs never starve worker pools."""

    failure_threshold: int = 2
    cooldown_seconds: int = 180
    consecutive_failures: int = 0
    open_until_ts: float = 0.0
    last_reason: str = ""
    tripped_routes: Dict[str, float] = field(default_factory=dict)

    def is_open(self, route: str) -> bool:
        return time.monotonic() < self.tripped_routes.get(route, 0.0)

    def trip(self, route: str, reason: str) -> None:
        self.last_reason = reason
        self.tripped_routes[route] = time.monotonic() + self.cooldown_seconds

    def record_success(self, route: str) -> None:
        self.tripped_routes.pop(route, None)
        self.consecutive_failures = 0


BREAKER = EngineCircuitBreaker()


def call_everyinfra_ebay(
    client: httpx.Client,
    action: str,
    params: Dict[str, Any],
    max_retries: int = 3,
) -> Dict[str, Any]:
    """Call any of the 5 synchronous EveryInfra eBay endpoints ($0.000958-$0.001389/call)."""
    url = f"{EVERYINFRA_BASE}/social/ebay/{action}"
    headers = {
        "Authorization": f"Bearer {EVERYINFRA_KEY}",
        "Content-Type": "application/json",
    }
    for attempt in range(max_retries):
        resp = client.post(url, headers=headers, json=params, timeout=25.0)
        if resp.status_code == 422:
            err = resp.json().get("error", {})
            raise SchemaValidationStop(
                f"422 {err.get('code')} ({err.get('request_id')}): "
                f"{err.get('message')} | example={err.get('example')}"
            )
        if resp.status_code in (429, 500, 502, 503, 504) and attempt < max_retries - 1:
            retry_after = float(resp.headers.get("Retry-After", 2 ** (attempt + 1)))
            time.sleep(min(retry_after, 15.0))
            continue
        resp.raise_for_status()
        payload = resp.json()
        return {
            "provider": "everyinfra",
            "endpoint": f"ebay/{action}",
            "request_id": payload.get("id") or resp.headers.get("x-request-id"),
            "count": payload.get("count", len(payload.get("results") or [])),
            "charged_usd": (payload.get("billing") or {}).get("charged_usd"),
            "next_page_token": payload.get("next_page_token"),
            "results": payload.get("results") or [],
        }
    raise RuntimeError(f"Exhausted retries for everyinfra/ebay/{action}")


def fetch_ebay_with_failover(
    keyword: str,
    ebay_domain: str = "ebay.com",
    sold_only: bool = False,
    primary_timeout_s: float = 12.0,
) -> Dict[str, Any]:
    """Fail fast before SerpApi 90s 503 stalls workers; route directly to EveryInfra eBay."""
    route_key = f"serpapi:{ebay_domain}"
    target_action = "sold" if sold_only else "search"

    with httpx.Client() as client:
        if SERPAPI_KEY and not BREAKER.is_open(route_key):
            try:
                r = client.get(
                    "https://serpapi.com/search.json",
                    params={
                        "engine": "ebay",
                        "ebay_domain": ebay_domain,
                        "_nkw": keyword,
                        "api_key": SERPAPI_KEY,
                    },
                    timeout=primary_timeout_s,
                )
                body = r.json() if "json" in r.headers.get("content-type", "") else {}
                err_msg = str(body.get("error", ""))
                if r.status_code in (503, 502, 504) or "couldn't get valid results" in err_msg.lower():
                    BREAKER.trip(route_key, f"HTTP {r.status_code}: {err_msg or 'remote 503'}")
                elif r.status_code == 200 and body.get("organic_results"):
                    BREAKER.record_success(route_key)
                    return {
                        "provider": "serpapi",
                        "endpoint": "engine=ebay",
                        "count": len(body["organic_results"]),
                        "results": body["organic_results"],
                    }
            except (httpx.TimeoutException, httpx.TransportError) as exc:
                BREAKER.trip(route_key, f"timeout/transport>{primary_timeout_s}s: {exc}")

        return call_everyinfra_ebay(
            client,
            action=target_action,
            params={"keyword": keyword, **({"site": ebay_domain} if sold_only else {"domain": ebay_domain})},
        )


def submit_ai_overview_or_sync_web(
    query: str,
    page_token: Optional[str] = None,
) -> Dict[str, Any]:
    """Handle SerpApi #4863 HTTP 400 on AIO page_token; decouple async AIO queue from sync SERP."""
    with httpx.Client() as client:
        if SERPAPI_KEY and page_token and not BREAKER.is_open("serpapi:aio_token"):
            r = client.get(
                "https://serpapi.com/search.json",
                params={"engine": "google_ai_overview", "page_token": page_token, "api_key": SERPAPI_KEY},
                timeout=12.0,
            )
            body = r.json() if "json" in r.headers.get("content-type", "") else {}
            err_msg = str(body.get("error", ""))
            if r.status_code == 400 or "hasn't returned any results" in err_msg.lower():
                BREAKER.trip("serpapi:aio_token", f"HTTP {r.status_code}: {err_msg}")
            elif r.status_code == 200:
                return {"provider": "serpapi", "mode": "sync", "payload": body}

        # Submit EveryInfra google_ai_overview/answer as non-blocking async job ($0.00125/call)
        # Note: job_fc56883e459519511ae0b20c155bf04b stayed in status="submitting" during minute 1;
        # always poll GET /api/v1/jobs/{job_id} in a background worker, or pair with sync /api/v1/search.
        headers = {"Authorization": f"Bearer {EVERYINFRA_KEY}", "Content-Type": "application/json"}
        aio_resp = client.post(
            f"{EVERYINFRA_BASE}/social/google_ai_overview/answer",
            headers=headers,
            json={"prompts": [query]},
            timeout=20.0,
        )
        aio_resp.raise_for_status()
        aio_job = aio_resp.json()

        sync_resp = client.post(
            f"{EVERYINFRA_BASE}/search",
            headers=headers,
            json={"tool": "web", "params": {"q": query, "num": 10}},
            timeout=20.0,
        )
        sync_resp.raise_for_status()
        sync_data = sync_resp.json()
        return {
            "provider": "everyinfra",
            "async_aio_job": {
                "request_id": aio_job.get("id"),
                "job_id": aio_job.get("job_id"),
                "status": aio_job.get("status"),
                "poll_url": f"{EVERYINFRA_BASE}/jobs/{aio_job.get('job_id')}",
            },
            "sync_web_fallback": {
                "request_id": sync_data.get("id"),
                "charged_usd": (sync_data.get("billing") or {}).get("charged_usd"),
                "results": sync_data.get("results") or [],
            },
        }
```

When validating parsers against the failover leg, schema precision matters just as much as HTTP uptime. The four truncated production payloads below come directly from our `2026-12-21` `18:20` Singapore time capture (`req_aaed7f34bdcb448d`, `req_8d19e4f95f364735`, `req_5a2535d326c84cfa`, and `req_299e072a15ab4792`) without synthetic edits:

```text
{
  "200_ebay_search_sample": {
    "id": "req_aaed7f34bdcb448d",
    "platform": "ebay",
    "action": "search",
    "count": 20,
    "charged_usd": 0.001389,
    "pagination": { "page": 1, "has_more": true, "stop_reason": null },
    "first_row": {
      "item_id": "225403996551",
      "title": "Wireless Gaming Keyboard Mechanical G-Cord Wired Keyboard LED Backlit 104 Keys",
      "url": "https://www.ebay.com/itm/225403996551",
      "price": 29.99,
      "price_text": "$29.99",
      "currency": "USD",
      "condition": "Brand New",
      "shipping": "Free delivery",
      "seller": "keywordfamily",
      "scraped_at": "2026-12-21T10:20:45.763000+00:00"
    }
  },
  "200_ebay_sold_sample": {
    "id": "req_8d19e4f95f364735",
    "platform": "ebay",
    "action": "sold",
    "count": 20,
    "charged_usd": 0.001389,
    "pagination": { "page": 1, "has_more": true, "stop_reason": null },
    "first_row": {
      "id": "920254726554",
      "url": "https://www.ebay.com/itm/920254726554",
      "name": "Apple iPhone 15 - 128 GB - Black (Carrier Unlocked) 100% BATTERY",
      "sold_price": 294.99,
      "shipping_price": 7.28,
      "total_price": 302.27,
      "currency": "USD",
      "sold_at": "2026-12-21T00:00:00+00:00",
      "condition": "Parts Only",
      "seller_username": "yoshiselectronicsoasis",
      "seller_feedback_score": 242,
      "seller_positive_percent": 99.2
    }
  },
  "422_ebay_missing_sample": {
    "status": 422,
    "latency_ms": 173.8,
    "error": {
      "code": "missing_param",
      "message": "missing required param: keyword",
      "request_id": "req_5a2535d326c84cfa",
      "param": "keyword",
      "catalog_url": "/api/v1/social/catalog?platform=ebay",
      "fault": "request",
      "retryable": false,
      "next_steps": [
        "Add the required `keyword`; `example` is a working request. Nothing was charged."
      ],
      "example": {
        "platform": "ebay",
        "action": "search",
        "params": { "keyword": "laptop" }
      }
    }
  },
  "async_aio_submit_receipt": {
    "id": "req_299e072a15ab4792",
    "job_id": "job_fc56883e459519511ae0b20c155bf04b",
    "status": "submitting",
    "billing_state": "charged",
    "billing": {
      "charged": true,
      "charged_usd": 0.00125,
      "amount": { "per_1k": { "USD": 1.25 } }
    }
  }
}
```

Inspecting the returned keys highlights why dedicated eBay endpoints outperform scraping generic search HTML during high-turbulence windows. In `200_ebay_search` (`req_aaed7f34bdcb448d`), each of the `20` items includes numeric `price` (`29.99`), `price_text`, `currency`, `condition` (`"Brand New"`), `shipping` (`"Free delivery"`), `seller` (`"keywordfamily"`), and `next_page_token` for 24-hour pagination. In `200_ebay_sold` (`req_8d19e4f95f364735`), every completed transaction isolates `sold_price` (`294.99`), `shipping_price` (`7.28`), `total_price` (`302.27`), `sold_at` (`"2026-12-21T00:00:00+00:00"`), `seller_username`, `seller_feedback_score` (`242`), and `seller_positive_percent` (`99.2`). Since eBay retired its legacy Finding API (`findCompletedItems`) in February 2025 while limiting historical sold data in the official Browse API, `ebay/sold` fills a critical valuation gap for recommerce and arbitrage models. Equally important, `req_5a2535d326c84cfa` verifies that missing required parameters fail in `173.8 ms` (`$0`), while `req_299e072a15ab4792` accurately reflects real-world queue behavior: `job_fc56883e459519511ae0b20c155bf04b` remained in `"submitting"` throughout the first 60 seconds, underscoring why engineers must treat `google_ai_overview/answer` as a background queue rather than a synchronous blocking endpoint.

## EveryInfra eBay 5-Endpoint Schema & Live Receipt Reference

Rather than folding every marketplace query into one coarse search call, EveryInfra splits `ebay` into **5 specialized synchronous operations** (`search`, `sold`, `store`, `reviews`, `product_detail`) behind `POST https://api.everyinfra.com/api/v1/social/ebay/{action}` and the unified `POST /api/v1/social` router. All five endpoints plus `google_ai_overview/answer` authenticate with the same Bearer key and draw from one non-expiring USD wallet documented in the [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) and OpenAPI specifications (`/api/v1/social/catalog?platform=ebay`).

| Endpoint (`action`) | Mode | Price / Call (USD) | Price / 1K Calls (USD) | Unit Size | Required Params | Optional Params | Dec 21 Live Verification & Schema Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [`ebay/search`](https://everyinfra.com/en/ebay-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | `sync` | `$0.001389` | `$1.39/1K` | `20` items | `keyword` | `condition`, `country`, `domain`, `max_price`, `min_price`, `page_token`, `sold_only` | `req_aaed7f34bdcb448d`: `14,478.3 ms`, `20` rows; missing `keyword` (`req_5a2535d326c84cfa`) `422` in `173.8 ms` (`$0`) |
| [`ebay/sold`](https://everyinfra.com/en/ebay-api/sold?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | `sync` | `$0.001389` | `$1.39/1K` | `20` items | `keyword` | `days`, `min_price`, `page_token`, `site`, `sort` | `req_8d19e4f95f364735`: `4,475.0 ms`, `20` completed sales with `sold_price`, `shipping_price`, `total_price` |
| `ebay/store` | `sync` | `$0.001389` | `$1.39/1K` | `20` items | `seller` | `country`, `domain`, `page_token`, `store`, `url`, `username` | Extracts active storefront inventory by exact eBay seller handle across global domains |
| `ebay/reviews` | `sync` | `$0.001389` | `$1.39/1K` | `20` rows | `seller`, `item_id` | `country`, `domain`, `page_token`, `product_id`, `q`, `seller_name`, `url`, `username` | Fetches buyer feedback tied to a `seller` + `item_id` pair for quality scoring |
| `ebay/product_detail` | `sync` | `$0.000958` | `$0.96/1K` | Single item | `url` | — | Parses full item specification and listing detail from an exact `url` at `$0.96/1K` |
| `google_ai_overview/answer` | `async` | `$0.00125` | `$1.25/1K` | Async job | `prompts` | `country`, `language`, `limit` | `req_299e072a15ab4792` (`job_fc56883e459519511ae0b20c155bf04b`) stayed `submitting` in first 60s |

Three parameter nuances prevent avoidable `422` errors when porting SerpAPI adapters to EveryInfra. First, `ebay/search` expects `keyword` and `domain` (such as `"ebay.com"` or `"ebay.co.uk"`) instead of SerpAPI's `_nkw` and `ebay_domain`, whereas `ebay/sold` names its storefront filter **`site`** alongside integer **`days`** lookback; mapping both cleanly in a thin wrapper avoids parameter mismatches. Second, live latency across endpoints varies by target surface complexity: `200_ebay_sold` finished in `4.48s` (`4,475.0 ms`), while `200_ebay_search` took `14.48s` (`14,478.3 ms`). Setting a client read timeout of at least `25s`—or adding `"mode": "async"` to trigger immediate `job_id` queuing as suggested in the `async_hint` response field—prevents premature timeouts during large keyword sweeps. Third, `google_ai_overview/answer` carries `mode: "async"` by design; because `job_fc56883e459519511ae0b20c155bf04b` remained in `"submitting"` across the initial 60-second window, pipelines needing immediate text should route search queries to `POST /api/v1/search` (`web` `$1.389/1K` or `bing` `$0.556/1K`) while polling AI Overview jobs separately.

## 10-Option Provider Matrix & Monthly USD TCO Breakdown

Selecting a durable failover stack requires balancing raw per-1K pricing, monthly requests expiration, structured eBay schema coverage, and operational overhead. Combining the `2026-11-22` public Q4 price index baseline (DOI `10.5281/zenodo.24453414`) with public pricing pages checked on `2026-12-21` (`serpapi.com/pricing`, `brightdata.com/pricing`, and corresponding vendor official pricing pages—always verify final rates on each provider's **official pricing** page), the 10-option matrix below places EveryInfra alongside seven established data/search APIs and the official/self-hosted baseline:

| Option (Checked Dec 21, 2026) | Entry & Billing Model | Effective USD / 1K | requests Rollover / Expiry | Structured eBay Active & Sold | Google SERP / AI Overview | Operational Fit & Failure Behavior |
| --- | --- | --- | --- | --- | --- | --- |
| **1. EveryInfra `ebay` 5 Endpoints** | Prepaid from `$10`; zero monthly seat | **`$0.96-$1.39 / 1K`** (`product_detail` `$0.000958`; 4 endpoints `$0.001389`) | **Never expires** | **Native**: `search`, `sold`, `store`, `reviews`, `product_detail` | Handled by sibling search/AIO routes on same key | `422` rejected in `173.8 ms` (`$0`); optional `"mode": "async"` |
| **2. EveryInfra `google_ai_overview` + `search`** | Shared `$10` prepaid USD wallet | `AIO` **`$1.25 / 1K`**; `web` `$1.389/1K`, `bing` `$0.556/1K` | **Never expires** | Paired via option 1 on identical API key | Async `google_ai_overview/answer` + sync `web`/`bing` | `AIO` queued (`submitting` in min 1); sync search isolates latency |
| **3. SerpAPI (`Developer` / `Production` / `Big Data`)** | Monthly `$75` / `$150` / `$275` | **`$9.17-$15.00 / 1K`** (1K–6K req/hr caps) | **Expires monthly** | `ebay` engine supported (`ebay.com` at `1.328%` on Dec 21 `#4880`) | Broad Google engines + AIO (`#4863` `page_token` 400 error) | Only charges successful calls, but `90s` 503 stalls exhaust threads |
| **4. Bright Data (`SERP` / `Scraper` / `Browser`)** | `$0/mo` (5K free requests); PAYG; Enterprise at `2 TB+` or `5M+` req/mo | SERP & Scraper API **`$1.50 / 1K`** up; Browser API **`$8 / GB`** up | Free 5K tier **resets monthly** | Dedicated eBay Web Scraper dataset billed per record delivered | SERP API returns Google HTML/JSON across geo targets | Failed requests unbilled; residential proxies require KYC verification |
| **5. Apify (`Platform` + `Store`)** | Monthly `$5` / `$19` / `$199` / `$999` tiers | Stacked CU (`$0.20-$0.13/CU`) + proxies + Store per-result fees | **Monthly quota resets** | Relies on community Store templates; schema varies by maintainer | Separate community Google SERP tasks via async runs | Container spin-up latency; failed runs can still burn compute units |
| **6. Serper (`Prepaid Google SERP`)** | `$50` prepaid pack (50K requests) | `$1.00 / 1K` (11–100 results = 2 requests = **`$2.00 / 1K`**); `$3,750` = `$0.30/1K` | **requests expire in 6 months** | **None** (no structured eBay listings or sold endpoints) | Fast Google organic, news, and knowledge graph JSON | Strong for pure Google links; cannot serve eBay failover leg |
| **7. Firecrawl (`Web / Search to Markdown`)** | Monthly `$19` Hobby (5K requests) to `$749` Scale | Search uses 2 requests/10 results (`$7.60/1K` Hobby; `$1.50/1K` Scale) | **Monthly reset** | Generic Markdown page scrape; lacks structured eBay `sold` fields | Web search + clean LLM-ready Markdown page extraction | Advanced JSON extraction adds requests; HTTP 403 scrapes still bill |
| **8. Tavily (`AI RAG Search`)** | PAYG or monthly tiers | PAYG **`$8.00 / 1K`** basic (`$16/1K` deep); monthly **`$5.00 / 1K`** | Monthly plan resets | **None** (no structured eBay marketplace prices/sellers) | Built for RAG snippet relevance and synthesized answers | Optimized for AI answer context rather than SKU price telemetry |
| **9. ScraperAPI (`Proxy & Templates`)** | Monthly `$49` (100K requests) up | `$0.49/1K` baseline; **25x–35x requests** on Google/Bing/bot-shielded (`$12.25+/1K`) | **Resets monthly** | Custom HTML parsing or specialized template requests | 25+ requests per Google/Bing request under standard plan | requests multipliers spike effective cost on anti-bot protected domains |
| **10. Official eBay Browse API + Self-Hosted Playwright** | Official app-scoped token auth free (`5K/day` default) + DIY proxies | `$0` license; DIY residential proxies + Chromium upkeep | Proxy vendor cycle | Browse API covers **active items only** (Finding API retired Feb 2025) | None for Google SERP or AI Overview | Restricted historical sold access + high engineering maintenance |

Applying `BLOG-EXT-13135` tier volumes directly against EveryInfra's live `$0.96-$1.39/1K` rates exposes why monthly lock-in inflates TCO even before considering idle waste:

| Monthly Volume Tier | SerpAPI Plan & Fixed Bill | SerpAPI Effective / 1K | EveryInfra `ebay/search` or `sold` | EveryInfra `ebay/product_detail` | List-Endpoint Cost Ratio |
| --- | --- | --- | --- | --- | --- |
| `5,000` searches/mo | Developer (`$75.00/mo`) | `$15.00 / 1K` | **`$6.95`** (`5 × $1.389`) | **`$4.79`** (`5 × $0.958`) | **`10.8x`** (`15.7x` on detail) |
| `15,000` searches/mo | Production (`$150.00/mo`) | `$10.00 / 1K` | **`$20.84`** (`15 × $1.389`) | **`$14.37`** (`15 × $0.958`) | **`7.2x`** |
| `30,000` searches/mo | Big Data (`$275.00/mo`) | `$9.17 / 1K` | **`$41.67`** (`30 × $1.389`) | **`$28.74`** (`30 × $0.958`) | **`6.6x`** |

For spiky or seasonal workloads, the gap widens further. If a team pays `$75/mo` on SerpAPI Developer during a slow month with `1,200` executed lookups, the effective rate jumps to `$62.50 / 1K` while `3,800` unused monthly searches vanish at cycle reset. By contrast, under the `$10` prepaid minimum, executing `1,200` `ebay/search` or `ebay/sold` requests deducts **`$1.67`** and preserves the remaining `$8.33` balance indefinitely—see full rules on [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) and endpoint documentation in [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3).

## Engineering Limitations & When to Keep Competitors

Evaluating failover architectures objectively means documenting where EveryInfra trades latency or breadth and when retaining another vendor is the sounder engineering call:

1. **Sub-5-Second Synchronous Google AI Overview Snapshots**: As proven by `req_299e072a15ab4792` on Dec 21, `google_ai_overview/answer` executes via an asynchronous queue where `job_fc56883e459519511ae0b20c155bf04b` remained in `submitting` throughout minute 1. Interactive chat applications requiring synchronous sub-5-second Google AI Overview payloads (when not hitting `#4863` `page_token` errors) should retain SerpAPI or Bright Data SERP API rather than blocking user HTTP threads on async job polling.
1. **Synchronous `ebay/search` Latency Variance (`14.48s`)**: While `ebay/sold` completed in `4.48s`, live `200_ebay_search` (`req_aaed7f34bdcb448d`) took `14,478.3 ms`. Direct user-facing autocomplete or synchronous web UI tables with tight `5s` SLA budgets should pre-warm caches or pass `"mode": "async"` rather than executing synchronous `ebay/search` inside request-time renders.
1. **Specialized Google Vertical Engines (Flights, Lens, Scholar, Patents)**: SerpAPI maintains dedicated parsers for niche Google properties outside eBay and standard web/news search. Keeping SerpAPI exclusively for those niche parsers while offloading eBay and standard search traffic eliminates 70%+ of monthly quota consumption.
1. **Authenticated Browser Automation & High-Volume Organic Google Links**: Teams running custom stateful Playwright flows behind residential IPs are better served by [Bright Data](https://brightdata.com/pricing) Browser API (`$8/GB` up, subject to KYC), while teams pulling millions of plain Google organic links who can commit `$3,750` upfront benefit from Serper's `$0.30/1K` bulk rate. Conversely, teams mitigating `#4880` `ebay.com` 503 outages and restoring post-Finding-API `ebay/sold` price tracking achieve a `6.6x-10.8x` spend reduction with non-expiring balances via [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3).

Verification note: SerpAPI issue telemetry, competitor official pricing references, and Dec 21, 2026 live EveryInfra execution receipts were reviewed manually with AI-assisted drafting and cross-locale verification.

## References

1. SerpApi Status & Public Roadmap Issue #4880 (`ebay.com` Search HTTP 503, Dec 21, 2026) · https://github.com/serpapi/public-roadmap/issues/4880
1. SerpApi Status & Public Roadmap Issue #4863 (Google AI Overview `page_token` HTTP 400, Dec 19–21, 2026) · https://github.com/serpapi/public-roadmap/issues/4863
1. SerpApi Official Status Dashboard · https://status.serpapi.com/
1. SerpApi Plans and Pricing (Developer / Production / Big Data, Dec 21, 2026) · https://serpapi.com/pricing
1. Bright Data Official Pricing & Billing FAQ · https://brightdata.com/pricing
1. Bright Data Developer Documentation · https://docs.brightdata.com/
1. Apify Official Pricing & Compute Units · https://apify.com/pricing
1. Apify API v2 Documentation · https://docs.apify.com/api/v2
1. Serper Official Pricing & requests Rules · https://serper.dev/
1. Firecrawl Search Feature Documentation · https://docs.firecrawl.dev/features/search
1. Tavily API requests Documentation · https://docs.tavily.com/documentation/api-requests
1. ScraperAPI Developer Documentation · https://docs.scraperapi.com/
1. EveryInfra eBay OpenAPI Specification · https://api.everyinfra.com/openapi/ebay.json
1. EveryInfra Google AI Overview OpenAPI Specification · https://api.everyinfra.com/openapi/google_ai_overview.json
1. EveryInfra eBay Catalog JSON · https://api.everyinfra.com/api/v1/social/catalog?platform=ebay
1. EveryInfra Google AI Overview Catalog JSON · https://api.everyinfra.com/api/v1/social/catalog?platform=google_ai_overview
1. EveryInfra Platform Stats JSON · https://api.everyinfra.com/api/v1/stats.json
1. eBay Developers Program · Browse API Overview · https://developer.ebay.com/api-docs/buy/browse/overview.html
1. eBay Developers Program · Q1 2024 Newsletter (Finding API Decommission Notice) · https://developer.ebay.com/updates/newsletter/q1_2024
1. IETF RFC 9110 · HTTP Semantics · https://www.rfc-editor.org/rfc/rfc9110
1. MDN Web Docs · HTTP 503 Service Unavailable · https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503
1. Python `time` Standard Library Reference · https://docs.python.org/3/library/time.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Read the complete interactive charts and test live endpoints across **`145` platforms (`1,269` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | [中文版](https://everyinfra.com/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | [Español](https://everyinfra.com/es/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | [日本語](https://everyinfra.com/ja/blog/serpapi-ebay-503-ai-overview-400-failover-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
- [Free Companion Tool: SerpApi-to-EveryInfra Drop-In Migrator](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-hashnode-a-b3)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | [Get API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
