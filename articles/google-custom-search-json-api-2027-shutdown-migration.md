---
title: "Google Custom Search JSON API Shuts Down Jan 1, 2027 (10 Days Left): Drop-In Migration + Live Benchmark"
slug: google-custom-search-json-api-2027-shutdown-migration
canonical_url: https://everyinfra.com/en/blog/google-custom-search-api-alternative
hashnode_url: https://everyinfra.hashnode.dev/google-custom-search-json-api-2027-shutdown-migration
synced_at: 2026-12-22T04:08:59+08:00
---

Existing keys on **Google Custom Search JSON API (`customsearch.googleapis.com/customsearch/v1`)** shut down permanently on **January 1, 2027**—leaving **10 days** for teams still pulling open-web JSON results or using legacy `cx` identifiers (`developers.google.com/custom-search/v1/overview`). Google Vertex AI / Agent Search caps configured site search at **`50` domains** and offers no self-serve open-web replacement.

**Last verified:** December 22, 2026 (`01:10 SGT`) via official Google Custom Search documentation, live EveryInfra gateway latency probes (`2,891 ms` web search at **`$0.694 / 1K`**), and canonical comparison benchmarks ([Google Custom Search API Alternative](https://everyinfra.com/en/blog/google-custom-search-api-alternative?ref=c1-cse-sunset-a)).

## TL;DR

- **Deadline**: January 1, 2027 ends all remaining `customsearch/v1` endpoints (`100` free/day + `$5/1K` up to `10K/day` disappears; new signups are already closed).
- **Live Drop-in Price (`7.2×` lower)**: `POST https://api.everyinfra.com/api/v1/search` (`{"tool": "web", "params": {"q": "...", "num": 10}}`) costs **`$0.694 / 1K` USD**—cutting `10,000 queries/day` (`300K/mo`) from **`$1,485/mo`** down to **`$208.20/mo`** with zero daily query cap and `$0/mo` minimum commitment.
- **Prevent silent 422 migration bugs**: Do not send legacy Google keys like `cx`, `start`, or `query`—the gateway expects `"q"` and short-circuits invalid keys at `HTTP 422` in `139 ms` for **`$0.00` USD**.

**Quick Migration Links (`138` Platforms · `$0/mo` USD PAYG):** [Google CSE Migration Guide](https://everyinfra.com/en/blog/google-custom-search-api-alternative?ref=c1-cse-sunset-a) | [API Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-cse-sunset-a) | [Open Console](https://everyinfra.com/app?ref=c1-cse-sunset-a)

---

## Live Search Latency & Cost Benchmark (Measured Dec 22, 2026 SGT)

Instead of porting apps onto Vertex AI's `50`-domain cap or getting stuck on enterprise contact forms, here are direct production timings captured at `01:08–01:12 SGT` on December 22, 2026:

| Search Endpoint (`POST /api/v1/search`) | Live HTTP Status | Measured Latency | Payload Size | Unit Price (USD / 1K) | Legacy Google CSE Equivalent |
|---|---|---|---|---|---|
| **`web`** (`params: {"q": "...", "num": 10}`) | **`HTTP 200`** | **`2,891 ms`** | `3,623 B` | **`$0.694`** | `cse.list` web (`$5.00/1K`, retired Jan 1, 2027) |
| **`suggest`** (`params: {"q": "..."}`) | **`HTTP 200`** | **`1,875 ms`** | `956 B` | **`$0.694`** | Query autocomplete / expansion |
| **`read`** (`params: {"url": "..."}`) | **`HTTP 200`** | **`4,707 ms`** | `4,243 B` | **`$0.694`** | Full cleaned Markdown (CSE gave snippets only) |
| **`news`** (`params: {"q": "...", "num": 5}`) | **`HTTP 200`** | **`8,116 ms`** | `8,708 B` | **`$0.694`** | Date-filtered news articles JSON |
| **`HTTP 422 unknown_param`** (e.g., `"query"` vs `"q"`) | **`HTTP 422`** | **`139–175 ms`** | Typo hint JSON | **`$0.000`** | Ignored / burned quota |

Notice one subtle parameter trap caught during live migration testing: `search` `web` expects **`"q"`** (not `"query"`), and restricting results to a specific host works cleanest with **`site:` directly inside `"q"`** (for example `"q": "site:docs.python.org asyncio timeout"`) rather than passing `cx` engine IDs.

---

## Step-by-Step Parameter & Code Migration (`customsearch/v1` -> `/api/v1/search`)

| Legacy Google CSE Parameter | Direct Migration Behavior | Notes |
|---|---|---|
| `key` + `cx` query params | `Authorization: Bearer $EVERYINFRA_API_KEY` | Single header key; drop `cx` completely |
| `q` | `params.q` | Put `site:domain.com` directly inside `q` |
| `num` (`1–10`) | `params.num` | Returns clean JSON array in `results` |
| `start` | `params.page` | Passing `start` returns `HTTP 422` (`$0.00`) |

Below is a zero-dependency Python drop-in wrapper preserving clean error isolation (`422` fast fail at `$0.00`, jittered retries only on `{429, 502, 503, 504}`):

```python
import json
import os
import random
import time
import urllib.error
import urllib.request

SEARCH_ENDPOINT = "https://api.everyinfra.com/api/v1/search"
RETRY_CODES = {429, 502, 503, 504}


def cse_dropin_search(query: str, *, num: int = 10, page: int = 1, site: str | None = None, retries: int = 3) -> list[dict]:
    key = os.environ["EVERYINFRA_API_KEY"]
    effective_q = f"site:{site} {query}" if site else query
    payload = json.dumps({"tool": "web", "params": {"q": effective_q, "num": num, "page": page}}).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "User-Agent": "cse-2027-migrator/1.0",
    }
    for attempt in range(retries + 1):
        req = urllib.request.Request(SEARCH_ENDPOINT, data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("results") or []
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8", errors="replace")
            if err.code == 422:
                raise ValueError(f"Check parameter names ($0.00 charged): {raw[:240]}") from err
            if err.code in RETRY_CODES and attempt < retries:
                time.sleep(min(15.0, (2 ** attempt) + random.uniform(0.1, 0.7)))
                continue
            raise RuntimeError(f"HTTP {err.code}: {raw[:300]}") from err
    raise RuntimeError("Retry budget exhausted")


if __name__ == "__main__":
    hits = cse_dropin_search("python httpx async timeout", num=5)
    print(f"Returned {len(hits)} live SERP items")
```

### Free Zero-Login Engineering Tools to Speed Up Migration (MIT Open-Source)

Test queries, calculate your post-CSE savings, and verify bot policies in-browser without creating an account:
- **[Google CSE Shutdown Migration Calculator (Free Tool #7)](https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html)** — plug in daily CSE volume, auto-strip legacy `cx` / `start` / `query` params, and export drop-in `cURL`, Python, Node.js, or Remote MCP snippets.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — compare `$5/1K` legacy search vs `$0.694/1K` flat USD monthly spend.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — convert existing `customsearch/v1` `cURL` commands into REST/MCP snippets.
- **[AI Crawler `robots.txt` & `llms.txt` Checker](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html)** — inspect crawlability and `/llms.txt` exposure across target domains ([Full 10-Tool MIT Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

### Interactive Browser Utility (MIT, Zero Login)

- **[SerpApi-to-EveryInfra Drop-In Migrator (Tool #13)](https://everyinfra.github.io/everyinfra-browser-extension/serpapi-to-everyinfra-migrator.html?ref=c1-cse-sunset-a)**: Map search parameters and estimate flat USD savings ($0.694/1K) across Google Search & SERP endpoints in your browser (zero signup).
- Explore all **14 zero-login utilities** in the **[EveryInfra Open Browser Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-cse-sunset-a)**.

*Originally published on the EveryInfra blog: [Google Custom Search API Alternative: 2027 Migration](https://everyinfra.com/en/blog/google-custom-search-api-alternative?ref=c1-cse-sunset-a). This article was written with AI assistance; shutdown dates come from `developers.google.com/custom-search/v1/overview`, and EveryInfra latencies and USD prices were verified live on December 22, 2026 (`01:08–01:12 SGT`).*
