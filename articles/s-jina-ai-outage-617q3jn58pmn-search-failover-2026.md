---
title: "s.jina.ai Outage (617q3jn58pmn): $0.694/1K Search Failover in Python"
slug: s-jina-ai-outage-617q3jn58pmn-search-failover-2026
canonical_url: https://everyinfra.com/en/blog/jina-reader-ai-api-pricing-alternatives
hashnode_url: https://everyinfra.hashnode.dev/s-jina-ai-outage-617q3jn58pmn-search-failover-2026
synced_at: 2026-12-23T10:44:16+08:00
---

*Full pricing comparison and endpoint benchmark: [Jina Reader API Pricing & Alternatives](https://everyinfra.com/en/blog/jina-reader-ai-api-pricing-alternatives?ref=c1-hashnode-a-b5).*

**Summary (Verified Dec 23, 2026 SGT):** Between December 18 and December 23, 2026, `status.jina.ai` logged four resolved reliability incidents on `s.jina.ai`, culminating in a 60-minute partial outage (`617q3jn58pmn`) on December 23 (`00:25:37` to `01:25:34` UTC / `08:25` to `09:25` SGT) that closed around `17.85%` errors and `6,173 ms` P99 latency before recovering to `0.00%`. Adding a stateless `POST https://api.everyinfra.com/api/v1/search` secondary route (`tool="web"` and `tool="read"`, **`$0.6944 / 1K` calls**, **`$0/mo` minimum**, 17 standalone search tools alongside **176 platforms and 1,784 data capabilities**) eliminates single-provider stalls for less than `$0.0007` per call.

![s.jina.ai Outage Failover Architecture & Pricing Matrix](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/2e291712-2608-4013-b7e1-97b43120e9fd.jpg)

## 1. Timeline of Recent `s.jina.ai` Incidents (`status.jina.ai`)

All timestamps below were retrieved directly from `status.jina.ai/api/v2/incidents.json` on December 23, 2026 (`10:37 SGT`):

| Incident ID | Service | Classification | Window (UTC) | Duration |
|---|---|---|---|---|
| `617q3jn58pmn` | `s.jina.ai` | Partial outage | `2026-12-23 00:25:37` -> `01:25:34` | `60m` |
| `j68417jzjz39` | `s.jina.ai` | Degraded performance | `2026-12-22 19:25:36` -> `19:35:36` | `10m` |
| `38yj4l2rknbs` | `s.jina.ai` | Partial outage | `2026-12-20 18:00:33` -> `18:05:31` | `5m` |
| `tqhy6cz9jqw7` | `s.jina.ai` | Degraded performance | `2026-12-18 11:20:47` -> `11:25:43` | `5m` |

When an AI agent orchestrator or RAG retriever blocks on `5xx` errors or `6s+` P99 latency spikes during an incident window, tool-calling chains cascade into timeouts unless a schema-clean failover path already exists.

## 2. Live Gateway Receipts & Parameter Guard (`q` vs `query`)

EveryInfra exposes **17 AI search tools** (`web`, `read`, `crawl`, `map`, `news`, `suggest`, and vertical engines) via `POST https://api.everyinfra.com/api/v1/search` at flat USD rates (`$0.6944 / 1K` calls for standard `web`/`read`/`crawl`, starting as low as **`$0.56 / 1K`** across the broader **176 platforms / 1,784-capability** gateway).

Live non-cached probes captured against `api.everyinfra.com` (`2026-12-23 10:40 SGT`):

| Probe Payload | HTTP Status | Latency | Request ID | Billed (USD) | Returned |
|---|---:|---:|---|---:|---|
| `{"tool": "web", "query": "..."}` | `422` | `0.19s` | `req_5371c3f88a6c4c9a` | **`$0.00`** | `unknown_param`, `did_you_mean: ["q"]` |
| `{"tool": "web", "q": "s.jina.ai outage status"}` | `200` | `6.45s` | `req_5ba038e8f4564844` | `$0.000694` | `10` SERP items |
| `{"tool": "read", "url": "..."}` | `200` | `2.99s` | `req_e5cc57e854d64520` | `$0.000694` | Clean Markdown doc |
| `{"tool": "crawl", "url": "...", "num": 1}` | `200` | `0.76s` | `req_93c6a11a1b93438e` | `$0.000694` | `1` structured page |

Note two important schema guardrails:
1. Pass top-level `"q"` for `tool="web"` (not `"query"`), and `"url"` for `tool="read"` or `tool="crawl"`. Invalid field names fail fast at validation (`HTTP 422`, `$0.00` charge).
2. Always enable `timeout` caps and disable blind retries on `HTTP 400`, `402`, or `422` responses; failed synchronous upstream runs are never billed (`$0.00`).

## 3. Drop-In Python Failover Client (`search.web` & `search.read`)

```python
import os
import httpx

EVERYINFRA_KEY = os.environ["EVERYINFRA_API_KEY"]
EI_SEARCH = "https://api.everyinfra.com/api/v1/search"


def search_with_failover(query: str, timeout_s: float = 12.0) -> dict:
    """Query primary endpoint with fast fallback to EveryInfra POST /api/v1/search ($0.6944/1K)."""
    with httpx.Client(timeout=timeout_s) as client:
        try:
            primary = client.get("https://s.jina.ai/", params={"q": query})
            if primary.status_code == 200 and primary.text.strip():
                return {"source": "primary", "raw": primary.text}
        except httpx.HTTPError:
            pass

        resp = client.post(
            EI_SEARCH,
            headers={
                "Authorization": f"Bearer {EVERYINFRA_KEY}",
                "Content-Type": "application/json",
            },
            json={"tool": "web", "q": query, "num": 10},
        )
        if resp.status_code in (400, 402, 422):
            raise ValueError(f"Non-retryable client error {resp.status_code}: {resp.text}")
        resp.raise_for_status()
        return {"source": "everyinfra", "data": resp.json()}


def read_markdown(url: str) -> str:
    with httpx.Client(timeout=25.0) as client:
        r = client.post(
            EI_SEARCH,
            headers={
                "Authorization": f"Bearer {EVERYINFRA_KEY}",
                "Content-Type": "application/json",
            },
            json={"tool": "read", "url": url},
        )
        r.raise_for_status()
        results = r.json().get("results") or []
        return results[0].get("content", "") if results else ""
```

## 4. Per-Key Governance & Hosted MCP Endpoint

- **Zero Monthly Minimum**: Top up once from `$10` USD (`Card / USDT`, never expiring) with per-API-key USD spend caps, RPM limits, IP allowlists, and instant key revocation.
- **Stateless Remote MCP**: Connect `https://api.everyinfra.com/mcp/all` (`Authorization: Bearer <scoped_key>`) to Claude Code, Cursor, or custom agents—no local browser binary required.
- **Explore Live Routes**: [Search web spec](https://everyinfra.com/en/search/web?ref=c1-hashnode-a-b5) · [Search read spec](https://everyinfra.com/en/search/read?ref=c1-hashnode-a-b5) · [Firecrawl alternatives](https://everyinfra.com/en/alternatives/firecrawl?ref=c1-hashnode-a-b5) · [Full 176-platform docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b5) · [Create scoped API key](https://everyinfra.com/app?ref=c1-hashnode-a-b5&ui_locales=en).

---

*Related benchmark: [Jina Reader API Pricing & Alternatives](https://everyinfra.com/en/blog/jina-reader-ai-api-pricing-alternatives?ref=c1-hashnode-a-b5). Data verified live against status.jina.ai and api.everyinfra.com on Dec 23, 2026.*
