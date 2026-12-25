---
title: "Firecrawl v1 HTTP 410 (ENDPOINT_REMOVED): v2 Silent Traps & Migration"
slug: firecrawl-v1-http-410-endpoint-removed-migration
canonical_url: https://everyinfra.com/en/alternatives/firecrawl
hashnode_url: https://everyinfra.hashnode.dev/firecrawl-v1-http-410-endpoint-removed-migration
synced_at: 2026-12-22T04:08:30+08:00
---

EveryInfra ([everyinfra.com/app](https://everyinfra.com/app?ref=k1-hot-fc410-c1-a-b1)) is strictly pay-as-you-go in USD with a `$0/mo` subscription, non-expiring balances, and a flat **`$0.6944 / 1K`** standard rate across `read`, `web`, `map`, and `crawl`—avoiding monthly seat expiration or stealth proxy multipliers.

If production web agents suddenly started failing with `HTTP 410 ENDPOINT_REMOVED`, you hit **Firecrawl's permanent `/v1/*` shutdown**:

- **December 10, 2026 (15:00 UTC)**: Firecrawl removed `/v1/*` endpoints for unpaid starter tiers (verified in [`docs.firecrawl.dev/migrate-to-v2`](https://docs.firecrawl.dev/migrate-to-v2)).
- **December 17, 2026 (15:00 UTC)**: Firecrawl **permanently shut down `/v1/*` across paid accounts as well**, returning `HTTP 410` on `/v1/scrape`, `/v1/crawl`, `/v1/batch/scrape`, `/v1/search`, `/v1/map`, `GET /v1/crawl/ongoing`, `/v1/team/credit-usage`, and `/v1/team/token-usage`.

*(Note: Unauthenticated probes to `POST https://api.firecrawl.dev/v1/scrape` still fail auth first with `HTTP 401 {"success":false,"error":"Unauthorized: Invalid token"}`, because token validation executes before version routing. Valid customer keys immediately receive `HTTP 410`.)*

## Real Production Failure Payload (`HTTP 410 ENDPOINT_REMOVED`)

Across open-source agent frameworks and routers (`juicesharp/rpiv-mono#398`, `symfony/ai#3205`, `Bike4Mind/bike4mind#10405`, `kaiban-ai/KaibanJS#293`), valid production keys hitting `/v1/*` now fail with:

```json
{
  "success": false,
  "code": "ENDPOINT_REMOVED",
  "error": "/v1/search is deprecated. Use /v2/search instead. See https://docs.firecrawl.dev/migrate-to-v2.",
  "replacement": "/v2/search",
  "documentation_url": "https://docs.firecrawl.dev/migrate-to-v2"
}
```

Wait before doing a global search-and-replace from `/v1/` to `/v2/`. While `/v1/extract`, `/v1/deep-research`, and `/v1/llmstxt` were temporarily left standing alone, **`formats: ["extract"]` inside `/v1/scrape` is dead**—and Firecrawl's official migration guide documents **six breaking defaults** in v2 that silently break parsers and multiply bills.

## 6 Silent Breaking Changes & 5× Billing Traps in Firecrawl v2

1. **5× Proxy Multiplier on `location.country`**: In v2, any scrape payload passing `location.country` switches the default `proxy` parameter from `"basic"` to `"auto"` unless you explicitly pass `"proxy": "basic"`. Stealth escalation bills at **5× the standard per-request tier**.
2. **`/v2/search` Returns Empty + Doubles Default Consumption**: Search results move from `data` to `data.web`—so legacy `resp["data"]` loops quietly ingest `[]`—while default `limit` jumps from `5` to `10` results per call.
3. **`/v2/map` & JSON Extraction Break Schemas**: `/v2/map` returns `links` as objects requiring `link.url` rather than plain URL strings. Meanwhile `/v1/scrape` `formats: ["extract"]` is removed in favor of `{ "type": "json" }` returning under `data.json`, and `systemPrompt` has been dropped.
4. **Crawl Depth Guardrail Removed**: `maxDepth` no longer exists in `/v2/crawl`. You must rewrite depth caps using regex `includePaths: ["^(/+[^/]+){0,N}/*$"]`; relying on `maxDiscoveryDepth` counts link hops instead of path segments and risks exhausting your monthly balance on a single deep domain. Status polling also changed from `GET /v1/crawl/ongoing` to `GET /v2/crawl/active`.
5. **Usage Monitoring Key Mismatch**: Billing monitors reading `/v2/team/credit-usage` switch from `snake_case` to `camelCase` (`remaining_credits` becomes `remainingCredits`).
6. **SDK Rewrites Across Every Language**: `@mendable/firecrawl-js`, `firecrawl-py`, Go (`github.com/firecrawl/firecrawl/apps/go-sdk` now requiring `ctx`), Rust, and `firecrawl-mcp` rename methods and throw exceptions instead of returning `{ "success": false }`.

## 1:1 Drop-In Replacement Table (`$0.6944 / 1K` Flat USD vs. v2 Traps)

Verified directly against live [`GET https://api.everyinfra.com/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) (`2026-12-21 SGT`) and `/en/alternatives/firecrawl`:

| Deprecated Firecrawl v1 Call | Current Status (Dec 17+) | Firecrawl v2 Migration Hazard | EveryInfra 1:1 Endpoint | Verified Rate (USD / 1K) |
|---|---|---|---|---:|
| `POST /v1/scrape` | `HTTP 410 ENDPOINT_REMOVED` | `location.country` defaults `proxy` to `"auto"` (5× cost) | `read` (`POST /api/v1/search` / `tool: "read"`) | **`$0.6944 / 1K`** |
| `POST /v1/search` | `HTTP 410 ENDPOINT_REMOVED` | Payload moved to `data.web`; default `limit` doubled `5 -> 10` | `web` (`deep` `$1.3889` / `crosscheck` `$2.7778`) | **`$0.6944 / 1K`** |
| `POST /v1/map` | `HTTP 410 ENDPOINT_REMOVED` | String array changed to `{ url }` objects | `map` (`site structure URLs`) | **`$0.6944 / 1K`** |
| `POST /v1/crawl` | `HTTP 410 ENDPOINT_REMOVED` | `maxDepth` deleted; poll endpoint renamed to `active` | `crawl` (`multi-page clean extraction`) | **`$0.6944 / 1K`** |
| Structured Social / Marketplace | Timeouts & 5× proxy escalation | Manual prompt extraction per target | `176` platforms /`1,784` native JSON endpoints | **`$0.556–$5.556 / 1K`** |

For full pricing comparisons—including non-expiring PAYG balances versus monthly subscription resets—see our [Firecrawl Pricing Explained breakdown](https://everyinfra.com/en/blog/firecrawl-pricing-explained?ref=k1-hot-fc410-c1-a-b1) and [Firecrawl Alternative hub](https://everyinfra.com/en/alternatives/firecrawl?ref=k1-hot-fc410-c1-a-b1).

## Drop-In Python Migration Example (`HTTP 410` Fix in 15 Lines)

If your codebase needs an immediate replacement for dead `/v1/scrape` or `/v1/search` calls without rewriting every parser around v2's `data.web` and regex `includePaths`:

```python
import os
import httpx

EVERYINFRA_KEY = os.environ["EVERYINFRA_API_KEY"]
HEADERS = {"Authorization": f"Bearer {EVERYINFRA_KEY}"}

def read_clean_page(url: str) -> dict:
    r = httpx.post(
        "https://api.everyinfra.com/api/v1/search",
        headers=HEADERS,
        json={"tool": "read", "params": {"url": url}},
        timeout=45.0,
    )
    r.raise_for_status()
    return r.json()

def search_web_keyword(query: str) -> dict:
    r = httpx.post(
        "https://api.everyinfra.com/api/v1/search",
        headers=HEADERS,
        json={"tool": "web", "params": {"query": query}},
        timeout=30.0,
    )
    r.raise_for_status()
    return r.json()
```

Or connect via Remote MCP (`https://api.everyinfra.com/mcp/all`) and CLI (`npx @everyinfra/cli` / `uvx --from everyinfra-cli everyinfra`) with built-in per-key USD spend caps, RPM limits, IP allowlists, and `Idempotency-Key` retry protection.

## Next Steps

- **Migrate off `HTTP 410` in minutes**: **[Open EveryInfra Console (`$0/mo` PAYG USD)](https://everyinfra.com/app?ref=k1-hot-fc410-c1-a-b1)**
- **Side-by-side comparison**: **[Firecrawl vs EveryInfra](https://everyinfra.com/en/alternatives/firecrawl?ref=k1-hot-fc410-c1-a-b1)** | **[Firecrawl Pricing Explained](https://everyinfra.com/en/blog/firecrawl-pricing-explained?ref=k1-hot-fc410-c1-a-b1)** | **[API Documentation](https://everyinfra.com/en/docs?ref=k1-hot-fc410-c1-a-b1)**

![Firecrawl v1 to EveryInfra 1:1 Migration Matrix](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/057fe088-b495-48fb-9215-0ac19e04f940.png)

### Free Zero-Login Migration & TCO Utilities (MIT Open-Source)

Benchmark migration savings and test endpoint payloads locally in-browser with zero account setup:
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — calculate true USD TCO vs. fixed monthly seat plans.
- **[AI Crawler `robots.txt` & `llms.txt` Checker](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html)** — audit AI crawler access rules and `/llms.txt` readiness.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — translate brittle cURL commands into normalized JSON / MCP workflows ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

### Interactive Browser Utility (MIT, Zero Login)

- **[Firecrawl v1 410-to-EveryInfra Migrator (Tool #14)](https://everyinfra.github.io/everyinfra-browser-extension/firecrawl-v1-410-to-everyinfra-migrator.html?ref=k1-hot-fc410-c1-a-b1)**: Convert deprecated /v1/extract and scrape endpoints to live /api/v1/search (tool="read", $0.694/1K) or Remote MCP configs interactively (zero signup).
- Explore all **14 zero-login utilities** in the **[EveryInfra Open Browser Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=k1-hot-fc410-c1-a-b1)**.
