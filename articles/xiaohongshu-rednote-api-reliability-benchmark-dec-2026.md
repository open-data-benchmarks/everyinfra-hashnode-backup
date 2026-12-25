---
title: "Xiaohongshu (RedNote) API Reliability Benchmark (Dec 25, 2026): Fixing 42.9% Scraper Failures, RapidAPI 61% Drops & HTTP 461 Cookie Locks"
slug: xiaohongshu-rednote-api-reliability-benchmark-dec-2026
canonical_url: https://everyinfra.com/en/blog/rapidapi-xiaohongshu-api-alternative
hashnode_url: https://everyinfra.hashnode.dev/xiaohongshu-rednote-api-reliability-benchmark-dec-2026
synced_at: 2026-12-26T00:04:11+08:00
---

*By EveryInfra Research · Telemetry verified December 25–26, 2026*

If your Xiaohongshu (RedNote) monitoring jobs or AI agent workflows started failing with HTTP 461 security redirects, expired `xsec_token` 406 errors, or silent timeouts this week, live December 25 public telemetry explains why.

Across RapidAPI listings, third-party containerized cloud scraper runs, open-source GitHub trackers, three newer REST/MCP wrappers, and direct production gateway probes, cookie-tied scrapers and stale wrappers degraded sharply while verified stateless REST routes held **`96.7%–100%`** availability (including **`98.8%`** on **`comments`** across **`14,632`** 24-hour customer calls).

## 1. Live Failure & Latency Audit (December 25–26, 2026)

| Provider / Competing Scraper | Verified Live Telemetry | Public USD Cost | Operational Trade-Off |
|---|---|---|---|
| **RapidAPI `dataapiman` (`xiaohongshu-all-api`)** | **`84%` avg success · `6,716 ms` latency** (vs `6,640 ms` on Dec 19) | `$20.00–$22.22 / 1K` calls | Monthly subscription tiers; latency slower than Dec 19 |
| **RapidAPI `dataapiman` (`xiaohongshu-pugongying-api`)** | **`61%` avg success · `2,196 ms`** (Service Level **`97% -> 83%`**) | `$20.00 / 1K` calls | Over 2.3x slower than Dec 19 (`943 ms`) |
| **Cloud Store `selleraim.com/xiaohongshu-pro-scraper`** | **`42.86%` fail+timeout** (`927` FAILED + `43` TO / `2,263` runs) | `$3.99` bulk / `$20.00` detail per 1K | Nearly half of 30d runs failed or timed out |
| **Cloud Store `easyapi/rednote-xiaohongshu-search-scraper`** | **`35.90%` fail+timeout** (`55` FAILED + `1` TO / `156` runs) | Free / rate-limited | High 30d error ratio |
| **Cloud Store `socialdatax/socialdatax-xhs-data-api`** | **`31,837` FAILED** + `280` TO / `341,178` (**`9.41%`**) | `$4.99 / 1K` items + run start | Container startup overhead + failed retries |
| **Cloud Store `memo23/xiaohongshu-all-in-one-scraper`** | **`5.82%` fail+timeout** (`198` FAILED + `57` TO / `4,382`) | `$3.00–$30.00 / 1K` + start fee | Mixed per-event pricing |
| **Low-Failure Cloud Runners (`atomus` / `zhorex` / `unitbytes` / `zen-studio`)** | **`<2.3%` fail+timeout** (well-maintained 30d runs) | `$2.20–$60.00 / 1K` items + start | Reliable runs, yet `$4.99–$60/1K` costs 18x–215x search note cost |
| **EveryInfra Steady XHS Endpoints** | **`96.7%–100%`** verified (`search` `99.8%` `6.53s` / Dec 26 `2.41s`, `comments` **`98.8%`** over `14,632` 24h calls / Dec 26 `1.54s`, `profile` `100%` `1.63s`, `user_posts` `97.5%` `1.66s`, `note` `96.7%` `6.42s`, `sub_comments` `99.2%`, `video` `100%`) | **`$0.278 / 1K` search notes (`$5.56 / 1K` calls)** | Zero personal cookies, `$0/mo` base, `176` platforms / `1,785` capabilities (`Data APIs 156/1,716` + `SEO / GEO 69`) + `17` AI search |

## 2. Why Open-Source Cookie Runners Kept Breaking This Week

Real GitHub issues logged between **Dec 21 and Dec 25, 2026** highlight structural browser-cookie fragility:

- **`xpzouying/xiaohongshu-mcp#930`** (updated Dec 21): Just **3 consecutive read-only calls** (`check_login_status`, `get_my_profile`, `list_feeds`) pushed `search_feeds` straight to a verification gate.
- **`xpzouying/xiaohongshu-mcp#954`** (opened Dec 24): Local Windows `publish_with_video` calls crashed the bundled Chromium renderer (`0xFFFF7003`).
- **`JoeanAmier/XHS-Downloader#508`** (updated Dec 25): Batch scraping beyond **~60 notes** triggered risk control and forced browser logout.
- **`JoeanAmier/XHS-Downloader#516`** (opened Dec 23): Overseas IPs auto-redirect `xiaohongshu.com/explore/<id>` to `rednote.com/explore/<id>`, breaking regex extractors.

## 3. Benchmarking Three Newer XHS REST & MCP Entrants

Teams looking beyond RapidAPI and marketplace runners also benchmarked three newer REST/MCP wrappers on Dec 25:

1. **OneFeedAPI (`onefeedapi.com`)**: Lists 37 Xiaohongshu routes at **`$0.02/call` (`$20/1K`)** for standard search/note/user endpoints and **`$0.04/call` (`$40/1K`)** for `pgy.*` (3.6x and 2.5x EveryInfra's `$5.56/1K` and `$16/1K` rates), alongside a narrower 24-platform catalog.
2. **Data to AI (`datatoai.app`)**: Lists 34 Xiaohongshu routes at the same **`$20/1K`** / **`$40/1K`** tiers (wrapped inside internal units at 10,000 units per USD), across a 25-platform catalog.
3. **MaxHub API (`XieWxx/maxhub-api-skills` / `aconfig.cn`)**: Exposes 19 Xiaohongshu endpoints via point billing recharged through third-party card-key platforms (`购买卡密`) without transparent USD rate tables, omits `video`, `transcript`, `following_list`, and `hot_list`, and retains `optional_cookies_or_tokens` in its `SKILL.md` privacy spec.

## 4. Production Failover Code (Verified Steady Endpoints Only)

EveryInfra runs **`176` platforms, `1,785` data capabilities (`Data APIs 156/1,716` + `SEO / GEO 69`), and `17` AI search tools** from a single flat-USD pay-as-you-go balance (`$0/mo` recurring commitment; **failed synchronous calls are not charged**). Fresh Dec 26 `00:00 SGT` gateway probes confirmed `xiaohongshu/search` (`200`, `2,413.7 ms`, `20` items, `req_1624764ee7a543a2`) and `xiaohongshu/comments` (`200`, `1,541.9 ms`, `req_09427b08f56c405b`, `$0.005556`).

On Xiaohongshu, route production discovery, comments, and enrichment through the steady endpoints verified live (`search`, `comments`, `profile`, `user_posts`, `note`, `sub_comments`, `video`, `product_search`, `reviews`, `search_users`):

```python
import json
import os
import urllib.request

API_KEY = os.environ["EVERYINFRA_API_KEY"]  # https://everyinfra.com/app?ref=d4-xhs-1225
ENDPOINT = "https://api.everyinfra.com/api/v1/social"


def call_xhs(action: str, params: dict) -> dict:
    body = json.dumps({"platform": "xiaohongshu", "action": action, "params": params}).encode()
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())


# 1. Search returns up to 20 notes per call ($0.005556/call = $0.278/1K notes)
search_res = call_xhs("search", {"keyword": "咖啡探店", "sort": "newest"})
first_note = search_res["results"][0]

# 2. Enrich full note + fresh xsec_token, comments (98.8% 24h rate), and creator profile
note_detail = call_xhs("note", {"url": first_note["url"]})
comments_res = call_xhs("comments", {"url": first_note["url"]})
creator = call_xhs("profile", {"user_id": first_note["author_id"]})
```

- **Full Xiaohongshu API & Live Docs**: [EveryInfra Xiaohongshu REST & MCP](https://everyinfra.com/en/xiaohongshu-api?ref=d4-xhs-1225)
- **Live Empirical Benchmark (Telegraph)**: [https://telegra.ph/Xiaohongshu--RedNote-API-Failover-Benchmark-Dec-25-2026-Fix-429-Failing-Scrapers--461-Cookie-Locks-02781K-Notes-12-25](https://telegra.ph/Xiaohongshu--RedNote-API-Failover-Benchmark-Dec-25-2026-Fix-429-Failing-Scrapers--461-Cookie-Locks-02781K-Notes-12-25)
- **RapidAPI vs EveryInfra Pricing Breakdown**: [RapidAPI Xiaohongshu API Alternative](https://everyinfra.com/en/blog/rapidapi-xiaohongshu-api-alternative?ref=d4-xhs-1225) · [10-Provider XHS Benchmark](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=d4-xhs-1225)
- **Pay-As-You-Go Key Setup (`$0/mo`)**: [Open Console](https://everyinfra.com/app?ref=d4-xhs-1225) · [API Docs](https://everyinfra.com/en/docs?ref=d4-xhs-1225) · [USD Pricing](https://everyinfra.com/en/pricing?ref=d4-xhs-1225)

---

*Originally published on the EveryInfra blog: [RapidAPI Xiaohongshu API Alternative](https://everyinfra.com/en/blog/rapidapi-xiaohongshu-api-alternative). Written with AI assistance; live gateway telemetry and public run counters were verified on December 25–26, 2026 before publishing.*
