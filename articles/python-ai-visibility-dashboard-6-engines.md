---
title: "Generative Engine Optimization in Python: 6-Engine Dashboard ($1.25/1K)"
slug: python-ai-visibility-dashboard-6-engines
canonical_url: https://everyinfra.com/en/blog/python-ai-visibility-dashboard-6-engines
hashnode_url: https://everyinfra.hashnode.dev/python-ai-visibility-dashboard-6-engines
synced_at: 2026-12-23T01:23:53+08:00
---

> **Verified Live Benchmark & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,269` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Generative Engine Optimization in Python: 6-Engine Dashboard ($1.25/1K)](https://everyinfra.com/en/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **中文完整版:** [everyinfra.com/blog/python-ai-visibility-dashboard-6-engines](https://everyinfra.com/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **Edición en Español:** [everyinfra.com/es/blog/python-ai-visibility-dashboard-6-engines](https://everyinfra.com/es/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **日本語完全版:** [everyinfra.com/ja/blog/python-ai-visibility-dashboard-6-engines](https://everyinfra.com/ja/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **Free Zero-Login Utility:** [Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3) · [Generate PAYG API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) · [Search & SEO Hub (`94` Capabilities)](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)

```text
+---------------------------+     +------------------------------+     +---------------------------------+     +-----------------------------+
| 1. Batch Submit (Async)   | --> | 2. Poll job_id Concurrently  | --> | 3. Domain Registry Normalize    | --> | 4. Mention-Share & BI CSV   |
| 6 x POST /api/v1/social   |     | GET /api/v1/jobs/{job_id}    |     | strip www/sub + 2-part TLD      |     | brand regex + MD tables     |
| platform=<engine>         |     | terminal: succeeded/partial  |     | 1 count per reg-domain / answer |     | engine + domain CSV export  |
| + Idempotency-Key header  |     | Dec 16: 541/600 ok (2,451 c) |     | Dec 16: 759 unique reg-domains  |     | Dec 22 OVH: $1.25 / 1K rows |
+---------------------------+     +------------------------------+     +---------------------------------+     +-----------------------------+
```

Developers building an internal **generative engine optimization** telemetry stack quickly run into two incompatible engineering walls. Standard LLM completion endpoints return parametric text without live web-search citation panels, while scripting headless browsers across ChatGPT, Gemini, Google AI Mode, Copilot, Google AI Overview, and Perplexity breaks every time an interface updates its DOM selectors, session cookies, or anti-bot wall; EveryInfra fixes that ingestion gap with its unified [AI Answers API](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3). Launched on `2026-12-12` (and verified across the full catalog on `2026-12-19`), the gateway puts all six live web engines behind one Bearer key and an asynchronous JSON schema priced at **`$0.00125` per engine answer (`$1.25 / 1,000` calls)**.

To establish an empirical baseline before writing the Python collector, we executed a `600`-prompt unbranded US software buyer sweep on `2026-12-16` between `13:00` and `13:12` Singapore time (`SGT`), dispatching `100` prompts to each of the six engines. That run returned **`541` valid `status=ok` answers**, **`2,451` per-engine summed citations** (logged as `2,551` headline links in the published Dec 16 cross-engine report, plus `1,436` inline body links), and **`759` unique registered domains**. On `2026-12-22` between `12:38` and `12:42` `SGT`, fresh live checks on OVH verified [`ai_answers/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`req_c20fd223b1aa4cee`, `2` billed units at `$0.0025`), `perplexity/answer` (`req_fee276aa288548c3`, `$0.00125`), `google_ai_overview/answer` (`req_6ed98c58e45f473a`, `$0.00125`), and an invalid-engine schema rejection (`req_5f20581ff4954b58`, stopped pre-execution by `HTTP 422` validation in `163.9 ms` at `$0.00`). Before wiring your cron job, you can also run single queries interactively in the [free AI Visibility Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) or inspect [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and the [quickstart documentation](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3#quickstart); note that EveryInfra provides strictly observational extraction and never promises to increase AI citation frequency.

| Engine (`platform` ID) | Dec 16 Job ID (`2026-12-16 13:00–13:12 SGT`) | Answered / Prompts | Non-OK Breakdown | Answers w/ `citations` | `citations` Count | Answers w/ `links` (Count) | Distinct Reg. Domains | Median Answer Chars |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Perplexity** (`perplexity`) | `job_fb5f4fb2087c678b2a67fcc71f216862` | `100 / 100` | `0` | `100` | `998` | `4` (`9` links) | `451` | `397` |
| **Copilot** (`copilot`) | `job_6f5141d056d3bb79c08f2d30a28ac6be` | `99 / 100` | `timeout: 1` | `99` | `303` | `0` (`0` links) | `134` | `4,061` |
| **Gemini** (`gemini`) | `job_10f6cd6003a66725a50e3e64a3bd4fd5` | `93 / 100` | `timeout: 7` | `89` | `461` | `83` (`223` links) | `169` | `2,728` |
| **Google AI Overview** (`google_ai_overview`) | `job_349dff58dd2e555f4c777ab28c1611a5` | `93 / 100` | `timeout: 5`, `no_answer: 2` | `8` | `17` | `69` (`254` links) | `10` | `1,446` |
| **Google AI Mode** (`google_ai_mode`) | `job_cfff56c4bcc652953094f87ec5963fe8` | `91 / 100` | `timeout: 9` | `91` | `210` | `91` (`719` links) | `79` | `5,288` |
| **ChatGPT** (`chatgpt`) | `job_afd837c2ccc0a341f90f5d4ab68f62bf` | `65 / 100` | `timeout: 35` | `64` | `462` | `52` (`231` links) | `190` | `2,649` |
| **All 6 Engines Combined** | Six async `POST /api/v1/social` jobs | **`541 / 600`** | `59` non-ok | **`451`** | **`2,451`** | **`299`** (`1,436` links) | **`759`** (union) | — |

> **Key Engineering Signals From the Dec 16 Sweep & Dec 22 OVH Verification**
>
> - **Sharp cross-engine source isolation**: Across the `541` answered Dec 16 rows, `g2.com` (`18.7%`), `pcmag.com` (`15.0%`), `zapier.com` (`10.5%`), and `reddit.com` (`9.4%`) topped overall share, yet `587` of `759` unique domains (`77.3%`) appeared on only a single engine and only `capterra.com` (`6.8%`) scored across all six.
> - **Google AI Overview schema split**: While `google_ai_overview` succeeded on `93/100` prompts, only `8` answers populated structured `citations[]` (`17` items across `10` domains), whereas `69` answers placed root links solely inside inline `links[]`—making separate tracking of both arrays essential.
> - **Dec 22 OVH live receipts & `422` validation guard**: Live `2026-12-22 12:38–12:42 SGT` OVH probes returned `5,224` Markdown chars and `11` citations from [`ai_answers/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`req_c20fd223b1aa4cee`), `10` citations from `perplexity/answer` (`req_fee276aa288548c3`, `$0.00125`), inline `links[]` with empty `citations[]` on `google_ai_overview/answer` (`req_6ed98c58e45f473a`), and `HTTP 422` validation rejection in `163.9 ms` (`req_5f20581ff4954b58`, `$0.00`).
> - **Predictable REST unit economics**: At `$0.00125` per engine answer (`$1.25 / 1K` calls) with a `$10` non-expiring minimum wallet balance, one full `6`-engine × `100`-prompt benchmark costs `~$0.75` at list rate; [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) confirms `145` live platforms, `1,269` capabilities, and `17` search tools.

![Horizontal bar chart illustrating the Python 6-engine visibility dashboard citation output from the Dec 16, 2026 100-prompt run and Dec 22 OVH verification: Perplexity 998 citations (451 domains, 100/100 ok), ChatGPT 462 citations (190 domains, 65/100 ok), Gemini 461 citations (169 domains, 93/100 ok), Copilot 303 citations (134 domains, 99/100 ok), Google AI Mode 210 citations (79 domains, 91/100 ok), and Google AI Overview 17 citations (10 domains, 8 of 93 ok answers carrying citations).](https://everyinfra.com/articles/python-ai-visibility-dashboard-6-engines/fig-01-python-6-engine-citations-output.light.svg)

*Dec 16, 2026 6-engine 100-prompt baseline (2,451 summed structured citations across 541 ok answers) verified against Dec 22 OVH pipeline contracts.*

## Unified Ingestion Architecture and Dec 22 Live OVH Receipts

Before writing a line of Python, choose the right dispatch granularity from EveryInfra's [OpenAPI 3.1 specification](https://api.everyinfra.com/openapi.json) and [AI Answers catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers). Sending `platform="ai_answers"` and `action="answer"` to `POST /api/v1/social` enforces `len(prompts) × len(engines) <= 100` per job, which caps all-six-engine requests at **`16` prompts per async batch** (`16 × 6 = 96 <= 100`). For a production visibility dashboard tracking `50` to `100` prompts per run, dispatching **six separate asynchronous `POST /api/v1/social` jobs concurrently**—setting `platform` to `"chatgpt"`, `"gemini"`, `"google_ai_mode"`, `"copilot"`, `"google_ai_overview"`, and `"perplexity"`—allows up to `100` prompts inside each engine job and prevents slower web UIs from delaying faster engines like Perplexity.

Each platform exposes subtle parameter and response differences documented by the underlying providers and mirrored in EveryInfra's normalized schema. OpenAI's [Web Search tool guide](https://platform.openai.com/docs/guides/tools-web-search) details dynamic web retrieval, which appears on [`chatgpt/answer`](https://everyinfra.com/en/chatgpt-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) rows as the boolean `web_search_triggered` flag. Google's [Grounding with Google Search](https://ai.google.dev/gemini-api/docs/google-search) and [AI Features documentation](https://developers.google.com/search/docs/appearance/ai-features) reflect distinct presentation modes: [`gemini/answer`](https://everyinfra.com/en/gemini-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) includes a `model` string, while [`google_ai_mode/answer`](https://everyinfra.com/en/google-ai-mode-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and [`google_ai_overview/answer`](https://everyinfra.com/en/google-ai-overview-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) return root-homepage URLs (`https://www.reddit.com/`, etc.) in `citations[]` and `links[]` while preserving the source page title. Because Microsoft's [Copilot architecture](https://learn.microsoft.com/en-us/copilot/overview) and Perplexity's [developer overview](https://docs.perplexity.ai/getting-started/overview) run region-agnostic search pipelines in this gateway, `copilot` and `perplexity` reject or omit `country`, and `language` applies strictly to `google_ai_overview` (default `en`; pass e.g. `zh-CN` or `ja` when matching interface localization). For deep empirical breakdowns of those behaviors, read our [6-engine 100-prompt citation study](https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and [Gemini Web vs. API 50-prompt comparison](https://everyinfra.com/en/blog/gemini-web-vs-api-50-prompts-comparison?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3).

On `2026-12-22` between `12:38` and `12:42` `SGT`, four live OVH production requests verified both the normalized JSON shape and pre-execution error validation:

| Dec 22 OVH Live Probe (`2026-12-22 SGT`) | Request ID | Job ID / Latency | Status & Verified Payload Shape | Billed USD | Rate / 1K |
| --- | --- | --- | --- | --- | --- |
| **`ai_answers/answer`** (`US`, `Browserbase`/scraping prompt) | `req_c20fd223b1aa4cee` (`12:38 SGT`) | `job_b4c970c67390727bd780522cbb19d26a` | `HTTP 200` · `succeeded`, `units=2`; ChatGPT row returned `5,224` Markdown chars, `11` `citations`, `7` `links`, `web_search_triggered: true`, and a 4-col Markdown table | **`$0.00250`** | `$1.25 / 1K` engine row |
| **`perplexity/answer`** (`Best structured SERP... 2026`) | `req_fee276aa288548c3` (`12:40 SGT`) | `job_fe758a633e91043824471cd740e74078` | `HTTP 200` · `succeeded`, `551` Markdown chars with `[1][2][3][4]` footnotes and `10` `citations` (`parallel.ai`, `sfailabs.com`, `brightdata.com`, `firecrawl.dev`, etc.) | **`$0.00125`** | **`$1.25 / 1K`** |
| **`google_ai_overview/answer`** (`US`, identical prompt) | `req_6ed98c58e45f473a` (`12:40 SGT`) | `job_d0a883594a62bd2355461cde06bce386` | `HTTP 200` · `succeeded`, `589` structured Markdown chars; `citations: []` empty alongside `1` entry in `links[]` | **`$0.00125`** | **`$1.25 / 1K`** |
| **`ai_answers/answer` 422 Guard** (`engines: ["unknown_llm"]`) | `req_5f20581ff4954b58` (`12:42 SGT`) | `163.9 ms` | `HTTP 422` validation · `code: "invalid_value"`, `fault: "request"`, `retryable: false`, returning valid enum options per [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) | **`$0.00000`** | **`$0.00`** (pre-exec stop) |

![Screenshot of four live Dec 22, 2026 12:38 to 12:42 SGT OVH production API receipts for the 6-engine Python dashboard pipeline: panel 1 shows ai_answers returning HTTP 200 with ChatGPT 5,224 chars and 11 citations including browserless.io and docs.browserbase.com (req_c20fd223b1aa4cee); panel 2 shows perplexity/answer returning HTTP 200 with 10 citations at $0.00125 (req_fee276aa288548c3); panel 3 shows google_ai_overview returning HTTP 200 with inline links at $0.00125 (req_6ed98c58e45f473a); panel 4 shows HTTP 422 schema validation guard catching unknown_llm in 163.9 ms at $0 (req_5f20581ff4954b58).](https://everyinfra.com/articles/python-ai-visibility-dashboard-6-engines/img-01-python-6-engine-dashboard-receipts.webp)

*Dec 22, 2026 12:38–12:42 SGT live OVH receipt screenshot validating multi-engine JSON normalization and HTTP 422 pre-execution guards.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)

Two structural lessons emerge directly from inspecting those four payloads. First, `req_c20fd223b1aa4cee` shows that ChatGPT routinely synthesizes full Markdown pricing and feature comparison tables inside `answer_markdown`; parsing those pipe tables in Python exposes whether your product sits inside structured buyer grids rather than just trailing paragraphs. Second, `req_6ed98c58e45f473a` proves that `google_ai_overview` often populates `links[]` when `citations[]` is empty—confirming why our `2026-12-16` sweep recorded `69/93` AI Overview rows with `links[]` versus only `8/93` with `citations[]`. Tracking both signals in distinct CSV columns keeps dashboard numbers mathematically honest.

## Domain Normalization, Mention Share, and Table Extraction Rules

Summing raw `citations[]` array lengths across six engines distorts any visibility scorecard because Perplexity and ChatGPT frequently attach multiple anchor links pointing to the same domain within a single answer, whereas Google AI Mode compresses `200` of its `210` citations in our Dec 16 dataset to root `/` URLs. Following empirical methodology from recent generative engine optimization papers—[*What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization*](https://arxiv.org/abs/2610.15033) and [*From Citation Selection to Citation Absorption*](https://arxiv.org/abs/2604.25707)—your Python aggregator should lock down four normalization invariants before emitting CSV rows:

1. **Separate answer coverage from citation and mention denominators**: Record `submitted`, `answered_ok` (`status == "ok"`), and explicit failure reasons (`timeout`, `no_answer`, `blocked`) per engine. Divide `citation_share` and `mention_share` exclusively by `answered_ok` so a transient timeout spike on one engine never artificially depresses brand mention percentages among answered rows.
1. **Strip subdomains with explicit two-part country TLD protection**: Extract hostnames via `urllib.parse.urlparse`, lowercase, strip `www.`, and match trailing labels against `{"co.uk", "com.au", "co.jp", "com.br", "co.in"}` (aligned with the [Public Suffix List](https://publicsuffix.org/list/) hierarchy) so `docs.browserbase.com` folds into `browserbase.com` while `shop.bbc.co.uk` retains `bbc.co.uk`.
1. **Deduplicate registered domains once per answered row**: Build a `set` of registered domains per `status == "ok"` response before incrementing the domain counter, ensuring every website scores at most `1` per prompt on a given engine. Keep `citations[]` domain shares strictly separated from `links[]` counts.
1. **Extract brand mentions and Markdown comparison tables**: Run word-boundary regex matching against `answer_markdown` plus citation titles/domains for brand mention share, and parse GitHub-flavored pipe tables (`| ... |`) to track structured recommendation grid placement.

Running these exact normalization rules on the `541` valid Dec 16 responses exposes massive engine-by-engine divergence hidden behind single-engine tracking:

| Overall Rank | Registered Domain | Answers Citing (`N=541`) | Overall Share | Perplexity (`100`) | Copilot (`99`) | Gemini (`93`) | Google AI Mode (`91`) | ChatGPT (`65`) | Google AI Overview (`93`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `#1` | **`g2.com`** | `101` | **`18.7%`** | `28.0%` | `30.3%` | `16.1%` | `15.4%` | `21.5%` | `0.0%` |
| `#2` | **`pcmag.com`** | `81` | **`15.0%`** | `37.0%` | `1.0%` | `20.4%` | `26.4%` | `0.0%` | `0.0%` |
| `#3` | **`zapier.com`** | `57` | **`10.5%`** | `13.0%` | `3.0%` | `18.3%` | `19.8%` | `9.2%` | `0.0%` |
| `#4` | **`reddit.com`** | `51` | **`9.4%`** | `12.0%` | `0.0%` | `15.1%` | `26.4%` | `0.0%` | `1.1%` |
| `#5` | **`toolradar.com`** | `41` | **`7.6%`** | `0.0%` | `35.4%` | `0.0%` | `0.0%` | `9.2%` | `0.0%` |
| `#6` | **`capterra.com`** | `37` | **`6.8%`** | `12.0%` | `9.1%` | `4.3%` | `2.2%` | `13.8%` | `1.1%` |
| `#7` | **`zdnet.com`** | `32` | **`5.9%`** | `27.0%` | `0.0%` | `2.2%` | `3.3%` | `0.0%` | `0.0%` |
| `#8` | **`techradar.com`** | `30` | **`5.5%`** | `13.0%` | `0.0%` | `5.4%` | `1.1%` | `16.9%` | `0.0%` |

Notice how `toolradar.com` captured **`35.4%`** of all Copilot responses (`35/99`)—ahead of even `g2.com` on Copilot—while recording **`0.0%`** on Perplexity, Gemini, Google AI Mode, and Google AI Overview. Conversely, `pcmag.com` hit **`37.0%`** on Perplexity and **`26.4%`** on Google AI Mode while scoring **`0.0%`** on ChatGPT. Any dashboard polling fewer than all six engines generates blind spots you cannot spot from aggregate counts alone.

## Complete Runnable Python CLI Dashboard (`httpx` + `asyncio`)

The complete CLI script below uses [`httpx`](https://www.python-httpx.org/) ([GitHub repository](https://github.com/encode/httpx)) with [`asyncio`](https://docs.python.org/3/library/asyncio.html), [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html), and [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180.html)-compliant [`csv`](https://docs.python.org/3/library/csv.html) exports (if your codebase relies on synchronous worker pools instead of async coroutines, swap `httpx.AsyncClient` for [`concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html) `ThreadPoolExecutor` using the identical job-chunking boundaries). Key production safeguards built directly into the pipeline include:

- **Six concurrent single-engine async jobs**: Dispatches separate `POST /api/v1/social` jobs to `chatgpt`, `gemini`, `google_ai_mode`, `copilot`, `google_ai_overview`, and `perplexity` (`100` prompts per chunk) and strips `country` automatically on `copilot` and `perplexity`.
- **`Idempotency-Key` boundary protection**: Because the gateway deduplicates identical payloads inside fixed `5`-minute UTC clock windows, sending a unique `Idempotency-Key` header per job prevents duplicate billing if a network retry crosses a UTC five-minute boundary.
- **Fail-fast `HTTP 422` validation guard**: Honors [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) problem payloads and [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) semantics by aborting immediately on `422` schema errors (`fault == "request"`), which stop pre-execution at `$0.00`.

```text
#!/usr/bin/env python3
"""Six-engine Python AI visibility CLI dashboard using EveryInfra async REST endpoints."""
from __future__ import annotations

import argparse
import asyncio
import collections
import csv
import os
import pathlib
import re
import sys
import uuid
from urllib.parse import urlparse

import httpx

BASE_URL = "https://api.everyinfra.com"
ENGINES = [
    "chatgpt",
    "gemini",
    "google_ai_mode",
    "copilot",
    "google_ai_overview",
    "perplexity",
]
NO_COUNTRY_ENGINES = {"copilot", "perplexity"}
TWO_PART_TLDS = {"co.uk", "com.au", "co.jp", "com.br", "co.in"}
TERMINAL_JOB_STATES = {"succeeded", "failed", "partial", "completed", "cancelled"}
MAX_PROMPTS_PER_JOB = 100


def registered_domain(url_or_domain: str) -> str:
    """Normalize URL or host to its registered domain, preserving two-part country TLDs."""
    raw = (url_or_domain or "").strip()
    if not raw:
        return ""
    host = urlparse(raw).hostname if "://" in raw else raw.split("/")[0]
    parts = [p for p in (host or "").lower().removeprefix("www.").split(".") if p]
    if len(parts) >= 3 and ".".join(parts[-2:]) in TWO_PART_TLDS:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else (host or "")


def extract_markdown_tables(markdown: str) -> list[list[list[str]]]:
    """Extract GitHub-style Markdown pipe tables from an engine's answer_markdown."""
    tables: list[list[list[str]]] = []
    block: list[str] = []
    for ln in (markdown or "").splitlines():
        stripped = ln.strip()
        if stripped.startswith("|"):
            block.append(stripped)
            continue
        if len(block) >= 3 and re.match(r"^\|[\s:|-]+\|$", block[1]):
            tables.append([[c.strip() for c in r.strip("|").split("|")] for r in (block[0], *block[2:])])
        block = []
    if len(block) >= 3 and re.match(r"^\|[\s:|-]+\|$", block[1]):
        tables.append([[c.strip() for c in r.strip("|").split("|")] for r in (block[0], *block[2:])])
    return tables


async def submit_and_poll_engine(
    client: httpx.AsyncClient,
    sem: asyncio.Semaphore,
    engine: str,
    prompts: list[str],
    country: str,
    language: str,
    poll_interval_s: float = 10.0,
    timeout_s: float = 900.0,
) -> tuple[str, list[dict], float]:
    """Submit chunked async jobs for one engine and poll GET /api/v1/jobs/{job_id} until settled."""
    rows: list[dict] = []
    charged_usd = 0.0
    for offset in range(0, len(prompts), MAX_PROMPTS_PER_JOB):
        chunk = prompts[offset : offset + MAX_PROMPTS_PER_JOB]
        params: dict = {"prompts": chunk}
        if engine not in NO_COUNTRY_ENGINES and country:
            params["country"] = country
        if engine == "google_ai_overview" and language:
            params["language"] = language

        payload = {"platform": engine, "action": "answer", "mode": "async", "params": params}
        idem_key = f"ei-dash-{engine}-{offset}-{uuid.uuid4().hex[:12]}"

        async with sem:
            resp = await client.post(
                f"{BASE_URL}/api/v1/social",
                json=payload,
                headers={"Idempotency-Key": idem_key},
                timeout=60.0,
            )
            if resp.status_code == 422:
                err = resp.json().get("error", {})
                raise RuntimeError(
                    f"Schema validation error 422 on {engine} ({err.get('code')}): {err.get('message')} [$0.00]"
                )
            resp.raise_for_status()
            job_id = resp.json()["job_id"]

        loop = asyncio.get_running_loop()
        deadline = loop.time() + timeout_s
        while True:
            async with sem:
                jr = await client.get(f"{BASE_URL}/api/v1/jobs/{job_id}", timeout=30.0)
                jr.raise_for_status()
                job = jr.json()
            status = job.get("status", "")
            if status in TERMINAL_JOB_STATES:
                rows.extend(job.get("results") or [])
                billing = job.get("billing") or {}
                charged_usd += float(billing.get("charged_usd") or job.get("charged_usd") or 0.0)
                break
            if loop.time() >= deadline:
                raise TimeoutError(f"Polling job {job_id} ({engine}) exceeded {timeout_s}s")
            await asyncio.sleep(poll_interval_s)
    return engine, rows, charged_usd


def build_brand_pattern(brands: list[str]) -> re.Pattern[str] | None:
    cleaned = [re.escape(b.strip()) for b in brands if b.strip()]
    if not cleaned:
        return None
    return re.compile(r"(?<!\w)(?:" + "|".join(cleaned) + r")(?!\w)", re.IGNORECASE)


def analyze_visibility(
    engine_rows: dict[str, list[dict]],
    engine_spend: dict[str, float],
    brands: list[str],
) -> tuple[list[dict], list[dict]]:
    """Compute per-engine metrics and per-domain citation shares using status=ok denominators."""
    brand_rx = build_brand_pattern(brands)
    brand_list = [b.strip().lower() for b in brands if b.strip()]
    summary_rows: list[dict] = []
    per_engine_doms: dict[str, collections.Counter[str]] = {}
    per_engine_ok: dict[str, int] = {}
    total_doms: collections.Counter[str] = collections.Counter()

    for engine in ENGINES:
        rows = engine_rows.get(engine, [])
        ok_rows = [r for r in rows if r.get("status") == "ok"]
        fail_rows = [r for r in rows if r.get("status") != "ok"]
        ok_n = len(ok_rows)
        per_engine_ok[engine] = ok_n

        dom_counter: collections.Counter[str] = collections.Counter()
        brand_mentions = 0
        brand_table_hits = 0
        with_cites = 0
        with_links = 0
        raw_cites = 0
        tables_found = 0

        for row in ok_rows:
            cites = row.get("citations") or []
            links = row.get("links") or []
            md = row.get("answer_markdown") or row.get("answer_text") or ""
            if cites:
                with_cites += 1
            if links:
                with_links += 1
            raw_cites += len(cites)

            seen_doms = {
                registered_domain(c.get("domain") or c.get("url") or "")
                for c in cites
                if isinstance(c, dict) and (c.get("domain") or c.get("url"))
            }
            seen_doms.discard("")
            dom_counter.update(seen_doms)

            cite_text = " ".join(
                f"{c.get('title', '')} {c.get('domain', '')}" for c in cites if isinstance(c, dict)
            )
            if brand_rx and (brand_rx.search(md) or brand_rx.search(cite_text)):
                brand_mentions += 1

            tables = extract_markdown_tables(md)
            tables_found += len(tables)
            if brand_list and tables:
                flat_cells = " ".join(cell.lower() for t in tables for tr in t for cell in tr)
                if any(b in flat_cells for b in brand_list):
                    brand_table_hits += 1

        per_engine_doms[engine] = dom_counter
        total_doms.update(dom_counter)
        summary_rows.append(
            {
                "engine": engine,
                "submitted": len(rows),
                "answered_ok": ok_n,
                "failed": len(fail_rows),
                "with_citations": with_cites,
                "with_inline_links": with_links,
                "total_citations": raw_cites,
                "distinct_domains": len(dom_counter),
                "brand_mention_share": round(brand_mentions / ok_n, 4) if ok_n else 0.0,
                "markdown_tables": tables_found,
                "brand_in_tables": brand_table_hits,
                "charged_usd": round(engine_spend.get(engine, 0.0), 6),
            }
        )

    total_ok = sum(per_engine_ok.values())
    domain_rows: list[dict] = []
    for dom, cnt in total_doms.most_common(100):
        rec: dict = {
            "domain": dom,
            "answers_citing": cnt,
            "overall_share": round(cnt / total_ok, 4) if total_ok else 0.0,
        }
        for engine in ENGINES:
            denom = per_engine_ok[engine]
            rec[f"{engine}_share"] = round(per_engine_doms[engine][dom] / denom, 4) if denom else 0.0
        domain_rows.append(rec)
    return summary_rows, domain_rows


def write_csv_reports(out_dir: pathlib.Path, summary_rows: list[dict], domain_rows: list[dict]) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    if summary_rows:
        with (out_dir / "dashboard_summary.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
            writer.writeheader()
            writer.writerows(summary_rows)
    if domain_rows:
        with (out_dir / "domain_share.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(domain_rows[0].keys()))
            writer.writeheader()
            writer.writerows(domain_rows)


async def run_dashboard(args: argparse.Namespace) -> int:
    api_key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
    if not api_key:
        print("Error: set EVERYINFRA_API_KEY in environment.", file=sys.stderr)
        return 1
    prompts = [ln.strip() for ln in pathlib.Path(args.prompts).read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not prompts:
        print("Error: prompts file is empty.", file=sys.stderr)
        return 1

    brands = [b.strip() for b in args.brands.split(",") if b.strip()]
    sem = asyncio.Semaphore(args.concurrency)
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "EveryInfra-Visibility-Dashboard/1.0",
    }
    async with httpx.AsyncClient(headers=headers, http2=True) as client:
        tasks = [
            submit_and_poll_engine(client, sem, eng, prompts, args.country, args.language)
            for eng in ENGINES
        ]
        completed = await asyncio.gather(*tasks)

    engine_rows = {eng: rows for eng, rows, _ in completed}
    engine_spend = {eng: usd for eng, _, usd in completed}
    summary_rows, domain_rows = analyze_visibility(engine_rows, engine_spend, brands)
    write_csv_reports(pathlib.Path(args.out_dir), summary_rows, domain_rows)

    print(f"\n6-Engine Summary ({len(prompts)} prompts, brands={brands or 'none'})")
    for s in summary_rows:
        print(
            f"  {s['engine']:20s} ok={s['answered_ok']:3d}/{s['submitted']:<3d} "
            f"cites={s['total_citations']:4d} doms={s['distinct_domains']:3d} "
            f"mention={s['brand_mention_share']:6.1%} tables={s['markdown_tables']:3d} usd=${s['charged_usd']:.4f}"
        )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Build 6-engine AI visibility CSV dashboard via EveryInfra API.")
    ap.add_argument("--prompts", required=True, help="Path to newline-delimited prompt list.")
    ap.add_argument("--brands", default="", help="Comma-separated target brand aliases, e.g. Acme,acme.io")
    ap.add_argument("--country", default="US", help="2-letter country code for supported engines.")
    ap.add_argument("--language", default="en", help="Language code applied to google_ai_overview.")
    ap.add_argument("--out-dir", default="./visibility_out", help="Directory for CSV reports.")
    ap.add_argument("--concurrency", type=int, default=6, help="Max concurrent API requests.")
    return asyncio.run(run_dashboard(ap.parse_args()))


if __name__ == "__main__":
    raise SystemExit(main())
```

Save the script, point `--prompts` to a plain newline-delimited list of commercial buyer queries, and execute the CLI to materialize both the engine-level summary CSV and registered-domain share CSV for direct ingestion into Metabase, Looker Studio, DuckDB, or Excel:

```bash
pip install httpx
export EVERYINFRA_API_KEY="YOUR_API_KEY"
python ai_visibility_dashboard.py \
  --prompts prompts.txt \
  --brands "Browserbase,browserbase.com" \
  --country US \
  --language en \
  --out-dir ./visibility_out
```

For smaller runs of `16` or fewer prompts where you prefer receiving all six engine rows inside a single job, swap the dispatcher to `platform="ai_answers"` on [`ai_answers/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`prompts × engines <= 100`). Teams pairing AI answer telemetry with organic web search extraction can review our [web search API benchmark for AI agents](https://everyinfra.com/en/blog/best-web-search-api-for-ai-agents?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) alongside each individual platform guide: [ChatGPT API](https://everyinfra.com/en/chatgpt-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Gemini API](https://everyinfra.com/en/gemini-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Perplexity API](https://everyinfra.com/en/perplexity-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Copilot API](https://everyinfra.com/en/copilot-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Google AI Mode API](https://everyinfra.com/en/google-ai-mode-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), and [Google AI Overview API](https://everyinfra.com/en/google-ai-overview-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3).

## Pricing, Single Top-Up Bonuses, and Dashboard Cost Math

Budgeting recurring **generative engine optimization** sweeps is straightforward because every single-engine endpoint and `ai_answers/answer` row shares a flat list rate of **`$0.00125` per call (`$1.25 / 1,000` calls)**. Per [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) and the [USD pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), balances start at a **`$10` non-expiring minimum top-up** (available in `$10`, `$25`, `$50`, `$100`, `$500`, and `$1,000` steps) with API calls metered at flat list price and non-expiring bonus credit added on single top-ups (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`).

| Monitoring Cadence & Prompt Volume | Monthly Volume (All 6 Engines) | List Spend (`$1.25 / 1K`) | Top-Up Coverage & Non-Expiring Bonus Note |
| --- | --- | --- | --- |
| **One-off 100-prompt sweep** (`100 × 6`) | `600` calls | **`$0.75`** | Covered easily inside `$10` minimum top-up (`$9.25` left permanently) |
| **Weekly 50-prompt pulse** (`50 × 6 × 4`) | `1,200` calls/mo | **`$1.50 / mo`** | One `$10` deposit covers `6.6` months |
| **Daily 20-prompt monitor** (`20 × 6 × 30`) | `3,600` calls/mo | **`$4.50 / mo`** | Billed at `$1.25 / 1K` list price; `$0/mo` idle months |
| **Agency 20-client report** (`20 × 25 × 6`) | `3,000` calls/mo | **`$3.75 / mo`** | `$100` single top-up grants `$110` balance (`~29` months runway) |
| **SaaS tracker production pool** (`500 × 6 × 30`) | `90,000` calls/mo | **`$112.50 / mo`** | Single top-ups `$500` (`+$75`) to `$5,000` (`+$1,500`) extend wallet balance |

Two platform boundaries keep budgeting accurate. First, although EveryInfra runs `145` platforms, `1,269` capabilities, and `17` AI search tools (`/api/v1/search`) live behind one key, those endpoints cover structured social, review, marketplace, and live web search extraction—and alongside `/api/v1/search`, the unified [Search & SEO catalog](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`94` capabilities total) also exposes dedicated endpoints across [Keywords API](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`5`, `search_volume` `$0.153`, `difficulty` `$0.224403`), [SEO Domains API](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`4`, `overview` `$0.020611`, `ranked_keywords` `$0.040806`), and [Backlinks API](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`8`, `summary` `$0.040875`, `list` `$0.046931`) behind the exact same Bearer key. Second, invalid request payloads (such as bad engine names or missing required fields) are rejected pre-execution by `HTTP 422` schema validation at `$0.00`, and the API never promises to boost or influence any website's AI citation frequency.

## Scope Boundaries and Developer FAQ

Attach two explicit scope notes whenever exporting dashboard CSVs to stakeholders: Google AI Mode (`200/210` citations at `/`) and Google AI Overview report root-domain citation links rather than deep article paths, and citation share varies sharply by `country`, language, prompt wording, and weekly retrieval refreshes. When ready to deploy, test individual prompts in the [AI Visibility Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), explore the [AI Answers API hub](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and [`ai_answers/answer` reference](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), or review [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and the [quickstart guide](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3#quickstart).

**Why does the CLI dispatch 6 separate engine jobs instead of one `ai_answers/answer` job?**

Unified `ai_answers/answer` enforces `prompts × engines <= 100` per job, limiting six-engine calls to `16` prompts per request. Submitting six parallel single-engine jobs scales each batch to `100` prompts per engine while preventing slow responses on one platform from stalling fast engines like Perplexity.

**Why separate `citations[]` and `links[]` into distinct dashboard columns?**

In our Dec 16 sweep and Dec 22 `google_ai_overview` check (`req_6ed98c58e45f473a`), `google_ai_overview` returned empty `citations[]` on `85/93` ok rows while embedding root links inside `links[]` on `69/93` rows. Separate columns let analysts inspect both signals without corrupting `citations[]` denominators.

**How does `Idempotency-Key` protect automated cron retries?**

EveryInfra deduplicates identical params within fixed `5`-minute UTC clock windows; a network retry crossing a clock boundary without an `Idempotency-Key` header starts a new job. Passing a deterministic per-chunk `Idempotency-Key` ensures retries return the original `job_id`.

**Can the same Bearer key pull both AI answers and traditional SEO keyword volume or backlink data?**

Yes. While the `17` `/api/v1/search` tools handle live web retrieval, the `145`-platform (`1,269`-capability) catalog also includes live [Keywords API](https://everyinfra.com/en/keywords-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`5` actions), [SEO Domains API](https://everyinfra.com/en/seo-domains-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`4` actions), and [Backlinks API](https://everyinfra.com/en/backlinks-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) (`8` actions) under one balance, while AI visibility sweeps remain strictly observational with zero citation guarantees.

Verification note: AI assistance helped format tables and code snippets in this tutorial, while every figure, schema constraint, and receipt was manually verified by our engineering team against the raw payloads; the `600`-prompt dataset (`541` ok answers, `2,451` summed per-engine citations / `2,551` headline citations, `759` unique registered domains) reflects six production async jobs executed `2026-12-16 13:00–13:12 SGT`, and live OVH checks (`req_c20fd223b1aa4cee`, `req_fee276aa288548c3`, `req_6ed98c58e45f473a`, `req_5f20581ff4954b58`) plus catalog scale (`145` platforms / `1,269` capabilities / `17` search tools) were verified `2026-12-22 12:38–12:42 SGT`.

## References

1. EveryInfra, "OpenAPI 3.1 Specification", verified `2026-12-22`, https://api.everyinfra.com/openapi.json
1. EveryInfra, "Live Platform Catalog Stats (`145` platforms / `1,269` capabilities / `17` search tools)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "AI Answers Capability Catalog (`ai_answers/answer`)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers
1. EveryInfra, "Perplexity Capability Catalog (`perplexity/answer`)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/social/catalog?platform=perplexity
1. EveryInfra, "Google AI Overview Capability Catalog (`google_ai_overview/answer`)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/social/catalog?platform=google_ai_overview
1. Python Software Foundation, "`asyncio` — Asynchronous I/O", https://docs.python.org/3/library/asyncio.html
1. Python Software Foundation, "`urllib.parse` — Parse URLs into components", https://docs.python.org/3/library/urllib.parse.html
1. Python Software Foundation, "`csv` — CSV File Reading and Writing", https://docs.python.org/3/library/csv.html
1. Python Software Foundation, "`concurrent.futures` — Launching parallel tasks", https://docs.python.org/3/library/concurrent.futures.html
1. HTTPX Project, "HTTPX — A next-generation HTTP client for Python", https://www.python-httpx.org/
1. GitHub `encode/httpx`, "HTTPX AsyncClient & HTTP/2 Repository", https://github.com/encode/httpx
1. Mozilla Foundation, "Public Suffix List", https://publicsuffix.org/list/
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. IETF, "RFC 4180: Common Format and MIME Type for Comma-Separated Values (CSV) Files", https://www.rfc-editor.org/rfc/rfc4180.html
1. OpenAI API Docs, "Web search tool guide", https://platform.openai.com/docs/guides/tools-web-search
1. Perplexity Docs, "Getting Started Overview", https://docs.perplexity.ai/getting-started/overview
1. Google Search Central, "Google's Guide to Optimizing for Generative AI Features on Google Search", https://developers.google.com/search/docs/appearance/ai-features
1. Google AI for Developers, "Grounding with Google Search", https://ai.google.dev/gemini-api/docs/google-search
1. Microsoft Learn, "What is Microsoft Copilot?", https://learn.microsoft.com/en-us/copilot/overview
1. arXiv:2610.15033, "What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization", `2026-10`, https://arxiv.org/abs/2610.15033

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Read the complete interactive charts and test live endpoints across **`145` platforms (`1,269` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [中文版](https://everyinfra.com/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [Español](https://everyinfra.com/es/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [日本語](https://everyinfra.com/ja/blog/python-ai-visibility-dashboard-6-engines?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
- [Free Companion Tool: Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [Get API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
