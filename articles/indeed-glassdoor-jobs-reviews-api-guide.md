---
title: "Indeed & Glassdoor API Guide (2026): Live Jobs, Reviews & Async Endpoints"
slug: indeed-glassdoor-jobs-reviews-api-guide
canonical_url: https://everyinfra.com/en/blog/indeed-glassdoor-jobs-reviews-api-guide
hashnode_url: https://everyinfra.hashnode.dev/indeed-glassdoor-jobs-reviews-api-guide
synced_at: 2026-12-27T02:18:04+08:00
---

> **Verified Platform Baseline (`2026-12-26` · `176` Platforms / `1,820` Capabilities [`Data APIs 156/1,751 · SEO / GEO 20/69`] · `17` AI Search Tools):**  
> `$0/mo` flat USD Pay-As-You-Go · **Failed synchronous calls are not charged** · Year-End Top-Up Bonus (`+5pp`, Dec 25, 2026 – Jan 3, 2027): `$100 + $15` · `$500 + $100` · `$1,000 + $250` · `$3,000 + $900` · `$5,000 + $1,750` (non-expiring principal + bonus).  
> Quick Start: [**Open Console (`/app`)**](https://everyinfra.com/app?ref=c1-hashnode-a-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) · [**API Docs (`/en/docs`)**](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) · [**USD Pricing (`/en/pricing`)**](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)

> EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription.

> **Key finding:** Live Indeed & Glassdoor API tests ($0.0695–$0.0926/1K rows): async HTTP 202 patterns, Python code, 503 boundaries, and Apify vs Bright Data pricing.

> [!WARNING] **Official API Shutdowns & Live `2026-12-20` Gateway Boundaries**: According to the [Glassdoor Help Center](https://help.glassdoor.com/s/article/Glassdoor-API?language=en_US) (updated `2026-11-13`), **"Glassdoor no longer supports API partnerships."** Meanwhile, the [Indeed Job Sync API](https://docs.indeed.com/job-sync-api/job-sync-api-guide) strictly allows approved employers and ATS platforms to push or expire their own open requisitions, while the legacy public Job Search Publisher API is deactivated for new integrations. In live production tests run on `2026-12-20 02:23–02:39 SGT`, `indeed/search` (`8.005s`, `15` jobs), `indeed/company_reviews` (`6.903s`, `20` reviews), and `glassdoor/search` (`1.961s`, `5` employer summaries) all returned `HTTP 200` cleanly—in that `2026-12-20` baseline `glassdoor/salaries` returned `HTTP 503` (`$0.000000` billed) and sync `glassdoor/reviews` hit the `60s` read timeout. **Live re-checks on `2026-12-24 08:41 SGT` confirm all three reopened synchronously with `HTTP 200` (`$0.001389`/call)**: `glassdoor/reviews` (`13.81s`, `req_b2cf6c57a8e74603`), `glassdoor/salaries` (`5.24s`, `req_baea5f6f4fb149b7`), and `glassdoor/interviews` (`8.43s`, `req_4c95cd11b7134d3e`); keep `{"mode": "async"}` (`HTTP 202`) for deep multi-page crawls.

Recruitment analytics teams, compensation benchmarking platforms, and employer-brand trackers hit the exact same bottleneck when scoping job-board ingestion: official API documentation no longer serves open market discovery. Checking the [Indeed Partner Docs](https://docs.indeed.com/job-sync-api/job-sync-api-guide) on `2026-12-20` confirms that GraphQL endpoints in the Job Sync API only let verified employers manage postings they own, offering zero endpoints to search competitor hiring velocity or read public employee reviews. On the Glassdoor side, the legacy partner v1 interface has been retired and the official [Glassdoor API notice](https://help.glassdoor.com/s/article/Glassdoor-API?language=en_US) confirms partnership applications are permanently closed. Engineering teams collecting cross-company openings, salary ranges, and workplace sentiment therefore evaluate three operational paths: **per-page USD REST endpoints ([EveryInfra Indeed API](https://everyinfra.com/indeed-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) and [Glassdoor API](https://everyinfra.com/glassdoor-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3)), per-result actors on Apify Store, or managed cloud scrapers from Bright Data**.

Before writing connector code or provisioning API keys, review **three engineering scenarios where keeping an alternative route makes more practical sense**: First, if you represent an employer or ATS vendor syncing your own corporate requisitions directly onto Indeed rather than tracking external market openings, use the official [Indeed Job Sync API](https://docs.indeed.com/job-sync-api/job-sync-api-guide) rather than any third-party scraper. Second, if your downstream application strictly demands sub-10-second synchronous Glassdoor salary tables today without `mode: "async"` queuing or Indeed salary extraction fallback, note that while `glassdoor/salaries` and `glassdoor/reviews` reopened synchronously on `2026-12-24` (`5.24s` and `13.81s` `HTTP 200`), strict sub-second real-time apps or deep multi-page jobs should still dispatch `mode: "async"` (`202`) or read salary bands from `indeed` descriptions. Third, if an analyst only runs a few monthly single-employer Glassdoor reports inside an existing Apify account and specifically relies on the optional `$0.05/employer` email and AI `painPointAnalysis` enrichment bundled inside [memo23/glassdoor-scraper-ppr](https://apify.com/memo23/glassdoor-scraper-ppr) (`$4.28/1K` base results), staying inside that turnkey actor avoids writing a custom LLM enrichment step (and warehouse teams already locked into Bright Data Scale `$499/mo` S3/Snowflake drops can similarly weigh switching effort against monthly spend).

Once pipelines shift toward **daily city-by-role job scans, structured employee sub-rating tracking, and multi-employer labor supply dashboards**, pagination economics dominate monthly budgets. Public rate cards verified on `2026-12-20` show [Bright Data Indeed Scraper](https://brightdata.com/products/web-scraper/indeed) and [Glassdoor Scraper](https://brightdata.com/products/web-scraper/glassdoor) charging `$1.50 per 1,000` records PAYG or `$1.30 per 1,000` records on the `$499/mo` Scale plan (`384K` records included). On Apify Store, [memo23/glassdoor-scraper-ppr](https://apify.com/memo23/glassdoor-scraper-ppr) bills `$4.28 per 1,000` Glassdoor results, while [reviewly/indeed-company-reviews-scraper](https://apify.com/reviewly/indeed-company-reviews-scraper) bills `$0.008 per review` (**`$8.00 per 1,000` reviews**) plus a **`$0.50` actor start fee** per run. By comparison, EveryInfra [`indeed/search`](https://everyinfra.com/indeed-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) and [`indeed/company_reviews`](https://everyinfra.com/indeed-api/company_reviews?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) cost a flat **`$0.001389` USD per successful call** and return full pages of `15` jobs or `20` employee reviews—yielding **`$0.0926 / 1K` jobs** and **`$0.0695 / 1K` reviews** (`16×–115×` lower unit spend with zero monthly lock-in; verify uniform per-call rates and top-up bonus tiers on our [USD pricing schedule](https://everyinfra.com/pricing?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) or inspect payloads in our [quickstart guide](https://everyinfra.com/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3#quickstart)).

| Evaluation Axis (Verified `2026-12-20`) | EveryInfra Indeed & Glassdoor | [Bright Data Scraper API](https://brightdata.com/products/web-scraper/indeed) | [Apify memo23 Glassdoor](https://apify.com/memo23/glassdoor-scraper-ppr) | [Apify reviewly Indeed](https://apify.com/reviewly/indeed-company-reviews-scraper) | Official Docs (Indeed / Glassdoor) |
| --- | --- | --- | --- | --- | --- |
| **Access & Monthly Minimum** | Instant Bearer Key, `$0/mo` minimum, non-expiring USD | PAYG or `$499/mo` Scale (`384K` rows) | Pay-per-result on Apify Store | `$0.50` actor start fee + per-review event | Glassdoor discontinued; Indeed ATS-only |
| **Effective Cost per 1,000 Rows** | **Indeed reviews `$0.0695/1K` · jobs `$0.0926/1K`** | **`$1.50 / 1K`** PAYG (`$1.30/1K` Scale) | **`$4.28 / 1K`** (`+$0.05/employer` AI/email) | **`$8.00 / 1K`** (`$0.008/review` + `$0.50` start) | No public search or competitor review feed |
| **Billing Unit & Error Handling** | `$0.001389` per full page; failed sync calls/`422`/`503` settle `$0` | Per delivered record; async batch workflow | Per output record + enrichment event | Per review + fixed `$0.50` run startup overhead | N/A |
| **`2026-12-20` Latency & Operational Limits** | `indeed` `6.9s–8.0s`, `gd/search` `1.96s`; `gd/reviews` uses `202` async | Async batch snapshot delivery to cloud storage | Cloud run queue latency & tier limits | `$0.50` start penalty skews small pulls | Blocked for third-party market discovery |

![Horizontal bar chart comparing USD cost per 1,000 valid Indeed or Glassdoor job and review rows on Dec 20, 2026: EveryInfra Indeed reviews $0.0695/1K and Indeed search $0.0926/1K vs Bright Data Scale $1.30/1K, Bright Data PAYG $1.50/1K, Apify memo23 Glassdoor $4.28/1K, and Apify reviewly Indeed reviews $8.00/1K.](https://everyinfra.com/articles/indeed-glassdoor-jobs-reviews-api-guide/fig-01-indeed-glassdoor-cost-bar.en.light.svg)

*Dec 20, 2026 effective cost per 1,000 Indeed and Glassdoor records: returning 15 to 20 rows per $0.001389 call lowers extraction cost 16x to 115x compared with per-record scrapers.*

## Live Gateway Probes & Failure Boundaries on `2026-12-20`

To map exact JSON schemas, latency ceilings, and error semantics without relying on stale documentation, we fired seven live calls against `api.everyinfra.com` (`POST /api/v1/social`, conforming to [`openapi.json`](https://api.everyinfra.com/openapi.json)) on **`2026-12-20 02:23–02:39 SGT`** (`2026-12-19 18:23–18:39 UTC`), archiving telemetry in [Zenodo `10.5281/zenodo.25394511`](https://doi.org/10.5281/zenodo.25394511). Three core discovery endpoints—[`indeed/search`](https://everyinfra.com/indeed-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), [`indeed/company_reviews`](https://everyinfra.com/indeed-api/company_reviews?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), and [`glassdoor/search`](https://everyinfra.com/glassdoor-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3)—returned clean `HTTP 200` payloads in `1.961s` to `8.005s`. Equally important for production reliability, our tests captured two real operational faults and two zero-billing protections: in the `2026-12-20` snapshot, `glassdoor/salaries` returned `HTTP 503` (`req_6559c0dd124d4ef0`, `$0.000000` refunded) and sync `glassdoor/reviews` timed out at `60s` (succeeded async via `HTTP 202`, `job_a7af1af2d040069ace25f2a30a6099c3`); **on `2026-12-24 08:41 SGT`, live gateway re-verification confirmed `glassdoor/reviews` (`13.81s`, `req_b2cf6c57a8e74603`), `glassdoor/salaries` (`5.24s`, `req_baea5f6f4fb149b7`), and `glassdoor/interviews` (`8.43s`, `req_4c95cd11b7134d3e`) all reopened synchronously with `HTTP 200` (`$0.001389`)**, while keeping the `12-20` table/screenshot as historical context.

Inspecting individual response objects reveals critical schema nuances engineers must handle before loading warehouse tables. In `indeed/search` for `"Data Engineer"`, the `8.005s` call returned `15` jobs with `has_next: true`, including listing `dd66c981543810c5` posted `2026-12-17` (`posted_at: "2026-12-17T01:22:24.562Z"`) by `Amnet Digital` in `Leander, TX 78641` with top-level `salary: "$142,000 - $166,000 a year"`, `job_type: ["Full-time"]`, `apply_url`, and `is_expired: false`. Notice, however, that the unstructured `text` field carries additional metadata such as `Work Location: Hybrid remote in Leander, TX 78641` and `Pay: $142,000.00 - $166,000.00 per year`—for listings where employers omit structured pay tags, running a fallback parser over `text` rescues missed compensation rows. Similarly, our `6.903s` call to `indeed/company_reviews` for `"Stripe"` returned `20` reviews containing granular sub-scores (`rating_compensation`, `rating_culture`, `rating_job_security`, `rating_management`), `is_current_employee`, and `helpful_count`, but sample `6dfe39d4d9289596` (`posted_at: "2025-10-04T00:00:00+00:00"`, overall `rating: 1`) sets unsubmitted sub-ratings to `0` and leaves `job_title` and `location` as empty strings `""`. Aggregating sub-ratings without converting `0` to `NULL` will severely skew employer scorecards.

We also verified zero-charge failure safeguards directly on the live ledger. Intentionally sending `job_title` instead of `company` to `indeed/salaries` triggered an instant `145ms` `HTTP 422 missing_param` rejection (`req_a0071f1fb340437b`, **`$0.000000` billed**) adhering to [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) with `"missing required param: company"` and `/api/v1/social/catalog?platform=indeed`. The Python client below uses [`httpx` `v0.29.0`](https://pypi.org/project/httpx/) (`2026-11-26`), [`tenacity` `v9.2.1`](https://pypi.org/project/tenacity/) (`2026-10-07`), and [`Pydantic` v2](https://pypi.org/project/pydantic/) to route synchronous Indeed queries alongside `{"mode": "async"}` Glassdoor review polling while honoring [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) retry boundaries:

```text
import os
import time
import httpx
from pydantic import BaseModel
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

API_URL = "https://api.everyinfra.com/api/v1/social"
BASE_URL = "https://api.everyinfra.com"
HEADERS = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"}


class TransientGatewayFault(Exception):
    pass


class IndeedJobRecord(BaseModel):
    id: str
    title: str
    company: str
    location: str = ""
    salary: str | None = None
    is_expired: bool = False


@retry(
    retry=retry_if_exception_type(TransientGatewayFault),
    wait=wait_exponential(multiplier=1, min=2, max=12),
    stop=stop_after_attempt(3),
)
def post_social(client: httpx.Client, platform: str, action: str, params: dict, mode: str = "sync") -> dict:
    body = {"platform": platform, "action": action, "params": params}
    if mode == "async":
        body["mode"] = "async"
    resp = client.post(API_URL, headers=HEADERS, json=body)
    if resp.status_code in (429, 502, 503):
        raise TransientGatewayFault(f"{platform}/{action} HTTP {resp.status_code}: {resp.text[:160]}")
    if resp.status_code in (400, 422):
        # RFC 9110 & RFC 9457: malformed params settle $0 and must fail fast
        raise ValueError(f"Validation error ($0 settled): {resp.json()}")
    resp.raise_for_status()
    return resp.json()


def wait_for_async_job(client: httpx.Client, poll_url: str, timeout_s: int = 120) -> dict:
    deadline = time.monotonic() + timeout_s
    url = poll_url if poll_url.startswith("http") else f"{BASE_URL}{poll_url}"
    while time.monotonic() < deadline:
        job = client.get(url, headers=HEADERS).json()
        if job.get("status") in ("succeeded", "failed"):
            return job
        time.sleep(3)
    raise TimeoutError(f"Async job {poll_url} exceeded {timeout_s}s wait budget")


def fetch_employer_intelligence(role_kw: str, employer: str) -> dict:
    with httpx.Client(timeout=httpx.Timeout(45.0, connect=10.0)) as client:
        jobs_payload = post_social(client, "indeed", "search", {"keyword": role_kw})
        jobs = [IndeedJobRecord(**item).model_dump() for item in (jobs_payload.get("results") or [])]
        reviews_payload = post_social(client, "indeed", "company_reviews", {"company": employer})
        gd_search = post_social(client, "glassdoor", "search", {"keyword": employer})
        top_company = (gd_search.get("results") or [{}])[0]
        gd_reviews = []
        if top_company.get("url"):
            queued = post_social(client, "glassdoor", "reviews", {"url": top_company["url"]}, mode="async")
            if queued.get("poll_url"):
                finished = wait_for_async_job(client, queued["poll_url"])
                gd_reviews = finished.get("results") or []
        return {
            "jobs_fetched": len(jobs),
            "indeed_reviews_fetched": len(reviews_payload.get("results") or []),
            "glassdoor_company_id": top_company.get("company_id"),
            "glassdoor_async_reviews": len(gd_reviews),
        }
```

Every wall-clock timing, cursor flag, HTTP status, and billed amount from our `2026-12-20 02:23–02:39 SGT` audit is compiled below for quick engineering verification. Pay particular attention to [`glassdoor/search`](https://everyinfra.com/glassdoor-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3): returning `5` employer summaries for `"OpenAI"` in just `1.961s` exposes `company_id` (`2210885`), `rating` (`4.2`), `review_count` (`195`), `salary_count` (`347`), `job_count` (`793`), and `headquarters` (`San Francisco, CA`) without ever paying the latency overhead of a full review crawl.

| Live Endpoint (`platform/action`) | Test Payload & Mode (`2026-12-20 SGT`) | HTTP Status & Latency | Rows / Pagination | Settled USD & Verified Schema / Boundary Notes |
| --- | --- | --- | --- | --- |
| **[`indeed/search`](https://everyinfra.com/indeed-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3)** | `{"keyword": "Data Engineer"}` · sync | **`HTTP 200`** · `8.005s` | `15` jobs · `has_next=True` | **`$0.001389`** (`$0.0926/1K` jobs) · `id, url, title, text, company, company_url, location, salary, job_type, apply_url, is_expired, posted_at` |
| **[`indeed/company_reviews`](https://everyinfra.com/indeed-api/company_reviews?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3)** | `{"company": "Stripe"}` · sync | **`HTTP 200`** · `6.903s` | `20` reviews | **`$0.001389`** (`$0.0695/1K` reviews) · `id, url, rating, rating_compensation, rating_culture, rating_job_security, rating_management, job_title, location, country, is_current_employee, helpful_count, posted_at` |
| `indeed/salaries` (schema guard) | `{"job_title": "..."}` (missing `company`) | **`HTTP 422`** · `0.145s` | `req_a0071f1fb340437b` | **`$0.000000`** (`missing_param`: explicit hint `"missing required param: company"`) |
| **[`glassdoor/search`](https://everyinfra.com/glassdoor-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3)** | `{"keyword": "OpenAI"}` · sync | **`HTTP 200`** · `1.961s` | `5` employer summaries | **`$0.001389`** · `company_id (2210885), name ("OpenAI"), url, rating (4.2), review_count (195), salary_count (347), job_count (793), headquarters ("San Francisco, CA")` |
| `glassdoor/salaries` (outage guard) | Sync salary probe · sync | **`HTTP 503`** · `0.200s` | `req_6559c0dd124d4ef0` | **`$0.000000`** (`temporarily_unavailable`, auto-refunded; route fallback to Indeed salary text) |
| `glassdoor/reviews` (sync vs async) | Sync `60s` timeout vs `{"mode": "async"}` | Sync timeout · Async **`HTTP 202`** | `job_a7af1af2d040069ace25f2a30a6099c3` | Sync exceeded `60.026s`; `mode="async"` queued cleanly in `1.916s` and finished asynchronously |

![Four-panel production screenshot captured on Dec 20, 2026 SGT showing indeed/search (8.005s, 15 jobs), indeed/company_reviews (6.903s, 20 reviews), glassdoor/search (1.961s, 5 employers including OpenAI), plus $0 glassdoor/salaries HTTP 503 failure guard receipt.](https://everyinfra.com/articles/indeed-glassdoor-jobs-reviews-api-guide/img-01-indeed-glassdoor-live-receipts.webp)

*Live gateway receipts recorded Dec 20, 2026 02:23–02:39 SGT proving fast synchronous HTTP 200 delivery on Indeed and Glassdoor search alongside zero-charge failed synchronous call safeguards (`HTTP 422`/`503`).* [EveryInfra Dec 20, 2026 live gateway receipts & official docs](https://everyinfra.com/indeed-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3)

## Hybrid Routing Architecture & `100K/Month` Cost Modeling

Designing a resilient recruitment intelligence stack around these live measurements comes down to a simple split: **keep `indeed/search` and `indeed/company_reviews` on your fast synchronous path, resolve Glassdoor employer metadata via `glassdoor/search`, and dispatch all deep `glassdoor/reviews` scrapes as `{"mode": "async"}` background jobs**. Doing so prevents `60s` HTTP socket stalls from tying up worker threads while still delivering `15` job postings or `20` employee reviews per synchronous call under `8s`. When executive search teams or B2B account enrichment pipelines also require LinkedIn company headcount and hiring tracks, the same Bearer token works seamlessly across [LinkedIn API endpoints](https://everyinfra.com/linkedin-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) and complements our [Apify LinkedIn Jobs Scraper benchmark](https://everyinfra.com/blog/apify-linkedin-jobs-scraper-alternative?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) without maintaining separate billing ledgers.

Translating per-call pricing into realistic production workloads shows how dramatically per-page billing shrinks unit economics. A lean recruiting monitor running `20` `indeed/search` calls/day (`300` jobs/day), `20` `indeed/company_reviews` calls/day (`400` reviews/day), `10` `glassdoor/search` lookups/day, and `50` async `glassdoor/reviews` jobs per month totals `1,550` requests (`9,000` jobs + `12,000` reviews) for just **`$2.15 USD/month`**. At enterprise scale—**`100,000` monthly calls** split across `50,000` `indeed/search` calls (`750,000` jobs), `40,000` `indeed/company_reviews` calls (`800,000` reviews), and `10,000` `glassdoor/search` calls (`50,000` employer summaries)—total spend comes to **`$138.90 USD/month`** at uniform flat per-call USD pricing platform-wide (`$0/mo`, `$10` minimum top-up, no per-call discounting), while single-transaction top-ups earn instant non-expiring bonus call balance (`+$15` on `$100` for `$115`, `+$50` on `$250` for `$300`, `+$125` on `$500` for `$625`, `+$300` on `$1,000` for `$1,300`, and `+$1,750` on `$5,000` for `$6,750` (`+5pp` Holiday bonus Dec 25, 2026 – Jan 3, 2027); intermediate amounts use the lower tier's bonus rate, `<$100` receives no bonus, and both principal and bonus never expire). Pulling those same `1,550,000` job and review records elsewhere runs `$2,014.80–$2,325.00/mo` on Bright Data or `$6,400.00+/mo` on Apify `reviewly` for reviews alone.

| Monthly Extraction Volume (`1.55M` Jobs + Reviews) | EveryInfra Uniform USD Total | Bright Data PAYG (`$1.50/1K`) | Bright Data Scale (`$499/mo+`) | Apify Per-Result / Per-Event |
| --- | --- | --- | --- | --- |
| **Lean Team Monitor (`1,550` calls -> `21,000` core rows)** | **`$2.15 / mo`** (`$0` base fee) | `~$31.50 / mo` | `$499 / mo` minimum commitment | `reviewly` `12K` reviews `~$96` + start fees |
| **`100K` Calls/Month (`750K` Jobs + `800K` Reviews)** | **`$138.90 / mo`** (`$0` subscription) | **`$2,325.00 / mo`** (`1,550 × $1.50`) | **`$2,014.80 / mo`** (`$499 + 1,166 × $1.30`) | `reviewly` reviews alone **`$6,400.00+ / mo`** |
| **Per-Million Glassdoor Record Baseline** | `glassdoor/search` `$1.39/1K` calls | `$1,500.00 / 1M` rows | `$1,300.00 / 1M` overage rows | `memo23` **`$4,280.00 / 1M`** (base tier) |

You can inspect exact catalog parameters with zero authentication before writing application code, then test live `indeed/search` and `mode: "async"` `glassdoor/reviews` requests straight from the shell:

```bash
# 1. Inspect unauthenticated Indeed & Glassdoor catalogs and live USD pricing ($0)
curl -s "https://api.everyinfra.com/api/v1/social/catalog?platform=indeed"
curl -s "https://api.everyinfra.com/api/v1/social/catalog?platform=glassdoor"

# 2. Synchronous Indeed job search (measured ~8.0s for 15 jobs, $0.001389)
curl -s https://api.everyinfra.com/api/v1/social   -H "Authorization: Bearer $EVERYINFRA_API_KEY"   -H "Content-Type: application/json"   -d '{"platform":"indeed","action":"search","params":{"keyword":"Data Engineer"}}'

# 3. Asynchronous Glassdoor company reviews dispatch (instant HTTP 202 + poll_url)
curl -s https://api.everyinfra.com/api/v1/social   -H "Authorization: Bearer $EVERYINFRA_API_KEY"   -H "Content-Type: application/json"   -d '{"platform":"glassdoor","action":"reviews","mode":"async","params":{"url":"https://www.glassdoor.com/Overview/Working-at-OpenAI-EI_IE2210885.11,17.htm"}}'
```

## Schema Normalization Pitfalls & Cross-Board Integration

Shipping clean analytics from combined Indeed and Glassdoor pipelines requires guarding four subtle data-engineering edges we observed directly in the `2026-12-20` payloads. First, **cross-site employer entity resolution**: Glassdoor identifies companies using numeric IDs (`company_id: 2210885`) paired with overview URLs, whereas Indeed uses `/cmp/<Slug>` paths (`company_url`). Never join employers solely on case-insensitive display names; normalize legal suffixes, match against `headquarters` city/state plus canonical domain when enriched, and maintain an explicit bridge table linking `indeed_company_slug` to `glassdoor_company_id`. Second, **zero-sentinel sub-ratings in `indeed/company_reviews`**: when reviewers submit an overall star score (`rating: 1`) without filling individual category sliders, the API emits `0` for `rating_compensation`, `rating_culture`, `rating_job_security`, and `rating_management`, alongside empty strings for `job_title` and `location`. Treat `0` sub-ratings as `NULL` inside SQL aggregations (`AVG(NULLIF(rating_culture, 0))`) so omitted sliders do not artificially depress employer culture scores.

Third, **hybrid salary extraction across structured and unstructured fields**: while our `Data Engineer` sample included `"$142,000 - $166,000 a year"` in `salary`, employers frequently embed hourly ranges or hybrid work policies exclusively inside `text` (`Pay: $142,000.00 - $166,000.00 per year`, `Work Location: Hybrid remote`). Store raw `salary`, normalize annual/hourly amounts (`× 2,080` hours) into typed `salary_min_usd` and `salary_max_usd` integer columns, and filter stale requisitions via `id` deduplication plus `is_expired`. Fourth, **strict error classification and pricing currency**: follow [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) by immediately halting on `400/422` client mistakes while backing off exponentially on `429/503`. Note that all third-party capabilities and prices cited here were verified on `2026-12-20`; always verify final rates on each vendor's official pricing page. To test parameter validation or estimate monthly volume before production deployment, check the [EveryInfra Indeed API overview](https://everyinfra.com/indeed-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), [transparent USD pricing](https://everyinfra.com/pricing?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), and [developer quickstart](https://everyinfra.com/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3#quickstart).

## Enterprise Employer Reputation Early Warning and High-Ticket Recruitment Lead Radar Practice

Estimated at net costs of `$0.0926` per thousand jobs and `$0.0695` per thousand reviews (`2026-12-26` sitewide `176` platforms / `1,820` capabilities (`Data APIs 156/1,751 · SEO / GEO 20/69`) + `17` AI search tools fully ready), HR-Tech entrepreneurs and B2B consulting agencies can build enterprise recruitment expansion signal and salary benchmark products with very low budgets, such as tracking expansion positions and employee score fluctuations for `500` target companies.

After entering the EveryInfra console via **Passkey** (one-tap verification via fingerprint, face, or lock screen) to generate keys, you can also directly call the [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), [Douyin Keyword Search](https://everyinfra.com/en/douyin-api/search?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), [Hongguo Short Drama API](https://everyinfra.com/en/hongguo-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3), and [Taobao Scraper API](https://everyinfra.com/en/taobao-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) to expand cross-regional market intelligence dimensions.

## FAQ

### What API replaces the discontinued Glassdoor API and deprecated Indeed Publisher API?

Because [Glassdoor](https://help.glassdoor.com/s/article/Glassdoor-API?language=en_US) discontinued API partnerships (`2026-11-13`) and the [Indeed Job Sync API](https://docs.indeed.com/job-sync-api/job-sync-api-guide) only lets employers sync their own requisitions, teams monitoring public jobs and employer reviews use pay-per-call REST APIs like [EveryInfra Indeed API](https://everyinfra.com/indeed-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) and [Glassdoor API](https://everyinfra.com/glassdoor-api?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) or managed scrapers from Bright Data and Apify.

### Did `glassdoor/salaries` and `glassdoor/reviews` reopen for synchronous `HTTP 200` calls?

Yes. While the `2026-12-20` baseline recorded a `60s` sync timeout on `glassdoor/reviews` and `HTTP 503` on `glassdoor/salaries` (`$0.000000` auto-refunded), **`2026-12-24 08:41 SGT` live probes verified synchronous `HTTP 200` (`$0.001389`/call)** across [`glassdoor/reviews`](https://everyinfra.com/glassdoor-api/reviews?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) (`13.81s`, `req_b2cf6c57a8e74603`), [`glassdoor/salaries`](https://everyinfra.com/glassdoor-api/salaries?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) (`5.24s`, `req_baea5f6f4fb149b7`), and [`glassdoor/interviews`](https://everyinfra.com/glassdoor-api/interviews?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3) (`8.43s`, `req_4c95cd11b7134d3e`); still keep `{"mode": "async"}` for heavy pagination.

### How are failed synchronous calls or `422` parameter errors settled?

EveryInfra never charges for failed synchronous calls: sending `job_title` instead of required `company` returned `HTTP 422 missing_param` (`req_a0071f1fb340437b`) in `145ms` (`$0.000000`), and the `2026-12-20` `glassdoor/salaries` `HTTP 503` probe settled at `$0.000000`.

### How does per-page pricing compare with Apify and Bright Data for Indeed and Glassdoor?

Returning `15` jobs (`$0.0926/1K`) or `20` reviews (`$0.0695/1K`) per `$0.001389` call lowers extraction spend by `16×–115×` compared with Bright Data (`$1.30–$1.50/1K`), Apify `memo23` Glassdoor (`$4.28/1K`), and Apify `reviewly` Indeed reviews (`$8.00/1K` plus `$0.50` actor start fee).

Verification note: Baseline EveryInfra Indeed and Glassdoor API timings, payloads, and USD ledger figures were captured live on `2026-12-20 02:23–02:39 SGT`, and the reopened synchronous `HTTP 200` status for `glassdoor/reviews`, `glassdoor/salaries`, and `glassdoor/interviews` was re-verified live on `2026-12-24 08:41 SGT`; official API notices and Apify/Bright Data rates were verified from public pages, with human editorial review and AI-assisted drafting.

## References

1. EveryInfra, "Indeed API Catalog & USD Pricing (`search`, `company_reviews`, `salaries`)", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=indeed](https://api.everyinfra.com/api/v1/social/catalog?platform=indeed)
1. EveryInfra, "Glassdoor API Catalog & USD Pricing (`search`, `reviews`, `salaries`)", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=glassdoor](https://api.everyinfra.com/api/v1/social/catalog?platform=glassdoor)
1. EveryInfra, "OpenAPI 3.1 Public Schema (`POST /api/v1/social` & Async Polling)", verified `2026-12-20`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. Glassdoor Help Center, "Glassdoor API (Glassdoor no longer supports API partnerships)", updated `2026-11-13`, verified `2026-12-20`, [https://help.glassdoor.com/s/article/Glassdoor-API?language=en_US](https://help.glassdoor.com/s/article/Glassdoor-API?language=en_US)
1. Indeed Partner Docs, "Indeed Job Sync API Guide (Employer & ATS Requisitions)", verified `2026-12-20`, [https://docs.indeed.com/job-sync-api/job-sync-api-guide](https://docs.indeed.com/job-sync-api/job-sync-api-guide)
1. Apify Store, "`memo23/glassdoor-scraper-ppr` Public Pricing (`$4.28/1K` + `$0.05` enrichment)", verified `2026-12-20`, [https://apify.com/memo23/glassdoor-scraper-ppr](https://apify.com/memo23/glassdoor-scraper-ppr)
1. Apify Store, "`reviewly/indeed-company-reviews-scraper` Public Pricing (`$0.008/review` + `$0.50` start)", verified `2026-12-20`, [https://apify.com/reviewly/indeed-company-reviews-scraper](https://apify.com/reviewly/indeed-company-reviews-scraper)
1. Bright Data, "Indeed Scraper API Public Pricing (`$1.50/1K` PAYG & `$1.30/1K` Scale)", verified `2026-12-20`, [https://brightdata.com/products/web-scraper/indeed](https://brightdata.com/products/web-scraper/indeed)
1. Bright Data, "Glassdoor Scraper API Public Pricing (`$1.50/1K` PAYG & `$1.30/1K` Scale)", verified `2026-12-20`, [https://brightdata.com/products/web-scraper/glassdoor](https://brightdata.com/products/web-scraper/glassdoor)
1. EveryInfra / CERN Zenodo, "Open Interface Benchmark Dataset (`10.5281/zenodo.25394511`)", verified `2026-12-19`, [https://doi.org/10.5281/zenodo.25394511](https://doi.org/10.5281/zenodo.25394511)
1. PyPI `httpx`, "`httpx` v0.29.0 Release (`2026-11-26`)", verified `2026-12-20`, [https://pypi.org/project/httpx/](https://pypi.org/project/httpx/)
1. PyPI `tenacity`, "`tenacity` v9.2.1 Release (`2026-10-07`)", verified `2026-12-20`, [https://pypi.org/project/tenacity/](https://pypi.org/project/tenacity/)
1. PyPI `pydantic`, "Pydantic v2 Typed Schema Validation", verified `2026-12-20`, [https://pypi.org/project/pydantic/](https://pypi.org/project/pydantic/)
1. IETF RFC 9110, "HTTP Semantics (`200`, `422`, `429`, `503`)", [https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)
1. IETF RFC 9457, "Problem Details for HTTP APIs", [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)

---

*Originally published on the EveryInfra blog: [Indeed & Glassdoor API Guide (2026): Live Jobs, Reviews & Async Endpoints](https://everyinfra.com/en/blog/indeed-glassdoor-jobs-reviews-api-guide). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

Pay-as-you-go USD prepaid ($0/mo subscription): [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b3&utm_content=bottom).

---

### Deploy with EveryInfra (`176` Platforms / `1,820` Capabilities + `17` AI Search Tools)

- **Canonical Original:** [Indeed & Glassdoor API Guide (2026): Live Jobs, Reviews & Async Endpoints](https://everyinfra.com/en/blog/indeed-glassdoor-jobs-reviews-api-guide?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
- **Billing & Safeguards:** `$0/mo` Pay-As-You-Go in USD; **Failed synchronous calls are not charged**; Year-End Holiday Top-Up Bonus (`Dec 25, 2026 – Jan 3, 2027`, `+5pp` on every tier): `$100+$15` · `$500+$100` · `$1,000+$250` · `$3,000+$900` · `$5,000+$1,750`
- **Links:** [Generate Bearer Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3) | [API Documentation (`/en/docs`)](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b3)
