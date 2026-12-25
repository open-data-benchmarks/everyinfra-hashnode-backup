---
title: "Stop Piping Raw HTML Into 30d LLM Prompts: Pre-Filter LinkedIn JSON"
slug: stop-piping-raw-html-linkedin-llm-cost-json-filter
canonical_url: standalone
hashnode_url: https://everyinfra.hashnode.dev/stop-piping-raw-html-linkedin-llm-cost-json-filter
synced_at: 2026-12-24T04:04:57+08:00
---

*AI-Assisted Disclosure: Written with AI assistance; raw HTML byte size, LinkedIn structured response size, and Dec 24, 2026 catalog pricing were measured live prior to publication.*

Every time an agent scrapes a raw company page HTML shell and pastes the markup straight into a large-context prompt, two budgets burn simultaneously: proxy bandwidth for broken DOM fetches and unnecessary input tokens spent stripping navigation boilerplate inside the model.

On December 24, 2026, we measured the exact payload gap live on a public company profile (`stripe`):
- **Raw `https://www.linkedin.com/company/stripe/` HTML**: **`346,124 B`** (`~346 KB`)
- **`POST /api/v1/social` (`linkedin` · `company_profile`) JSON**: **`5,011 B`** (`5,560.8 ms`, **`$0.000556` / `$0.556 / 1K`**) — **`69.1×` smaller** before a single prompt token is tokenized.

- **Instant No-Signup Key (`$10 USD` min)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-rawdiet-hn-b1)
- **Live Playable Demos (`3` free runs/day)**: [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-rawdiet-hn-b1)
- **LinkedIn `16`-Endpoint Catalog Page**: [everyinfra.com/en/linkedin-api](https://everyinfra.com/en/linkedin-api?ref=c1-rawdiet-hn-b1)
- **Agent Key Discovery (`auth.md`)**: [everyinfra.com/auth.md](https://everyinfra.com/auth.md)

## 1. Live LinkedIn Structured Capabilities (`16` Endpoints)

| Action | Required Params | USD / 1K Requests |
|---|---|---:|
| `company_profile` | `company` | `$0.556` |
| `profile_search` | `keyword` | `$0.556` |
| `person_profile` | public profile slug / params | `$0.778` |
| `employees` | `company` | `$0.792` |
| `jobs` / `comments` / `followers` / `transcript` | platform action params | `$0.556` |
| `post_detail` / `job_detail` | post / job identifier | `$0.792`–`$1.194` |
| `ads` / `ad_detail` | query / ad id | `$0.944`–`$0.958` |
| `company_posts` / `person_posts` / `company_search` / `search` | entity / search filter | `$2.319`–`$12.00` |

Sending a nonexistent action such as `"profile"` returns **`HTTP 400 unknown_capability` in `182.1 ms` (`$0.00` billed)** along with an inline correction list (`profile_search`, `company_profile`, `person_profile`, etc.). Sending `"company_id"` instead of `"company"` is caught cleanly with **`HTTP 422` (`$0.00` billed)** prior to execution.

## 2. Pre-Filter Before Tokenizing in Python

```python
import json
import os
import urllib.request

API_KEY = os.environ["EVERYINFRA_API_KEY"]

req = urllib.request.Request(
    "https://api.everyinfra.com/api/v1/social",
    data=json.dumps(
        {
            "platform": "linkedin",
            "action": "company_profile",
            "params": {"company": "stripe"},
        }
    ).encode(),
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    method="POST",
)
with urllib.request.urlopen(req, timeout=25) as r:
    payload = json.load(r)
print(list(payload.keys()), len(json.dumps(payload)))
```

All `16` LinkedIn capabilities sit inside the **`176` platforms / `1,784`-capability catalog across `11` categories + `17` AI search tools** (`tool="read"` also converts general web pages into clean Markdown at `$0.694 / 1K`). Explore demos on [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-rawdiet-hn-b1) or grab a pay-as-you-go Bearer key from `$10 USD` at [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-rawdiet-hn-b1).
