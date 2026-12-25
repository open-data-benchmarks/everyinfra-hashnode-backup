---
title: "Supadata 429 Throttle & Transcript Pricing (2026)"
slug: supadata-429-rate-limit-youtube-transcript-pricing
canonical_url: https://everyinfra.com/en/blog/supadata-429-rate-limit-youtube-transcript-pricing
hashnode_url: https://everyinfra.hashnode.dev/supadata-429-rate-limit-youtube-transcript-pricing
synced_at: 2026-12-22T04:08:42+08:00
---

```text
import asyncio
import json
import os
import time
import httpx

SOCIAL_API = "https://api.everyinfra.com/api/v1/social"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}


async def call_social(
    client: httpx.AsyncClient,
    sem: asyncio.Semaphore,
    platform: str,
    action: str,
    params: dict,
) -> dict:
    async with sem:
        t0 = time.perf_counter()
        url = f"{SOCIAL_API}/{platform}/{action}"
        for attempt in range(2):
            resp = await client.post(url, headers=HEADERS, json=params)
            if resp.status_code in (401, 422):
                raise ValueError(f"Pre-billing stop {resp.status_code}: {resp.text}")
            if resp.status_code == 503 and attempt == 0:
                wait_s = min(int(resp.json().get("error", {}).get("retry_after", 5)), 15)
                await asyncio.sleep(wait_s)
                continue
            resp.raise_for_status()
            payload = resp.json()
            billing = payload.get("billing", {})
            return {
                "channel": f"{platform}/{action}",
                "request_id": payload.get("id"),
                "latency_ms": round((time.perf_counter() - t0) * 1000, 1),
                "charged_usd": float(billing.get("charged_usd", 0.0)),
                "reason": billing.get("reason"),
                "data": payload.get("data") or {},
            }
        raise RuntimeError(f"Transient failure persisted on {platform}/{action}")


async def fetch_concurrent_bundle(yt_url: str, tt_url: str) -> dict:
    sem = asyncio.Semaphore(4)
    timeout = httpx.Timeout(30.0, connect=10.0)
    async with httpx.AsyncClient(timeout=timeout) as client:
        yt_tx, yt_comments, tt_tx = await asyncio.gather(
            call_social(client, sem, "youtube", "transcript", {"url": yt_url}),
            call_social(client, sem, "youtube", "comments", {"url": yt_url}),
            call_social(client, sem, "tiktok", "transcript", {"url": tt_url}),
        )
    tx_data = yt_tx["data"]
    return {
        "original_language": tx_data.get("original_language"),
        "available_languages": tx_data.get("available_languages", []),
        "youtube_chars": len(tx_data.get("text", "")),
        "tiktok_refund_reason": tt_tx["reason"],
        "total_usd": round(
            yt_tx["charged_usd"] + yt_comments["charged_usd"] + tt_tx["charged_usd"],
            6,
        ),
        "receipts": [
            {k: r[k] for k in ("channel", "request_id", "latency_ms", "charged_usd", "reason")}
            for r in (yt_tx, yt_comments, tt_tx)
        ],
    }


if __name__ == "__main__":
    result = asyncio.run(
        fetch_concurrent_bundle(
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://www.tiktok.com/@tiktok/video/7106594312292453675",
        )
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
```

Wiring the concurrent [`httpx` `v0.29.0`](https://pypi.org/project/httpx/) (`2026-11-26`) and [`asyncio`](https://docs.python.org/3/library/asyncio.html) client above into a production pipeline reveals two immediate architectural contrasts against subscription transcript tiers. During live gateway verification on `2026-12-21` (`00:02:50–00:02:53 SGT`), EveryInfra's [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) endpoint (`req_50b4a85ef3394de6`) returned `original_language`, `available_languages`, timestamped `segments`, and channel metadata in a single synchronous call billed at **`$0.000556`** (**`$0.556 / 1K`**), while [`tiktok/transcript`](https://everyinfra.com/en/tiktok-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) (`req_748600ed338243d0`) detected a silent video with zero spoken audio, tagged `empty_result_refunded`, and billed **`$0.000000`**. Pairing those production receipts with `2026-12-20` US search telemetry from [DataForSEO](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/)—where `"supadata"` registers `880` monthly searches (`$1.06 CPC`) and `"supadata alternative"` registers `10`—teams scaling AI video ingestion need to examine effective per-1K pricing, concurrency walls, and auto-dubbing metadata behavior together. Full USD tiers, schemas, and per-key limits are published on the [pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), and [Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2#quickstart).

## Why Do Supadata's $16.67/1K Tier, 1 req/s Throttle, and Auto-Dubbing Break Pipelines?

Auditing [Supadata's official pricing schedule](https://supadata.ai/pricing), [documentation home](https://docs.supadata.ai/), and [transcript endpoint specification](https://docs.supadata.ai/get-transcript) on `2026-12-21` highlights four concrete bottlenecks in multi-video production workflows. First is **annual lock-in on the entry paid plan plus strict monthly expiration**: Supadata's Free tier includes `100` monthly calls capped at **`1 req/s`**, while the Basic tier advertised at `$5/mo` is strictly **billed annually at `$60/year`** for `300` monthly requests—an effective **`$16.67 / 1K`**, or **`30.0x`** EveryInfra's `$0.556 / 1K` rate standardized on `2026-11-30`—and excludes advanced batch routes such as `/v1/youtube/transcript/batch`. Upgrading to Pro costs `$17/mo` for `3,000` calls (**`$5.67 / 1K`**, still **`10.2x`** higher), followed by Mega at `$47/mo` (`30,000` calls, `50 req/s`), Giga at `$297/mo` (`300,000` calls, `100 req/s`), and Supa at `$897/mo` (`1,000,000` calls). Across every subscription tier, Supadata's FAQ confirms unused monthly allowances **do not roll over** to the next billing cycle, and Basic/Pro auto-recharge refills at `$10 per 1,000` units.

Second is **the `1 req/s` `HTTP 429` ceiling combined with hidden duration multipliers**. Open-source meal planner [`aslakhol/plan-eat-repeat#199`](https://github.com/aslakhol/plan-eat-repeat/issues/199) documented hitting [`HTTP 429`](https://everyinfra.com/en/blog/youtube-transcript-api-cloud-ip-429-fix?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) ([IETF RFC 6585](https://datatracker.ietf.org/doc/html/rfc6585)) immediately on the `1 req/s` allowance when firing concurrent metadata and transcript lookups for a single YouTube video (`BoFkDmTm2uc`), forcing sequential execution that took `2.24s + 2.35s` (`~4.6s`). Equally consequential is `mode=auto` (Supadata's default behavior): whenever a video lacks native captions, the API falls back to AI transcription billed at **`2` quota units per minute**, meaning one `30`-minute captionless lecture burns `60` units (`20%` of an entire Basic monthly allocation), while transcript translation consumes `30` units per minute. Moreover, Supadata's transcript docs explicitly note that an `HTTP 200` response with an empty `content: []` array (silent audio) is **still charged by media duration**, and long videos switch asynchronously to `HTTP 202` with a `jobId` requiring polling against `/transcript/{jobId}`.

Third is **YouTube auto-dubbed language drift and active migration issues on GitHub**. Summarizer project [`niftymonkey/brief#136`](https://github.com/niftymonkey/brief/issues/136) reported that calling Supadata without specifying `lang` returns whichever language track appears first—causing YouTube auto-dubbed videos to return a machine-translated dub instead of the original spoken language. Meanwhile, `1,203`-star video note-taking app [`SamuelZ12/longcut#69`](https://github.com/SamuelZ12/longcut/issues/69) (`longcut.ai`) opened an active evaluation to replace its paid Supadata Pro fallback (`~$5.67/1K`), citing both cost and the engineering overhead of handling `jobId` polling (`unexpected_job`). Among pay-as-you-go alternatives, [ScrapeCreators](https://scrapecreators.com/pricing) (benchmarked `2026-12-13` on its pricing page) eliminates monthly subscriptions via non-expiring packs—`$47` for `25,000` calls (**`$1.88 / 1K`**, `3.4x` EveryInfra) and `$497` for `500,000` calls (**`$0.99 / 1K`**, `1.8x`)—with no account RPM wall, though its Pricing FAQ explicitly confirms that most endpoints still consume a unit when a live check returns an empty result.

![Four-panel production gateway screenshot captured 2026-12-21 00:02–00:03 SGT on EveryInfra displaying youtube/transcript req_50b4a85ef3394de6 (HTTP 200 returning original_language and segments for $0.000556), tiktok/transcript req_748600ed338243d0 (HTTP 200 empty_result_refunded at $0.000000), youtube/transcript HTTP 503 retry_after guard req_df83c4d2d21040d1 ($0.000000), and bing/search HTTP 422 missing_param rejection req_57269b968e4a4936 (158ms, $0.000000).](https://everyinfra.com/articles/supadata-429-rate-limit-youtube-transcript-pricing/img-01-supadata-live-receipts.webp)

*Live production receipts captured 2026-12-21 00:02–00:03 SGT verifying original_language metadata alongside $0.000000 empty-transcript and 422/503 error guards.* [EveryInfra 2026-12-21 live probes and USD catalog](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2)

| Technical & Pricing Dimension (`2026-12-21`) | EveryInfra Unified Gateway (`138` Platforms) | Supadata (`Free / Basic / Pro / Mega / Giga`) | ScrapeCreators (`Freelance / Business`) |
| --- | --- | --- | --- |
| **Entry Price & Billing Model** | **`$0/mo` pure PAYG in USD**; non-expiring balance; `youtube/transcript` & `tiktok/transcript` at **`$0.556/1K`** | Free `100/mo`; Basic `$5/mo` (**`$60/yr` annual-only**, `300/mo`); Pro `$17/mo` (`3K`); Mega `$47/mo` (`30K`); Giga `$297/mo` (`300K`) | Prepaid non-expiring packs: Freelance `$47 / 25K`; Business `$497 / 500K` |
| **Effective Rate & Multiplier** | **`$0.556 / 1K`** (`1.0x` baseline) | Basic **`$16.67/1K` (`30.0x`)**; Pro **`$5.67/1K` (`10.2x`)**; Mega `$1.57/1K`; Giga `$0.99/1K` | Freelance **`$1.88/1K` (`3.4x`)**; Business `$0.99/1K` (`1.8x`) |
| **Concurrency & `429` Risk** | Elastic concurrency (`asyncio.Semaphore` friendly; no `1 req/s` wall) | Free **`1 req/s`** (`plan-eat-repeat#199` hit `429`); Basic/Pro `10/s`; Mega `50/s`; Giga `100/s` | No account-level quota (`< 500` concurrent recommended) |
| **Original Spoken Language Field** | Returns explicit **`original_language`** + `available_languages` | Returns `lang` + `availableLangs`; omitting `lang` risks dubbed track (`brief#136`) | Endpoint-specific schema |
| **Sync Response vs. Job Polling** | Synchronous REST JSON with text + segments; zero `jobId` queue | Long videos return **`HTTP 202` + `jobId`**, requiring `/transcript/{jobId}` polling | Synchronous REST (`30s` server timeout returns `5xx`) |
| **Empty Transcripts & Error Guards** | Silent video triggers `empty_result_refunded` (**`$0.000000`**); `422`/`503` **`$0.0`** | Empty `content: []` **still billed by duration**; AI mode `2x/min`, translate `30x/min` | Official FAQ confirms most endpoints bill on empty live checks |
| **Cross-Platform Coverage** | Single Bearer key spans [138 platforms](https://everyinfra.com/en/tiktok-api?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) (video, social, SERP) | Focused on YouTube / TikTok / IG / X / FB transcripts & web reader | `39+` overseas social media and ad library APIs |

![Bar chart comparing effective USD cost per 1,000 video transcript requests on Dec 21, 2026: EveryInfra youtube/transcript and tiktok/transcript at $0.556/1K (1.0x baseline) versus ScrapeCreators Business $0.99/1K (1.8x) and Freelance $1.88/1K (3.4x), and Supadata Mega $1.57/1K (2.8x), Pro $5.67/1K (10.2x), and Basic $16.67/1K (30.0x).](https://everyinfra.com/articles/supadata-429-rate-limit-youtube-transcript-pricing/fig-01-supadata-30x-gap.en.light.svg)

*Dec 21, 2026 effective USD spend per 1,000 transcripts: Supadata Basic and Pro tiers run 10.2x to 30.0x above flat $0.556/1K PAYG pricing.*

## What Do Live Gateway Probes and Monthly TCO Show From 300 to 300,000 Transcripts?

To validate real-world response structures, latencies, and pre-billing safeguards rather than relying solely on brochure numbers, EveryInfra ran live probes across production on `2026-12-20` (`23:58 SGT`) and `2026-12-21` (`00:02–00:03 SGT`), aligned with [`/api/v1/social/catalog`](https://api.everyinfra.com/api/v1/social/catalog), [`openapi.json`](https://api.everyinfra.com/openapi.json), and [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) (`138` platforms, `1,142` capabilities, `17` search tools):

| Live Probe (`SGT`) | Endpoint | Test Scenario & Payload | HTTP & Latency | Request ID & Settled USD |
| --- | --- | --- | --- | --- |
| `2026-12-21 00:02:50 SGT` | [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) | Public YouTube video with `original_language` detection | **`HTTP 200`** · `15,343 ms` | `req_50b4a85ef3394de6` · **`$0.000556`** (`10` top-level keys) |
| `2026-12-20 23:58:54 SGT` | [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) | Repeat latency verification on standard captioned video | **`HTTP 200`** · `5,224 ms` | `req_6461c688eb9c428c` · Full text & timestamped `segments` |
| `2026-12-21 00:02:53 SGT` | [`tiktok/transcript`](https://everyinfra.com/en/tiktok-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) | Public TikTok video lacking spoken dialogue | **`HTTP 200`** · `2,209 ms` | `req_748600ed338243d0` · **`$0.000000`** (`empty_result_refunded`) |
| `2026-12-20 23:59:32 SGT` | `youtube/transcript` (invalid ID) | Deliberate invalid video ID `NOTVALID99999` | **`HTTP 503`** · `251 ms` | `req_df83c4d2d21040d1` · **`$0.000000`** (`retry_after: 52` guidance) |
| `2026-12-20 23:59:35 SGT` | [`bing/search`](https://everyinfra.com/en/bing-api/search?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) (validation) | Empty `keyword` testing RFC 9457 pre-billing guard | **`HTTP 422`** · `158 ms` | `req_57269b968e4a4936` · **`$0.000000`** (`missing_param` + example) |

Two billing safeguards directly affect batch production economics. First, compare error handling: under [Supadata's error reference](https://docs.supadata.ai/errors/list), missing captions emit `HTTP 206` (`Transcript Unavailable`) while rate/quota overages emit `HTTP 429` ([limit-exceeded docs](https://docs.supadata.ai/errors/limit-exceeded)). On EveryInfra, malformed payloads fail fast in `158 ms` with an [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) `HTTP 422` response containing `catalog_url` and a working `example` body at `$0.000000` billed, while an invalid YouTube ID (`NOTVALID99999`) returns `HTTP 503` in `251 ms` with an explicit `retry_after: 52` countdown at `$0.000000` billed. Second, empty-result refunds protect silent short-video scans: `req_748600ed338243d0` (`has_transcript: false`) automatically reversed billing to `$0.000000`, whereas both Supadata's empty `content: []` rule and ScrapeCreators' Pricing FAQ normally charge a full unit.

Modeling monthly Total Cost of Ownership (TCO) across four operational volumes illustrates how subscription floors and uncaptioned duration multipliers compound. The table below assumes `20%` of ingested videos (`5` minutes average length) lack native captions—triggering `2x/min = 10` units per captionless video under Supadata's default `mode=auto`, while EveryInfra applies `empty_result_refunded` (`$0.0`) when no transcript exists:

| Monthly Workload (`20%` Uncaptioned `5`-Min Videos) | Supadata Plan + Auto-Recharge Estimate | ScrapeCreators Prepaid Pack Cost | EveryInfra PAYG USD (`$0.556/1K`) |
| --- | --- | --- | --- |
| **Prototype (`300` videos/mo)** | Basic `$5/mo` (`$60/yr`) + overage top-up ≈ **`$13.00`** (`est.` for `840` units) | Freelance `$1.88/1K` = **`$0.56`** | **`$0.13`** (`240 × $0.000556`, `60` empty `$0.0`) |
| **Early SaaS (`3,000` videos/mo)** | Pro `$17/mo` + auto-recharge (`8,400` units ≈ **`$71.00`** `est.`) | Freelance `$1.88/1K` = **`$5.64`** | **`$1.33`** (`2,400 × $0.000556`) |
| **Growth Team (`30,000` videos/mo)** | Mega `$47/mo` + `$10/5K` auto-recharge (`84K` units ≈ **`$155.00`** `est.`) | Business `$0.99/1K` = **`$29.70`** | **`$13.34`** (`24,000 × $0.000556`) |
| **Scale Indexer (`300,000` videos/mo)** | Giga `$297/mo` + `$20/20K` auto-recharge (`840K` units ≈ **`$837.00`** `est.`) | Business `$0.99/1K` = **`$297.00`** | **`$133.44`** (`240,000 × $0.000556`) |

Even in a best-case workload where `100%` of videos already carry native captions (`0` AI generation multipliers), EveryInfra at `$0.556/1K` still undercuts every Supadata monthly tier across `300` (`$0.17` vs. `$5`), `3,000` (`$1.67` vs. `$17`), `30,000` (`$16.68` vs. `$47`), and `300,000` (`$166.80` vs. `$297`) calls—without expiring unused balances on the first of the month. All API calls meter at list price (`$0.556/1K`) while single top-ups unlock non-expiring bonus credit (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`), and teams can configure per-key USD spend limits, RPM caps, IP allowlists, and endpoint scopes in the [Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2#quickstart).

## How Do You Fix YouTube Auto-Dub Language Bugs and Eliminate Async `jobId` Polling?

Teams migrating away from self-hosted [`youtube-transcript-api`](https://pypi.org/project/youtube-transcript-api/) scripts (often blocked on cloud datacenter IPs) or Google's official [YouTube Data API Captions resource](https://developers.google.com/youtube/data/reference/rest/v3/captions) (restricted to channel owners via OAuth) usually care as much about clean downstream data pipelines as per-request cost. Switching to EveryInfra's [YouTube API](https://everyinfra.com/en/youtube-api?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) and [TikTok API](https://everyinfra.com/en/tiktok-api?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) streamlines three recurring engineering headaches:

1. **Enforce spoken-track accuracy with `original_language`**: Live receipt `req_50b4a85ef3394de6` returns `language`, `original_language`, and `available_languages` side by side in one call. Instead of re-creating `niftymonkey/brief#136`—where omitting `lang` silently pulled an auto-dubbed track—or making a prior metadata hop just to inspect audio tracks, your parser checks `original_language` directly before indexing transcripts into RAG chunks.
1. **Replace `HTTP 202 jobId` polling queues with bounded `asyncio` concurrency**: As highlighted in `SamuelZ12/longcut#69`, handling `unexpected_job` responses forces teams to maintain job state tables, Redis timers, and dead-letter sweeps. Using the `httpx.AsyncClient` + `asyncio.Semaphore` wrapper above keeps every request inside one synchronous HTTP cycle while observing [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) (`401`/`422` fail-fast at `$0.0`) and `503` `retry_after` backoff.
1. **Unify transcripts, comments, search, and no-code orchestration under one Bearer key**: Workflows combining [YouTube search](https://everyinfra.com/en/youtube-api/search?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), [YouTube comments](https://everyinfra.com/en/youtube-api/comments?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), and [TikTok video details](https://everyinfra.com/en/tiktok-api/video?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) can pass the exact same token into the [n8n HTTP Request node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) or connect AI agents via hosted Remote MCP (`https://api.everyinfra.com/mcp/all`) adhering to [MCP specification `2025-11-25`](https://modelcontextprotocol.io/specification/2025-11-25).

## Honest Selection Boundaries: Supadata vs. ScrapeCreators vs. EveryInfra

Choosing the right API means mapping real workload constraints rather than forcing every job onto one vendor. Keep **Supadata** when any of these conditions hold: (1) monthly demand stays cleanly inside the `100`-request Free tier at `1 req/s` for personal prototypes; (2) your catalog consists heavily of raw uncaptioned audio/video files where built-in `2`-unit/min Whisper transcription or `30`-unit/min translation on `Pro+` replaces managing your own GPU inference pipeline; or (3) you already rely on its `/v1/web/crawl` and batch translation bundle on Mega/Giga. Choose **ScrapeCreators** if your primary need centers on Facebook Groups, Marketplace, or Meta/TikTok Ad Library endpoints bundled with non-expiring prepaid packs.

Move to **EveryInfra** (`$0.556/1K`) when high-concurrency [YouTube transcript](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) and [TikTok transcript](https://everyinfra.com/en/tiktok-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) ingestion hits `1 req/s` `429` walls, auto-dubbed tracks corrupt RAG summaries without `original_language`, monthly unused allocations waste budget, or empty-transcript billing inflates costs on silent short-form clips. Dive deeper in our [YouTube Transcript API alternatives guide](https://everyinfra.com/en/blog/youtube-transcript-api-alternatives?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) and [cloud IP 429 troubleshooting tutorial](https://everyinfra.com/en/blog/youtube-transcript-api-cloud-ip-429-fix?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), and verify current terms across our [USD pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2), and each vendor's official pricing page.

## Frequently Asked Questions

### Is Supadata Basic ($5/mo) billed month-to-month, and what is the real cost per 1K?

No. Per Supadata's official pricing table checked on `2026-12-21`, the Basic plan (`300` requests/month) is **billed annually only (`$60/year`)**, equating to **`$16.67 / 1K`**, and omits advanced batch and translation endpoints. Pay-as-you-go rates without annual lock-in are published on our [USD pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2).

### Why did `plan-eat-repeat#199` hit HTTP 429 fetching just one video's metadata and transcript?

Supadata's Free tier enforces a `1 req/s` rate limit. Dispatching a metadata call and a transcript call concurrently inside the same second immediately triggers `HTTP 429`, forcing sequential `4.6s` runs. Using an elastic REST gateway with `asyncio.Semaphore` lets you pull transcripts, comments, and metadata in parallel.

### How do Supadata, ScrapeCreators, and EveryInfra bill when a video has no spoken transcript?

Supadata's documentation specifies that empty `content: []` transcript responses are still billed by video duration (and `mode=auto` falls back to `2` units/minute AI generation), while ScrapeCreators' Pricing FAQ states that most endpoints deduct a unit upon completing an empty live check. EveryInfra probe `req_748600ed338243d0` (`2026-12-21 00:02:53 SGT`) returned `empty_result_refunded` at **`$0.000000`** charged.

### How does EveryInfra prevent YouTube auto-dubbed tracks from replacing the original language?

EveryInfra's [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) response (`req_50b4a85ef3394de6`) includes both `original_language` and `available_languages` alongside `language`. Your client can verify `original_language` in a single request instead of accidentally indexing an auto-dubbed track, with full schemas documented in our [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2) and testable in the [Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2#quickstart).

Verification note: Drafted with AI assistance and verified by engineering against primary vendor documentation and live production gateway logs. EveryInfra request IDs (`req_50b4a85ef3394de6`, `req_6461c688eb9c428c`, `req_748600ed338243d0`, `req_df83c4d2d21040d1`, `req_57269b968e4a4936`), latencies, and USD charges were captured on `2026-12-20 23:58` through `2026-12-21 00:03 SGT`; Supadata and ScrapeCreators pricing, concurrency, and empty-result terms were verified on `2026-12-21` and remain subject to each vendor's official website.

## References

1. Supadata, "Supadata Pricing — Plans, Annual Basic Tier & No-Rollover FAQ", verified `2026-12-21`, [Supadata Pricing](https://supadata.ai/pricing)
1. Supadata Docs, "Get Video Transcript Specification (`HTTP 202 jobId` & Empty Billing)", verified `2026-12-21`, [Supadata Transcript Docs](https://docs.supadata.ai/get-transcript)
1. Supadata Docs, "Getting Started & API Overview", verified `2026-12-21`, [Supadata Docs Home](https://docs.supadata.ai/)
1. Supadata Docs, "API Error Codes (`429` & `206`)", verified `2026-12-21`, [Supadata Errors List](https://docs.supadata.ai/errors/list)
1. Supadata Docs, "Rate Limit Exceeded Guide", verified `2026-12-21`, [Supadata Limit Exceeded](https://docs.supadata.ai/errors/limit-exceeded)
1. GitHub / aslakhol, "`plan-eat-repeat#199`: Parallelize Supadata requests (`1 req/s` `429`)", verified `2026-12-21`, [plan-eat-repeat Issue #199](https://github.com/aslakhol/plan-eat-repeat/issues/199)
1. GitHub / niftymonkey, "`brief#136`: Supadata transcripts can come back in a dubbed language", verified `2026-12-21`, [brief Issue #136](https://github.com/niftymonkey/brief/issues/136)
1. GitHub / SamuelZ12, "`longcut#69`: Alternative transcript fallback (`jobId` & `$5.67/1K`)", verified `2026-12-21`, [longcut Issue #69](https://github.com/SamuelZ12/longcut/issues/69)
1. ScrapeCreators, "Pricing: Pay-As-You-Go Social Media API & Empty-Result FAQ", verified `2026-12-21`, [ScrapeCreators Pricing](https://scrapecreators.com/pricing)
1. EveryInfra, "Public Social & Transcript Catalog", verified `2026-12-21`, [EveryInfra Social Catalog](https://api.everyinfra.com/api/v1/social/catalog)
1. EveryInfra, "Platform Coverage & Pricing Stats", verified `2026-12-21`, [EveryInfra Stats JSON](https://api.everyinfra.com/api/v1/stats.json)
1. EveryInfra, "OpenAPI 3.1 Specification", verified `2026-12-21`, [EveryInfra OpenAPI](https://api.everyinfra.com/openapi.json)
1. Google Developers, "YouTube Data API v3 Captions Resource", verified `2026-12-21`, [YouTube Captions Docs](https://developers.google.com/youtube/data/reference/rest/v3/captions)
1. PyPI, "`youtube-transcript-api` Package", verified `2026-12-21`, [PyPI youtube-transcript-api](https://pypi.org/project/youtube-transcript-api/)
1. PyPI, "`httpx v0.29.0` Release (`2026-11-26`)", verified `2026-12-21`, [PyPI httpx](https://pypi.org/project/httpx/)
1. Python Docs, "`asyncio` — Asynchronous I/O", verified `2026-12-21`, [Python asyncio Docs](https://docs.python.org/3/library/asyncio.html)
1. IETF RFC 6585, "Additional HTTP Status Codes (`429`)", verified `2026-12-21`, [IETF RFC 6585](https://datatracker.ietf.org/doc/html/rfc6585)
1. IETF RFC 9110 & RFC 9457, "Problem Details for HTTP APIs", verified `2026-12-21`, [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)
1. DataForSEO Docs, "Google Ads Search Volume & CPC (`supadata`: `880/mo`, `$1.06 CPC`)", verified `2026-12-21`, [DataForSEO Search Volume API](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/)
1. Model Context Protocol, "MCP Specification (`2025-11-25`)", verified `2026-12-21`, [MCP Spec](https://modelcontextprotocol.io/specification/2025-11-25)

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Supadata 429 Throttle & Transcript Pricing (2026)](https://everyinfra.com/en/blog/supadata-429-rate-limit-youtube-transcript-pricing). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

EveryInfra is a pay-per-call data API for AI agents and developers: [everyinfra.com](https://everyinfra.com/en?ref=c1-hashnode-a-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-a-b2).

### Interactive Browser Utility (MIT, Zero Login)

- **[YouTube / TikTok SRT & WebVTT Batch Cleaner & Converter (Tool #11)](https://everyinfra.github.io/everyinfra-browser-extension/youtube-tiktok-srt-vtt-batch-converter.html?ref=c1-hashnode-a-b2)**: Clean timestamps, strip duplicate rolling captions, export RAG Markdown/JSON, and calculate flat USD video transcript cost in browser (zero signup).
- Explore all **14 zero-login utilities** in the **[EveryInfra Open Browser Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-hashnode-a-b2)**.
