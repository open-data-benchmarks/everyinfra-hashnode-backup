---
title: "Proxycurl Shutdown: Complete 16-Endpoint LinkedIn Data API Migration Guide (2026)"
slug: proxycurl-shutdown-16-endpoint-linkedin-migration
canonical_url: https://everyinfra.com/en/alternatives/proxycurl
hashnode_url: https://everyinfra.hashnode.dev/proxycurl-shutdown-16-endpoint-linkedin-migration
synced_at: 2026-12-22T04:59:17+08:00
---

After LinkedIn filed its January 2025 lawsuit against Proxycurl, the team announced **Proxycurl's permanent shutdown** (`nubela.co/blog/goodbye-proxycurl/`) on July 4, 2025—leaving prospecting CRMs, recruiting scrapers, and enrichment pipelines looking for a reliable structured alternative.

**EveryInfra ([everyinfra.com](https://everyinfra.com/en/alternatives/proxycurl?ref=c1-proxycurl-16-a)) is strictly pay-as-you-go in USD with `$0/mo` subscription, `176` platforms, and `1,784` live JSON endpoints** (including **16 live LinkedIn capabilities** with automatic refunds on failed synchronous calls).

**Last verified:** December 22, 2026 (`04:57 SGT`) directly against `GET https://api.everyinfra.com/api/v1/social/catalog?platform=linkedin` and live `POST /api/v1/social` probes (`company_profile`: `5,115.7–5,255.3 ms` at **`$0.556 / 1K`**, `profile_search`: `7,481.9 ms` at **`$0.556 / 1K`**, `employees`: `17,374.8 ms` at **`$0.792 / 1K`**, `jobs`: `17,739.7 ms` at **`$0.556 / 1K`**, `HTTP 422` validation guard in `144.6 ms` at **`$0.000`**). Map your legacy Proxycurl paths right in your browser using **[Tool #15: Proxycurl Shutdown Migrator](https://everyinfra.github.io/everyinfra-browser-extension/proxycurl-shutdown-linkedin-migrator.html?ref=c1-proxycurl-16-a)**.

## TL;DR: Three Migration Traps That Break Naive Proxycurl Ports

- **16 LinkedIn endpoints replace Person, Company, Employee, Jobs, Posts, Ads & Video Transcripts**: Core enrichment and job endpoints (`profile_search`, `company_profile`, `jobs`, `comments`, `followers`, `transcript`) start at **`$0.556 / 1K` USD**, base `person_profile` is **`$0.778 / 1K`** (`$2.556 / 1K` with `full_profile: true`), and `employees` / `post_detail` cost **`$0.792 / 1K`** (`20` to `50` records per unit).
- **Watch the `full_profile: true` JSON boolean pitfall**: Passing `"full_profile": "true"` (string query-param carryover) fails immediately with **`HTTP 422`** in `144.6 ms` (`$0.000` billed: ``full_profile` is not valid (got 'true'): boolean true or false`). Send native JSON boolean `true`.
- **Action names use `person_profile` + `username` (and `company` slug on `company_posts`)**: Calling `"action": "profile"` rejects cleanly with `HTTP 400 unknown_capability` (`135 ms`, `$0.000`), and passing `url` instead of `company` on `company_posts` rejects with `HTTP 422 missing_param` (`269.4 ms`, `$0.000`). Failed synchronous calls are **not charged**.

**Quick Links (`$0/mo` PAYG USD):** [Proxycurl Migrator (Free Tool #15)](https://everyinfra.github.io/everyinfra-browser-extension/proxycurl-shutdown-linkedin-migrator.html?ref=c1-proxycurl-16-a) | [15-Tool Open Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-proxycurl-16-a) | [EveryInfra Proxycurl Alternatives](https://everyinfra.com/en/alternatives/proxycurl?ref=c1-proxycurl-16-a) | [LinkedIn Data API Docs](https://everyinfra.com/en/linkedin-api?ref=c1-proxycurl-16-a)

---

## 1. Complete 16-Endpoint LinkedIn Catalog (`Verified Dec 22, 2026 04:57 SGT`)

Every endpoint below lives under `POST https://api.everyinfra.com/api/v1/social` with `"platform": "linkedin"`:

| Action (`action`) | Required Param | Mode | Flat USD / Call | Effective USD / 1K | Key Output Notes |
|---|---|---|---|---|---|
| `company_profile` | `company` | `sync` | `$0.000556` | **`$0.556 / 1K`** | Returns `results` dict (`id`, `name`, `tagline`, `employee_count`, `follower_count`, `industries`) |
| `profile_search` | `keyword` | `sync` | `$0.000556` | **`$0.556 / 1K`** | ~10 person matches (`name`, `username`, `url`) |
| `jobs` | `keyword` | `sync` | `$0.000556` | **`$0.556 / 1K`** | Up to `20–25` job rows per unit (`location`, `page_token` optional) |
| `followers` | `username` | `sync` | `$0.000556` | **`$0.556 / 1K`** | Profile follower counts |
| `transcript` | `url` | `sync` | `$0.000556` | **`$0.556 / 1K`** | LinkedIn video captions + structured `reason` (`no_caption`, `not_video`) |
| `comments` | `url` | `async` | `$0.000556` | **`$0.556 / 1K`** | Async `job_id` -> poll `GET /api/v1/jobs/{id}` (`~10` relevant comments) |
| `person_profile` | `username` | `sync` | `$0.000778` (`$0.002556` full) | **`$0.778 / 1K`** (`$2.556` full) | Pass `"full_profile": true` (JSON bool!) for `skills`, `certifications`, `languages`, `projects`, `publications`, `section_totals` |
| `employees` | `company` | `sync` | `$0.000792` | **`$0.792 / 1K`** | Up to `50` public employees per call (`page_token` pagination) |
| `post_detail` | `url` | `sync` | `$0.000792` | **`$0.792 / 1K`** | Full post engagement, media URLs, reshared post payload |
| `ads` | *(optional filters)* | `sync` | `$0.000944` | `$0.944 / 1K` | Ad Library search rows |
| `ad_detail` | `url` | `sync` | `$0.000958` | `$0.958 / 1K` | Creative & targeting detail for a single LinkedIn ad |
| `job_detail` | `url` | `sync` | `$0.001194` | `$1.194 / 1K` | Full job description, salary/benefits/seniority where listed |
| `company_posts` | `company` | `sync` | `$0.002319` | `$2.319 / 1K` | Up to `50` newest company posts + article attachments |
| `person_posts` | `username` | `sync` | `$0.004000` | `$4.000 / 1K` | Up to `50` newest member posts + attachments |
| `company_search` | `keyword` | `sync` | `$0.004000` | `$4.000 / 1K` | Company discovery search |
| `search` | `keyword` | `sync` | `$0.012000` | `$12.000 / 1K` | Keyword post search |

---

## 2. Live Boolean & Schema Validation Checks (`04:57–04:59 SGT`)

When teams convert Proxycurl query parameters (`?skills=include`) into JSON POST payloads, two silent schema mismatches are caught before billing:

| Live Request Sent | HTTP Code | Latency | Billing Result | Error / Payload Returned |
|---|---|---|---|---|
| `person_profile` with `"full_profile": "true"` (string trap) | **`422`** | **`144.6 ms`** | **`$0.000`** (`None`) | ``full_profile` is not valid (got 'true'): boolean true or false` |
| `person_profile` with `"full_profile": true` (JSON bool, `satyanadella` transient retry) | **`503`** | `4,277.2 ms` | **`$0.000`** (`request_failed_refunded`) | Sync call failed cleanly with **auto-refund** |
| `person_profile` with `"full_profile": true` (`williamhgates`) | **`200`** | **`7,409.4 ms`** | `$0.002556` (`$2.556 / 1K`) | Extended profile returned under `results` |
| `company_profile` (`"company": "anthropicresearch"`) | **`200`** | **`5,115.7 ms`** | **`$0.000556`** (`$0.556 / 1K`) | Structured `results` dict (`id`, `name`, `tagline`, `website`, `follower_count`, `employee_count`) |
| `profile_search` (`"keyword": "data engineer"`) | **`200`** | **`7,481.9 ms`** | **`$0.000556`** (`$0.556 / 1K`) | `10` rows/unit (`USD`) |
| `employees` (`"company": "anthropicresearch"`) | **`200`** | **`17,374.8 ms`** | **`$0.000792`** (`$0.792 / 1K`) | Up to `50` public profiles (`rows_per_unit=20`) |
| `jobs` (`"keyword": "data engineer"`) | **`200`** | **`17,739.7 ms`** | **`$0.000556`** (`$0.556 / 1K`) | Structured job rows (`location` + `page_token` supported) |
| Wrong action `"profile"` / wrong param `"url"` on `company_posts` | **`400` / `422`** | `135.4 ms` / `269.4 ms` | **`$0.000`** | Self-healing hints (`did_you_mean: ["profile_search"]` / `missing required param: company`) |

Notice an important transparency rule on billing: **failed synchronous calls are never charged**, and **synchronous invalid-schema `422` checks cost `$0.000`**, whereas valid `HTTP 200` synchronous lookups or `async` job submissions (`comments`) bill normally even when a target company page yields sparse fields.

---

## 3. Clean Python Migration Client (`results` Envelope + Bool Guard)

Notice the live top-level JSON keys returned by `POST /api/v1/social`:
`id`, `platform`, `action`, `results`, `billing`, `quota`. Always read **`payload["results"]`** (and pass boolean **`True`/`False`** in Python—never strings):

```python
import os
import requests

API_KEY = os.environ["EVERYINFRA_API_KEY"]
URL = "https://api.everyinfra.com/api/v1/social"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def fetch_person(username: str, full_profile: bool = False) -> dict:
    # Replaces Proxycurl GET /api/v2/linkedin; failed sync calls are automatically not charged.
    resp = requests.post(
        URL,
        json={
            "platform": "linkedin",
            "action": "person_profile",
            "params": {
                "username": username,
                "full_profile": bool(full_profile),  # Must be JSON boolean, never string "true"
            },
        },
        headers=HEADERS,
        timeout=30,
    )
    if resp.status_code == 422:
        raise ValueError(resp.json()["error"]["message"])
    resp.raise_for_status()
    return resp.json().get("results") or {}


def fetch_company_and_staff(company_slug: str) -> dict:
    # Combines company_profile ($0.556/1K) + employees ($0.792/1K) under one flat USD balance.
    comp = requests.post(
        URL,
        json={"platform": "linkedin", "action": "company_profile", "params": {"company": company_slug}},
        headers=HEADERS,
        timeout=30,
    )
    comp.raise_for_status()
    staff = requests.post(
        URL,
        json={"platform": "linkedin", "action": "employees", "params": {"company": company_slug}},
        headers=HEADERS,
        timeout=30,
    )
    staff.raise_for_status()
    return {
        "company": comp.json().get("results") or {},
        "employees": staff.json().get("results") or [],
    }


if __name__ == "__main__":
    data = fetch_company_and_staff("anthropicresearch")
    print("Company keys:", list(data["company"].keys())[:8])
```

---

## 4. Migrate in 30 Seconds Without Leaving Your Browser

Paste your retired Proxycurl endpoints (`person`, `company`, `role_lookup`, `employees`, `jobs`) into our free zero-login tool to get mapped EveryInfra parameters, exact USD cost projections, and runnable `cURL` / `Python` / `Node.js` / `MCP` snippets:

- **[Tool #15: Proxycurl Shutdown to EveryInfra LinkedIn API Migrator (Free, MIT)](https://everyinfra.github.io/everyinfra-browser-extension/proxycurl-shutdown-linkedin-migrator.html?ref=c1-proxycurl-16-a)**
- **[15-Tool Browser Engineering Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-proxycurl-16-a)**

**[Open Free PAYG Console ($0/mo Base)](https://everyinfra.com/app?ref=c1-proxycurl-16-a)** · **[Proxycurl Alternatives Comparison](https://everyinfra.com/en/alternatives/proxycurl?ref=c1-proxycurl-16-a)** · **[All 16 LinkedIn Endpoints](https://everyinfra.com/en/linkedin-api?ref=c1-proxycurl-16-a)**
