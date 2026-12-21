---
title: "How to Scrapfly Pricing (2026): 30x Credit Math & Alternatives"
slug: scrapfly-pricing-alternatives
canonical_url: https://everyinfra.com/en/blog/scrapfly-pricing-alternatives
hashnode_url: https://everyinfra.hashnode.dev/scrapfly-pricing-alternatives
synced_at: 2026-12-22T00:13:22+08:00
---

**TL;DR:** Compare Scrapfly's 25x residential and 30x JS credit multipliers, 404/410 billing, and 50% PAYG caps against flat USD routing from $0.556/1K.

> [!WARNING] **Live Multiplier Audit & Production Telemetry (`2026-12-20 18:13–18:17 SGT`, UTC+8)**: Verified directly against [Scrapfly Pricing](https://scrapfly.io/pricing) and [Web Scraping API Billing](https://scrapfly.io/docs/scrape-api/billing), a baseline datacenter fetch consumes `1` API credit, switching to residential proxies consumes `25` API credits, and enabling `render_js=true` brings the charge to **`30` API credits per request**—an effective **`$4.50/1K`** on Discovery (`$30/mo`, `200K` credits, `5` concurrent, no PAYG) or **`$3.00/1K`** on Pro (`$100/mo`, `1M` credits), while `HTTP 404` and `410` responses remain excluded from Scrape Failed Protection and bill as regular scrapes. Over the same `2026-12-20 18:13–18:17 SGT` test window on EveryInfra's single-key gateway (`138` platforms /`1,142` capabilities), `search read` (`req_05d9b9846fbb4a20`) fetched `scrapfly.io/pricing` in `2,799.4 ms` for a flat **`$0.000694`** (`$0.694/1K`), `web/search` (`req_aa0b4dc96c754ff4`) settled at **`$0.001389`** (`$1.389/1K`), `duckduckgo/search` (`req_86a21cbd1bd949fa`) returned `20` results for **`$0.000556`** (`$0.556/1K`), and a malformed `HTTP 422` validation call rejected in `128.8 ms` at `$0.000000`.

Engineering teams reviewing **Scrapfly pricing** rarely run into trouble during early smoke tests on the `1,000`-credit monthly Free plan. Budget drift begins when production jobs move beyond plain datacenter HTML fetches into JavaScript-heavy storefronts or residential IP pools. On paper, Discovery prices credits at `$0.15/1K` (`$30/mo` for `200,000` API credits) and Pro prices credits at `$0.10/1K` (`$100/mo` for `1,000,000` API credits), yet enabling residential proxies plus browser rendering (`30` API credits per request) shrinks Discovery from `200,000` requests down to **`6,666` effective scrapes**. Even more disruptive in automated pipelines, Discovery prohibits pay-as-you-go overflow entirely—hard-stopping callers with `HTTP 429 ERR::SCRAPE::QUOTA_LIMIT_REACHED`—while Pro overflow jumps 3.5x to `$3.50/10K` API credits and suspends the workspace once extra usage crosses `50%` of the monthly base quota. On EveryInfra's [transparent USD pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) and [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2), list and search routes shifted to unified per-page flat USD billing on `2026-11-30`, carrying zero monthly minimums and non-expiring balances. US keyword telemetry from [DataForSEO](https://api.dataforseo.com/) recorded on `2026-12-20` puts `"scrapfly pricing"` at **`$17.24 CPC`** (`LOW` competition), signaling strong engineering demand for simpler unit economics.

![Four-panel production gateway screenshot captured 2026-12-20 18:13–18:17 SGT on EveryInfra showing search read of scrapfly.io/pricing req_05d9b9846fbb4a20 (HTTP 200, 2799.4ms, $0.000694), search map req_395aa37a88e949d0 (1077.6ms returning 50 URLs for $0.000694), duckduckgo/search req_86a21cbd1bd949fa (5595.1ms returning 20 results for $0.000556), and pre-billing HTTP 422 guard req_ef949492ab7440db (128.8ms, $0.000000).](https://everyinfra.com/articles/scrapfly-pricing-alternatives/img-01-scrapfly-live-receipts.webp)

*Live production receipts captured 2026-12-20 18:13–18:17 SGT demonstrating flat-USD page reading, 50-URL mapping, search, and zero-spend 422 validation.* [EveryInfra live probes and published pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2)

Splitting traffic by workload type solves most of that unit-cost bloat immediately. Public documentation reads, full-site URL discovery, search engine retrieval, and structured social feeds do not require interactive headless browsers or `25x` residential proxies per call. Routing those predictable jobs through EveryInfra's [Web API](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) ([Web Search](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2)), [DuckDuckGo API](https://everyinfra.com/en/duckduckgo-api?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) ([Search endpoint](https://everyinfra.com/en/duckduckgo-api/search?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2)), and [Search Read](https://everyinfra.com/en/search/read?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) endpoints locks costs at `$0.556–$1.389/1K` in plain USD, reserving specialized browser-session APIs solely for heavily guarded interactive pages.

| Evaluation Axis (`2026-12-20`) | Scrapfly (`Free / Discovery / Pro / Startup / Enterprise`) | EveryInfra Unified Gateway (`138` platforms /`1,142` Capabilities) |
| --- | --- | --- |
| **Plans, Monthly Lock & Rollover** | Free `1,000` credits (`5` concurrent); Discovery `$30/mo` (`200K`); Pro `$100/mo` (`1M`); Startup `$250/mo` (`2.5M`); Enterprise `$500/mo` (`5.5M`), **resetting monthly without rollover** | **`$0/mo` pure PAYG in USD**, non-expiring balance, zero minimum commitment or concurrency paywalls |
| **Base vs. High-Cost Request Rate** | Datacenter `1` credit (`$0.09–$0.15/1K`); Residential `25` credits (`$2.27–$3.75/1K`); **Residential + JS `30` credits (`$2.73–$4.50/1K`)** | Flat catalog pricing: `duckduckgo/search` **`$0.556/1K`**, `search read/map/web` **`$0.694/1K`**, `web/search` **`$1.389/1K`** |
| **PAYG Overflow & Account Suspension** | Free & Discovery **ban PAYG**; Pro overflow **`$3.50/10K`** (`3.5x`), Startup `$2.00/10K`, Enterprise `$1.20/10K`, **auto-suspended past `50%` extra quota cap** | Zero overflow surcharge, zero `50%` usage ceiling, continuous scaling at published per-call USD rates |
| **404/410 & Payload Size Surcharges** | Scrape Failed Protection excludes `400/401/402/404/410/422` (`22` codes): **`404/410` bill normally**; responses `>1 MB` (`>3 MB` JS) add `3` credits per `100 KB` | Pre-billing `HTTP 422` guard (`128.8 ms`) bills **`$0.000000`**; flat page/tool billing with no `100 KB` slice surcharges |
| **Captcha & Browser Add-Ons** | `solve_captcha` adds **`5–88` API credits (`$0.375–$6.636/1K`)** billed **once solving starts regardless of outcome**; screenshots `60` credits | Focused on compliant public retrieval, clean Markdown reading, and structured platform endpoints with zero captcha billing surprises |
| **Concurrency & Cancellation Lock** | Concurrency capped at `5 / 5 / 20 / 50 / 100` by tier; `$50` min balance top-up; **cannot cancel subscription while any invoice is open** | Elastic gateway concurrency, small top-up flexibility, per-call `billing.charged_usd` field, zero lock-in |

## Why Scrapfly's 1x–30x Credit Multipliers, Captcha Billing Start, and 50% PAYG Cap Skew Budgets

Reading [`scrapfly.io/docs/scrape-api/billing`](https://scrapfly.io/docs/scrape-api/billing) alongside [`scrapfly.io/docs/crawler-api/billing`](https://scrapfly.io/docs/crawler-api/billing) reveals how quickly effective per-request pricing diverges from headline monthly tier labels. A plain datacenter GET takes `1` API credit (`$0.15/1K` on Discovery, `$0.10/1K` on Pro). Adding headless browser execution (`render_js=true`) tacks on `+5` API credits for `6` credits total (`$0.90/1K` Discovery, `$0.60/1K` Pro). Switching from datacenter IPs to `proxy_pool=public_residential_pool` jumps the base multiplier to **`25` API credits** (`$3.75/1K` Discovery, `$2.50/1K` Pro), and combining residential proxies with JS rendering reaches **`30` API credits per scrape**—documented explicitly in Scrapfly's Crawler API billing matrix at **`$4.50/1K` on Discovery**, **`$3.00/1K` on Pro/Startup**, and **`$2.73/1K` on Enterprise**. Even more critically, Scrapfly's [Unblocker documentation](https://scrapfly.io/docs/scrape-api/unblocker) (`unblocker=true`, formerly ASP) notes that the backend can dynamically override your chosen datacenter pool and browser settings to defeat anti-bot walls, silently elevating a `1`-credit job to `25–30+` credits; meanwhile, formal SLA commitments require a minimum **`$50k/Month`** enterprise contract.

Three additional billing clauses catch high-throughput scraping teams off guard during production scale-up. First, although Scrapfly markets zero billing on failed scrapes, its [Scrape API billing specification](https://scrapfly.io/docs/scrape-api/billing) lists **22 excluded HTTP 4xx status codes** (`400`, `401`, `402`, `404`, `405`, `406`, `408`, `409`, `410`, `411–418`, `422`, `424`, `426`, `428`, `456`) outside Scrape Failed Protection—meaning stale product catalogs returning `HTTP 404` or `410` still burn full `1–30` credit charges on every retry. Second, any `BINARY` transfer or large HTML/JSON/CSV payload exceeding `1 MB` (or `3 MB` under browser rendering) incurs `BINARY` bandwidth slicing at **`3` API credits per `100 KB`** beyond the initial megabyte; Scrapfly's own calculation example shows a single `5 MB` PDF consuming `40 × 3 = 120` extra credits, with a `256 MB` ceiling that fails with `ERR::SCRAPE::UPSTREAM_WEBSITE_ERROR` while still billing the scrape and transferred slices. Third, enabling `solve_captcha` in Cloud Browser or via Unblocker carries a **`5–88` API credit surcharge (`$0.375–$6.636/1K`, or `19–88` credits / `$2.727–$6.636/1K` under Unblocker)** that [`captcha-solver`](https://scrapfly.io/docs/cloud-browser-api/captcha-solver) confirms is billed **as soon as solving starts, regardless of whether the challenge succeeds or times out**.

Account lifecycle and overflow mechanics under [`scrapfly.io/docs/billing`](https://scrapfly.io/docs/billing) add operational rigidity on top of variable per-call pricing. Neither Free (`1,000` credits, `5` concurrent) nor Discovery (`$30/mo`, `200K` credits, `5` concurrent) supports pay-as-you-go overflow, rejecting calls at `100%` usage with `HTTP 429 ERR::SCRAPE::QUOTA_LIMIT_REACHED`. Pro, Startup, and Enterprise automatically switch to 10,000-credit PAYG batches once monthly credits run dry, yet Pro overflow jumps to **`$3.50/10K`** (`$0.35/1K` credits, turning a `30`-credit residential JS scrape into **`$10.50/1K` effective requests**) and hits a **default `50%` extra-usage hard cap** (`1.5M` credits max on Pro). Exceeding that cap triggers **`ERR::ACCOUNT::SUSPENDED` (`HTTP 429`)** until you prepay at least a **`$50` minimum top-up**, and Scrapfly's payment policy forbids cancelling any subscription carrying an unpaid draft invoice. Against a rapid ecosystem cadence—four `scrapfly-sdk` releases (`v1.0.0` to `v2.2.1`) between [`2026-11-15` and `2026-12-10`](https://github.com/scrapfly/python-scrapfly/tags) alongside [`Playwright v1.66.1`](https://github.com/microsoft/playwright/releases) on `2026-12-18`—decoupling straightforward web reading and search traffic into a flat-USD gateway cuts both maintenance drag and surprise overage suspensions.

![Bar chart comparing USD cost per 1,000 effective requests on Dec 20, 2026: EveryInfra duckduckgo/search ($0.556/1K), search read/map ($0.694/1K), and web/search ($1.389/1K) versus Scrapfly tiers—Discovery datacenter ($0.15/1K), Pro residential ($2.50/1K), Pro residential + JS ($3.00/1K), Discovery residential + JS ($4.50/1K), and Pro PAYG overflow residential + JS ($10.50/1K).](https://everyinfra.com/articles/scrapfly-pricing-alternatives/fig-01-scrapfly-multiplier-cost.en.light.svg)

*Dec 20, 2026 cost per 1,000 requests: Scrapfly multipliers and PAYG overflow push residential JS fetches to $3.00–$10.50/1K versus flat $0.556–$1.389/1K USD routing.*

```text
import os
import time
import httpx

# Tiered production router: send clean web reads, sitemaps, and search to flat-USD EveryInfra
# Reserve Scrapfly strictly for stateful interactive browser sessions under hard credit caps
EVERYINFRA_KEY = os.environ["EVERYINFRA_API_KEY"]
SCRAPFLY_KEY = os.environ.get("SCRAPFLY_API_KEY", "")


def call_everyinfra_search(client: httpx.Client, tool: str, payload: dict) -> dict:
    """Invoke EveryInfra search/read/map ($0.694/1K flat USD; 422 pre-billing guard)."""
    started = time.perf_counter()
    resp = client.post(
        "https://api.everyinfra.com/api/v1/search",
        headers={"Authorization": f"Bearer {EVERYINFRA_KEY}"},
        json={"tool": tool, **payload},
        timeout=30.0,
    )
    elapsed_ms = round((time.perf_counter() - started) * 1000, 1)
    if resp.status_code in (401, 403, 422):
        # Caught pre-billing ($0.000000); fail fast without exponential retry loops
        raise ValueError(f"Non-retryable HTTP {resp.status_code} ({elapsed_ms}ms): {resp.text}")
    resp.raise_for_status()
    data = resp.json()
    return {
        "provider": "everyinfra",
        "request_id": data.get("id"),
        "elapsed_ms": elapsed_ms,
        "charged_usd": data.get("billing", {}).get("charged_usd"),
        "results": data.get("results", []),
    }


def call_everyinfra_ddg(client: httpx.Client, keyword: str) -> dict:
    """Route general SERP queries via DuckDuckGo flat page rate ($0.556/1K)."""
    resp = client.post(
        "https://api.everyinfra.com/api/v1/social/duckduckgo/search",
        headers={"Authorization": f"Bearer {EVERYINFRA_KEY}"},
        json={"keyword": keyword},
        timeout=30.0,
    )
    resp.raise_for_status()
    data = resp.json()
    return {
        "provider": "everyinfra_ddg",
        "request_id": data.get("id"),
        "charged_usd": data.get("billing", {}).get("charged_usd"),
        "count": data.get("count"),
    }


def route_target(url: str, requires_browser_state: bool = False) -> dict:
    """Try flat-USD Markdown read first; fall back to bounded Scrapfly only when needed."""
    with httpx.Client(timeout=httpx.Timeout(35.0, connect=10.0)) as client:
        if not requires_browser_state:
            try:
                res = call_everyinfra_search(client, "read", {"url": url})
                if res["results"]:
                    return res
            except httpx.HTTPStatusError as exc:
                if exc.response.status_code not in (429, 502, 503):
                    raise

        if not SCRAPFLY_KEY:
            raise RuntimeError("Interactive fallback requested without SCRAPFLY_API_KEY")

        # Scrapfly read timeout defaults to 155s; enforce cost_budget to stop 30x+ drift
        sf_resp = client.get(
            "https://api.scrapfly.io/scrape",
            params={
                "key": SCRAPFLY_KEY,
                "url": url,
                "proxy_pool": "public_datacenter_pool",
                "render_js": "false",
                "cost_budget": "10",
            },
            timeout=155.0,
        )
        if sf_resp.status_code == 429:
            # ERR::SCRAPE::QUOTA_LIMIT_REACHED or ERR::ACCOUNT::SUSPENDED (50% PAYG ceiling)
            raise RuntimeError(f"Scrapfly HTTP 429 halt: {sf_resp.headers.get('X-Scrapfly-Reject-Code')}")
        sf_resp.raise_for_status()
        return {
            "provider": "scrapfly",
            "api_credit_cost": sf_resp.headers.get("X-Scrapfly-Api-Cost"),
            "remaining_credits": sf_resp.headers.get("X-Scrapfly-Remaining-Api-Credit"),
            "body": sf_resp.json(),
        }


if __name__ == "__main__":
    print(route_target("https://scrapfly.io/pricing"))
```

Built on [`httpx v0.29.0`](https://pypi.org/project/httpx/) (`2026-11-26`) and aligned with [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) problem semantics, this routing wrapper keeps validation failures (`401`/`422`) strictly non-retryable while capturing `billing.charged_usd` on every call. Keeping Scrapfly's default `155`-second timeout isolated behind `requires_browser_state=True` with an explicit `cost_budget` prevents background crawls from silently escalating to `25x` residential or `30x` browser pools. For deeper patterns on diagnosing blocked endpoints and choosing search primitives, see our guides on [fixing 403 scraping blocks](https://everyinfra.com/en/blog/403-forbidden-scraper-api-fix?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) and [agent search tool selection](https://everyinfra.com/en/guides/agent-search-tool-selection?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2).

## Live Dec 20 Gateway Probes and Monthly TCO Modeling

To establish verifiable latency and billing figures rather than relying on brochure estimates, we ran six live probes against EveryInfra's production gateway on `2026-12-20` between `18:13` and `18:17 SGT`. Pulling the full `scrapfly.io/pricing` page through `POST /api/v1/search` (`tool="read"`, `req_05d9b9846fbb4a20`) completed in `2,799.4 ms` for **`$0.000694`**, while `tool="map"` (`req_395aa37a88e949d0`) discovered `50` normalized URLs in `1,077.6 ms` for the same single **`$0.000694`** charge. Sending an intentional schema typo (`query` instead of `keyword`) hit the pre-billing guard in **`128.8 ms`** (`HTTP 422 missing_param`, `req_ef949492ab7440db`) with `$0.000000` billed.

| Live Production Probe (`2026-12-20 18:13–18:17 SGT`) | Request Payload Summary | HTTP Status & Latency | Settled USD (`/1K`) | Request ID & Output Evidence |
| --- | --- | --- | --- | --- |
| `POST /api/v1/search` (`tool="read"`) | Read `https://scrapfly.io/pricing` | **`HTTP 200`** · `2,799.4 ms` | **`$0.000694`** (`$0.694/1K`) | `req_05d9b9846fbb4a20` · Clean full Markdown output, zero size slice |
| `POST /api/v1/search` (`tool="read"`) | Read developer docs page | **`HTTP 200`** · `1,946.0 ms` | **`$0.000694`** (`$0.694/1K`) | `req_ccc839079f774b06` · Sub-2s Markdown fetch at flat call price |
| `POST /api/v1/search` (`tool="map"`) | Site-wide URL discovery | **`HTTP 200`** · `1,077.6 ms` | **`$0.000694`** (`$0.694/1K`) | `req_395aa37a88e949d0` · Returned `50` URLs in one request charge |
| `POST /api/v1/social/web/search` | Query `scrapfly billing credits residential` | **`HTTP 200`** · `2,936.5 ms` | **`$0.001389`** (`$1.389/1K`) | `req_aa0b4dc96c754ff4` · `10` ranked snippets + pagination cursor |
| `POST /api/v1/social/duckduckgo/search` | Organic web query | **`HTTP 200`** · `5,595.1 ms` | **`$0.000556`** (`$0.556/1K`) | `req_86a21cbd1bd949fa` · `20` search results in single page call |
| Pre-billing validation guard | Wrong `query` field name | **`HTTP 422`** · `128.8 ms` | **`$0.000000`** | `req_ef949492ab7440db` · Rejected with `missing required param: keyword` |

Applying those published rates to monthly production workloads highlights how multiplier variance transforms total spend. Take a growth pipeline executing `200,000` page fetches and `50,000` search calls per month: if `60%` of pages trigger Scrapfly's residential + JS combination (`30` credits each) and `40%` run datacenter + JS (`6` credits each), total credit draw hits **`4,080,000` API credits** before counting search or `404/410` dead links—blowing past Pro (`1.5M` max incl. `50%` overflow) and Startup (`2.5M` base / `3.75M` hard cap) into Enterprise (`$500/mo`). Routing the same call volume through EveryInfra's flat-USD read and search endpoints avoids `30x` credit inflation, `100 KB` slice charges, and monthly quota expiration.

| Monthly Production Scenario (`2026-12-20`) | Scrapfly Plan & Projected Spend | EveryInfra Flat-USD Routing | Financial & Operational Delta |
| --- | --- | --- | --- |
| **Light Evaluation (`10K` reads + `10K` search)** | Free (`1K` credits) covers `<35` `30x` scrapes; requires **Discovery `$30.00/mo`** (exhausted at `6,666` `30x` fetches with zero PAYG) | **`$12.50`–`$20.83`** (`10×$0.694 + 10×$0.556` to `$1.389`) | Zero `$30` monthly floor, no balance expiry, no hard `429` stop |
| **Growth Mixed Scrape (`200K` fetches: `60%` `30x`, `40%` `6x` + `50K` search)** | `4.08M` credits exceeds Pro (`1.5M` cap) & Startup (`3.75M` cap incl. `50%` PAYG), forcing **Enterprise `$500.00/mo`** | **`$166.60`–`$208.25`** (`200×$0.694 + 50×$0.556` to `$1.389`) | **~`58%–67%` lower monthly spend (`est.`)** with exact `billing.charged_usd` per call |
| **Burst `1M` Batch (`10%` `404/410` + `20%` `2MB` payloads, `50%` `30x`)** | `15.5M` base credits + `6M` `BINARY` slice credits = **`21.5M` credits**, requiring custom Enterprise tiers (`$1,935+/mo` `est.`) | **`$694.00`** (`1,000 × $0.694` flat read billing; zero `100 KB` slices, `$0` `422` rejects) | Eliminates `30x` multipliers, `404/410` dead-link burn, and PAYG suspension |

AI tooling workflows show a similar operational divide. While Scrapfly ships both a self-hosted Go server ([`scrapfly/scrapfly-mcp`](https://github.com/scrapfly/scrapfly-mcp)) and hosted [MCP Cloud](https://scrapfly.io/docs/mcp/getting-started) (`mcp.scrapfly.io/mcp`), autonomous agents looping over live search and long pages still inherit the underlying `5–100` concurrency slots and `30x` credit burn. Exposing EveryInfra's [`/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools), [`/api/v1/social/catalog`](https://api.everyinfra.com/api/v1/social/catalog), and [OpenAPI 3.1 spec](https://api.everyinfra.com/openapi.json) under a single Bearer key lets agent frameworks cap spend deterministically per tool invocation.

## Fit Boundaries and Production Rollout Checklist

Choosing the right boundary prevents unnecessary rewrites while plugging immediate cost leaks:

1. **Keep Scrapfly** when workloads explicitly depend on stateful remote Cloud Browser sessions over CDP WebSockets, Screenshot API captures, or custom extraction rules already tuned on a `$500+/mo` Enterprise pool.
1. **Route to EveryInfra** when pipelines focus on AI grounding, web and DuckDuckGo search, clean Markdown extraction, site URL mapping, and structured feeds across `138` platforms without monthly commitments or `30x` credit variance.

Run these four checks before shifting production traffic:

- **Strip client-side retries from `401`/`403`/`422`**: Configure workers to retry only `429`, `502`, and `503` transients so `128.8 ms` `HTTP 422` validation blocks never loop and remain `$0.000000`.
- **Offload predictable reads and SERP queries first**: Verify [Web Search API](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) and [Search Read](https://everyinfra.com/en/search/read?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) with the `cURL` commands below to move the `70%–85%` predictable slice off multiplied credit plans.
- **Audit open invoices and `50%` overflow headroom**: Confirm no unpaid draft invoices block downgrading on Scrapfly before cutting monthly plan tiers.
- **Log `id` and `billing.charged_usd` per call**: Reconcile live spend directly from JSON receipts and double-check catalog rates on our [pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2) and [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2).

```bash
# 1. Inspect EveryInfra search tool rates without an API key ($0)
curl -s "https://api.everyinfra.com/api/v1/search/tools" | head -c 1000

# 2. Fetch a live page in Markdown with one Bearer key and verify billing.charged_usd ($0.000694)
curl -s "https://api.everyinfra.com/api/v1/search"   -H "Authorization: Bearer $EVERYINFRA_API_KEY"   -H "Content-Type: application/json"   -d '{"tool":"read","url":"https://scrapfly.io/pricing"}'
```

All third-party rates and billing terms remain subject to each provider's official pricing page.

Verification note: Drafted with AI assistance and reviewed by an engineer against primary documentation and production logs. EveryInfra request IDs, latencies, and USD charges were captured in live probes on `2026-12-20` (`18:13–18:17 SGT`); Scrapfly plans, multipliers, excluded status codes, and billing policies were verified on `2026-12-20` from official published pages.

## References

1. Scrapfly, "Scrapfly Pricing: Web Scraping API Plans & 1,000 Free Credits", verified `2026-12-20`, [https://scrapfly.io/pricing](https://scrapfly.io/pricing)
1. Scrapfly Docs, "Web Scraping API Billing & Cost Calculation (`1/25/+5` credits, `404/410` excluded, `100KB` binary slice)", verified `2026-12-20`, [https://scrapfly.io/docs/scrape-api/billing](https://scrapfly.io/docs/scrape-api/billing)
1. Scrapfly Docs, "Billing Policy & Overview (`50%` PAYG Cap, `$50` Min Top-Up & Cancellation Rules)", verified `2026-12-20`, [https://scrapfly.io/docs/billing](https://scrapfly.io/docs/billing)
1. Scrapfly Docs, "Crawler API Billing (`$0.15–$4.50/1K` Effective Matrix)", verified `2026-12-20`, [https://scrapfly.io/docs/crawler-api/billing](https://scrapfly.io/docs/crawler-api/billing)
1. Scrapfly Docs, "Unblocker (formerly Anti Scraping Protection / ASP) & `$50k/mo` SLA", verified `2026-12-20`, [https://scrapfly.io/docs/scrape-api/unblocker](https://scrapfly.io/docs/scrape-api/unblocker)
1. Scrapfly Docs, "Web Scraping API Getting Started (`155s` Timeout & Meta Headers)", verified `2026-12-20`, [https://scrapfly.io/docs/scrape-api/getting-started](https://scrapfly.io/docs/scrape-api/getting-started)
1. Scrapfly Docs, "Scrapfly Web Scraping API Error Definitions (`billed` Flag & Reject Codes)", verified `2026-12-20`, [https://scrapfly.io/docs/scrape-api/errors](https://scrapfly.io/docs/scrape-api/errors)
1. Scrapfly Docs, "Cloud Browser Captcha Solver (`5–88` Credits Billed Once Started)", verified `2026-12-20`, [https://scrapfly.io/docs/cloud-browser-api/captcha-solver](https://scrapfly.io/docs/cloud-browser-api/captcha-solver)
1. Scrapfly Docs, "Getting Started with Scrapfly MCP Server", verified `2026-12-20`, [https://scrapfly.io/docs/mcp/getting-started](https://scrapfly.io/docs/mcp/getting-started)
1. Scrapfly Legal, "Terms of Service", verified `2026-12-20`, [https://scrapfly.io/terms-of-service](https://scrapfly.io/terms-of-service)
1. GitHub / scrapfly, "`python-scrapfly` Release Tags (`v1.0.0–v2.2.1`, `2026-11-15` to `2026-12-10`)", verified `2026-12-20`, [https://github.com/scrapfly/python-scrapfly/tags](https://github.com/scrapfly/python-scrapfly/tags)
1. GitHub / scrapfly, "`scrapfly-mcp` Repository", verified `2026-12-20`, [https://github.com/scrapfly/scrapfly-mcp](https://github.com/scrapfly/scrapfly-mcp)
1. PyPI, "`scrapfly-sdk` Package Distribution & Async Client Notes", verified `2026-12-20`, [https://pypi.org/project/scrapfly-sdk/](https://pypi.org/project/scrapfly-sdk/)
1. EveryInfra, "Search Tools Rate Catalog (`/api/v1/search/tools`)", read `2026-12-20`, [https://api.everyinfra.com/api/v1/search/tools](https://api.everyinfra.com/api/v1/search/tools)
1. EveryInfra, "Public Social & Search Catalog (`/api/v1/social/catalog`)", read `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog](https://api.everyinfra.com/api/v1/social/catalog)
1. EveryInfra, "OpenAPI 3.1 Specification", read `2026-12-20`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. PyPI, "`httpx` (`v0.29.0`, `2026-11-26`)", verified `2026-12-20`, [https://pypi.org/project/httpx/](https://pypi.org/project/httpx/)
1. GitHub / Microsoft, "`playwright` Releases (`v1.66.1`, `2026-12-18`)", verified `2026-12-20`, [https://github.com/microsoft/playwright/releases](https://github.com/microsoft/playwright/releases)
1. IETF RFC 9110, "HTTP Semantics", [https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)
1. IETF RFC 9457, "Problem Details for HTTP APIs", [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)
1. DataForSEO, "US Keyword CPC Telemetry (`scrapfly pricing` `$17.24 CPC`, `LOW`)", queried `2026-12-20`, [https://api.dataforseo.com/](https://api.dataforseo.com/)

### Free Zero-Login Migration & TCO Utilities (MIT Open-Source)

Benchmark migration savings and test endpoint payloads locally in-browser with zero account setup:
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — calculate true USD TCO vs. fixed monthly seat plans.
- **[AI Crawler `robots.txt` & `llms.txt` Checker](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html)** — audit AI crawler access rules and `/llms.txt` readiness.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — translate brittle cURL commands into normalized JSON / MCP workflows ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Scrapfly Pricing (2026): 30x Credit Math & Alternatives](https://everyinfra.com/en/blog/scrapfly-pricing-alternatives). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

**Compare live schemas & per-call costs:** [Open Web API](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2&utm_content=bottom) · [Pay-per-call Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b2&utm_content=bottom)
