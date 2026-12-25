---
title: "Crawl4AI Pricing Hikes, Scraping Fish Shutdown & Firecrawl /extract 410 Migration"
slug: scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration
canonical_url: https://everyinfra.com/en/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration
hashnode_url: https://everyinfra.hashnode.dev/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration
synced_at: 2026-12-23T03:10:06+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Crawl4AI Pricing Hikes, Scraping Fish Shutdown & Firecrawl /extract 410 Migration](https://everyinfra.com/en/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **中文完整版:** [everyinfra.com/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration](https://everyinfra.com/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration](https://everyinfra.com/es/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration](https://everyinfra.com/ja/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
> - **Free Zero-Login Utility:** [Firecrawl v1-to-EveryInfra Migrator](https://everyinfra.github.io/everyinfra-browser-extension/firecrawl-v1-to-everyinfra-migrator.html?ref=c1-hashnode-c-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)

Three separate vendor disruptions hit web extraction pipelines across sixteen days in December 2026: Scraping Fish permanently shut down on December 5 (`17:00 UTC`), Crawl4AI Cloud raised real-browser and hard-site billing multipliers by `+50%` to `+60%` on December 8, and Firecrawl permanently terminated `/extract` on December 17 (`15:00 UTC`) with `HTTP 410 Gone`. **EveryInfra** replaces brittle single-vendor scraping stacks with a predictable two-stage architecture—retrieving clean Markdown via `POST https://api.everyinfra.com/api/v1/search` (`tool="read"`, `"crawl"`, `"semantic"`, or `"harvest"`) at a flat `$0.6944 / 1K` USD (`$0.000694` per call), then parsing strict JSON schemas through `POST /api/v1/chat/completions`—backed by a non-expiring `$10` minimum deposit on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and unified access alongside [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), [`/ai-answers-api`](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), and the API [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4).

Commercial demand across US search telemetry on December 22, 2026 reflects how abruptly teams are re-evaluating their data stacks: `crawl4ai` records **`2,900` monthly US searches** at **`$14.85` CPC** (`LOW` competition), while `firecrawl alternative` logs **`320` monthly US searches** at **`$25.65` CPC** (`MEDIUM` competition). Live gateway telemetry verified on December 22, 2026 (`00:47` Singapore time, `SGT`) via [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) shows EveryInfra serving **`145` platforms**, **`1,274` capabilities**, and **`17` search tools** under a single Bearer key, with flat catalog list pricing and non-expiring single top-up bonuses (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`). For broader multi-provider benchmarks and legacy v1 endpoint breakage, pair this migration runbook with our [Firecrawl alternatives pricing breakdown](https://everyinfra.com/en/blog/firecrawl-alternatives?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [Firecrawl v1 HTTP 410 migration analysis](https://everyinfra.com/en/blog/firecrawl-v1-http-410-migration-alternative?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4).

```text
#!/usr/bin/env python3
"""Two-stage Python 3 migration replacing Scraping Fish, Crawl4AI Cloud & Firecrawl /extract."""
import json
import os
import time
import requests

API_BASE = "https://api.everyinfra.com/api/v1"
API_KEY = os.environ["EVERYINFRA_API_KEY"]
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "everyinfra-dec2026-migrator/1.0",
}


def post_gateway(path: str, payload: dict, timeout_s: int = 60, max_retries: int = 3) -> dict:
    """Execute sync POST; abort immediately on HTTP 401/410/422, backoff only on 429/503."""
    url = f"{API_BASE}{path}"
    for attempt in range(max_retries):
        resp = requests.post(url, headers=HEADERS, json=payload, timeout=timeout_s)
        if resp.status_code in (400, 401, 402, 410, 422):
            raise RuntimeError(f"Non-retryable HTTP {resp.status_code}: {resp.text}")
        if resp.status_code in (429, 503) and attempt + 1 < max_retries:
            wait_s = int(resp.headers.get("Retry-After") or (2 ** (attempt + 1)))
            time.sleep(min(wait_s, 30))
            continue
        resp.raise_for_status()
        return resp.json()
    raise RuntimeError(f"Exhausted retries calling {path}")


def read_and_extract_json(target_url: str, schema_instruction: str) -> dict:
    """Stage 1: flat $0.000694 Markdown read; Stage 2: OpenAI-compatible structured JSON."""
    doc = post_gateway("/search", {"tool": "read", "params": {"url": target_url}}, timeout_s=60)
    results = doc.get("results") or []
    if not results:
        raise ValueError(f"No content returned for {target_url}")

    markdown = results[0].get("content", "")
    charged = (doc.get("billing") or {}).get("charged_usd")

    ai_resp = post_gateway(
        "/chat/completions",
        {
            "model": "gemini-flash-lite",
            "temperature": 0,
            "max_tokens": 300,
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"{schema_instruction}\n"
                        "Return valid JSON only without markdown fences.\n\n"
                        f"{markdown[:12000]}"
                    ),
                }
            ],
        },
        timeout_s=75,
    )
    raw_json = ai_resp["choices"][0]["message"]["content"]
    return {
        "source_url": target_url,
        "read_request_id": doc.get("id"),
        "read_charged_usd": charged,
        "ai_completion_id": ai_resp.get("id"),
        "extracted": json.loads(raw_json),
    }


def crawl_and_discover(seed_url: str, semantic_query: str) -> dict:
    """Batch site crawl (up to 20 pages for $0.000694) + semantic URL discovery ($0.000694)."""
    batch = post_gateway("/search", {"tool": "crawl", "params": {"url": seed_url, "num": 5}}, timeout_s=60)
    refs = post_gateway("/search", {"tool": "semantic", "params": {"q": semantic_query, "num": 5}}, timeout_s=60)
    return {"crawled_pages": batch.get("results") or [], "semantic_hits": refs.get("results") or []}


if __name__ == "__main__":
    output = read_and_extract_json(
        "https://developers.google.com/custom-search/v1/overview",
        'Extract JSON with keys {"sunset_date": string, "price_per_1k_usd": number, "daily_cap": number}.',
    )
    print(json.dumps(output, indent=2))
```

Separating Markdown retrieval from schema extraction resolves both halves of the December 2026 cost spike in one codebase. Stage 1 calls [`/search/read`](https://everyinfra.com/en/search/read?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.000694` flat per call, regardless of JavaScript rendering or anti-bot fallback), [`/search/crawl`](https://everyinfra.com/en/search/crawl?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (up to `20` pages per `$0.000694` call), or [`/search/semantic`](https://everyinfra.com/en/search/semantic?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.000694` per natural-language discovery query), while reserving [`/search/harvest`](https://everyinfra.com/en/search/harvest?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.000694`) for difficult targets requiring explicit field extraction. Stage 2 sends truncated Markdown (`<= 45,000` characters per request) to [`POST /api/v1/chat/completions`](https://api.everyinfra.com/api/v1/chat/completions), which carries `$0.00` additional balance deduction for funded accounts (`gemini-flash-lite` completed `chatcmpl-6958057889cd4043` in `33.4 s`, so configure `timeout >= 60 s`).

![Horizontal bar chart comparing USD cost per 1,000 pages verified December 22, 2026 at 00:47:46 SGT after Scraping Fish closure and Crawl4AI December 8 multiplier hikes: EveryInfra /search read at $0.694/1K and EveryInfra /search crawl at $0.694/1K versus Crawl4AI Starter browser page at $0.800/1K (+60% hike to 0.8 unit), Crawl4AI Builder hard site at $2.376/1K (+50% hike to 3 units), and Crawl4AI Starter hard site at $3.000/1K (+50% hike to 3 units).](https://everyinfra.com/articles/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration/fig-01-churn-tco-comparison.light.svg)

*Dec 22, 2026 verified USD per 1,000 pages (bar chart) following Scraping Fish's Dec 5 shutdown and Crawl4AI Cloud's Dec 8 unit multiplier increases.*

| Extraction Vendor (`2026-12-22` Verified) | December 2026 Breaking Event | Billing Unit & Effective Rate per 1K Pages | Subscription Expiry & Rollover | Migration Status & Code Impact |
| --- | --- | --- | --- | --- |
| **EveryInfra `/search` + `/chat/completions`** ([Tools](https://api.everyinfra.com/api/v1/search/tools)) | Stable `POST` REST contract; `HTTP 422` guard (`$0.00`) | `read`, `crawl`, `semantic`, `harvest` flat **`$0.6944 / 1K`**; `/chat/completions` `$0.00` extra when funded | **`$10` min top-up**, `$0/mo` recurring, balance never expires | Drop-in `requests` REST pipeline; `145` platforms under one Bearer token |
| **Scraping Fish** ([Vendor Tracker](https://crawlfolio.com/data/vendor-changes/)) | **Permanent closure Dec 5, 2026 (`17:00 UTC`)** | Service offline; pack renewals stopped; domain unreachable Dec 8–22 | Existing pack balances terminated at shutdown | Dead dependency; immediate replacement required in all worker queues |
| **Crawl4AI Cloud** ([Pricing](https://crawl4ai.com/pricing)) | **Dec 8 multiplier hikes**: browser `0.5->0.8` (`+60%`), hard `2->3` (`+50%`) | Plain `$0.10/1K` Starter (`$10/mo`); Browser **`$0.800/1K`** Starter; Hard site **`$2.376/1K`** Builder (`$99/mo`) / **`$3.000/1K`** Starter | Monthly subscription allowance (`10K–750K` units); resets monthly | Effective browser/hard-site quota cut by `33.3%–37.5%` under identical monthly price |
| **Firecrawl `/extract` -> `/v2/scrape` JSON** ([Pricing](https://firecrawl.dev/pricing)) | **`/extract` permanently `HTTP 410 Gone` Dec 17 (`15:00 UTC`)** | Basic scrape `$0.99/1K` (`Standard $99/mo`) / `$1.267/1K` (`Hobby $19/mo`); JSON option adds `+4` units = **`$4.95/1K`** Standard / **`$6.33/1K`** Hobby | Monthly reset (`Scale $749/mo` allows `1`-month carryover only) | `POST /v1/extract`, `POST /v2/extract`, and `GET /extract/{id}` fail with `ENDPOINT_REMOVED` |

> **Verified December 22, 2026 Vendor Churn & Live Production Summary**
>
> - **Scraping Fish (`Dec 5, 17:00 UTC`)**: Permanently offline with pack sales halted; any live pipeline hitting its endpoint now faces connection timeouts or DNS failure.
> - **Crawl4AI Cloud (`Dec 8`)**: Monthly plan fees stayed flat (`$10` Starter / `$99` Builder / `$499` Scale), yet raising browser usage from `0.5` to `0.8` units (`+60%`) and hard-site usage from `2` to `3` units (`+50%`) lifted Starter browser cost to **`$0.800 / 1K`**, Builder hard sites to **`$2.376 / 1K`**, and Starter hard sites to **`$3.000 / 1K`**.
> - **Firecrawl `/extract` (`Dec 17, 15:00 UTC`)**: Pull request `#5998` deleted the `/extract` controllers, queues, and storage layers so all `v1`/`v2` extract endpoints immediately return `HTTP 410 Gone` ahead of auth and rate limits; shifting to `/v2/scrape` JSON incurs a `+4` unit surcharge (`5` units/page, or `$4.95 / 1K` on Standard). All third-party rates and terms remain subject to each vendor's official pricing page.
> - **Live OVH EveryInfra Receipts (`2026-12-22 00:47:46 SGT`)**: `read` (`req_92da68ba5acc46f5`), `crawl` (`req_217719518df04c18`), and `semantic` (`req_09457ff7d6264cce`) all succeeded with `HTTP 200` at **`$0.000694`** each, invalid empty `read` (`req_bee25e2135834047`) returned `HTTP 422 missing_param` at `$0.00`, and `gemini-flash-lite` (`chatcmpl-6958057889cd4043`) parsed strict JSON in `33.4 s`.

## OVH Production Gateway Snapshot and Pre-Billing Error Isolation

Every EveryInfra benchmark figure reported in this guide originates from live production requests executed against `api.everyinfra.com` on **December 22, 2026 at `00:47:46` SGT**, verified directly against the unauthenticated [`/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) catalog and [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json). Notice that unlike legacy endpoints that fail silently or consume paid units on malformed payloads, EveryInfra validates required parameters in `<150 ms` before dispatching downstream workers.

![Screenshot of four live OVH production API response cards captured December 22, 2026 at 00:47:46 SGT showing EveryInfra POST /api/v1/search read HTTP 200 in 7,060.6 ms at $0.000694 (req_92da68ba5acc46f5), crawl HTTP 200 in 1,010.2 ms at $0.000694 (req_217719518df04c18), semantic HTTP 200 in 6,319.4 ms at $0.000694 (req_09457ff7d6264cce), and empty-parameter read rejected with HTTP 422 missing_param in 149.4 ms at $0.000000 (req_bee25e2135834047).](https://everyinfra.com/articles/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration/img-01-ovh-live-receipts.webp)

*Live December 22, 2026 00:47:46 SGT OVH gateway verification snapshot across read, crawl, semantic discovery, and $0.00 HTTP 422 validation.* [EveryInfra Search API OVH Receipts](https://everyinfra.com/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)

Splitting input validation from downstream browser execution keeps runaway worker queues from draining account balances during schema migrations or bad deploys. In the snapshot above, every successful retrieval returns normalized `billing.charged_usd` and `quota.remaining` envelopes alongside `request_id` audit markers, while missing-parameter payloads halt inside the gateway layer before touching upstream fetchers.

## Verified OVH Receipt Ledger and Payload Boundaries

Inspecting the five captured receipts alongside [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) HTTP semantics and [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) Problem Details responses yields concrete retry and concurrency rules for production wrappers:

| OVH Live Probe (`2026-12-22 00:47:46 SGT`) | Endpoint & Submitted Payload | HTTP Status & Latency | Request ID & Billed USD | Returned Keys & Operational Takeaway |
| --- | --- | --- | --- | --- |
| **Single-Page Markdown Read** | `POST /api/v1/search` (`tool="read"`, `url="https://developers.google.com/custom-search/v1/overview"`) | `HTTP 200` · `7,060.6 ms` | `req_92da68ba5acc46f5` · **`$0.000694`** | `1` document (`content`, `title`, `url`); replaces Scraping Fish & basic `/scrape` |
| **Multi-Page Site Crawl** | `POST /api/v1/search` (`tool="crawl"`, `url="https://everyinfra.com/en/docs"`, `num=2`) | `HTTP 200` · `1,010.2 ms` | `req_217719518df04c18` · **`$0.000694`** | `2` full Markdown docs (`content`, `title`, `url`); supports up to `num=20` per call |
| **Semantic Source Discovery** | `POST /api/v1/search` (`tool="semantic"`, `q="Firecrawl extract endpoint deprecated HTTP 410 migration"`, `num=5`) | `HTTP 200` · `6,319.4 ms` | `req_09457ff7d6264cce` · **`$0.000694`** | `5` hits led by `firecrawl/firecrawl#5998` (`snippet`, `title`, `url`) |
| **Pre-Billing `422` Guard** | `POST /api/v1/search` (`tool="read"`, `params={}`) | `HTTP 422` · `149.4 ms` | `req_bee25e2135834047` · **`$0.00`** | `code="missing_param"`, `param="url"`, `retryable=false` per RFC 9457 |
| **AI Schema Extraction** | `POST /api/v1/chat/completions` (`model="gemini-flash-lite"`, `temperature=0`) | `HTTP 200` · `33.4 s` | `chatcmpl-6958057889cd4043` · `$0.00` extra when topped up | Strict JSON parsed from Markdown; set client timeout `>= 60 s` |

Inspecting those five receipts highlights two engineering rules grounded in [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) HTTP semantics and [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) Problem Details responses. First, distinguish non-retryable `4xx` responses (`401`, `402`, `410`, `422`) from transient `429` or `503` congestion inside every retry loop. When our probe submitted `{}` to `tool="read"`, the gateway answered in `149.4 ms` with `"code": "missing_param"`, `"fault": "request"`, `"retryable": false`, and `"next_steps": ["Add the required url. Nothing was charged."]`—preventing typo-driven retry storms from draining account balances. By contrast, calling a removed third-party `/extract` route returns `HTTP 410 Gone` (`ENDPOINT_REMOVED`), which means retry loops that naively retry all `4xx/5xx` failures waste compute and block worker pools indefinitely.

Second, pay attention to payload boundaries and model throughput limits on `POST /api/v1/chat/completions`. Per the live [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json) and `/api/v1/models` registry, funded accounts access both `gemini-3.6-flash` (default) and `gemini-flash-lite` at `$0.00` extra balance deduction, subject to a strict `45,000`-character message ceiling (`HTTP 422 input_too_large` if exceeded) and per-account rate limits scaled by cumulative deposit (`50 req/min` and `5` in-flight under `$100`; `500 req/min` and `50` in-flight at `$100+`; `5,000 req/min` and `500` in-flight at `$500+`). Whenever long documentation exceeds `45,000` characters, split Markdown along heading boundaries before calling `/chat/completions`, or inspect page structure first with [`/search/map`](https://everyinfra.com/en/search/map?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.000694` up to `200` URLs) so workers fetch only relevant subpages.

```bash
# 1. Inspect live search tools & unit pricing without spending balance
curl -fsS https://api.everyinfra.com/api/v1/search/tools | head -c 500

# 2. Fetch clean page Markdown ($0.000694 flat)
curl -fsS https://api.everyinfra.com/api/v1/search \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"read","params":{"url":"https://docs.firecrawl.dev/migrating-from-extract"}}'

# 3. Run multi-page crawl batch up to 20 pages ($0.000694 flat)
curl -fsS https://api.everyinfra.com/api/v1/search \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"crawl","params":{"url":"https://everyinfra.com/en/docs","num":2}}'
```

## Scraping Fish Closure and Crawl4AI Cloud December 8 Multiplier Math

Why did December 2026 expose so many scraping architectures at once? Both vendor failures trace back to proxy economics and variable per-page multipliers. According to the [Crawlfolio Web Data Vendor Changes tracker](https://crawlfolio.com/data/vendor-changes/), **Scraping Fish** announced its permanent shutdown effective **December 5, 2026 at `17:00 UTC`**, immediately halting new pack purchases and discontinuing API traffic thereafter (verified unreachable across December 8–22 checks). Teams that built residential/mobile proxy fallbacks solely around Scraping Fish endpoints had zero graceful failover path unless their HTTP wrapper separated target URL discovery from page rendering.

Three days later on **December 8, 2026**, **Crawl4AI Cloud** kept its headline subscription price tags unchanged while sharply increasing how many plan units real-world targets consume. On [Crawl4AI's official pricing page](https://crawl4ai.com/pricing), monthly plans still advertise Free at `$0/mo` (`1,000` units, `10 req/min`, `2` concurrent), Starter at **`$10/mo`** (`$100/yr`, `10,000` units, `120 req/min`, `10` concurrent, `$1.00/1K` extra units), Builder at **`$99/mo`** (`$990/yr`, `125,000` units, `600 req/min`, `27` concurrent, `$0.79/1K` extra units), and Scale at **`$499/mo`** (`$4,990/yr`, `750,000` units, `1,500 req/min`, `50` concurrent, `$0.67/1K` extra units). Those advertised "up to `100,000` / `1,250,000` / `7,500,000` pages" headline numbers assume every URL resolves as a plain static HTML page costing **`0.1` unit** (`$0.10/1K` on Starter).

Once pages require JavaScript execution or anti-bot evasion, the December 8 multiplier adjustments transform the real bill:

- **Real-browser pages jumped `+60%` (`0.5 -> 0.8` unit/page)**: On Starter (`$10` for `10,000` units), capacity dropped by `37.5%` from `20,000` pages (`$0.500/1K`) down to **`12,500` pages (`$0.800/1K`)**—already `15.3%` costlier per page than EveryInfra `read` (`$0.694/1K`) and far above multi-page `crawl` batches (`$0.0347/1K` at `20` pages per call).
- **Hard-to-access sites jumped `+50%` (`2 -> 3` units/page)**: On Builder (`$99` for `125,000` units, `$0.792/1K` units), a hard-site page rose from `$1.584/1K` to **`$2.376/1K`** (`41,666` pages/month instead of `62,500`, a `33.3%` cut). On Starter (`$10/mo`), `10,000` units yield just **`3,333` hard-site pages (`$3.000/1K`)**.
- **Self-hosting Crawl4AI shifts infrastructure and CVE patching onto engineering**: While [Crawl4AI on GitHub](https://github.com/unclecode/crawl4ai) and [PyPI (`Crawl4AI`)](https://pypi.org/project/Crawl4AI/) remain open source under Apache-2.0 (with an attribution requirement), the [Crawl4AI self-hosting guide](https://docs.crawl4ai.com/core/self-hosting/) specifies at least `4 GB` RAM and `--shm-size=1g` per Playwright container on port `11235`. As documented in [Crawlfolio's four-way Crawl4AI vs Firecrawl audit](https://crawlfolio.com/crawl4ai-vs-firecrawl/), teams running self-hosted containers also absorbed recurring 2026 security releases—including `v0.8.7` (hardcoded JWT secret RCE fix), `v0.8.8`/`v0.8.9` (SSRF fixes), and `v0.9.3` (`5` security advisories and `33` fixes)—plus residential proxy procurement.

Switching retrieval to EveryInfra [`/search/read`](https://everyinfra.com/en/search/read?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and [`/search/crawl`](https://everyinfra.com/en/search/crawl?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) eliminates per-domain tier surprises: every completed `read` call costs `$0.000694` regardless of headless browser fallback, every `crawl` call returns up to `20` pages for `$0.000694`, and topped-up USD balances never expire at month-end.

## Firecrawl /extract HTTP 410 Gone, PR #5998, and Multi-Format Surcharges

Teams migrating away from Firecrawl face a harder breaking change than simple URL renaming. According to [`docs.firecrawl.dev/migrating-from-extract`](https://docs.firecrawl.dev/migrating-from-extract) and [GitHub PR `#5998`](https://github.com/firecrawl/firecrawl/pull/5998) (`feat(api)!: remove /v1/extract and /v2/extract`, authored by `mogery` and verified live in our semantic receipt `req_09457ff7d6264cce`), Firecrawl terminated `/extract` on Free plans on **December 10, 2026** and enforced permanent shutdown across all tiers on **December 17, 2026 at `15:00 UTC`**.

Looking inside PR `#5998` explains why legacy workflows cannot be patched with header tweaks or fallback flags: the pull request removed the extract controllers, request/response schemas, `lib/extract` pipeline (`fire-0`), extract Redis/Bigtable/GCS state, extract worker roles, and extract webhooks entirely, wiring `POST /v1/extract`, `GET /v1/extract/:jobId`, `POST /v2/extract`, and `GET /v2/extract/:jobId` to answer **`HTTP 410 ENDPOINT_REMOVED`** before authentication, rate limiting, or balance checks even execute. That matches our [Firecrawl v1 HTTP 410 migration analysis](https://everyinfra.com/en/blog/firecrawl-v1-http-410-migration-alternative?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), where `POST /v1/scrape` and `POST /v1/crawl` simultaneously began failing with `410` on December 17.

Following Firecrawl's recommended migration path—rewriting `/extract` workloads into `/v2/scrape` with `{"type": "json"}` formats (referenced in [Firecrawl Scrape API docs](https://docs.firecrawl.dev/api-reference/endpoint/scrape) and [Firecrawl Extract legacy docs](https://docs.firecrawl.dev/features/extract))—triggers steep unit multipliers under [Firecrawl's billing rules](https://docs.firecrawl.dev/billing) and [pricing schedule](https://firecrawl.dev/pricing) (updated December 21, 2026):

- **JSON format adds `+4` units per page (`5` units total)**: On Hobby (`$19/mo` for `15,000` monthly units, `$1.267/1K` base), JSON scraping costs **`$6.333 / 1K` pages**. On Standard (`$99/mo` for `100,000` units, `$0.99/1K` base), JSON scraping rises `5x` to **`$4.950 / 1K`**.
- **Modifiers stack additively across Scrape, Crawl, and Search**: Combining JSON (`+4`) with Zero Data Retention (`+1`) bills `6` units/page (`$5.94/1K` on Standard); combining JSON (`+4`) with PII redaction (`+4`) bills `9` units/page (`$8.91/1K` on Standard); and `404` or `500` target responses still consume units because Firecrawl returns the error document (`401`/`403`/`429` do not consume units).
- **Rate limits and non-rollover monthly pools**: Hobby caps `/crawl` at `20 req/min` and `5` concurrent browsers ([rate-limits docs](https://docs.firecrawl.dev/rate-limits)), while unused monthly units reset every cycle on Free, Hobby, Standard, and Growth (only Scale at `$749/mo` carries unused units for one additional month). Self-hosting Firecrawl's AGPL-3.0 stack demands five coordinated services (`api`, `playwright-service`, `redis`, `rabbitmq`, `postgres`) while omitting Fire-engine anti-bot routing, screenshots, and page actions.

Where teams originally relied on `/extract`'s `enableWebSearch=true` mode to discover unknown URLs before pulling structured fields, EveryInfra unbundles discovery cleanly into explicit single-purpose routes: run [`/search/semantic`](https://everyinfra.com/en/search/semantic?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.6944/1K`) or [`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`web/search` capability on [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), `$0.001389` per call with explicit `country`, `language`, and `page` targeting for `10` organic SERP links), then pass curated URLs into [`/search/read`](https://everyinfra.com/en/search/read?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) or [`/search/harvest`](https://everyinfra.com/en/search/harvest?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`$0.000694`). Teams tracking how AI engines cite migrated pages can also append [`/ai-answers-api/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`ai_answers/answer` on [`/ai-answers-api`](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), `$0.00125` per prompt-engine row across ChatGPT, Gemini, Google AI Mode, Copilot, Google AI Overview, and Perplexity) under the exact same Bearer key.

## Monthly Cost Modeling, Pricing Matrix, and Four-Step Cutover

Translating per-unit rates into realistic December 2026 monthly production workloads reveals exactly where subscription plans leak cash and where pay-as-you-go REST wins. Below we model two common extraction profiles using only verified `2026-12-22` rates (reminder: third-party plan limits, overage packs, and multipliers remain governed by each vendor's official pricing page).

First, model a **growth SaaS monitoring pipeline**: **`10,000` browser-rendered pages + `5,000` structured JSON extractions + `2,000` hard-site pages per month (`17,000` total pages, with `20%` grouped as multi-page docs crawls)**.

- **Crawl4AI Cloud (post-Dec 8 multipliers)**: `10,000 × 0.8` (`8,000` units) + `5,000 × 0.8` (`4,000` units) + `2,000 × 3` (`6,000` units) = **`18,000` monthly units** (before running any external LLM extraction on the `5,000` JSON pages). That exceeds Starter's `10,000`-unit cap (`$10` base + `$8` extra `8,000` units = **`$18.00/mo`** plus separate LLM API fees, and capped at `10` concurrent browsers) or pushes teams onto Builder at **`$99.00/mo`**.
- **Firecrawl Cloud (`Standard $99/mo`, post-Dec 17 `/extract` removal)**: `12,000` non-JSON scrapes (`12,000` units) + `5,000` JSON scrapes (`5,000 × 5 = 25,000` units) = **`37,000` units**. Because `37,000` units exceed Hobby's `15,000` monthly allowance, the workload steps into **Standard (`$99.00/mo` for `100,000` units)**, where `63,000` unused monthly units expire at cycle reset.
- **EveryInfra Synchronous REST**: Even treating every single one of the `17,000` URLs as an individual `read` call (`17,000 × $0.00069444`) equals **`$11.81/mo`**, with `POST /api/v1/chat/completions` (`gemini-flash-lite` / `gemini-3.6-flash`) extracting the `5,000` JSON records at **`$0.00` incremental balance deduction** for funded accounts (`500 req/min` once cumulative top-ups reach `$100`). If `20%` (`3,400` pages) are documentation/catalog hubs batched via `crawl` (`10` pages/call = `340` calls = `$0.24`), monthly cash spend drops to **`$9.68`**—fitting inside a single non-expiring **`$10` minimum deposit**.

Second, scale to a **high-volume research pipeline (`100,000` browser pages + `20,000` JSON extractions + `10,000` hard-site pages/month = `130,000` pages)**:

- **Crawl4AI Cloud**: `100,000 × 0.8` (`80,000`) + `20,000 × 0.8` (`16,000`) + `10,000 × 3` (`30,000`) = **`126,000` units**, exceeding Builder (`$99/mo` `125,000` units + `$0.79` overage = **`$99.79/mo`** plus separate LLM extraction costs).
- **Firecrawl Cloud**: `110,000 × 1` (`110,000`) + `20,000 × 5` (`100,000`) = **`210,000` units**, exceeding Standard (`100,000` units) and requiring **Growth (`$399.00/mo` for `500,000` units)** where `290,000` units expire unspent each month.
- **EveryInfra Synchronous REST**: `130,000` flat `read` calls cost **`$90.28`** before batching (`$0.00069444 × 130,000`), with JSON parsing via `/chat/completions` (`gemini-flash-lite`) adding `$0.00` extra on funded accounts (`$90.28` list spend, funded even further when pairing a `$100 -> +$10` or larger single top-up bonus with non-expiring wallet credit), and `$0/mo` in idle months.

| Architecture Selection Matrix (`2026-12-22`) | EveryInfra (`/search` + `/chat/completions`) | Crawl4AI Cloud / Self-Hosted | Firecrawl Cloud (`/v2/scrape` + JSON) |
| --- | --- | --- | --- |
| **Best Fit Workload** | Multi-vendor churn cutover, variable monthly volume, `$10` entry, `145` total data platforms under one key | Python teams running mostly plain `0.1`-unit pages or maintaining Apache-2.0 Docker infra (`4 GB+` RAM) | Teams heavily invested in Firecrawl v2 interactive browser sandboxes or Scale-tier queues |
| **Hard-Site & Browser Volatility** | Flat **`$0.6944 / 1K`** across `read`, `crawl`, `semantic`, `harvest` | Browser **`0.8` unit (`$0.800/1K` Starter)**; hard site **`3` units (`$2.376/1K` Builder / `$3.000/1K` Starter)** | JSON adds **`+4` units** (`5` units/page = **`$4.95/1K`** Standard) |
| **Error & Quota Protection** | `HTTP 422` rejected `<150 ms` at **`$0.00`**; balance never expires | Failed calls cost `0`; monthly plan units reset monthly | `401`/`403`/`429` cost `0`; `404`/`500` cost `1` unit; monthly units reset (except Scale `1`-mo) |
| **Discovery & Ecosystem Scope** | Same Bearer token runs [`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`web/search`), [`/ai-answers-api/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) (`ai_answers/answer`), and `145` platforms | `109` hosted tools; self-host limited to single container (`11235`) | Search costs `2` units / `10` results; `/extract` permanently `HTTP 410` |

Execute this four-step cutover plan to retire dead endpoints cleanly before holiday traffic or January billing resets:

1. **Audit codebase routes and verify schemas**: Search repositories for `scrapingfish.com`, `/v1/extract`, `/v2/extract`, and `crawl4ai` multiplier assumptions, inspect [`/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) and [OpenAPI 3.1](https://api.everyinfra.com/openapi.json), then review single top-up bonus tiers on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) and generate an API key in [`/docs#quickstart`](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4#quickstart).
1. **Deploy the fail-fast `410/422` HTTP wrapper**: Replace proprietary SDK clients with standard `requests` calls targeting `POST /api/v1/search`, ensuring `400/401/402/410/422` errors terminate immediately without retries and only `429/503` back off via `Retry-After`.
1. **Split Markdown retrieval from schema parsing**: Route single URLs through [`/search/read`](https://everyinfra.com/en/search/read?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), multi-page docs through [`/search/crawl`](https://everyinfra.com/en/search/crawl?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), complex targets through [`/search/harvest`](https://everyinfra.com/en/search/harvest?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), and JSON formatting through `POST /api/v1/chat/completions` (`model="gemini-flash-lite"`, `timeout >= 60 s`, chunked under `45,000` chars).
1. **Extend discovery and monitor spend in real time**: Replace deprecated `enableWebSearch` extraction hooks with [`/search/semantic`](https://everyinfra.com/en/search/semantic?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), [`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), and [`/ai-answers-api/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4), logging `billing.charged_usd` and `quota.remaining.amount` from every gateway response while tracking ongoing limits on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4).

Verification note: Drafted with AI assistance and verified by engineering staff on `2026-12-22` SGT. EveryInfra live telemetry (`145` platforms, `1,274` capabilities, `17` search tools) and all OVH production receipts (`req_92da68ba5acc46f5`, `req_217719518df04c18`, `req_09457ff7d6264cce`, `req_bee25e2135834047`, and `chatcmpl-6958057889cd4043`) were captured directly on `2026-12-22` (`00:47:46` SGT). Scraping Fish shutdown records, Crawl4AI Cloud December 8 unit adjustments, Firecrawl `/extract` HTTP `410` retirement docs and PR `#5998`, and US DataForSEO search demand metrics were verified on `2026-12-22`; all third-party fees, quotas, and conditions remain subject to each vendor's official pricing page.

## References

1. EveryInfra, "Unified Search REST Endpoint (`read`, `crawl`, `semantic`, `harvest`, `map`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/search
1. EveryInfra, "Search Tools Catalog & Live USD Pricing", verified December 22, 2026, https://api.everyinfra.com/api/v1/search/tools
1. EveryInfra, "OpenAI-Compatible Chat Completions Endpoint", verified December 22, 2026, https://api.everyinfra.com/api/v1/chat/completions
1. EveryInfra, "Live Platform Telemetry (`145` platforms, `1,274` capabilities, `17` search tools)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. EveryInfra, "Web Search Platform Catalog (`web/search`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=web
1. EveryInfra, "AI Answers Platform Catalog (`ai_answers/answer`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers
1. Firecrawl Docs, "Migrating from `/extract` (Free Removal Dec 10, Permanent `410 Gone` Dec 17, 2026 15:00 UTC)", accessed December 22, 2026, https://docs.firecrawl.dev/migrating-from-extract
1. GitHub (`firecrawl/firecrawl`), "Pull Request #5998: `feat(api)!: remove /v1/extract and /v2/extract`", accessed December 22, 2026, https://github.com/firecrawl/firecrawl/pull/5998
1. Firecrawl Docs, "Migrate from v1 to v2 (`HTTP 410 ENDPOINT_REMOVED` & Mapping)", accessed December 22, 2026, https://docs.firecrawl.dev/migrate-to-v2
1. Firecrawl Docs, "Billing, Unit Surcharges (`+4` JSON), and Failed Request Rules", accessed December 22, 2026, https://docs.firecrawl.dev/billing
1. Firecrawl Docs, "Rate Limits & Concurrent Browser Tiers", accessed December 22, 2026, https://docs.firecrawl.dev/rate-limits
1. Firecrawl Docs, "Scrape Endpoint Reference (`/v2/scrape` JSON Format)", accessed December 22, 2026, https://docs.firecrawl.dev/api-reference/endpoint/scrape
1. Firecrawl Docs, "Legacy `/extract` Feature Overview", accessed December 22, 2026, https://docs.firecrawl.dev/features/extract
1. Firecrawl, "Plans & Pricing (Effective December 21, 2026)", accessed December 22, 2026, https://firecrawl.dev/pricing
1. Crawl4AI, "Crawl4AI Cloud Pricing (`0.1` Plain / `0.8` Browser / `3` Hard Site Units)", accessed December 22, 2026, https://crawl4ai.com/pricing
1. Crawl4AI Docs, "Self-Hosting Guide (`>=4 GB` RAM, `--shm-size=1g`, Port `11235`)", accessed December 22, 2026, https://docs.crawl4ai.com/core/self-hosting/
1. GitHub (`unclecode/crawl4ai`), "Crawl4AI Open-Source Repository (Apache-2.0)", accessed December 22, 2026, https://github.com/unclecode/crawl4ai
1. PyPI, "`Crawl4AI` Package Distribution", accessed December 22, 2026, https://pypi.org/project/Crawl4AI/
1. Crawlfolio, "Web Data Vendor Changes: Scraping Fish Dec 5 Shutdown & December 2026 Log", accessed December 22, 2026, https://crawlfolio.com/data/vendor-changes/
1. Crawlfolio, "Crawl4AI vs Firecrawl: All Four Ways to Run Them (Rechecked Dec 8 & Dec 22, 2026)", accessed December 22, 2026, https://crawlfolio.com/crawl4ai-vs-firecrawl/
1. DataForSEO Docs, "Google Ads Search Volume Live API (`crawl4ai` & `firecrawl alternative` US Telemetry)", accessed December 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. Google Developers, "Custom Search JSON API Overview (Live Probe Target `req_92da68ba5acc46f5`)", accessed December 22, 2026, https://developers.google.com/custom-search/v1/overview
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics (`410 Gone` & `422` Semantics)", https://www.rfc-editor.org/rfc/rfc9110.html
1. PyPI, "`requests` HTTP Library for Python", https://pypi.org/project/requests/

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [中文版](https://everyinfra.com/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [Español](https://everyinfra.com/es/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [日本語](https://everyinfra.com/ja/blog/scraping-fish-shutdown-crawl4ai-pricing-firecrawl-extract-migration?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
- [Free Companion Tool: Firecrawl v1-to-EveryInfra Migrator](https://everyinfra.github.io/everyinfra-browser-extension/firecrawl-v1-to-everyinfra-migrator.html?ref=c1-hashnode-c-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-c-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b4)
