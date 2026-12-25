---
title: "Google Custom Search API 2027 Sunset: Drop-In Python Adapter & Rate Math"
slug: google-custom-search-json-api-2027-sunset-migration
canonical_url: https://everyinfra.com/en/blog/google-custom-search-json-api-2027-sunset-migration
hashnode_url: https://everyinfra.hashnode.dev/google-custom-search-json-api-2027-sunset-migration
synced_at: 2026-12-23T03:09:57+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Google Custom Search API 2027 Sunset: Drop-In Python Adapter & Rate Math](https://everyinfra.com/en/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **中文完整版:** [everyinfra.com/blog/google-custom-search-json-api-2027-sunset-migration](https://everyinfra.com/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/google-custom-search-json-api-2027-sunset-migration](https://everyinfra.com/es/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/google-custom-search-json-api-2027-sunset-migration](https://everyinfra.com/ja/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **Free Zero-Login Utility:** [Google CSE Migration Calculator](https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html?ref=c1-hashnode-b-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)

> [!TIP] Ten-Day Countdown Verified Against Google Docs (`2026-12-22 00:40 SGT`) **EveryInfra** replaces legacy `customsearch/v1` endpoints at **`$0.694 / 1K`** across web, media, and news routes with transparent [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) starting at a `$10` non-expiring deposit. - **Hard cutoff**: Google confirms existing Custom Search JSON API billing (`$5 / 1K` after `100` free queries/day, capped at `10,000 / day`) terminates on **January 1, 2027**, while Vertex AI Search (Agent Search) focuses on a **`50`-domain** site search ceiling rather than self-serve open-web JSON. - **Monthly bill delta**: Running `300,000` queries/month (`10K / day`) drops from `$1,485.00 / mo` on legacy Google CSE to **`$208.20 / mo` (`-86.0%`)** on `/api/v1/search` (`tool="web"`), or `$416.70 / mo` when explicit `country` and `language` flags require `web/search`. - **Zero-waste parameter guard**: Legacy parameters `cx` and `start` trigger an immediate pre-billing `HTTP 422 unknown_param` rejection (`154.6 ms` at `$0.00` spent) listing valid parameters rather than silently dropping query constraints.

With only ten days remaining before **January 1, 2027**, engineering teams still calling `https://customsearch.googleapis.com/customsearch/v1` face an immediate production outage rather than a gradual deprecation warning; **EveryInfra** provides an immediate drop-in migration path through its unified `/api/v1/search` gateway (`$0.694 / 1K` flat USD) following its `2026-11-30` standardized search pricing rollout. Verified directly against the [Google Custom Search JSON API overview](https://developers.google.com/custom-search/v1/overview) at `00:40` Singapore time (`SGT`) on `2026-12-22`, Google's legacy endpoint is closed to new customers and stops serving existing projects on **January 1, 2027**. Even though Google's official Python SDK [`google-api-python-client`](https://github.com/googleapis/google-api-python-client/releases) released `v2.204.1` on `2026-12-10`, newly provisioned Google Cloud projects with active billing re-checked on `2026-12-20` already receive `HTTP 403` errors stating *"This project does not have the access to Custom Search JSON API"*, as documented in [Stack Overflow report 79918133](https://stackoverflow.com/questions/79918133/google-customsearch-json-api-persistent-403-this-project-does-not-have-the-ac).

Commercial migration intent continues to reflect active replacement searches: `2026-12-22` US keyword data pulled via [DataForSEO](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) records `10` monthly searches at **`$4.00` CPC** for `google custom search api alternative` and `10` monthly searches (`LOW` competition) for `google custom search api deprecated`. At `00:47` SGT on `2026-12-22`, live telemetry from [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) confirmed **`145` live platforms, `1,274` data capabilities, and `17` search tools** operating under one Bearer token. Teams looking for our earlier 59-call parameter audit can read the companion [Google Custom Search API alternative benchmark](https://everyinfra.com/en/blog/google-custom-search-api-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), review our [Bing Search API v7 retirement guide](https://everyinfra.com/en/blog/bing-search-api-v7-retirement-alternatives?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), explore the [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and [`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) specs, or check API setup steps in [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4).

## Drop-In Replacement Matrix and Python `items[]` Adapter (`$5/1K` vs `$0.694/1K`)

Google's January 20, 2026 announcement in the [Programmable Search Engine Blog](https://programmablesearchengine.googleblog.com/2026/01/updates-to-our-web-search-products.html) split Custom Search JSON API users into two incompatible tracks. Website owners indexing up to **`50` domains** are routed toward the free embedded [Programmable Search Element](https://support.google.com/programmable-search/answer/9069107) (`5,000` URL patterns, ad-supported) or Google Cloud's enterprise [Agent Search](https://cloud.google.com/generative-ai-app-builder/docs/introduction) (renamed from Vertex AI Search, using the `discoveryengine.googleapis.com` API). Developers running open-web search across arbitrary domains receive no self-serve Google JSON replacement—only an interest form and the `January 1, 2027` deadline.

Comparing the five active migration routes side by side clarifies how pricing, daily ceilings, image search support, and parameter errors behave once CSE shuts down. Note that third-party subscription pricing such as [SerpAPI](https://serpapi.com/pricing) (`$75/mo` Developer tier for `5,000` searches, or `$15.00/1K` before monthly quota expiration) always remains governed by each provider's official pricing page.

| Search API Option (`2026-12-22` Verified) | Minimum Entry & Commitment | Rate per `1,000` Queries | Web Scope & Daily Cap | `searchType=image` & News Parity | Parameter Guard & Error Cost |
| --- | --- | --- | --- | --- | --- |
| **Google CSE JSON API (Legacy)** ([Overview](https://developers.google.com/custom-search/v1/overview)) | Closed to new users; stops **Jan 1, 2027** | **`$5.00 / 1K`** (`100` free/day) | Open web or CSE domains; **hard cap `10,000 / day`** | `searchType=image` in same endpoint | Silently drops many unknown params; `start+num > 100` errors |
| **Google Vertex AI / Agent Search** ([Pricing](https://cloud.google.com/generative-ai-app-builder/pricing)) | Google Cloud billing; `10K` free trial/mo | **`$4.00 / 1K`** Enterprise (`$1.50` Standard non-web; `+$5/GB-mo` storage) | **`50`-domain** website cap (`300` QPM default quota) | Enterprise site index only; not open-web media | app-scoped token auth/IAM + `14`-step data store setup; `HTTP 4xx` per Google Cloud |
| **SerpAPI (`Developer` / `Starter`)** ([Pricing](https://serpapi.com/pricing)) | `$25/mo` Starter (`1K`) or **`$75/mo` Dev (`5K`)**; unused allotment expires | **`$15.00 / 1K`** on Dev (`$25.00` Starter; check official pricing) | Open Google SERP (ads, local packs, snippets) | Dedicated `google_images` and `google_news` engines | Errored searches not counted per official pricing FAQ |
| **EveryInfra `/api/v1/search` (`web`/`media`/`news`)** ([Tools](https://api.everyinfra.com/api/v1/search/tools)) | **`$10` non-expiring USD** deposit; `$0/mo` fixed fee | **`$0.694 / 1K`** (`$0.000694/call`, list price + single top-up bonuses) | Full open web + `site` filter; **no `10K/day` ceiling** (`60 rpm` default) | `tool="media"` (`<=100` images) & `tool="news"` at `$0.694/1K` | **`HTTP 422 unknown_param`** in `154.6 ms` at **`$0.00`** billed |
| **EveryInfra `web/search`** ([`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)) | Same **`$10` USD balance**; one Bearer key | **`$1.389 / 1K`** (`$0.001389/call`, up to `10` rows) | Full open web with explicit `country` & `language` flags | Pairs with `/api/v1/search` `media` and `news` | Same RFC 9457 pre-execution validation at **`$0.00`** billed |

To avoid rewriting downstream parsers that already consume Google's [Search response schema](https://developers.google.com/custom-search/v1/reference/rest/v1/Search) (`items[].{title, link, displayLink, snippet}` and `searchInformation.totalResults`), wrap `POST https://api.everyinfra.com/api/v1/search` behind a single adapter module. Using Python's [`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html), and [`json`](https://docs.python.org/3/library/json.html) (or [`requests`](https://pypi.org/project/requests/) in existing projects), the drop-in function below translates `start` offsets into 1-based `page` integers, removes obsolete `cx` engine IDs, maps `searchType="image"` onto `tool="media"`, routes `dateRestrict` windows onto `after` dates, and aborts immediately on non-retryable `HTTP 422` schema errors:

```text
#!/usr/bin/env python3
"""Drop-in Google Custom Search JSON API adapter targeting EveryInfra /api/v1/search."""
from __future__ import annotations

import datetime as dt
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

SEARCH_ENDPOINT = "https://api.everyinfra.com/api/v1/search"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def _date_restrict_to_after(expr: str | None) -> str | None:
    """Convert CSE dateRestrict (d7, w2, m1, y1) into YYYY-MM-DD for EveryInfra `after`."""
    if not expr or len(expr) < 2 or not expr[1:].isdigit():
        return None
    unit, n = expr[0].lower(), int(expr[1:])
    days = {"d": n, "w": n * 7, "m": n * 30, "y": n * 365}.get(unit)
    if days is None:
        return None
    return (dt.date.today() - dt.timedelta(days=days)).isoformat()


def _post_search(payload: dict, max_retries: int = 3) -> dict:
    """Execute POST /api/v1/search; fail fast on 400/401/402/422, backoff only on 429/503."""
    raw = json.dumps(payload).encode("utf-8")
    for attempt in range(max_retries):
        req = urllib.request.Request(
            SEARCH_ENDPOINT,
            data=raw,
            method="POST",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "everyinfra-cse-adapter/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")
            if exc.code in (400, 401, 402, 422):
                raise ValueError(f"Non-retryable HTTP {exc.code} (no backend execution): {detail}") from exc
            if exc.code in (429, 503) and attempt + 1 < max_retries:
                wait_s = int(exc.headers.get("Retry-After") or (2 ** (attempt + 1)))
                time.sleep(min(wait_s, 30))
                continue
            raise RuntimeError(f"Gateway HTTP {exc.code}: {detail}") from exc
    raise RuntimeError("Exceeded retry budget")


def cse_dropin_search(
    q: str,
    *,
    num: int = 10,
    start: int = 1,
    gl: str | None = None,
    siteSearch: str | None = None,
    dateRestrict: str | None = None,
    searchType: str | None = None,
    cx: str | None = None,
) -> dict:
    """Accept legacy cse.list kwargs, strip `cx`, and return Google CSE JSON shape."""
    _ = cx  # Never forward `cx` to /api/v1/search; triggers 422 unknown_param
    is_image = (searchType or "").lower() == "image"
    clean_q = q.strip()
    if siteSearch and f"site:{siteSearch}" not in clean_q:
        clean_q = f"site:{siteSearch} {clean_q}"

    if is_image:
        params: dict[str, object] = {"q": clean_q, "kind": "image", "num": min(max(1, num), 100)}
        tool = "media"
    else:
        page_size = min(max(1, num), 10)
        page = max(1, ((max(1, start) - 1) // page_size) + 1)
        params = {"q": clean_q, "num": page_size, "page": page}
        if gl:
            params["location"] = gl.lower()
        after = _date_restrict_to_after(dateRestrict)
        if after:
            params["after"] = after
        tool = "web"

    data = _post_search({"tool": tool, "params": params})
    items = []
    for row in data.get("results") or []:
        url = row.get("url") or ""
        items.append(
            {
                "title": row.get("title") or "",
                "link": url,
                "displayLink": urllib.parse.urlparse(url).netloc,
                "snippet": row.get("snippet") or "",
            }
        )
    return {
        "kind": "customsearch#search",
        "items": items,
        "searchInformation": {"totalResults": str(len(items))},
        "billing": data.get("billing") or {},
    }


if __name__ == "__main__":
    web_res = cse_dropin_search("python web scraping library", num=5, start=1, cx="legacy-ignored")
    img_res = cse_dropin_search("api dashboard chart", num=5, searchType="image")
    print("web items:", len(web_res["items"]), "charged_usd:", web_res["billing"].get("charged_usd"))
    print("media items:", len(img_res["items"]), "charged_usd:", img_res["billing"].get("charged_usd"))
```

Inspecting the two call paths inside `cse_dropin_search` highlights two operational safeguards directly grounded in live behavior. First, when `siteSearch` is passed, injecting `site:<domain>` directly into `q` (rather than forwarding `site` alone) aligns with Google's query syntax and avoids empty results observed when standalone site filters interact tightly with specific queries. Second, discarding `cx` and converting 1-based `start` offsets into 1-based `page` integers guarantees clean `HTTP 200` execution instead of firing repeated `HTTP 422` parameter errors during cutover.

![Four live OVH production API receipts captured Dec 22, 2026 at 00:47:46 SGT from EveryInfra /api/v1/search: web tool HTTP 200 in 2,417.4 ms at $0.000694 (req_355b6c66abd748fe), media image tool HTTP 200 in 2,935.9 ms at $0.000694 (req_fb23af8085664bcd), news tool HTTP 200 in 7,467.8 ms at $0.000694 (req_0eb75fd15a784867), and legacy cx/start rejection HTTP 422 unknown_param in 154.6 ms at $0.000000 (req_a88cbbe4b9054d88).](https://everyinfra.com/articles/google-custom-search-json-api-2027-sunset-migration/img-01-ovh-live-receipts.webp)

*Dec 22, 2026 00:47:46 SGT OVH live receipts verifying web, media, and news search parity plus pre-billing HTTP 422 rejection of legacy cx and start parameters.* [EveryInfra Search API OVH Receipts](https://everyinfra.com/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)

![Horizontal bar chart comparing monthly USD spend at 300,000 searches per month (10,000 per day CSE cap) verified Dec 22, 2026 00:47:46 SGT: Google CSE legacy rate stops Jan 1, 2027 at $1,485.00/mo, Google Vertex AI Search with 50-domain cap at $1,200.00/mo gross, EveryInfra web/search with country and language flags at $416.70/mo, and EveryInfra /api/v1/search tool=web with no 10K/day cap at $208.20/mo (-86.0%).](https://everyinfra.com/articles/google-custom-search-json-api-2027-sunset-migration/fig-01-cse-300k-monthly-bill.light.svg)

*Verified Dec 22, 2026 monthly bill comparison (bar chart) at 300,000 queries/month showing an 86.0% reduction from $1,485.00 to $208.20/mo on EveryInfra /api/v1/search.*

## Live OVH Gateway Receipts and Pre-Billing `HTTP 422` Guard

Rather than assuming parity from static documentation alone, all four migration scenarios—organic web search, `searchType=image` parity, dated news discovery, and accidental legacy `cx`/`start` forwarding—were executed against EveryInfra's OVH production gateway at `2026-12-22 00:47:46 SGT` (`https://api.everyinfra.com/api/v1/search`) and verified against [`/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) and the [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json). Every functional call returned `HTTP 200` on the first synchronous round-trip at exactly **`$0.000694`** (`$0.694 / 1K`), while the malformed `cx` + `start` request returned `HTTP 422` in `154.6 ms` with `charged_usd: null` (`$0.00`).

| OVH Live Probe (`2026-12-22 00:47:46 SGT`) | Endpoint & Payload | HTTP & Latency | Request ID | Charged USD | Returned Keys & Live Observation |
| --- | --- | --- | --- | --- | --- |
| **Web search** ([`/search/web`](https://everyinfra.com/en/search/web?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)) | `tool="web"`, `q="python web scraping library"`, `num=5` | `HTTP 200` · `2,417.4 ms` | `req_355b6c66abd748fe` | **`$0.000694`** | `5` items; keys `snippet`, `title`, `url` (organic Reddit/web results) |
| **Image parity** ([`/search/media`](https://everyinfra.com/en/search/media?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)) | `tool="media"`, `q="api dashboard chart"`, `num=5` | `HTTP 200` · `2,935.9 ms` | `req_fb23af8085664bcd` | **`$0.000694`** | `5` items; keys `title`, `url` (replaces `searchType=image`) |
| **News retrieval** ([`/search/news`](https://everyinfra.com/en/search/news?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)) | `tool="news"`, `q="Google Custom Search API deprecated"`, `num=5` | `HTTP 200` · `7,467.8 ms` | `req_0eb75fd15a784867` | **`$0.000694`** | `5` items; keys `published`, `snippet`, `title`, `url` (surfaced [Brave's shutdown guide](https://brave.com/learn/google-api-shutdown)) |
| **Legacy CSE param guard** (`cx` + `start`) | `tool="web"`, `q="test"`, `cx="012345"`, `start=11` | `HTTP 422` · `154.6 ms` | `req_a88cbbe4b9054d88` | **`$0.00`** | `code="unknown_param"`, `param="cx"`, `retryable=false`, `allowed=["after","before","location","num","page","q","site"]` |

Examine `req_a88cbbe4b9054d88` closely because that single `154.6 ms` response prevents one of the costliest silent bugs in search migrations. Under Google's legacy [`cse.list` REST spec](https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list), misnamed query parameters (such as lowercase `daterestrict` or unsupported combinations) were often ignored quietly while still returning `HTTP 200` and consuming query quota. By contrast, EveryInfra validates the payload before dispatch per [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) Problem Details and [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) semantics: passing `cx` or `start` returns `HTTP 422 unknown_param` with `fault: "request"`, `retryable: false`, `catalog_url: "/api/v1/search/tools"`, the exact `allowed` parameter array, and explicit `next_steps` confirming nothing was charged.

Notice also how Google's remaining [`cse.list`](https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list) query flags translate across `tool="web"` and `web/search` (`POST /api/v1/social`):

- **Pagination (`start` -> `page`) and `100`-item ceiling**: Google enforced `start + num <= 100`. EveryInfra `tool="web"` takes 1-based `page` (`1, 2, 3...`) with `num` from `1` to `10` without throwing an error past item `100`, though relevance still concentrates in pages `1–3`.
- **Site filtering (`siteSearch` / `siteSearchFilter`)**: Google's `cx` bundled saved control-panel inclusion and exclusion lists. With EveryInfra, pass `site:<domain>` or `-site:<domain>` directly inside `q` (or use `site` on single-domain lookups), keeping multiple domains in a reusable template string.
- **Locale and language (`gl`, `hl`, `lr`)**: `tool="web"` supports country biasing via `location` (`us`, `gb`, `sg`, `es`, `jp`) and relies on the language of `q` for matching pages. Whenever strict interface or document language parameters (`hl` / `lr`) are required, switch that specific route to `` `web/search` `` via [`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`platform="web"`, `action="search"`, `$1.389 / 1K`), which exposes both `country` and `language` fields (`10` results per unit).
- **Date windows (`dateRestrict`, `sort=date`)**: Translate `d[n]`, `w[n]`, `m[n]`, `y[n]` into ISO `after` (`YYYY-MM-DD`) and `before` bounds on `tool="web"`, or route time-sensitive coverage through `tool="news"` (`$0.694 / 1K`) which returns dedicated `published` timestamps.

Before updating cron workers or production containers, run these three verification commands from any shell to inspect live schema definitions at zero spend, confirm the `HTTP 422` guard works locally, and capture a live `$0.000694` response:

```bash
# 1. Inspect allowed search parameters and live pricing without an API key ($0)
curl -fsS "https://api.everyinfra.com/api/v1/search/tools" | python3 -m json.tool | head -n 45

# 2. Trigger the pre-billing HTTP 422 unknown_param guard with legacy cx/start ($0)
curl -s -X POST "https://api.everyinfra.com/api/v1/search" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"web","params":{"q":"test","cx":"012345","start":11}}' | python3 -m json.tool

# 3. Run one live web search call matching CSE output ($0.000694)
curl -fsS -X POST "https://api.everyinfra.com/api/v1/search" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"web","params":{"q":"Google Custom Search API migration","num":5}}' | python3 -m json.tool
```

## Monthly Cost and TCO Math: `100/Day` Tier, `300K/Month` Cap, and `900K/Month` Scale

Headline per-1K rates distort real monthly budgets unless modeled across Google's two legacy boundaries—the **`100` free queries/day** allowance and the **`10,000` queries/day** hard ceiling (`300,000` queries over a 30-day month)—alongside Vertex AI Search's **`10,000/mo`** free trial and **`50`-domain** constraint. The table below computes exact monthly outlays using `2026-12-22` verified unit rates (`$5.00/1K` beyond `100/day` on Google CSE, `$4.00/1K` Enterprise on Vertex AI Search after `10K` free trial or `$1,200.00` gross at `300K`, `$0.694/1K` on EveryInfra `/api/v1/search`, `$1.389/1K` on EveryInfra `web/search`, and published [SerpAPI](https://serpapi.com/pricing) Developer `$75/mo` for `5K` = `$15.00/1K`).

| Daily Query Volume | Monthly Queries (30 Days) | Google CSE Legacy (Stops Jan 1, 2027) | Vertex AI / Agent Search (`<=50` Domains Only) | EveryInfra `web/search` (`country` + `language`) | EveryInfra `/search` (`tool="web"`) | Monthly Savings vs Legacy CSE |
| --- | --- | --- | --- | --- | --- | --- |
| `100 / day` | `3,000 / mo` | `$0.00` (inside `100/day` free tier) | `$0.00` (inside `10K/mo` trial) | `$4.17 / mo` | **`$2.08 / mo`** (`4.8` mos per `$10` top-up) | Paid vs `$0`, but CSE ends Jan 1 |
| `1,000 / day` | `30,000 / mo` | `$135.00 / mo` (`27K × $5/1K`) | `$80.00 / mo` (`20K × $4/1K`) | `$41.67 / mo` | **`$20.82 / mo`** | **Saves `$114.18 / mo` (`-84.6%`)** |
| `3,000 / day` | `90,000 / mo` | `$435.00 / mo` (`87K × $5/1K`) | `$320.00 / mo` (`80K × $4/1K`) | `$125.01 / mo` | **`$62.46 / mo`** | **Saves `$372.54 / mo` (`-85.6%`)** |
| `10,000 / day` (CSE Max) | `300,000 / mo` | **`$1,485.00 / mo`** (`297K × $5/1K`) | `$1,160.00 / mo` net (`$1,200.00` gross) | **`$416.70 / mo`** | **`$208.20 / mo`** | **Saves `$1,276.80 / mo` (`-86.0%`)** |
| `30,000 / day` | `900,000 / mo` | Blocked (`10K/day` ceiling exceeded) | `$3,560.00 / mo` + QPM upgrade req. | `$1,250.10 / mo` (list rate) | **`$624.60 / mo`** (`$500` top-up adds `+$75` bonus; list rate) | Removes `10K/day` ceiling |

Three operational takeaways emerge immediately from those five volume tiers. First, projects running strictly under **`100` queries/day** (`3,000/mo`) previously paid `$0` on Google CSE; switching to EveryInfra `tool="web"` costs just **`$2.08 / month`**, meaning a single `$10` non-expiring deposit covers nearly five months of production traffic without monthly search-allowance expiration. Second, at Google CSE's **`10,000 / day` (`300K / mo`)** maximum, EveryInfra `/api/v1/search` cuts the monthly bill from `$1,485.00` to **`$208.20` (`-86.0%`)**—saving **`$15,321.60` annually** per Google project while also bypassing Vertex AI Search's `50`-domain boundary. Third, on EveryInfra, scaling past `10,000/day` requires no multi-project key sharding: default account throughput is `60` requests/minute (`86,400` queries/day), expandable via cumulative RPM tiers or 30-day rate packs, with non-expiring single top-up bonuses (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`; calls bill at list price) on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4).

By contrast, using [SerpAPI](https://serpapi.com/pricing) solely to replace `items[]` JSON search links scales steeply on standard subscription tiers: `5,000` searches/month on the **`$75/mo` Developer plan (`$15.00 / 1K`)** costs `21.6×` more per search than `/api/v1/search` (`$0.694 / 1K`), while unused monthly search quota expires at billing reset (always verify current tier limits on SerpAPI's official pricing site). Similarly, as noted in Google's [Agent Search quotas](https://cloud.google.com/generative-ai-app-builder/quotas) and [Brave's Dec 14, 2026 Google shutdown analysis](https://brave.com/learn/google-api-shutdown), exceeding Vertex AI Search's default `300` regional searches/minute quota directs teams to Configurable subscriptions starting at `1,000 QPM` and `50 GB` storage (~`$6,000/mo` baseline before add-ons).

## Selection Boundaries and Four-Step Cutover Before Jan 1, 2027

Choosing a replacement depends on whether your product searches your own sites, consumes rich Google SERP widgets, or queries the open web programmatically:

| Selection Criterion | EveryInfra `/api/v1/search` (`web`/`media`/`news`) | EveryInfra `web/search` (`/web-api/search`) | Google Vertex AI / Agent Search | SerpAPI (`Developer` & Up) |
| --- | --- | --- | --- | --- |
| **Best-Fit Workload** | Open-web JSON search, `site:` queries, image/news feeds, `100` to `900K+` calls/mo | Multi-country & explicit `language` (`hl`/`lr`) open-web SERPs | Private/enterprise corpus or `<= 50` owned domains inside Google Cloud | Full SERP extraction (ads, maps, shopping, knowledge panels) |
| **Domain & Daily Ceiling** | Full open web; no `10K/day` limit (`60 rpm` default, scalable) | Full open web; no `10K/day` limit | Hard **`50`-domain** website search cap; `300` QPM default | Open Google SERP capped by monthly subscription allotment |
| **Minimum Commitment** | **`$10` non-expiring USD**, `$0/mo` subscription | Same **`$10` USD balance**, `$0/mo` | Google Cloud billing + `$5/GB-mo` indexing above `10 GB` | **`$25–$75/mo`** (`Starter`/`Developer`); expires monthly |
| **Schema Validation Guard** | **`HTTP 422 unknown_param`** in `154.6 ms` at `$0.00` | **`HTTP 422`** validation at `$0.00` | Standard Cloud IAM/Discovery Engine errors | Errored searches unbilled per official pricing FAQ |

Follow this four-step cutover sequence to finish migration well before **January 1, 2027**:

1. **Inventory legacy `cx` settings and hidden flags**: Export every Programmable Search Engine configuration—included domains, excluded sites, `gl`/`hl`, and `searchType=image` flags—into code templates, and verify target schema types on [`/api/v1/search/tools`](https://api.everyinfra.com/api/v1/search/tools) and [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4).
1. **Deploy the `cse_dropin_search` adapter behind a feature flag**: Route `5%–10%` of live queries through `POST /api/v1/search` (`tool="web"` at `$0.694/1K`, `tool="media"` for images, or `web/search` at `$1.389/1K` where `language` isolation matters) while keeping downstream `items[].{title, link, displayLink, snippet}` parsers untouched.
1. **Assert zero `HTTP 422` parameter leaks in staging**: Confirm no caller forwards `cx`, `start`, or raw `dateRestrict` strings, and ensure exception handlers never retry `HTTP 422` responses.
1. **Cut over 100% traffic and revoke legacy Google keys**: Switch the remaining workload before `2026-12-31`, verify balance alerts on [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and API authentication in [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), and retire old `customsearch.googleapis.com` API keys cleanly.

Review full rate limits and single top-up bonus tiers on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), check endpoint payloads in [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and [`/web-api`](https://everyinfra.com/en/web-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (including [`/web-api/search`](https://everyinfra.com/en/web-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)), or read deeper benchmarks across [Google Custom Search API alternatives](https://everyinfra.com/en/blog/google-custom-search-api-alternative?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), [Bing Search API v7 retirement alternatives](https://everyinfra.com/en/blog/bing-search-api-v7-retirement-alternatives?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), and [SerpAPI alternatives](https://everyinfra.com/en/blog/serpapi-alternatives?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4). All third-party rates, quotas, and service terms—including Google Cloud Vertex AI Search and SerpAPI—remain subject to each vendor's official pricing pages.

Verification note: Drafted with AI assistance and verified by engineering staff on `2026-12-22` SGT. Google Custom Search JSON API discontinuation terms (`January 1, 2027`, `$5/1K` after `100/day`, `10,000/day` cap) and Vertex AI / Agent Search `50`-domain limits were verified against official Google documentation on `2026-12-22 00:40 SGT`; EveryInfra live platform totals (`145` platforms, `1,274` capabilities, `17` search tools) and all four OVH production receipts (`req_355b6c66abd748fe`, `req_fb23af8085664bcd`, `req_0eb75fd15a784867`, `req_a88cbbe4b9054d88`) were captured on `2026-12-22 00:47:46 SGT`. DataForSEO US search demand and SerpAPI pricing pages were checked on `2026-12-22`; third-party rates and quotas remain subject to each vendor's official pricing documentation.

## References

1. Google for Developers, "Custom Search JSON API Overview (Discontinuation January 1, 2027)", verified December 22, 2026, https://developers.google.com/custom-search/v1/overview
1. Google for Developers, "Method: `cse.list` | Custom Search JSON API", accessed December 22, 2026, https://developers.google.com/custom-search/v1/reference/rest/v1/cse/list
1. Google for Developers, "Resource: `Search` | Custom Search JSON API", accessed December 22, 2026, https://developers.google.com/custom-search/v1/reference/rest/v1/Search
1. Google Cloud Documentation, "Migrate from Custom Search Site Restricted JSON API", accessed December 22, 2026, https://developers.google.com/custom-search/v1/site_restricted_api
1. Google Programmable Search Engine Blog, "Updates to our Web Search Products & Programmable Search Engine Capabilities", January 20, 2026, https://programmablesearchengine.googleblog.com/2026/01/updates-to-our-web-search-products.html
1. Google Programmable Search Help Center, "Programmable Search Engine Versions (50 Domain Limit)", accessed December 22, 2026, https://support.google.com/programmable-search/answer/9069107
1. Google Programmable Search Help Community, "Updates to our Web Search Products", October 16, 2026, https://support.google.com/programmable-search/thread/473199482/updates-to-our-web-search-products-programmable-search-engine-capabilities
1. Google Cloud Documentation, "Agent Search Introduction (`discoveryengine.googleapis.com`)", accessed December 22, 2026, https://cloud.google.com/generative-ai-app-builder/docs/introduction
1. Google Cloud, "Agent Search Pricing", accessed December 22, 2026, https://cloud.google.com/generative-ai-app-builder/pricing
1. Google Cloud Documentation, "Quotas and Limits | Agent Search", accessed December 22, 2026, https://cloud.google.com/generative-ai-app-builder/quotas
1. Google Cloud Documentation, "Name Changes from Previous Versions (Vertex AI Search to Agent Search)", accessed December 22, 2026, https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes
1. Microsoft Learn, "Bing Search APIs Retiring on August 11, 2025", accessed December 22, 2026, https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement
1. Brave Learn, "Alternatives to the Google Search API: your options before the 2027 shutdown", updated December 14, 2026, https://brave.com/learn/google-api-shutdown
1. SerpAPI, "Plans and Pricing ($75/mo Developer Plan)", accessed December 22, 2026, https://serpapi.com/pricing
1. SerpAPI, "Google Search Engine Results API", accessed December 22, 2026, https://serpapi.com/search-api
1. DataForSEO Docs, "Google Ads Search Volume Live API", accessed December 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. EveryInfra, "Unified Search REST Endpoint (`POST /api/v1/search`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/search
1. EveryInfra, "Search Tools Catalog (`web`, `media`, `news`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/search/tools
1. EveryInfra, "Web Search Platform Catalog (`web/search`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=web
1. EveryInfra, "Live Platform Telemetry (`145` platforms, `1,274` capabilities, `17` search tools as of Dec 22, 2026 00:47 SGT)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`urllib.parse` — Parse URLs into components", https://docs.python.org/3/library/urllib.parse.html
1. PyPI, "`requests` — Python HTTP for Humans", https://pypi.org/project/requests/
1. GitHub Releases, "`googleapis/google-api-python-client` (`v2.204.1`, Dec 10, 2026)", https://github.com/googleapis/google-api-python-client/releases
1. Stack Overflow, "Google Custom Search JSON API returns 403 - project does not have access with billing enabled", https://stackoverflow.com/questions/79918133/google-customsearch-json-api-persistent-403-this-project-does-not-have-the-ac

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [中文版](https://everyinfra.com/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [Español](https://everyinfra.com/es/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [日本語](https://everyinfra.com/ja/blog/google-custom-search-json-api-2027-sunset-migration?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
- [Free Companion Tool: Google CSE Migration Calculator](https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html?ref=c1-hashnode-b-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-b-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
