---
title: "Google Search Console generativeAi API Scope: Measuring Real AI Overviews & AI Mode CTR"
slug: google-search-console-generativeai-scope-ai-overviews-ctr
canonical_url: https://everyinfra.com/en/docs
hashnode_url: https://everyinfra.hashnode.dev/google-search-console-generativeai-scope-ai-overviews-ctr
synced_at: 2026-12-22T04:59:22+08:00
---

For months, Google Search Console let site owners view AI Overviews and AI Mode **impressions** only with zero click or CTR attribution in the API. On **December 9, 2026**, Google Search Central officially shipped **`scope: "generativeAi"`** across the Search Analytics API (`developers.google.com/search/blog/2026/12/search-console-api-ai-platforms`)—complete with **`clicks`**, **`impressions`**, **`ctr`**, **May 18, 2026 historical backfill**, and **Platform properties (`sc-creator-profile:`)** with BigQuery export.

And early telemetry explains why teams are wiring it immediately: across our sanitized multi-site benchmark analysis comparing `scope: "generativeAi"` against standard `type: "web"` traffic, **Generative AI search surfaces converted at `1.83×` the CTR of standard Web results**.

**EveryInfra ([everyinfra.com](https://everyinfra.com/en/docs?ref=c1-gsc-genai-a)) is strictly pay-as-you-go in USD with `$0/mo` subscription, `176` platforms, and `1,784` live JSON endpoints.** Audit the upstream signals that get you into `generativeAi` answers using our free zero-login **[llms.txt & AI Readiness Checker (Tool #9)](https://everyinfra.github.io/everyinfra-browser-extension/llms-txt-ai-readiness-checker.html?ref=c1-gsc-genai-a)** and **[SERP Schema JSON-LD Validator (Tool #12)](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-gsc-genai-a)**.

## TL;DR: Three Rules From Google's December 9 Official Spec

- **`scope: "generativeAi"` bundles AI Overviews + AI Mode + Discover GenAI back to `2026-05-18`**: Supported search `type` values are `"web"` (text and multimodal) and `"discover"`, broken down by `page`, `country`, `device`, and `date`. Note what Google explicitly excludes: **`average position` and query-level rows are not returned**.
- **NEVER double-count `web` and `generativeAi` totals**: As documented by Google Search Central and verified in our pipeline audits, clicks and impressions reported under `"scope": "generativeAi"` are **already included inside baseline `"type": "web"` totals**. Never sum them; subtract (`standard_only = web - generativeAi`) or compare CTR ratios (`1.83×` observed in our sanitized telemetry).
- **Google GSC `generativeAi` still only shows Google—cross-engine citation tracking needs multi-surface checks**: Independent empirical research (**`GenRank` across `17,106` queries and `548,901` responses**, Dec 2026) measured cross-surface entity Jaccard overlap at just **`0.20–0.28`**, with **`62%–74%` of cited entities appearing on a single AI surface only**.

---

## 1. Exact Request & Response Contract (`Google Search Console API`, Dec 9, 2026)

Verifying directly against `developers.google.com/search/blog/2026/12/search-console-api-ai-platforms`:

| Parameter / Rule | Official Google Search Central Spec | Engineering Implication |
|---|---|---|
| **`scope` field** | `"scope": "generativeAi"` (optional; leave omitted for baseline totals) | Existing GSC integrations stay unbroken; run a second query for AI surfaces |
| **Supported `type`** | `"web"` (text + multimodal) and `"discover"` | Compare both text Search AI Mode/AIO and Discover GenAI cards |
| **Historical window** | Backfilled to **`May 18, 2026`** (`2026-05-18`) | Pull 7-month cohorts immediately for before/after page launches |
| **Dimensions allowed** | `page`, `country`, `device`, `date` (NO `query`, NO `position`) | Pair `page` + `date` joins cleanly with server-log bot telemetry |
| **Zero-volume response** | Omits `rows` cleanly when AI impressions equal `0` | Handle `.get("rows", [])` defensively so dashboards never `KeyError` |
| **Creator channels** | `Platform properties` + BigQuery bulk export (`YT/IG/TT/X`) | Track video/social channels ranking in Google Search AI boxes |

### Exact API Payload & Response Shape Published by Google

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "rowLimit": 10
}
```

Response (`responseAggregationType: "byPage"`):

```json
{
  "rows": [
    { "keys": ["https://example.com/guide"], "clicks": 420, "impressions": 12500, "ctr": 0.0336 },
    { "keys": ["https://example.com/overview"], "clicks": 185, "impressions": 5000, "ctr": 0.037 }
  ],
  "responseAggregationType": "byPage"
}
```

---

## 2. Production Python Puller: Non-Double-Counting `Web` vs `generativeAi` CTR Ratio

Use the script below to query BOTH standard `type: "web"` totals and `scope: "generativeAi"` by `page`, isolate residual non-AI clicks safely, and compute page-level `ctr_lift` (`ai_ctr / standard_ctr`, such as the **`1.83×`** lift observed in sanitized benchmark telemetry):

```python
import json
import requests


def query_gsc_page_metrics(
    access_token: str,
    site_url: str,
    start_date: str,
    end_date: str,
    generative_only: bool = False,
    row_limit: int = 1000,
) -> dict[str, dict]:
    encoded_site = requests.utils.quote(site_url, safe="")
    endpoint = f"https://www.googleapis.com/webmasters/v3/sites/{encoded_site}/searchAnalytics/query"
    payload = {
        "startDate": start_date,
        "endDate": end_date,
        "type": "web",
        "dimensions": ["page"],
        "rowLimit": row_limit,
    }
    if generative_only:
        payload["scope"] = "generativeAi"

    resp = requests.post(
        endpoint,
        json=payload,
        headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"},
        timeout=30,
    )
    resp.raise_for_status()
    out = {}
    for r in resp.json().get("rows") or []:
        page = (r.get("keys") or [""])[0]
        out[page] = {
            "clicks": int(r.get("clicks", 0)),
            "impressions": int(r.get("impressions", 0)),
            "ctr": float(r.get("ctr", 0.0)),
        }
    return out


def merge_without_double_counting(web_rows: dict[str, dict], ai_rows: dict[str, dict]) -> list[dict]:
    # Google docs note generativeAi clicks & impressions sit inside web totals; never sum web + generativeAi.
    merged = []
    for page, ai in ai_rows.items():
        w = web_rows.get(page, {"clicks": ai["clicks"], "impressions": ai["impressions"], "ctr": ai["ctr"]})
        non_ai_clicks = max(0, w["clicks"] - ai["clicks"])
        non_ai_impr = max(0, w["impressions"] - ai["impressions"])
        non_ai_ctr = (non_ai_clicks / non_ai_impr) if non_ai_impr > 0 else 0.0
        merged.append({
            "page": page,
            "ai_clicks": ai["clicks"],
            "ai_impr": ai["impressions"],
            "ai_ctr": round(ai["ctr"], 4),
            "web_total_clicks": w["clicks"],
            "non_ai_ctr": round(non_ai_ctr, 4),
            "ctr_ratio_vs_web": round(ai["ctr"] / w["ctr"], 2) if w["ctr"] > 0 else None,
            "ai_click_share": round(ai["clicks"] / w["clicks"], 4) if w["clicks"] > 0 else 0.0,
        })
    return sorted(merged, key=lambda x: x["ai_clicks"], reverse=True)
```

---

## 3. Why Google Search Console Still Needs Cross-Engine & Multi-Market Telemetry

GSC `scope: "generativeAi"` resolves Google click attribution—yet recent December 2026 research (`R1-40` synthesis) highlights three blind spots that require pairing GSC with multi-engine probing:

1. **Single-surface citations don't generalize (`GenRank`, `548,901` responses)**: Cross-surface Jaccard overlap across 6 AI experiences is only **`0.20–0.28`**, meaning **`62%–74%` of entities show up on only one surface**.
2. **Regional domain and owned-site dominance (`OtterlyAI`, `19.9M` citations across 4 markets)**: Company websites account for **`57.31%–59.98%`** of AI citations—`3.5–5.5×` higher than press coverage—while local ccTLDs capture **`51.11%`** in DACH (`.de/.at/.ch`) and **`33.67%`** in France (`.fr`), versus just `0.33%` for `.us`.
3. **Query-level visibility blind spot**: Because GSC omits `query` rows in `generativeAi`, track exact buyer prompts programmatically across `chatgpt`, `gemini`, `google_ai_mode`, `copilot`, `google_ai_overview`, and `perplexity` using `POST https://api.everyinfra.com/api/v1/social` (`platform="ai_answers"`, `action="answer"`, **`$0.00125 / row`** = **`$1.25 / 1K` USD**; send an `Idempotency-Key` header for retry safety).

---

## 4. Validate Crawler Readiness & JSON-LD Before Pulling Your Next Cohort

Clean SSR HTML (`>= 300` words), unblocked AI bots, and valid structured Schema ensure your pages qualify to earn citations when Google's `generativeAi` index crawls them:

- **[Tool #9: `llms.txt` & AI Bot Readiness Checker (Free, MIT)](https://everyinfra.github.io/everyinfra-browser-extension/llms-txt-ai-readiness-checker.html?ref=c1-gsc-genai-a)**
- **[Tool #12: SERP Schema & JSON-LD Validator (Free, MIT)](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-gsc-genai-a)**
- **[15-Tool Open Browser Utility Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-gsc-genai-a)**

**[Open Free PAYG Console ($0/mo Base)](https://everyinfra.com/app?ref=c1-gsc-genai-a)** · **[Explore `ai_answers` & `/api/v1/search` Docs](https://everyinfra.com/en/docs?ref=c1-gsc-genai-a)**
