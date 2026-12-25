---
title: "Firecrawl v1 410 & Jina s.jina.ai 2x Outage: Drop-In $0.694/1K Search Failover"
slug: firecrawl-v1-410-endpoint-removed-jina-double-outage-agent-401-2026
canonical_url: https://everyinfra.com/en/alternatives/firecrawl
hashnode_url: https://everyinfra.hashnode.dev/firecrawl-v1-410-endpoint-removed-jina-double-outage-agent-401-2026
synced_at: 2026-12-23T13:52:49+08:00
---

*Official migration matrix & zero-login converter: [Firecrawl v1 Alternatives](https://everyinfra.com/en/alternatives/firecrawl?ref=c1-hashnode-a-b6) · [Firecrawl v1-to-EveryInfra Migrator](https://everyinfra.github.io/everyinfra-browser-extension/firecrawl-v1-to-everyinfra-migrator.html?ref=c1-hashnode-a-b6) · [Agent Key Protocol (`/auth.md`)](https://everyinfra.com/auth.md).*

**Summary (`2026-12-23 SGT`):** Two separate production failures hit web-data and AI agent stacks on December 23, 2026: **Firecrawl `/v1`** endpoints (`/v1/scrape`, `/v1/map`, `/v1/search`, `/v1/crawl`, `/extract`) now fail permanently with **`HTTP 410 ENDPOINT_REMOVED`** across **49 tracked open-source repositories** (including `onyx-dot-app/onyx#20219`, `ClixsyDAI/Clixsy_Onboarding#42`, and Korean adapter breakage `smalljiny/yoshi-saddle#132`), while **`status.jina.ai`** logged **two `s.jina.ai` incidents inside 6 hours** (`03:25–03:35 SGT` `j68417jzjz39` Degraded performance + `08:25–09:25 SGT` `617q3jn58pmn` 60-min Partial outage closing around `17.85%` errors). Adding a flat **`$0.694 / 1K` USD** route at `POST https://api.everyinfra.com/api/v1/search` (`17` search tools alongside **`176` platforms and `1,784` structured capabilities** on `POST https://api.everyinfra.com/api/v1/social`) keeps pipelines online with **`$0/mo` base spend**.

## 1. Live Failure Evidence & Gateway Benchmarks (`Dec 23, 2026 SGT`)

| Incident / Route Tested | Status / Latency | Verified Output / Notes | Flat Failover Rate |
|---|---|---|---|
| **Firecrawl `/v1/scrape`, `/v1/search`, `/v1/map`** | `HTTP 410 ENDPOINT_REMOVED` | Sunset effective Dec 10 (Free) & Dec 17 (`/extract`, paid tiers); `49` GH breakages | Replace with `/api/v1/search` |
| **Jina `s.jina.ai` (`03:25` & `08:25 SGT`)** | `j68417jzjz39` + `617q3jn58pmn` | Two incidents within 6 hours (`10m` degraded + `60m` partial outage) | Secondary failover at `$0.694/1K` |
| **`POST /api/v1/search` (`crawl` / `read` / `web`)** | `389.7ms` / `2,050.8ms` / `3,527.1ms` | Measured `13:10 SGT`: `crawl` `2` pages (`200`), `read` Markdown, `web` JSON SERP | **`$0.694 / 1K` (`$0/mo`)** |
| **`POST /api/v1/social` (`alibaba1688` `search`)** | `HTTP 200` (`0.79s`, `req_1f110bddf74f4d38`) | Live verified **`36`** capabilities on slug `alibaba1688` (`20` items returned) | **`$2.78 / 1K`** (`$0.002778/call`) |
| **`POST /v1/search` (missing `/api` prefix)** | `HTTP 404 not_found` | Always include `/api/v1/...` on `api.everyinfra.com` | **`$0.00`** |

## 2. Copy-Paste `curl` for AI Coding Agents (Self-Discoverable `HTTP 401` + `/auth.md`)

Developers and AI coding agents (`Claude Code`, `Cursor`, `ChatGPT`, `Codex`) frequently copy a `curl` template straight from technical docs before configuring credentials. Calling our gateway with the full **`/api/v1/...`** path returns a machine-readable `HTTP 401` payload (`req_328db54f37fe4f57` on `/api/v1/social`) containing explicit `next_steps` and a pointer to [`https://everyinfra.com/auth.md`](https://everyinfra.com/auth.md)—letting agents bootstrap an authorized Bearer key cleanly:

```bash
# 1) Search & page extraction (ALWAYS include /api/v1/search; /v1/search returns 404)
# For tool="web", pass "q" inside the JSON body (passing "query" fails HTTP 422 at $0.00)
curl -sS -X POST https://api.everyinfra.com/api/v1/search \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"web","q":"firecrawl v1 410 migration","num":5}'

# 2) Structured ecommerce/social call across 176 platforms & 1,784 capabilities
# Note: 1688 uses platform="alibaba1688" with search arguments nested under "params"
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"alibaba1688","action":"search","params":{"keyword":"TWS"}}'
```

Two schema rules prevent accidental wasted retries:
1. Always hit **`https://api.everyinfra.com/api/v1/search`** or **`https://api.everyinfra.com/api/v1/social`** (paths missing `/api` return `404`).
2. For `search` `tool="web"`, use `"q"` (not `"query"`); for unified `/api/v1/social` calls, nest action arguments inside `"params"` (`{"platform":"alibaba1688","action":"search","params":{"keyword":"..."}}`). Schema errors return **`HTTP 422`** (`$0.00` billed) with exact `did_you_mean` hints.

## 3. Production Python Failover Wrapper (Zero Monthly Lock-In)

```python
import os
import requests

EI_KEY = os.environ["EVERYINFRA_API_KEY"]
SEARCH_URL = "https://api.everyinfra.com/api/v1/search"


def web_search_or_read(tool: str, payload: dict) -> dict:
    body = {"tool": tool, **payload}
    resp = requests.post(
        SEARCH_URL,
        headers={"Authorization": f"Bearer {EI_KEY}", "Content-Type": "application/json"},
        json=body,
        timeout=25,
    )
    if resp.status_code == 401:
        raise RuntimeError("Missing/invalid EVERYINFRA_API_KEY — inspect https://everyinfra.com/auth.md")
    if resp.status_code in (400, 402, 422):
        raise ValueError(f"Non-retryable client error {resp.status_code} ($0.00): {resp.text}")
    resp.raise_for_status()
    return resp.json()
```

## 4. Verified Migration Links & Console

- **Firecrawl Alternatives & Schema Migrator**: [everyinfra.com/en/alternatives/firecrawl](https://everyinfra.com/en/alternatives/firecrawl?ref=c1-hashnode-a-b6) · [Browser Migrator Tool](https://everyinfra.github.io/everyinfra-browser-extension/firecrawl-v1-to-everyinfra-migrator.html?ref=c1-hashnode-a-b6)
- **Agent Key Onboarding Spec**: [everyinfra.com/auth.md](https://everyinfra.com/auth.md) · **1688 (`alibaba1688`) Reference**: [everyinfra.com/en/alibaba1688-api](https://everyinfra.com/en/alibaba1688-api?ref=c1-hashnode-a-b6)
- **Full 176 platforms / 1,784-Capability Catalog**: [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b6) · [Pricing (USD)](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b6) · [Create Scoped Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b6&ui_locales=en)

---

*Verified live against status.jina.ai, GitHub public issue records, and api.everyinfra.com on Dec 23, 2026.*
