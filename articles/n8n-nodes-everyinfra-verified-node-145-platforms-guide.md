---
title: "Official n8n Verified Node (v0.2.3): 176 platforms, 1,784 APIs & Zero Polling"
slug: n8n-nodes-everyinfra-verified-node-176-platforms-guide
canonical_url: https://everyinfra.com/en/blog/n8n-social-media-scraping-api
hashnode_url: https://everyinfra.hashnode.dev/n8n-nodes-everyinfra-verified-node-145-platforms-guide
synced_at: 2026-12-23T10:44:24+08:00
---

*Full HTTP Request setup and 4-language guides: [n8n Social Media Scraping API Setup](https://everyinfra.com/en/blog/n8n-social-media-scraping-api?ref=c1-hashnode-b-b5) | [Español](https://everyinfra.com/es/blog/n8n-social-media-scraping-api?ref=c1-hashnode-b-b5) | [日本語](https://everyinfra.com/ja/blog/n8n-social-media-scraping-api?ref=c1-hashnode-b-b5) | [中文](https://everyinfra.com/blog/n8n-social-media-scraping-api?ref=c1-hashnode-b-b5).*

**Summary (`2026-12-23 SGT`):** The official verified **`n8n-nodes-everyinfra`** community integration is now live on the [n8n Integrations Directory](https://n8n.io/integrations/everyinfra/) (`npm: n8n-nodes-everyinfra@0.2.3`, open source at [github.com/everyinfra/n8n-nodes-everyinfra](https://github.com/everyinfra/n8n-nodes-everyinfra)). While the `0.2.3` npm package summary prints an older snapshot, the live gateway backing your credential already serves **176 platforms, 1,784 data capabilities across 9 categories, and 17 standalone AI search tools**, starting at **`$0.56 / 1K` USD** (`$0.694 / 1K` for web search & read) with synchronous single-hop JSON responses.

## 1. Watch the Verified Node Setup Walkthrough (YouTube)

@[youtube](cTf6dlsvXG0)

Watch directly on YouTube: [Official n8n Verified Node Walkthrough (`cTf6dlsvXG0`)](https://www.youtube.com/watch?v=cTf6dlsvXG0)

## 2. Why Single-Hop Synchronous Calls Beat 4-Node Polling Loops

Most multi-step workflow scrapers fail in production for mechanical reasons:

1. **Async Trigger + Wait + Status Loop + Dataset Fetch** creates four intermediate failure points for simple lookups (video transcripts, note comments, store product specs, or SERP checks).
2. Leaving **Retry On Fail** enabled on generic n8n `HTTP Request` nodes replays `HTTP 400`, `402`, and `422` validation or balance errors on a schedule while ignoring `Retry-After` guidance.

With `n8n-nodes-everyinfra`, one node action runs synchronously against `https://api.everyinfra.com`:
- **Quick Platform Preset**: Zero-JSON UI forms for top actions (YouTube transcripts, Xiaohongshu search & batch comments, TikTok, Instagram, Amazon, Reddit, X).
- **Video Transcript (By Platform)**: Structured subtitle and speech extraction across 9 video platforms (native YouTube captions from `$0.56 / 1K`).
- **Catalog Action (Any Platform)**: Invoke any of the **1,784** JSON endpoints across **`176`** platforms without hand-building bodies.
- **AI Search & Read Tools**: Invoke all **17** search tools (`web`, `read`, `crawl`, `map`, `news`, `suggest`) at `$0.694 / 1K` USD.
- **AI Agent Tool Compatibility**: Attach the node directly to n8n AI Agent workflows (`usableAsTool: true`) or wire n8n Cloud via Hosted HTTPS MCP (`https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b-b5`).

## 3. Install & Wire in Under 3 Minutes

1. In self-hosted n8n, open **Settings -> Community Nodes -> Install** and enter `n8n-nodes-everyinfra` (`0.2.3`).
2. Generate a scoped API key with an explicit USD spend cap in the [EveryInfra English Console](https://everyinfra.com/app?ref=c1-hashnode-b-b5&ui_locales=en).
3. Create an **EveryInfra API** credential (`Authorization: Bearer <your_key>`) inside n8n.
4. Pair your canvas with an **Error Trigger** branch instead of infinite retries on `4xx` responses, and validate parameters once before scaling concurrency.

```json
{
  "name": "Xiaohongshu Keyword Search -> Batch Comments (n8n-nodes-everyinfra)",
  "endpoint": "POST https://api.everyinfra.com/api/v1/social/xiaohongshu/search",
  "auth": "Authorization: Bearer $EVERYINFRA_API_KEY",
  "body": {
    "keyword": "sensitive skin sunscreen",
    "sort": "most_commented"
  },
  "follow_up": "POST https://api.everyinfra.com/api/v1/social/xiaohongshu/comments"
}
```

## 4. Next Steps & Free Companion Tools

- **Official n8n Listing**: [n8n.io/integrations/everyinfra/](https://n8n.io/integrations/everyinfra/) · **Source**: [github.com/everyinfra/n8n-nodes-everyinfra](https://github.com/everyinfra/n8n-nodes-everyinfra)
- **3-Minute Xiaohongshu n8n Guide**: [Xiaohongshu API 3-Minute Quickstart](https://everyinfra.com/en/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-b-b5)
- **Free MCP & Schema Validator**: [MCP Config Validator](https://everyinfra.github.io/everyinfra-browser-extension/mcp-config-validator.html?ref=c1-hashnode-b-b5)
- **Full API Catalog (`176` platforms)**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b5) · [USD Pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b5) · [Create API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b5&ui_locales=en)

---

*Canonical guide: [n8n Social Media Scraping API Setup](https://everyinfra.com/en/blog/n8n-social-media-scraping-api?ref=c1-hashnode-b-b5). All platform counts (176 platforms, 1,784 capabilities, 17 AI search tools) verified live on Dec 23, 2026.*
