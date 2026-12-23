---
title: "Xiaohongshu API Pricing: DataXAPI ($20/1K & $40/1K PGY) vs. EveryInfra ($5.56/1K)"
slug: dataxapi-xiaohongshu-20-usd-vs-everyinfra-5-56-usd-1k
canonical_url: https://everyinfra.com/en/xiaohongshu-api
hashnode_url: https://everyinfra.hashnode.dev/dataxapi-xiaohongshu-20-usd-vs-everyinfra-5-56-usd-1k
synced_at: 2026-12-23T10:44:50+08:00
---

*Official Xiaohongshu endpoint specification: [everyinfra.com/en/xiaohongshu-api](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-a-b5) | [3-Minute Quickstart](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-a-b5).*

**Summary (Verified `2026-12-23 SGT`):** Checking `dataxapi.com/pricing/` firsthand on December 23, 2026 confirms that **DataXAPI** prices Xiaohongshu (`RedNote`) search, note detail, note comments (`~10 comments/page`), and user notes at **`$0.0200 / call or page` (`$20.00 / 1K` calls)**, and PGY creator analytics endpoints at **`$0.0400 / call` (`$40.00 / 1K` calls)**. On **EveryInfra** (`145` platforms / `1,274` capabilities / `17` AI search tools), **21 core `xiaohongshu/*` synchronous endpoints run at flat `$5.556 / 1K` (`$0.005556 / call` — `3.60x` cheaper)**, while `pgy_content_square` bills **`$16.00 / 1K`** (`2.50x` cheaper) and video `transcript` bills **`$16.67 / 1K`**, all under `$0/mo` pay-as-you-go USD with an official verified **`n8n`** integration.

## 1. Published Rate Comparison (`dataxapi.com/pricing/` vs Live EveryInfra Catalog)

| Capability | DataXAPI (`dataxapi.com/pricing/`) | EveryInfra Live Gateway (`$0/mo`) | Savings Ratio |
|---|---:|---:|---:|
| **Xiaohongshu Note Comments** | `$20.00 / 1K` (`$0.0200/page`) | **`$5.556 / 1K`** (`$0.005556/call`) | **`3.60x` cheaper (`-72.2%`)** |
| **Batch Comment Export (`comments_batch`)** | Page-by-page (`$20.00 / 1K`) | **`$5.556 / 1K`** | **`3.60x` cheaper** |
| **Keyword Note Search & Note Detail** | `$20.00 / 1K` (`$0.0200/call`) | **`$5.556 / 1K`** (`$0.005556/call`) | **`3.60x` cheaper** |
| **PGY Content / Creator Discovery** | `$35.00 – $40.00 / 1K` | **`$16.00 / 1K`** (`pgy_content_square`) | **`2.19x – 2.50x` cheaper** |
| **10,000 Core Calls (`search`/`comments`/`note`)** | `$200.00` | **`$55.56`** | **Save `$144.44`** |
| **No-Code Workflow Integration** | Plain HTTP | **Official Verified [`n8n` Node `0.2.3`](https://n8n.io/integrations/everyinfra/)** | Zero-JSON presets |

*Live verification note: Pulling `GET /api/v1/social/catalog?platform=xiaohongshu` confirms 23 active Xiaohongshu methods—21 standard sync actions at `$0.005556/call`, `pgy_content_square` at `$0.016000/call`, and `transcript` (video-to-text) at `$0.016667/call`.*

## 2. Reproducible Python Benchmark (`comments_batch` & `search`)

Live calls recorded on Dec 23, 2026 (`10:40 SGT`): `xiaohongshu/search` (`req_6aa115d64bf84c1a`, `0.62s`, `17` notes, `$0.005556`) -> `xiaohongshu/comments` (`req_2f8beb6189474927`, `4.86s`, `15` comments, `$0.005556`), while sending wrong parameter `"query"` returned `HTTP 422` (`req_0c44795a2c1343bc`) at **`$0.00`**.

```python
import os
import requests

H = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}

# Single call pulls comments across multiple clean Xiaohongshu URLs ($0.005556/call)
resp = requests.post(
    "https://api.everyinfra.com/api/v1/social/xiaohongshu/comments_batch",
    headers=H,
    json={"urls": [
        "https://www.xiaohongshu.com/explore/REPLACE_NOTE_ID_1",
        "https://www.xiaohongshu.com/explore/REPLACE_NOTE_ID_2",
    ]},
    timeout=45,
)
resp.raise_for_status()
print(resp.json().get("billing"))
```

## 3. Connect via Verified `n8n` Node or Console

- **Xiaohongshu Docs & 3-Min Quickstart**: [everyinfra.com/en/xiaohongshu-api](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-a-b5) · [3-Minute Guide](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-a-b5)
- **Official n8n Walkthrough Video**: [Watch on YouTube (`cTf6dlsvXG0`)](https://www.youtube.com/watch?v=cTf6dlsvXG0) · [n8n Integration](https://n8n.io/integrations/everyinfra/)
- **145 Platforms (`1,274` Capabilities)**: [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b5) · [USD Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b5) · [Create API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b5&ui_locales=en)

---

*Competitor pricing verified live from dataxapi.com/pricing/ and api.everyinfra.com on Dec 23, 2026.*
