---
title: "GEO Monitoring: How Do You Track 20 Buyer Prompts Daily Across 6 AI Engines?"
slug: geo-ai-visibility-monitoring-20-prompts-daily
canonical_url: https://everyinfra.com/en/blog/geo-ai-visibility-monitoring-20-prompts-daily
hashnode_url: https://everyinfra.hashnode.dev/geo-ai-visibility-monitoring-20-prompts-daily
synced_at: 2026-12-23T01:23:21+08:00
---

> **Verified Live Benchmark & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,269` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [GEO Monitoring: How Do You Track 20 Buyer Prompts Daily Across 6 AI Engines?](https://everyinfra.com/en/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **中文完整版:** [everyinfra.com/blog/geo-ai-visibility-monitoring-20-prompts-daily](https://everyinfra.com/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **Edición en Español:** [everyinfra.com/es/blog/geo-ai-visibility-monitoring-20-prompts-daily](https://everyinfra.com/es/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **日本語完全版:** [everyinfra.com/ja/blog/geo-ai-visibility-monitoring-20-prompts-daily](https://everyinfra.com/ja/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **Free Zero-Login Utility:** [Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3) · [Generate PAYG API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) · [Search & SEO Hub (`94` Capabilities)](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)

> **20 Prompts x 6 Engines x 30 Days Cost Math & Dec 22, 2026 Live Baseline**
>
> - **Daily & monthly run rate (est.)**: Running `20` locked buyer prompts across `6` web AI engines (`chatgpt`, `gemini`, `google_ai_mode`, `copilot`, `google_ai_overview`, `perplexity`) generates `120` API calls per day. At `$0.00125` per call (`$1.25 / 1K`), daily spend is **`$0.15/day`** (est.), and a `30`-day month (`3,600` calls) totals **`$4.50/month`** (est.).
> - **Entry deposit runway (est.)**: A `$10` non-expiring balance lasts **`66` full days** (`7,920` calls plus `$0.10` remaining; `8,000` calls total capacity) with zero monthly seat lock-in.
> - **Live OVH receipts (`2026-12-22 12:38–12:42 SGT`)**: `ai_answers` (`chatgpt` row, `req_c20fd223b1aa4cee`) returned `5,224` Markdown chars and `11` citations; `perplexity/answer` (`req_fee276aa288548c3`) returned `10` citations for `$0.00125`; `google_ai_overview/answer` (`req_6ed98c58e45f473a`) returned `589` Markdown chars plus `links[]` for `$0.00125`; and `engines=["unknown_llm"]` (`req_5f20581ff4954b58`) triggered `HTTP 422 invalid_value` pre-execution validation in `163.9 ms` (`$0.00`).

Once a brand or GEO service provider ships new comparison pages, documentation updates, or third-party reviews, teams need reproducible daily evidence instead of occasional manual screenshots. **EveryInfra** launched [`/ai-answers-api`](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) on `2026-12-12` so developers can query `6` live web AI search engines through one Bearer endpoint and write brand mentions, citation counts, and first-mention ranks straight into `daily_mentions.csv`. Demand for systematic tracking continues to climb: DataForSEO US keyword metrics recorded `4,400/mo` searches for `generative engine optimization` and `2,900/mo` for `answer engine optimization`, while Bing Webmaster CN exact impressions from `2026-09-10` to `2026-12-10` hit `2,501` for Chinese GEO optimization queries and `96` / `39` for GEO tooling and tracking queries.

Before writing a single line of cron automation, you can inspect how live engines answer one target query in the interactive [AI Visibility Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), grab a Bearer token from the [quickstart docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3#quickstart), and confirm flat pay-as-you-go rates on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3). Keep two strict scope boundaries clear when presenting results to clients or executives: first, **EveryInfra** returns observed answers and citations verbatim and **never promises or guarantees raising AI citation counts or brand mentions**; second, the live gateway catalog verified on `2026-12-22 12:48 SGT` covers `145` platforms and `1,269` structured capabilities centered on live AI answers and public web/social data feeds rather than legacy keyword-volume or backlink databases. Your daily cron setup follows four clear steps:

1. **Lock `20` buyer prompts**: Store `8` discovery, `6` comparison, `4` troubleshooting, and `2` pricing/compliance prompts in `prompts_v1.json` without mid-week edits.
1. **Submit chunked async jobs**: Respect `len(prompts) * len(engines) <= 100` by sending two `60`-row batches (`10 × 6`) with `Idempotency-Key` to `POST /api/v1/social`.
1. **Parse `citations[]` and `links[]`**: Poll `GET /api/v1/jobs/{job_id}`, filter `status == "ok"`, strip tracking parameters, and merge both link arrays per domain.
1. **Append `daily_mentions.csv`**: Record `brand_mentioned`, `cited_url_count`, and `rank_of_first_mention` each morning for weekly SQL/CSV rollups.

Copy the `20`-prompt matrix below into `prompts_v1.json`—and follow one golden rule: **never edit prompt wording mid-week**, so week-over-week movement reflects retrieval changes rather than phrasing drift.

| ID | Bucket (`20` Fixed Prompts) | Buyer Stage | Sample Locked Prompt Text (`prompts_v1.json`) | Key CSV Fields Watched |
| --- | --- | --- | --- | --- |
| `P01` | Category discovery (`1/8`) | Shortlist search | `Best web scraping and structured social data API for AI agents in 2026?` | `brand_mentioned`, `rank` |
| `P02` | Category discovery (`2/8`) | Startup budget | `Which pay-as-you-go web data API fits a startup with a $50 monthly budget?` | `brand_mentioned`, `cited_url_count` |
| `P03` | Category discovery (`3/8`) | Technical shortlist | `Top 5 headless browser scraping APIs for dynamic SaaS pricing pages?` | `cited_domains`, `rank` |
| `P04` | Category discovery (`4/8`) | Commerce feeds | `Reliable product review and marketplace search API without monthly seat fees?` | `brand_mentioned`, `rank` |
| `P05` | Category discovery (`5/8`) | Social intelligence | `Which API returns structured Reddit and X posts with citations and timestamps?` | `brand_mentioned`, `cited_url_count` |
| `P06` | Category discovery (`6/8`) | Visibility tooling | `Best API for tracking brand mentions across ChatGPT, Gemini, and Perplexity?` | `brand_mentioned`, `rank` |
| `P07` | Category discovery (`7/8`) | Agent protocols | `Hosted remote MCP server options for connecting Claude to live web data?` | `brand_mentioned`, `cited_domains` |
| `P08` | Category discovery (`8/8`) | Hiring & leads | `Structured job listing and company data APIs with simple REST endpoints?` | `brand_mentioned`, `rank` |
| `P09` | Comparison `"A vs B"` (`1/6`) | DIY vs dashboard | `EveryInfra vs Peec AI: which fits automated daily GEO reporting in Python?` | `brand_mentioned`, `rank` |
| `P10` | Comparison `"A vs B"` (`2/6`) | API limits | `EveryInfra vs Otterly.AI for multi-engine prompt monitoring via REST API?` | `brand_mentioned`, `rank` |
| `P11` | Comparison `"A vs B"` (`3/6`) | SERP migration | `SerpApi vs Bright Data vs EveryInfra for Google AI Overview monitoring?` | `brand_mentioned`, `cited_domains` |
| `P12` | Comparison `"A vs B"` (`4/6`) | Web vs model API | `Gemini web grounded answers vs standard Gemini API for brand tracking?` | `cited_url_count`, `cited_domains` |
| `P13` | Comparison `"A vs B"` (`5/6`) | Unblocking stack | `Bright Data Web Unlocker vs managed REST endpoints for JSON extraction?` | `brand_mentioned`, `rank` |
| `P14` | Comparison `"A vs B"` (`6/6`) | Warehouse ingest | `DataForSEO vs pay-per-row REST APIs for daily AI search citations?` | `brand_mentioned`, `rank` |
| `P15` | Buyer-pain (`1/4`) | Anti-bot blocks | `How to avoid Cloudflare 403 blocks when scraping SaaS pricing pages daily?` | `cited_domains`, `brand_mentioned` |
| `P16` | Buyer-pain (`2/4`) | Job chunking | `How to batch 120 AI answer monitoring prompts without hitting job row limits?` | `brand_mentioned`, `cited_url_count` |
| `P17` | Buyer-pain (`3/4`) | Schema safety | `How do pre-execution HTTP 422 checks prevent wasted spend in data pipelines?` | `brand_mentioned`, `rank` |
| `P18` | Buyer-pain (`4/4`) | Missing arrays | `Why does Google AI Overview return empty citations arrays in JSON responses?` | `cited_url_count`, `cited_domains` |
| `P19` | Pricing/Compliance (`1/2`) | Billing terms | `Which AI visibility monitoring APIs use prepaid USD without monthly seat lock-in?` | `brand_mentioned`, `rank` |
| `P20` | Pricing/Compliance (`2/2`) | Rate transparency | `Does EveryInfra charge $1.25 per 1,000 AI engine answers with non-expiring USD balance?` | `brand_mentioned`, `rank` |

## Why Lock 20 Prompts Mid-Week, and How Much Does Daily Tracking Cost vs Peec AI & Otterly.AI?

Editing prompt strings mid-week is one of the fastest ways to invalidate a client baseline. When an operator swaps a single modifier on Wednesday—changing `"best CRM"` to `"best CRM for small SaaS teams"`—underlying search engines expand different sub-queries and retrieve different URLs, making Friday's delta impossible to interpret. Our `2026-12-16` six-engine benchmark of `100` unbranded US prompts (see the [full 6-engine citations study](https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)) yielded `541` valid responses and `2,551` citations spanning `759` distinct domains, where **`587` domains (`77.3%`) surfaced in only one engine**. Freezing `prompts_v1.json` Monday through Sunday and bumping to `prompts_v2.json` only on scheduled Monday checkpoints keeps noise out of your longitudinal CSV logs.

Running `20 prompts × 6 engines = 120` calls/day translates into **`$0.15/day`** (est.) or **`$4.50/month`** (est.) across `3,600` monthly calls at `$1.25 / 1K`. By contrast, published SaaS dashboard tiers verified directly on `2026-12-22` carry fixed monthly commitments and strict model or API thresholds. On [Peec AI's pricing page](https://peec.ai/pricing), **Starter (`$95/mo`)** tracks `50` prompts across `3` active models daily (`4,500` answers/mo, `1` project, `1` country) with **no REST API access** (MCP and CSV included; extra models cost `+$30/mo` each). **Pro (`$245/mo`)** covers `150` prompts × `3` models (`13,500` answers/mo, `2` projects, `3` countries, API/MCP included; extra models `+$70/mo`), and **Advanced (`$495/mo`)** covers `350` prompts × `3` models (`31,500` answers/mo, `5` projects, Looker Studio connector, API/MCP included; extra models `+$140/mo`).

![Horizontal bar chart comparing monthly USD spend for tracking 20 buyer prompts daily over 30 days: EveryInfra REST across 6 engines (3,600 calls/mo) costs an estimated $4.50/month ($0.15/day) versus Peec AI Starter at $95/mo (50 prompts, no REST API), OtterlyAI Standard at $189/mo (120 prompts, 2,000 API request cap), Peec AI Pro at $245/mo (150 prompts), and Peec AI Advanced at $495/mo (350 prompts).](https://everyinfra.com/articles/geo-ai-visibility-monitoring-20-prompts-daily/fig-01-daily-20-prompts-monthly-cost.light.svg)

*Dec 22, 2026 verified monthly baseline math: fixed 20-prompt daily monitoring across 6 engines ($4.50/mo est. PAYG) vs SaaS dashboard plans (subject to each vendor's official pricing page).*

At [Otterly.AI's pricing page](https://otterly.ai/pricing) verified on `2026-12-22`, **Lite (`$29/mo`)** caps usage at `16` prompts (`2,000` requests/mo across `4 of 11` engines, `1` workspace) with **no API and no MCP access**, falling short of a `20`-prompt × `6`-engine setup. **Standard (`$189/mo`)** includes `120` prompts (`15,000` requests/mo, `4 of 11` engines, unlimited workspaces, Data Studio connector) alongside a hard **`2,000` API requests/month** and `2,000` MCP requests/month limit (`+5,000` requests cost `€65/mo`). Because `20 × 6 = 120` queries/day crosses `2,000` requests on day `17` (`2,040` calls), full programmatic 6-engine tracking hits Standard's API cap mid-month, whereas direct REST calls stay at `$4.50/mo` (est.) with no monthly ceiling. All third-party quotas and prices remain subject to each vendor's official pricing page.

| Solution & Tier (`2026-12-22` Verified) | Monthly Entry / Floor | Prompt & Engine Scope | Programmatic API / Export | `20 Prompts × 6 Engines × 30 Days` (`3,600` Calls/Mo) Fit |
| --- | --- | --- | --- | --- |
| **EveryInfra `/ai-answers-api`** ([pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)) | **`$0/mo`**, `$10` non-expiring balance | All `6` engines included; `100` rows/job | **Uncapped REST JSON + DIY `daily_mentions.csv`** | **Est. `$4.50/mo`** (`$0.15/day`); `$10` deposit runs **`66` days** |
| **Otterly.AI Lite** ([pricing](https://otterly.ai/pricing)) | **`$29/mo`** | `16` prompts (`2,000` requests/mo), `4` engines | **No API, no MCP** | Too small for `20` prompts or `6` engines; no programmatic loop |
| **Peec AI Starter** ([pricing](https://peec.ai/pricing)) | **`$95/mo`** | `50` prompts × `3` models daily (`4,500`/mo) | **No REST API** (MCP + CSV) | Adding `3` extra engines requires add-on model packs (`+$30/model/mo`) |
| **Otterly.AI Standard** ([pricing](https://otterly.ai/pricing)) | **`$189/mo`** | `120` prompts (`15,000` requests/mo), `4` engines | **`2,000` API + `2,000` MCP / mo** | Reaches `2,000` API call limit on day `17` at `120` calls/day |
| **Peec AI Pro** ([pricing](https://peec.ai/pricing)) | **`$245/mo`** | `150` prompts × `3` models daily (`13,500`/mo) | API + MCP + CSV included | Fixed `$245/mo` base plus `+$70/mo` per added model beyond `3` |
| **Peec AI Advanced** ([pricing](https://peec.ai/pricing)) | **`$495/mo`** | `350` prompts × `3` models daily (`31,500`/mo) | API + MCP + Looker Studio | Designed for large multi-project UI teams; `110x` above `$4.50/mo` |

## How Do You Verify a Single Call with Curl and Test the HTTP 422 Guard?

Before scheduling daily batches, inspect one live `POST /api/v1/social` call, poll `GET /api/v1/jobs/{job_id}`, and intentionally trigger an `HTTP 422` validation rejection so your parser handles both paths cleanly. Full payload specifications live on the [AI Answers capability page](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json).

![Screenshot of four live OVH production API receipts captured on 2026-12-22 between 12:38 and 12:42 SGT: ai_answers ChatGPT returning 5,224 chars and 11 citations (req_c20fd223b1aa4cee), perplexity/answer returning 10 citations at $0.00125 (req_fee276aa288548c3), google_ai_overview returning 589 chars plus links[\] at $0.00125 (req_6ed98c58e45f473a), and an invalid engine array rejected by HTTP 422 pre-execution validation in 163.9 ms at $0 (req_5f20581ff4954b58).](https://everyinfra.com/articles/geo-ai-visibility-monitoring-20-prompts-daily/img-01-daily-20-prompts-receipts.webp)

*2026-12-22 12:38–12:42 SGT OVH live receipts showing normalized answer_markdown, citations[], links[], and 163.9 ms HTTP 422 validation rejection at $0.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)

Four live OVH production calls captured on `2026-12-22 12:38–12:42 SGT` illustrate the exact JSON schema your collector must handle:

| Live OVH Receipt (`2026-12-22 SGT`) | `request_id` / `job_id` | HTTP Status & Timing | Observed Payload Structure & Sources | Billed Amount (USD) |
| --- | --- | --- | --- | --- |
| **`ai_answers/answer`** ([ChatGPT API](https://everyinfra.com/en/chatgpt-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) row) | `req_c20fd223b1aa4cee` / `job_b4c970c67390727bd780522cbb19d26a` | `HTTP 200` (`12:38:40 SGT`) | `5,224` Markdown chars; `11` `citations` across `7` unique domains (`browserless.io`, `docs.browserbase.com`, `scrapingbee.com`, `brightdata.com`) + `7` `links` | `$0.0025` (`2` units = **`$0.00125`/row**) |
| **`perplexity/answer`** ([Perplexity API](https://everyinfra.com/en/perplexity-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)) | `req_fee276aa288548c3` / `job_fe758a633e91043824471cd740e74078` | `HTTP 200` (`12:40:21 SGT`) | `551` Markdown chars; `10` `citations` across `10` domains (`parallel.ai`, `firecrawl.dev`, `oxylabs.io`); `links: []` | **`$0.00125`** |
| **`google_ai_overview/answer`** ([AI Overview API](https://everyinfra.com/en/google-ai-overview-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)) | `req_6ed98c58e45f473a` / `job_d0a883594a62bd2355461cde06bce386` | `HTTP 200` (`12:40:43 SGT`) | `589` Markdown chars; **`citations: []`** while **`links[]` returned `1` URL** (`https://www.tavily.com`) | **`$0.00125`** |
| **Invalid `engines` validation guard** | `req_5f20581ff4954b58` (rejected pre-queue) | **`HTTP 422`** · **`163.9 ms`** | `code: "invalid_value"`, `param: "engines"`, `fault: "request"`, `retryable: false`, listing all `6` valid engine keys | **`$0.00`** (pre-execution validation) |

Notice `req_6ed98c58e45f473a`: `google_ai_overview` succeeded (`status == "ok"`) with `citations: []` while returning its external URL inside `links[]`. Always merge `citations[]` and `links[]` before deduplicating domains. Furthermore, the [AI Answers catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers) specifies four operational rules: first, keep `len(prompts) * len(engines) <= 100` per async job, splitting `20 × 6 = 120` rows into two `60`-row chunks (`10 × 6`); second, `country` (`us`, `gb`, `de`, `es`, `jp`, `sg`) routes `chatgpt`, `gemini`, `google_ai_mode`, and `google_ai_overview`, whereas `copilot` and `perplexity` ignore `country`; third, `language` applies exclusively to `google_ai_overview`; fourth, include an `Idempotency-Key` header on cron retries so crossing a five-minute UTC window boundary never creates duplicate jobs.

Run these two `curl` commands (aligned with [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) problem details and [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) HTTP semantics) to test both live execution and `HTTP 422` validation rejection:

```bash
# 1) Submit 1 prompt to Perplexity and Google AI Overview, then poll results
JOB_ID=$(curl -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: geo-smoke-$(date -u +%F)" \
  -d '{
    "platform": "ai_answers",
    "action": "answer",
    "params": {
      "prompts": ["Best structured SERP and web data API for AI agents 2026"],
      "engines": ["perplexity", "google_ai_overview"],
      "country": "us",
      "language": "en"
    }
  }' | python3 -c "import sys, json; print(json.load(sys.stdin)['job_id'])")

curl -sS "https://api.everyinfra.com/api/v1/jobs/${JOB_ID}" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" | python3 -m json.tool

# 2) Verify HTTP 422 pre-execution validation ($0.00, 163.9 ms observed)
curl -i -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "platform": "ai_answers",
    "action": "answer",
    "params": {
      "prompts": ["test"],
      "engines": ["unknown_llm"]
    }
  }'
```

## How Do You Automate the 20-Prompt Batch in Python and Export `daily_mentions.csv`?

The complete Python 3 collector below uses zero third-party packages—relying strictly on [`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`json`](https://docs.python.org/3/library/json.html), and [`csv`](https://docs.python.org/3/library/csv.html) (though teams already standardized on [`httpx`](https://www.python-httpx.org/) can swap `api_call` for an `httpx.Client` wrapper to poll chunks concurrently). It enforces the `20`-prompt count check, splits the `120` daily rows into two `60`-row jobs, passes `Idempotency-Key`, catches `HTTP 422` validation errors without retrying, strips `utm_source=chatgpt.com` and `#:~:text=` fragments, extracts `citations[].domain` plus `links[]`, computes `brand_mentioned`, `cited_url_count`, and `rank_of_first_mention`, and appends daily rows to `daily_mentions.csv`.

```text
#!/usr/bin/env python3
"""Daily 20-prompt x 6-engine GEO visibility collector (stdlib only)."""
import csv
import datetime as dt
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = "https://api.everyinfra.com"
API_KEY = os.environ["EVERYINFRA_API_KEY"]
TARGET_BRAND = "everyinfra"
TARGET_DOMAIN = "everyinfra.com"
ENGINES = [
    "chatgpt",
    "gemini",
    "google_ai_mode",
    "copilot",
    "google_ai_overview",
    "perplexity",
]
MAX_ROWS_PER_JOB = 100
OUT_CSV = Path("daily_mentions.csv")


def load_prompts(path: Path) -> list[dict]:
    """Load fixed 20-prompt baseline sheet (never edit wording mid-week)."""
    items = json.loads(path.read_text(encoding="utf-8"))
    if len(items) != 20:
        raise ValueError(f"Expected 20 locked prompts, got {len(items)}")
    return items


def api_call(
    method: str,
    path: str,
    payload: dict | None = None,
    idempotency_key: str | None = None,
) -> dict:
    """Call EveryInfra REST API; HTTP 422 stops pre-execution at $0.00."""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "User-Agent": "geo-daily-monitor/1.0",
    }
    if idempotency_key:
        headers["Idempotency-Key"] = idempotency_key
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(f"{API_BASE}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        if exc.code == 422:
            raise ValueError(f"Pre-execution validation rejected request (HTTP 422): {body}") from exc
        raise RuntimeError(f"HTTP {exc.code} on {path}: {body}") from exc


def normalize_url(raw: str) -> tuple[str, str]:
    """Strip utm_source=chatgpt.com and text-fragment anchors; return (url, domain)."""
    url = (raw or "").strip()
    if not url.startswith(("http://", "https://")):
        return "", ""
    parts = urllib.parse.urlsplit(url)
    kept = [p for p in urllib.parse.parse_qsl(parts.query) if p != ("utm_source", "chatgpt.com")]
    frag = parts.fragment.split(":~:text=")[0]
    cleaned = urllib.parse.urlunsplit((parts.scheme, parts.netloc, parts.path, urllib.parse.urlencode(kept), frag))
    host = (parts.hostname or "").lower().removeprefix("www.")
    return cleaned, host


def submit_and_poll(prompts: list[dict], run_date: str, country: str = "us") -> list[dict]:
    """Split 20 x 6 = 120 rows into <=100-row jobs and poll until terminal status."""
    chunk_size = max(1, MAX_ROWS_PER_JOB // len(ENGINES))
    rows_out: list[dict] = []
    for batch_idx in range(0, len(prompts), chunk_size):
        chunk = prompts[batch_idx : batch_idx + chunk_size]
        dispatch = api_call(
            "POST",
            "/api/v1/social",
            {
                "platform": "ai_answers",
                "action": "answer",
                "params": {
                    "prompts": [item["prompt"] for item in chunk],
                    "engines": ENGINES,
                    "country": country,
                    "language": "en",
                },
            },
            idempotency_key=f"geo20-{run_date}-b{batch_idx}",
        )
        job_id = dispatch["job_id"]
        while True:
            job = api_call("GET", f"/api/v1/jobs/{job_id}")
            status = job.get("status")
            if status in ("succeeded", "completed", "done"):
                rows_out.extend(job.get("results") or job.get("rows") or [])
                break
            if status in ("failed", "canceled"):
                raise RuntimeError(f"Job {job_id} ended with {status}: {job.get('error')}")
            time.sleep(8)
    return rows_out


def first_mention_rank(answer_md: str, citations: list[dict], brand: str, domain: str) -> int:
    """Return 1-based citation rank or numbered list mention rank (0 if absent)."""
    for idx, cite in enumerate(citations, 1):
        dom = (cite.get("domain") or "").lower().removeprefix("www.")
        if dom == domain or dom.endswith(f".{domain}"):
            return int(cite.get("position") or idx)
    ranked_lines = re.findall(r"(?m)^\s*(?:#{1,3}\s*)?(\d+)[.)]\s+(.+)$", answer_md)
    for num, line in ranked_lines:
        if brand.lower() in line.lower() or domain.lower() in line.lower():
            return int(num)
    return 1 if brand.lower() in answer_md.lower() else 0


def append_daily_csv(rows: list[dict], prompt_meta: dict[str, dict], run_date: str) -> int:
    """Write normalized daily brand mention metrics to daily_mentions.csv."""
    write_header = not OUT_CSV.exists()
    written = 0
    with OUT_CSV.open("a", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        if write_header:
            writer.writerow([
                "run_date", "prompt_id", "bucket", "engine", "status",
                "brand_mentioned", "cited_url_count", "target_domain_cited",
                "rank_of_first_mention", "cited_domains",
            ])
        for row in rows:
            status = str(row.get("status") or "failed")
            prompt_text = str(row.get("prompt") or "").strip()
            meta = prompt_meta.get(prompt_text, {"id": "unknown", "bucket": "unknown"})
            engine = str(row.get("engine") or "unknown").lower()
            if status != "ok":
                writer.writerow([run_date, meta["id"], meta["bucket"], engine, status, 0, 0, 0, 0, ""])
                written += 1
                continue
            md = str(row.get("answer_markdown") or row.get("answer_text") or "")
            mentioned = int(TARGET_BRAND in md.lower())
            raw_sources = (row.get("citations") or []) + (row.get("links") or [])
            seen_urls: set[str] = set()
            domains: list[str] = []
            domain_hit = 0
            for item in raw_sources:
                if not isinstance(item, dict):
                    continue
                clean_u, dom = normalize_url(str(item.get("url") or item.get("href") or ""))
                if not clean_u or clean_u in seen_urls:
                    continue
                seen_urls.add(clean_u)
                if dom and dom not in domains:
                    domains.append(dom)
                if dom == TARGET_DOMAIN or dom.endswith(f".{TARGET_DOMAIN}"):
                    domain_hit = 1
            rank = first_mention_rank(md, row.get("citations") or [], TARGET_BRAND, TARGET_DOMAIN)
            writer.writerow([
                run_date, meta["id"], meta["bucket"], engine, status,
                mentioned, len(seen_urls), domain_hit, rank, ";".join(domains),
            ])
            written += 1
    return written


if __name__ == "__main__":
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    sheet = load_prompts(Path("prompts_v1.json"))
    meta_map = {item["prompt"]: item for item in sheet}
    results = submit_and_poll(sheet, today)
    count = append_daily_csv(results, meta_map, today)
    print(f"{today}: wrote {count} rows to {OUT_CSV}")
```

Save the script as `geo_daily_cron.py`, place your locked `20` prompts in `prompts_v1.json`, and schedule one off-peak daily cron job (`02:15 UTC` / `10:15 SGT`) so `daily_mentions.csv` accumulates clean, non-overlapping snapshots:

```bash
# Run daily at 02:15 UTC (10:15 SGT) and append metrics to daily_mentions.csv
15 2 * * * cd /opt/geo-monitor && EVERYINFRA_API_KEY="ei_live_xxx" /usr/bin/python3 geo_daily_cron.py >> /var/log/geo_daily.log 2>&1
```

## How Do the 6 AI Engines Differ on Citations, and Where Are This Pipeline's Limits?

Interpreting weekly trends from `daily_mentions.csv` accurately requires separating how each engine retrieves and renders sources. Primary docs from [OpenAI Web Search](https://platform.openai.com/docs/guides/tools-web-search), [Google Search Central AI features](https://developers.google.com/search/docs/appearance/ai-features), [Perplexity overview](https://docs.perplexity.ai/getting-started/overview), [Gemini API models](https://ai.google.dev/gemini-api/docs/models), and [Microsoft Copilot overview](https://learn.microsoft.com/en-us/copilot/overview)—alongside `2026` peer research ([arXiv:2610.15033](https://arxiv.org/abs/2610.15033) showing retrieval explains `32%` of citation variance vs `2.8%` for page formatting, and [arXiv:2604.25707](https://arxiv.org/abs/2604.25707) separating citation selection from prose absorption)—confirm that single-engine reporting distorts visibility. Our `2026-12-16` six-engine US study ([read the benchmark](https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)) reinforces these differences across `541` valid answers:

| AI Engine Endpoint | Dec 16 `100`-Prompt Yield | Observed Citation Structure | Locale Parameter Scope | Reporting Interpretation Rule |
| --- | --- | --- | --- | --- |
| **[ChatGPT API](https://everyinfra.com/en/chatgpt-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)** (`chatgpt`) | `65 / 100` (`462` citations) | Full page URLs plus `web_search_triggered` flag | Accepts `country` | Strip `utm_source=chatgpt.com` before counting unique cited URLs |
| **[Gemini API](https://everyinfra.com/en/gemini-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)** (`gemini`) | `93 / 100` (`461` citations) | Page URLs (`~5` per answer) + `model` label | Accepts `country` | Deduplicate multiple section links pointing to one domain |
| **[Google AI Mode API](https://everyinfra.com/en/google-ai-mode-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)** (`google_ai_mode`) | `91 / 100` (`210` citations) | `200/210` URLs resolve to root site homepages | Accepts `country` | Aggregate at registered root domain level rather than exact page path |
| **[Copilot API](https://everyinfra.com/en/copilot-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)** (`copilot`) | `99 / 100` (`303` citations) | `1–5` source cards per answer; median `4,061` chars | Ignores `country` | Surfaces distinct software directory domains absent in Google/ChatGPT |
| **[Google AI Overview API](https://everyinfra.com/en/google-ai-overview-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)** (`google_ai_overview`) | `93 / 100` (`8` w/ `citations`) | Often leaves `citations: []` and places URLs in `links[]` | Accepts `country` + `language` | Merge `citations[]` and `links[]` and track `brand_mentioned` separately |
| **[Perplexity API](https://everyinfra.com/en/perplexity-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)** (`perplexity`) | `100 / 100` (`998` citations) | Highest citation density (`~10` per answer) | Ignores `country` | Benchmark third-party listicles and comparison hubs your brand lacks |

Keep two operational limits explicit with clients and stakeholders. First, automated daily tracking observes baseline mentions and citations exactly as engines return them today—it **never guarantees raising AI citation counts or product recommendations**. Second, **EveryInfra** (`145` platforms and `1,269` capabilities on `2026-12-22 12:48 SGT`) provides structured AI answers and web/social feeds rather than legacy SEO keyword-volume or backlink databases. Whenever you want to run a quick manual sanity check before editing `prompts_v1.json`, start in the [AI Visibility Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), or head straight to [`/ai-answers-api`](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [`/ai-answers-api/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), and the [quickstart guide](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3#quickstart) to deploy your daily cron loop.

## Frequently Asked Questions

### Why should you keep the 20 buyer prompts frozen mid-week?

Changing even two words inside a buyer prompt alters query fan-out terms sent by ChatGPT, Gemini, or Google AI Mode to their live web indexes. If prompt wording changes mid-week, a jump or drop in `brand_mentioned` on Friday mixes phrasing noise with genuine citation movement. Keep `prompts_v1.json` locked Monday through Sunday and introduce edits only under versioned Monday snapshots such as `prompts_v2.json`.

### How much does daily 20-prompt tracking across 6 engines cost, and what happens on invalid parameters?

Running `20` prompts across `6` engines equals `120` rows per day, or `3,600` rows over a `30`-day month. At `$0.00125` per call (`$1.25 / 1K`), daily spend is an estimated `$0.15/day` and monthly spend is an estimated `$4.50/month`, meaning a `$10` non-expiring deposit covers roughly `66` full daily runs. As confirmed on `2026-12-22` (`req_5f20581ff4954b58`), invalid inputs such as an unknown engine name fail pre-execution parameter validation with `HTTP 422 invalid_value` in `163.9 ms` (`$0.00`).

### Why did Google AI Overview return an empty `citations` array in the live Dec 22 receipt?

In live OVH receipt `req_6ed98c58e45f473a` (`2026-12-22 12:40 SGT`), `google_ai_overview/answer` returned `589` Markdown characters and placed its outbound source (`https://www.tavily.com`) in `links[]` while leaving `citations: []` empty. Similarly, in our `2026-12-16` `100`-prompt study, only `8 of 93` Google AI Overview responses carried `citations[]`. Merging `citations[]` and `links[]` in Python ensures every rendered source URL is counted while tracking text mentions independently.

### Does daily GEO monitoring automatically improve brand mentions in AI search?

No. Both [`/ai-answers-api`](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and the cron script strictly observe and log raw engine answers and cited URLs as returned at query time. They never promise higher citation counts or rankings; instead, they surface concrete gaps—such as third-party review directories or technical docs repeatedly cited ahead of your domain—that your content and engineering teams can address offline.

Verification note: Authored with AI assistance and verified by engineering on `2026-12-22` SGT; live OVH API receipts (`req_c20fd223b1aa4cee`, `req_fee276aa288548c3`, `req_6ed98c58e45f473a`, and `req_5f20581ff4954b58`) and catalog counts (`145` platforms, `1,269` capabilities) were captured between `12:38` and `12:48` SGT on `2026-12-22`. Peec AI and Otterly.AI tiers were verified on `2026-12-22` and remain subject to each vendor's official pricing page.

## References

1. EveryInfra, "AI Answers Capability Catalog (`ai_answers`)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers
1. EveryInfra, "Live Platform Stats JSON (145 platforms / 1,269 capabilities)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified `2026-12-22`, https://api.everyinfra.com/openapi.json
1. Peec AI, "Pricing (Starter $95 / Pro $245 / Advanced $495)", verified `2026-12-22`, https://peec.ai/pricing
1. Otterly.AI, "Pricing (Lite $29 / Standard $189 / API 2K cap)", verified `2026-12-22`, https://otterly.ai/pricing
1. Google Search Central, "AI Features and Your Website", https://developers.google.com/search/docs/appearance/ai-features
1. OpenAI Platform Docs, "Web Search Tool Guide", https://platform.openai.com/docs/guides/tools-web-search
1. Perplexity Docs, "Getting Started Overview", https://docs.perplexity.ai/getting-started/overview
1. Google AI for Developers, "Gemini API Models", https://ai.google.dev/gemini-api/docs/models
1. Microsoft Learn, "Microsoft Copilot Overview", https://learn.microsoft.com/en-us/copilot/overview
1. Python 3 Standard Library, "urllib.request — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "csv — CSV File Reading and Writing", https://docs.python.org/3/library/csv.html
1. Python 3 Standard Library, "json — JSON encoder and decoder", https://docs.python.org/3/library/json.html
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. arXiv:2610.15033, "What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization", `2026-10-10`, https://arxiv.org/abs/2610.15033
1. arXiv:2604.25707, Zhang, He & Yao, "From Citation Selection to Citation Absorption", `2026-04-29`, https://arxiv.org/abs/2604.25707

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Read the complete interactive charts and test live endpoints across **`145` platforms (`1,269` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [中文版](https://everyinfra.com/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [Español](https://everyinfra.com/es/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [日本語](https://everyinfra.com/ja/blog/geo-ai-visibility-monitoring-20-prompts-daily?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
- [Free Companion Tool: Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [Get API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
