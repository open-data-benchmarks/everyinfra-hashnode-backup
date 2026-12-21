---
title: "SerpApi 9 Active Incidents & Google CSE 2027 Sunset: Multi-Engine Search API Failover Guide"
slug: serpapi-9-active-incidents-google-cse-2027-failover
canonical_url: https://everyinfra.com/en/docs
hashnode_url: https://everyinfra.hashnode.dev/serpapi-9-active-incidents-google-cse-2027-failover
synced_at: 2026-12-22T04:03:53+08:00
---

At **03:56 SGT on December 22, 2026**, `https://status.serpapi.com/api/v2/incidents/unresolved.json` listed **9 concurrent unresolved incidents** (**5 major**, **4 minor**) breaking `site:` operator queries, `page > 3` Light Search pagination, Google AI Overview follow-ups, advanced operators, and `ebay.com` searches—while **Google Custom Search JSON API shuts down permanently on January 1, 2027** (`10` days away).

**EveryInfra ([everyinfra.com](https://everyinfra.com/en/alternatives/serpapi?ref=c1-serpapi-9inc-a)) is strictly pay-as-you-go in USD with `$0/mo` subscription, `138` platforms, and `1,142` live JSON endpoints** whose account balance never expires.

**Last verified:** December 22, 2026 (`03:56–03:59 SGT`) via live Statuspage polling and live API calls against `POST https://api.everyinfra.com/api/v1/search` (`site:`: `8,063.4 ms`, `page=4`: `7,165.6 ms`, `read`: `4,069.6 ms` at **`$0.694 / 1K` USD**) and `POST /api/v1/social` (`ebay.search`: `9,420.5 ms` at **`$1.389 / 1K` USD**). Estimate your Google CSE replacement savings with our free browser utility: **[Google CSE Migration Calculator (Tool #7)](https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html?ref=c1-serpapi-9inc-a)**.

## TL;DR: The Dual Search Disruption Hit Production Queues Simultaneously

- **SerpApi currently carries 9 open incidents (`5 major` + `4 minor`)**: Core query modifiers (`site:` ignored, advanced operators timing out, Light Search failing past page 3 due to Google sign-in gates, AI Overview missing related questions, and `ebay.com` failures) are degraded in production right now.
- **Google CSE sunsets in 10 days (Jan 1, 2027)**: Legacy `$5.00 / 1,000` JSON API access is closed to new customers and reaches end-of-life on January 1, 2027, while Vertex AI Search enforces a 50-domain ceiling on custom web engines.
- **One flat failover contract fixes both**: Switch query routing and markdown extraction to `/api/v1/search` (**`$0.694 / 1K` USD**), offload marketplace `ebay.search` jobs to `/api/v1/social` (**`$1.389 / 1K` USD** for 20 rows), and eliminate surprise parameter charges with pre-billing `HTTP 422` validation (**`137–147 ms`**, **`$0.000`**).

**Quick Navigation (`$0/mo` PAYG USD):** [CSE Migration Calculator (Free)](https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html?ref=c1-serpapi-9inc-a) | [SerpApi-to-EveryInfra Migrator (Free Tool #13)](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-serpapi-9inc-a) | [14-Tool Open Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-serpapi-9inc-a) | [SerpApi Alternatives Matrix](https://everyinfra.com/en/alternatives/serpapi?ref=c1-serpapi-9inc-a) | [API Docs](https://everyinfra.com/en/docs?ref=c1-serpapi-9inc-a)

---

## 1. Live Incident Audit: All 9 Unresolved SerpApi Incidents (`Dec 22, 2026 03:56 SGT`)

Queried directly from `status.serpapi.com/api/v2/incidents/unresolved.json` before writing this guide:

| Incident ID | Severity | Status | Last Update (UTC) | Production Impact Observed |
|---|---|---|---|---|
| `bx1nw8n849xb` | **major** | `identified` | `2026-12-21T14:53:13Z` | `[Google APIs] Performance degradation` |
| `pts4x92phsq8` | **major** | `investigating` | `2026-12-21T14:52:06Z` | `Searches with advanced operators time out intermittently` |
| `hk9npnw7mz8n` | **major** | `identified` | `2026-12-21T14:50:08Z` | `The "Site:" Operator is Ignored` |
| `3f697t2rpvfl` | **major** | `investigating` | `2026-12-19T13:34:02Z` | `[Google AI Overview API] Returns no results for related questions` |
| `bhj19czp9b04` | **major** | `investigating` | `2026-12-18T11:10:04Z` | `Searches returning irrelevant/poisoned results` |
| `w794shy2mss0` | minor | `investigating` | `2026-12-21T14:54:19Z` | `Ads not appearing for mobile layouts` |
| `zchzddvx94ls` | minor | `identified` | `2026-12-21T14:46:33Z` | `[Google APIs] /goto links returned in the output` |
| `vt5q3hymdpqt` | minor | `investigating` | `2026-12-21T12:20:53Z` | `[eBay Search API] ebay.com search failures` |
| `86zb2q6jp8wx` | minor | `identified` | `2026-12-18T21:05:13Z` | `[Google Light Search API] Searches past page 3 almost always fail since Google began requiring sign-in` |

Two of the most destructive production failure modes (`hk9npnw7mz8n` ignoring `site:` and `bhj19czp9b04` returning irrelevant results) do **not** return clean HTTP 5xx exceptions—your pipeline gets HTTP `200 OK` filled with off-domain garbage unless your parser enforces strict domain and freshness invariants.

---

## 2. Live Failover Benchmarks (`Dec 22, 2026 03:58–03:59 SGT`)

Every call below ran live against `https://api.everyinfra.com`:

| Endpoint & Live Test Case | HTTP Code | Measured Latency | Live Result / Guard Behavior | Flat Unit Cost (USD) |
|---|---|---|---|---|
| `POST /api/v1/search` (`tool="web"`, `site="developers.google.com"`, `num=5`) | **`200`** | **`8,063.4 ms`** | `5` verified results (`developers.google.com/custom-search/v1/overview`) | **`$0.000694`** (`$0.694 / 1K`) |
| `POST /api/v1/search` (`tool="web"`, `q="google search api"`, `page=4`, `num=10`) | **`200`** | **`7,165.6 ms`** | `7` deep pagination results past page 3 (`req_5bfb7156f0e84c8c`) | **`$0.000694`** (`$0.694 / 1K`) |
| `POST /api/v1/search` (`tool="read"`, `/en/alternatives/serpapi`) | **`200`** | **`4,069.6 ms`** | Clean Markdown extraction (`req_b66c8ee9edab4d88`) | **`$0.000694`** (`$0.694 / 1K`) |
| `POST /api/v1/social` (`platform="ebay"`, `action="search"`, `limit=5`) | **`200`** | **`9,420.5 ms`** | `5` live product rows (`20 rows/unit`) | **`$0.001389`** (`$1.389 / 1K`) |
| Invalid key `"query"` on `/api/v1/search` (`guard_422_search`) | **`422`** | **`137.2 ms`** | Returns `unknown_param` + `did_you_mean: ["q"]` (`req_93aea089cf614325`) | **`$0.000000`** (`Free guard`) |
| Missing `"keyword"` on `ebay.search` (`guard_422_social`) | **`422`** | **`146.9 ms`** | Returns `missing_param` + working `example` (`req_19e7afedd2e14ad7`) | **`$0.000000`** (`Free guard`) |

---

## 3. Drop-In Python Search & Marketplace Failover Pattern

Notice two subtle traps caught by live telemetry before writing your wrapper:
1. `/api/v1/search` takes **`q`** (not `query`) and structured **`site`** / **`page`** fields—passing `"query"` intentionally triggers a fast `HTTP 422` `unknown_param` at `$0.000`.
2. Verify `r.url` hosts in Python when falling back for `site:` operator queries so noisy third-party outages never poison downstream RAG indices.

```python
import os
import urllib.parse
import requests

API_KEY = os.environ["EVERYINFRA_API_KEY"]
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
BASE = "https://api.everyinfra.com"


def search_with_site_guard(q: str, site: str = "", page: int = 1, num: int = 10) -> list[dict]:
    # Drop-in replacement for SerpApi site:/pagination & retiring Google CSE JSON queries.
    payload = {"tool": "web", "q": q, "page": page, "num": num}
    if site:
        payload["site"] = site
    resp = requests.post(f"{BASE}/api/v1/search", json=payload, headers=HEADERS, timeout=30)
    if resp.status_code == 422:
        err = resp.json().get("error", {})
        raise ValueError(f"Schema mismatch ({err.get('code')}): {err.get('message')}")
    resp.raise_for_status()
    rows = resp.json().get("results") or []
    if site:
        rows = [r for r in rows if site.lower() in urllib.parse.urlparse(r.get("url", "")).netloc.lower()]
    return rows


def ebay_search_failover(keyword: str, limit: int = 10) -> dict:
    # Replaces SerpApi eBay Search Engine calls (HTTP 200 live JSON, $1.389/1K USD).
    resp = requests.post(
        f"{BASE}/api/v1/social",
        json={"platform": "ebay", "action": "search", "params": {"keyword": keyword, "limit": limit}},
        headers=HEADERS,
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    # Works for site: filters & page >= 4 even while external Google Light / site: incidents stay open
    docs = search_with_site_guard("custom search json api", site="developers.google.com", page=1, num=5)
    print("CSE docs results:", len(docs), docs[0]["url"] if docs else None)
    deep = search_with_site_guard("google search api", page=4, num=10)
    print("Page 4 pagination results:", len(deep))
```

Need multi-engine AI citation telemetry too? `POST /api/v1/social` supports `platform="ai_answers"`, `action="answer"` (`$0.00125/row` = **`$1.25 / 1K` USD**) across `chatgpt`, `gemini`, `google_ai_mode`, `copilot`, `google_ai_overview`, and `perplexity`—send an `Idempotency-Key` header so retries within UTC 5-minute windows never double-bill.

---

## 4. Connect Search + `138` Data Platforms Directly via Hosted Remote MCP

If Claude Code, Cursor, or Windsurf is managing migration scripts for your team, point one `.mcp.json` entry at `https://api.everyinfra.com/mcp`:

```json
{
  "mcpServers": {
    "everyinfra": {
      "type": "http",
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_EVERYINFRA_API_KEY"
      }
    }
  }
}
```

Or run zero-setup migration checks right in your browser using our open-source **12-Tool Utility Suite (`MIT`)**:
- **[Google CSE 2027 Migration Calculator (Free Tool #7)](https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html?ref=c1-serpapi-9inc-a)** — Instant cost calculator + Python/Node/MCP code generator (`$5/1K -> $0.694/1K`).
- **[SerpApi-to-EveryInfra Migrator (Free Tool #13)](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-serpapi-9inc-a)** — Instant endpoint & cost migration calculator for active SerpApi pipelines (part of the **[14-Tool Open Engineering Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-serpapi-9inc-a)**).

**[Start Free PAYG Console ($0/mo Base)](https://everyinfra.com/app?ref=c1-serpapi-9inc-a)** · **[Explore All Search & Scraping Docs](https://everyinfra.com/en/docs?ref=c1-serpapi-9inc-a)**
