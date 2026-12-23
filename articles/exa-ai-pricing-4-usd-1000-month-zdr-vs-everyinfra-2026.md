---
title: "Exa Pricing ($4-$12/1K & $1,000/mo ZDR) vs. Flat $0.694/1K Search REST & MCP"
slug: exa-ai-pricing-4-usd-1000-month-zdr-vs-everyinfra-2026
canonical_url: https://everyinfra.com/en/blog/exa-vs-tavily-search-api-comparison
hashnode_url: https://everyinfra.hashnode.dev/exa-ai-pricing-4-usd-1000-month-zdr-vs-everyinfra-2026
synced_at: 2026-12-23T10:44:41+08:00
---

*Companion comparison: [Exa vs Tavily Search API Comparison](https://everyinfra.com/en/blog/exa-vs-tavily-search-api-comparison?ref=c1-hashnode-d-b5) | [Exa Overview on EveryInfra](https://everyinfra.com/en/partners/exa?ref=c1-hashnode-d-b5).*

**Summary (Verified `2026-12-23 SGT`):** Checking `exa.ai/pricing` directly on December 23, 2026 highlights two cost cliffs for AI search workloads: on the pay-as-you-go **Developer** plan, Exa bills **`$4 / 1K` requests** for Lite Search (`$7 / 1K` Auto, `$12 / 1K` Deep Search, `$5 / 1K` Answer, `$2 / 1K` Monitors, `$1 / 1K` Contents), while unlocking contractual **Zero Data Retention (ZDR)** and standard DPA/MSA jumps to the **Growth** plan at **`$1,000 / month` (`$10,000 / year`)**. Meanwhile, teams looking for predictable, low-cost search + page Markdown extraction alongside structured social/ecommerce data can call **`POST /api/v1/search`** on EveryInfra at flat **`$0.6944 / 1K` USD** (`5.76x` below Exa Lite) with `$0/mo` base spend and standalone `/legal/dpa` + `/legal/subprocessors` transparency.

## 1. Published Rate Card Comparison (`exa.ai/pricing` vs EveryInfra, Dec 23, 2026)

| Feature / Endpoint | Exa.ai (Published Dec 23, 2026) | EveryInfra (`$0/mo` PAYG) | Delta |
|---|---|---|---|
| **Entry Web Search (`10` results)** | `$4.00 / 1K` (Lite), `$7.00 / 1K` (Auto), `$12.00 / 1K` (Deep) | **`$0.6944 / 1K`** (`web`) | **`5.76x` – `17.28x` lower** |
| **Page Markdown Extract** | `$1.00 / 1K` pages (`Contents`) | **`$0.6944 / 1K`** (`read` / `crawl`) | **Single flat rate** |
| **Minimum Subscription** | Developer PAYG; Growth **`$1,000/mo`** (`$10,000/yr`) | **`$0/mo`** (`$10` non-expiring start) | No annual lock-in |
| **Compliance & DPA Access** | ZDR/DPA requires **`Growth ($1k/mo)`** or Enterprise; FAQ notes ZDR excludes 3rd-party gateways | Standard standalone [DPA](https://everyinfra.com/en/legal/dpa?ref=c1-hashnode-d-b5) & [Subprocessors](https://everyinfra.com/en/legal/subprocessors?ref=c1-hashnode-d-b5) public for all tiers | Self-serve transparency |
| **Platform Scope** | Web index, Websets (`$0.10/ACU + $5/1K`), Agent (`$0.012–$1.00/run`) | **17 Search Tools + 145 Social/Ecom/Video Platforms (`1,274` APIs)** | One Bearer key + MCP |

*Note on data handling: EveryInfra publishes standalone DPA and subprocessor disclosures directly (`everyinfra.com/en/legal/dpa`), plus per-API-key USD spend limits, RPM throttling, IP allowlists, and instant revocation; however, like most non-enterprise gateways, standard API responses are sanitized and logged briefly rather than operating a separate ZDR tier. Choose Exa Growth ($1k/mo+) specifically when contractual ZDR directly with Exa is a hard compliance blocker, and avoid assuming ZDR carries over through any third-party proxy.*

## 2. Live Search & Read Cost at `50,000` Monthly Calls

| Monthly Workload (`50,000` Requests) | Exa Lite (`$4/1K`) | Exa Auto (`$7/1K`) | EveryInfra (`$0.6944/1K`) |
|---|---:|---:|---:|
| `50K` Web Search Calls | `$200.00` | `$350.00` | **`$34.72`** |
| `50K` Search + `50K` Read (`100K` total) | `$250.00` | `$400.00` | **`$69.44`** |

## 3. Drop-In Python + Hosted HTTPS MCP (`https://api.everyinfra.com/mcp/all`)

```python
import os
import requests

H = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}", "Content-Type": "application/json"}

# 1) Live SERP search ($0.000694/call; wrong param like `query` fails fast with HTTP 422 at $0.00)
web = requests.post(
    "https://api.everyinfra.com/api/v1/search",
    headers=H,
    json={"tool": "web", "q": "exa pricing comparison 2026", "num": 10},
    timeout=30,
).json()

# 2) Clean Markdown extraction ($0.000694/call)
doc = requests.post(
    "https://api.everyinfra.com/api/v1/search",
    headers=H,
    json={"tool": "read", "url": "https://everyinfra.com/en/pricing"},
    timeout=30,
).json()
print("web rows:", len(web.get("results") or []), "doc ok:", bool(doc.get("results")))
```

Connect the exact same scoped Bearer token to Claude Code or Cursor via **Stateless Remote HTTPS MCP** (`https://api.everyinfra.com/mcp/all`, docs at [everyinfra.com/en/mcp-server](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-d-b5)).

## 4. Verified Resources & Console

- **Search Endpoints**: [search/web](https://everyinfra.com/en/search/web?ref=c1-hashnode-d-b5) · [search/read](https://everyinfra.com/en/search/read?ref=c1-hashnode-d-b5) · [Web API Overview](https://everyinfra.com/en/web-api?ref=c1-hashnode-d-b5)
- **Exa & Firecrawl Benchmarks**: [Exa vs Tavily Comparison](https://everyinfra.com/en/blog/exa-vs-tavily-search-api-comparison?ref=c1-hashnode-d-b5) · [Firecrawl Alternatives](https://everyinfra.com/en/alternatives/firecrawl?ref=c1-hashnode-d-b5)
- **Legal & Console**: [Standard DPA](https://everyinfra.com/en/legal/dpa?ref=c1-hashnode-d-b5) · [Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b5) · [Create API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b5&ui_locales=en)

---

*Pricing verified directly from exa.ai/pricing and api.everyinfra.com on Dec 23, 2026.*
