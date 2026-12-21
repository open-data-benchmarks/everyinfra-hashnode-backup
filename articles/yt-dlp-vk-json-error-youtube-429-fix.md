---
title: "yt-dlp VK JSON Error & YouTube 429 Fix (2026) — Architecture & Cost"
slug: yt-dlp-vk-json-error-youtube-429-fix
canonical_url: https://everyinfra.com/en/blog/yt-dlp-vk-json-error-youtube-429-fix
hashnode_url: https://everyinfra.hashnode.dev/yt-dlp-vk-json-error-youtube-429-fix
synced_at: 2026-12-22T04:08:47+08:00
---

> **Key benchmarks (measured):**
> - **VK `JSONDecodeError` at `char 0` (`#12970`)**: Damaged VK clips or empty HTML error pages crash `yt-dlp`'s JSON decoder mid-playlist;
> - **YouTube Subtitle `HTTP 429` Throttling (`#13831`)**: Auto-translated captions trigger widespread `429` blocks on shared IPs;
> - **Decoupling Metadata From `HTTP 403` `videoplayback` Blocks (`#11868`)**: IP-level `403` rejections hit HTTPS, DASH, HLS, UMP, SABR, and

*Run this workflow against live data in seconds via [Vk API](https://everyinfra.com/en/vk-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2&utm_content=top).*

Running [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) (latest PyPI release [`2026.12.12`](https://pypi.org/project/yt-dlp/) uploaded `2026-12-13`) inside unattended metadata and transcript pipelines regularly trips three well-documented production walls. Batch VK crawls crash on `[vk] Failed to parse JSON (caused by JSONDecodeError("Expecting value in '': line 1 column 1 (char 0)"))` ([`#12970`](https://github.com/yt-dlp/yt-dlp/issues/12970), `28` comments); YouTube caption jobs run straight into `[YouTube] Unable to download video subtitles: HTTP Error 429: Too Many Requests` ([`#13831`](https://github.com/yt-dlp/yt-dlp/issues/13831), `109` comments, active through `2026-12-03`); and media stream fetches trigger `[Youtube] Immediate HTTP Error 403 on download` ([`#11868`](https://github.com/yt-dlp/yt-dlp/issues/11868), `88` comments).

When a pipeline only needs search rankings, VK wall posts, video metadata, comments, or clean speech transcripts rather than raw local `.mp4` files, stateless REST endpoints eliminate HTML error parsing crashes and IP blocks cleanly. Live production gateway probes executed on `2026-12-20` (`18:15–18:20 SGT`, UTC+8) under EveryInfra's per-page USD billing (standardized `2026-11-30`; see our [USD pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) and [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2)) confirmed `HTTP 200` across `vk/video_search` (`req_fc0f1b19f5d043c3`, `4,054.0 ms`, `10` items, `$0.016000`), `vk/user_posts` (`req_82675eab801d4db9`, `28,703.9 ms`, `20` posts, `$0.005097`), `youtube/search` (`req_ba4100f6efc646d3`, `3,979.8 ms`, `10` items, `$0.000778`), and `youtube/transcript` (`req_6014643d7ed94709`, `3,973.9 ms`, `$0.000556`), with `HTTP 422` pre-billing validation blocking typos in `128.8 ms` at `$0.000000`. Browse full schemas on our [VK API](https://everyinfra.com/en/vk-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) and [YouTube API](https://everyinfra.com/en/youtube-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) pages or read our [YouTube comment pagination audit](https://everyinfra.com/en/blog/youtube-comment-replies-pagination?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2).

```text
# Typical yt-dlp production failures (yt-dlp/yt-dlp #12970, #13831, #11868):
# ERROR: [vk] 2019924_456239369: Failed to parse JSON (caused by JSONDecodeError("Expecting value in '': line 1 column 1 (char 0)"))
# ERROR: Unable to download video subtitles: HTTP Error 429: Too Many Requests
# ERROR: [youtube] videoplayback: HTTP Error 403: Forbidden

import os
import time
import httpx

GATEWAY_URL = "https://api.everyinfra.com/api/v1/social"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}


def call_rest_fallback(client: httpx.Client, platform: str, action: str, params: dict) -> dict:
    t0 = time.perf_counter()
    resp = client.post(
        GATEWAY_URL,
        headers=HEADERS,
        json={"platform": platform, "action": action, "params": params},
    )
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
    if resp.status_code in (401, 422):
        raise ValueError(f"{platform}/{action} pre-billing {resp.status_code} ({elapsed_ms}ms): {resp.text}")
    resp.raise_for_status()
    payload = resp.json()
    return {
        "request_id": payload.get("id"),
        "platform": platform,
        "action": action,
        "elapsed_ms": elapsed_ms,
        "count": payload.get("count"),
        "charged_usd": payload.get("billing", {}).get("charged_usd"),
        "results": payload.get("results"),
    }


if __name__ == "__main__":
    with httpx.Client(timeout=httpx.Timeout(40.0, connect=10.0)) as http:
        vk_videos = call_rest_fallback(http, "vk", "video_search", {"keyword": "python automation"})
        vk_wall = call_rest_fallback(http, "vk", "user_posts", {"username": "durov"})
        yt_hits = call_rest_fallback(http, "youtube", "search", {"keyword": "yt-dlp python tutorial"})
        yt_subs = call_rest_fallback(http, "youtube", "transcript", {"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"})
        print(vk_videos["request_id"], vk_wall["count"], yt_hits["count"], yt_subs["charged_usd"])
```

> **Production Failure Summary (`Verified 2026-12-20 18:17 SGT`)**
>
> - **VK `JSONDecodeError` at `char 0` (`#12970`)**: Damaged VK clips or empty HTML error pages crash `yt-dlp`'s JSON decoder mid-playlist; [`vk/video_search`](https://everyinfra.com/en/vk-api/video_search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) (`$0.016`) and [`vk/user_posts`](https://everyinfra.com/en/vk-api/user_posts?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) (`$0.005097`) return clean JSON arrays server-side.
> - **YouTube Subtitle `HTTP 429` Throttling (`#13831`)**: Auto-translated captions trigger widespread `429` blocks on shared IPs; [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) returns plain `text` and timestamped `segments` in `3.97s` for `$0.000556`.
> - **Decoupling Metadata From `HTTP 403` `videoplayback` Blocks (`#11868`)**: IP-level `403` rejections hit HTTPS, DASH, HLS, UMP, SABR, and ONESIE streams alike; discovery and RAG pipelines stay clear by calling [`youtube/search`](https://everyinfra.com/en/youtube-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) (`$0.000778`) and `youtube/transcript` directly.
> - **Pre-Billing Schema Guard (`$0.000000`)**: Invalid parameter names fail fast in `128.8 ms` (`HTTP 422 missing_param`) without deducting account balance.

## Root-Cause Breakdown of `yt-dlp` `#12970`, `#13831`, and `#11868`

Inspecting the primary issue threads on [`github.com/yt-dlp/yt-dlp`](https://github.com/yt-dlp/yt-dlp) shows why upgrading to [`yt-dlp 2026.12.12`](https://pypi.org/project/yt-dlp/) (`2026-12-13`) alone cannot shield metadata pipelines from upstream edge rejections. In [`#12970`](https://github.com/yt-dlp/yt-dlp/issues/12970) (`28` comments, tracked through `2026-07-18`), batch VK runs fail with `[vk] Failed to parse JSON (caused by JSONDecodeError("Expecting value in '': line 1 column 1 (char 0)"))`. As Python's standard [`json`](https://docs.python.org/3/library/json.html) error indicates, the extractor attempts to decode an empty body or server-side error page (such as VK's `"The source file was damaged due to a server error"` player response) where valid JSON begins. Without isolation around individual items, one broken video halts channel loops or forces repeated retries over the exact failing URL.

YouTube subtitle scraping exhibits an orthogonal bottleneck tracked in [`#13831`](https://github.com/yt-dlp/yt-dlp/issues/13831) (`109` comments, active on `2026-12-03`). Maintainer guidance from `2026-01-06` ([`issuecomment-3712613129`](https://github.com/yt-dlp/yt-dlp/issues/13831#issuecomment-3712613129)) confirms that auto-translated caption requests (`--write-auto-subs`) hit `HTTP Error 429: Too Many Requests` heavily, while PO-token additions primarily mitigate original/manual tracks. For server-side AI pipelines requesting transcripts across hundreds of videos concurrently, datacenter IP blocks escalate rapidly.

At the download layer, [`#11868`](https://github.com/yt-dlp/yt-dlp/issues/11868) (`88` comments, closed `2026-08-18`) documents maintainer `coletdjnz`'s `2026-01-29` finding ([`issuecomment-2560431566`](https://github.com/yt-dlp/yt-dlp/issues/11868#issuecomment-2560431566)): YouTube rolls out aggressive IP-based `HTTP 403` blocks across `videoplayback` endpoints regardless of transport protocol—affecting HTTPS, DASH, HLS, UMP, SABR, and ONESIE alongside `"sign in to confirm you are not a bot"` ([`#10128`](https://github.com/yt-dlp/yt-dlp/issues/10128)). Using a heavyweight local downloader solely to harvest search rankings, channel posts, or VTT transcripts exposes your workers to full media-stream defenses unnecessarily.

| `yt-dlp` Failure Mode (`2026-12-20`) | Observed Error & Thread Volume | Technical Root Cause | EveryInfra REST Replacement | Live Probe Cost & Status |
| --- | --- | --- | --- | --- |
| [`#12970`](https://github.com/yt-dlp/yt-dlp/issues/12970) VK JSON error | `Failed to parse JSON` (`JSONDecodeError`, `28` comments) | Empty body or damaged player HTML decoded as JSON | [`vk/video_search`](https://everyinfra.com/en/vk-api/video_search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) & [`vk/user_posts`](https://everyinfra.com/en/vk-api/user_posts?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `req_fc0f1b19f5d043c3` (`$0.016`) / `req_82675eab801d4db9` (`$0.005097`) |
| [`#13831`](https://github.com/yt-dlp/yt-dlp/issues/13831) YouTube subtitle `429` | `HTTP Error 429: Too Many Requests` (`109` comments) | Caption requests and auto-translated subs throttled by IP | [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `req_6014643d7ed94709` (`3,973.9 ms` · **`$0.000556`**) |
| [`#11868`](https://github.com/yt-dlp/yt-dlp/issues/11868) YouTube download `403` | `Immediate HTTP Error 403` (`88` comments) | IP blocks on `videoplayback` (HTTPS/DASH/HLS/SABR) | Metadata path: [`youtube/search`](https://everyinfra.com/en/youtube-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `req_ba4100f6efc646d3` (`3,979.8 ms` · **`$0.000778`**) |
| Multi-video comments & discovery | High local CLI process & VTT parsing overhead | Subprocess management lacks unified cursors | [`youtube/comments`](https://everyinfra.com/en/youtube-api/comments?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) + `next_page_token` | `req_ec712e7f937247ba` (`2,179.6 ms` · **`$0.000556`**) |
| Malformed batch parameters | Silent loop waste or CLI exits after upstream hit | Bad flags consume local IP budget first | Pre-billing `HTTP 422` guard | `req_ef949492ab7440db` (`128.8 ms` · **`$0.000000`**) |

![Production gateway screenshot captured 2026-12-20 18:15-18:20 SGT displaying live EveryInfra REST responses replacing yt-dlp failure paths: vk/video_search (req_fc0f1b19f5d043c3, 4,054.0 ms, 10 items, $0.016), vk/user_posts (req_82675eab801d4db9, 28,703.9 ms, 20 posts, $0.005097), youtube/search (req_ba4100f6efc646d3, 3,979.8 ms, 10 items, $0.000778), youtube/transcript (req_6014643d7ed94709, 3,973.9 ms, $0.000556), and HTTP 422 validation (req_ef949492ab7440db, 128.8 ms, $0.000000).](https://everyinfra.com/articles/yt-dlp-vk-json-error-youtube-429-fix/img-01-ytdlp-vk-live-receipts.webp)

*Live Dec 20, 2026 18:15-18:20 SGT production receipts proving stable JSON extraction across VK video search, VK wall posts, YouTube search, and YouTube transcripts.* [EveryInfra Dec 20, 2026 live gateway probes](https://everyinfra.com/en/vk-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2)

![Bar chart comparing Dec 20, 2026 18:15-18:20 SGT EveryInfra REST endpoint costs and latencies replacing yt-dlp failures: youtube/transcript ($0.000556, 3,973.9 ms), youtube/comments ($0.000556, 2,179.6 ms), youtube/search ($0.000778, 3,979.8 ms), vk/user_posts ($0.005097, 28,703.9 ms, 20 posts), and vk/video_search ($0.016000, 4,054.0 ms, 10 videos).](https://everyinfra.com/articles/yt-dlp-vk-json-error-youtube-429-fix/fig-01-ytdlp-fallback-cost.en.light.svg)

*Dec 20, 2026 18:15-18:20 SGT per-call USD cost and response latency across VK and YouTube REST endpoints used to bypass yt-dlp JSONDecodeError and HTTP 429 blocks.*

## Live Dec 20 Gateway Benchmarks, Schemas, and Python Fallback Client

Checking EveryInfra's [VK catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=vk), [YouTube catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=youtube), and [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json) confirms every endpoint shares `POST https://api.everyinfra.com/api/v1/social` with deterministic request IDs, `next_page_token` cursors, and exact `billing.charged_usd` accounting. All five live probes recorded on `2026-12-20` (`18:15–18:20 SGT`) returned `HTTP 200` on first attempt:

| Live Probe (`2026-12-20 18:15–18:20 SGT`) | Request Summary | HTTP & Latency | Request ID & Output Highlights | Unit Cost (`/1K`) |
| --- | --- | --- | --- | --- |
| [`vk/video_search`](https://everyinfra.com/en/vk-api/video_search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | Keyword video query | **`HTTP 200`** · `4,054.0 ms` | `req_fc0f1b19f5d043c3` · `10` videos (`title`, `duration_sec`, `view_count`) | **`$0.016000`** (`$16.000/1K`) |
| [`vk/user_posts`](https://everyinfra.com/en/vk-api/user_posts?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `{"username": "durov"}` | **`HTTP 200`** · `28,703.9 ms` | `req_82675eab801d4db9` · `20` wall posts with `media_urls` & counts | **`$0.005097`** (`$5.097/1K`) |
| [`youtube/search`](https://everyinfra.com/en/youtube-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `{"keyword": "yt-dlp python tutorial"}` | **`HTTP 200`** · `3,979.8 ms` | `req_ba4100f6efc646d3` · `10` ranked videos + channel metrics | **`$0.000778`** (`$0.778/1K`) |
| [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `youtube.com/watch?v=dQw4w9WgXcQ` | **`HTTP 200`** · `3,973.9 ms` | `req_6014643d7ed94709` · Clean `text`, `segments` & `available_languages` | **`$0.000556`** (`$0.556/1K`) |
| [`youtube/comments`](https://everyinfra.com/en/youtube-api/comments?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | `youtube.com/watch?v=CgiPy1ZvFT8` | **`HTTP 200`** · `2,179.6 ms` | `req_ec712e7f937247ba` · `3` top comments with timestamps | **`$0.000556`** (`$0.556/1K`) |
| Pre-billing validation test | Wrong required key | **`HTTP 422`** · `128.8 ms` | `req_ef949492ab7440db` · `missing_param` + `catalog_url` hint | **`$0.000000`** (`$0/1K`) |

Latency spreads highlight one essential client safeguard: `youtube/search`, `youtube/transcript`, `youtube/comments`, and `vk/video_search` settle within `2.1–4.1` seconds, whereas `vk/user_posts` took `28,703.9 ms` to extract `20` full VK wall posts with media attachments and engagement counts. Pair [`httpx` `v0.29.0`](https://pypi.org/project/httpx/) (`2026-11-26`) with [`tenacity` `v9.2.1`](https://pypi.org/project/tenacity/) (`2026-10-07`), set `read=40.0` (or `60.0` seconds) when invoking `vk/user_posts`, retry only `429`/`502`/`503` transients under [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), and fail fast on `401`/`422`:

```text
import os
import httpx
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

GATEWAY_URL = "https://api.everyinfra.com/api/v1/social"
HEADERS = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"}


class TransientMediaError(Exception):
    pass


@retry(
    retry=retry_if_exception_type(TransientMediaError),
    wait=wait_exponential(multiplier=1, min=2, max=16),
    stop=stop_after_attempt(3),
)
def post_gateway(client: httpx.Client, platform: str, action: str, params: dict) -> dict:
    resp = client.post(
        GATEWAY_URL,
        headers=HEADERS,
        json={"platform": platform, "action": action, "params": params},
    )
    if resp.status_code in (429, 502, 503):
        raise TransientMediaError(f"Transient HTTP {resp.status_code} on {platform}/{action}")
    if resp.status_code in (401, 422):
        # Schema validation stops invalid parameters before billing ($0.000000)
        raise ValueError(f"Non-retryable {resp.status_code}: {resp.json()}")
    resp.raise_for_status()
    return resp.json()


def run_cross_platform_metadata_pipeline(vk_query: str, yt_query: str, vk_user: str) -> dict:
    spent_usd = 0.0
    with httpx.Client(timeout=httpx.Timeout(40.0, connect=10.0)) as client:
        vk_res = post_gateway(client, "vk", "video_search", {"keyword": vk_query})
        spent_usd += float(vk_res.get("billing", {}).get("charged_usd") or 0.0)

        vk_posts = post_gateway(client, "vk", "user_posts", {"username": vk_user})
        spent_usd += float(vk_posts.get("billing", {}).get("charged_usd") or 0.0)

        yt_search = post_gateway(client, "youtube", "search", {"keyword": yt_query})
        spent_usd += float(yt_search.get("billing", {}).get("charged_usd") or 0.0)

        transcripts = []
        for video in (yt_search.get("results") or [])[:3]:
            tr = post_gateway(client, "youtube", "transcript", {"url": video["url"]})
            spent_usd += float(tr.get("billing", {}).get("charged_usd") or 0.0)
            res = tr.get("results") or {}
            transcripts.append({
                "url": video["url"],
                "title": res.get("title"),
                "chars": len(res.get("text") or ""),
            })

    return {
        "vk_video_hits": len(vk_res.get("results") or []),
        "vk_wall_posts": len(vk_posts.get("results") or []),
        "yt_search_hits": len(yt_search.get("results") or []),
        "yt_transcripts": transcripts,
        "total_usd": round(spent_usd, 6),
    }
```

Replacing `yt-dlp --dump-json` subprocess calls also eliminates custom VTT/SRT subtitle cleanup. `youtube/transcript` delivers pre-cleaned `text`, timestamped `segments`, `original_language`, `available_languages`, and channel engagement counters in one call; `vk/video_search` provides `duration_sec`, `cover_image_url`, `owner_id`, and `repost_count`; and `vk/user_posts` emits `media_urls`, `like_count`, `comment_count`, `repost_count`, and `view_count` under uniform keys.

Moreover, `youtube/search` and `youtube/comments` surface explicit signal flags that `yt-dlp` callers normally extract manually across nested JSON keys. Search rows expose `view_count_estimated`, `like_count_estimated`, `comment_count_estimated`, `is_comments_disabled`, `is_members_only`, `is_paid_partnership`, and `description_links`, enabling downstream ingestion workers to distinguish exact counters from display approximations and skip members-only or comment-locked videos before queuing deeper crawls. The parameter and schema matrix below aligns each REST endpoint against common `yt-dlp` extraction steps:

| REST Action (`POST /api/v1/social`) | Required & Optional Params | Key Normalized Output Fields | `yt-dlp` Friction Removed |
| --- | --- | --- | --- |
| [`vk/video_search`](https://everyinfra.com/en/vk-api/video_search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | Req: `keyword`; Opt: `page_token` | `id`, `title`, `text`, `media_type`, `duration_sec`, `view_count`, `owner_url` | Prevents `#12970` JSON crashes on malformed VK pages |
| [`vk/user_posts`](https://everyinfra.com/en/vk-api/user_posts?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | Req: `username`; Opt: `page_token` | `id`, `text`, `posted_at`, `media_urls`, `like_count`, `comment_count`, `repost_count` | Removes custom VK wall HTML and media list scraping |
| [`youtube/search`](https://everyinfra.com/en/youtube-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | Req: `keyword`; Opt: `page_token`, `sort` | `id`, `url`, `title`, `view_count_estimated`, `is_members_only`, `description_links` | Replaces blocking `ytsearchN:` CLI subprocess calls |
| [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | Req: `url`; Opt: `extract`, `language`, `preset` | `title`, `text`, `segments`, `language`, `available_languages`, `original_language` | Avoids `#13831` `429` caption blocks & VTT regex cleanup |
| [`youtube/comments`](https://everyinfra.com/en/youtube-api/comments?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) | Req: `url`; Opt: `page_token`, `since`, `sort` | `id`, `text`, `author_name`, `like_count`, `reply_count`, `is_reply`, `reply_to_id` | Eliminates slow `--write-comments` sidecar downloads |

```bash
# 1. Inspect VK and YouTube live catalog schemas and USD prices without an API key ($0)
curl -s "https://api.everyinfra.com/api/v1/social/catalog?platform=vk"
curl -s "https://api.everyinfra.com/api/v1/social/catalog?platform=youtube"

# 2. Fetch YouTube video transcript via REST to avoid yt-dlp 429 subtitle blocks ($0.000556)
curl -s -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"youtube","action":"transcript","params":{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ"}}' 
```

## Monthly Budget Math and Honest Media-Muxing Boundaries

Splitting local media downloads from metadata and transcript collection keeps both reliability and engineering scope sharp:

1. **Keep local `yt-dlp` (`2026.12.12`)** whenever your application literally requires raw `.mp4` or `.webm` media files on disk, `ffmpeg` audio/video stream muxing, offline archival of video binaries, or authenticated downloads using personal session cookies.
1. **Switch discovery, wall feeds, comments, and captions to EveryInfra REST** whenever your workload indexes video catalogs, summarizes spoken transcripts for LLM RAG pipelines, or tracks public creator feeds without touching `videoplayback` binaries.

Consider three monthly workload tiers priced from our `2026-12-20` live rates (`vk/video_search` `$16.000/1K`, `vk/user_posts` `$5.097/1K`, `youtube/search` `$0.778/1K`, `youtube/transcript` `$0.556/1K`, `youtube/comments` `$0.556/1K`). Because EveryInfra charges `$0` monthly platform minimums and balances never expire, bursts and quiet weeks incur zero idle overhead:

| Monthly Workload (`2026-12-20` Rates) | Monthly Request Mix (`30` Days) | Cost Breakdown (USD) | Total Monthly Spend | Primary Operational Savings |
| --- | --- | --- | --- | --- |
| **Small PoC & Regression Tests** | `50` VK search + `50` VK wall + `500` YT search + `1,000` YT transcript | `$0.80 + $0.25 + $0.39 + $0.56` | **`$2.00/mo`** | Zero residential proxy setup or PO-token upkeep |
| **Mid-Size Cross-Platform Monitoring** | `500` `vk/video_search` + `1,000` `vk/user_posts` + `10K` `youtube/search` + `15K` `youtube/transcript` | `$8.00 + $5.10 + $7.78 + $8.34` | **`$29.22/mo`** | Eliminates `#12970` aborts & `#13831` `429` limits |
| **High-Volume AI Caption & Comment Sync** | `50,000` `youtube/search` + `100,000` `youtube/transcript` + `50,000` `youtube/comments` | `$38.90 + $55.60 + $27.80` | **`$122.30/mo`** | Replaces large `yt-dlp` worker fleets & VTT parsers |

## Production Rollout Checklist and Cross-Platform Sources

Review these five checks before routing production jobs off `yt-dlp` subprocesses onto unified REST endpoints:

1. **Separate binary downloads from metadata/captions**: Keep `.mp4`/`.webm` media muxing in dedicated `yt-dlp` workers, and migrate search, VK walls, comments, and transcript extraction to `POST /api/v1/social`.
1. **Use `40–60s` read timeouts for `vk/user_posts`**: Keep timeouts generous on shared HTTP pools so `28.7s` full-wall extractions do not trigger false client retries.
1. **Restrict retries to `429`/`502`/`503`**: Terminate immediately on `HTTP 401` and `422` schema errors (`$0.000000` billed) and inspect the returned `catalog_url` hint.
1. **Preserve query filters across `page_token` calls**: Keep `keyword`, `username`, and `sort` unchanged between page one and subsequent `next_page_token` requests.
1. **Verify live pricing and schemas before release**: Confirm current USD per-page rates on our [pricing page](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2), copy starter requests in [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2), inspect [VK API](https://everyinfra.com/en/vk-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) and [YouTube API](https://everyinfra.com/en/youtube-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) specs, and review [YouTube comment pagination behavior](https://everyinfra.com/en/blog/youtube-comment-replies-pagination?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2).

For observability in production, persist every response `id` (such as `req_fc0f1b19f5d043c3`), HTTP status code, latency in milliseconds, and `billing.charged_usd` into your pipeline telemetry log. Unlike parsing unstructured `stderr` strings from spawned `yt-dlp` CLI jobs, structured REST telemetry reveals daily unit spend per platform and immediately flags any regression that triggers `HTTP 422` validation blocks before balance is touched.

Verification note: Drafted with AI assistance and verified by an engineer. All EveryInfra request IDs, latencies (`2.1–28.7 s`), output counts, and USD charges reflect live production probes on `2026-12-20` (`18:15–18:20 SGT`); `yt-dlp` GitHub issues (`#12970`, `#13831`, `#11868`, `#10128`) and PyPI package dates were verified on `2026-12-20`.

## References

1. GitHub `yt-dlp/yt-dlp`, "Issue `#12970`: `[vk] Failed to parse JSON (caused by JSONDecodeError)` (`28` comments, updated `2026-07-18`)", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/issues/12970](https://github.com/yt-dlp/yt-dlp/issues/12970)
1. GitHub `yt-dlp/yt-dlp`, "Issue `#13831`: `[YouTube] Unable to download video subtitles: HTTP Error 429: Too Many Requests` (`109` comments, updated `2026-12-03`)", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/issues/13831](https://github.com/yt-dlp/yt-dlp/issues/13831)
1. GitHub `yt-dlp/yt-dlp`, "Maintainer Note on `#13831` (Auto-Translated Captions & PO Token `issuecomment-3712613129`, `2026-01-06`)", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/issues/13831#issuecomment-3712613129](https://github.com/yt-dlp/yt-dlp/issues/13831#issuecomment-3712613129)
1. GitHub `yt-dlp/yt-dlp`, "Issue `#11868`: `[Youtube] Immediate HTTP Error 403 on download` (`88` comments, updated `2026-08-18`)", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/issues/11868](https://github.com/yt-dlp/yt-dlp/issues/11868)
1. GitHub `yt-dlp/yt-dlp`, "Maintainer Note on `#11868` (IP-Based `videoplayback` `403` across HTTPS/DASH/HLS/UMP/SABR/ONESIE `issuecomment-2560431566`, `2026-01-29`)", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/issues/11868#issuecomment-2560431566](https://github.com/yt-dlp/yt-dlp/issues/11868#issuecomment-2560431566)
1. GitHub `yt-dlp/yt-dlp`, "Issue `#10128`: `Sign in to confirm you are not a bot`", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/issues/10128](https://github.com/yt-dlp/yt-dlp/issues/10128)
1. GitHub `yt-dlp/yt-dlp`, "Official Repository & Releases", verified `2026-12-20`, [https://github.com/yt-dlp/yt-dlp/releases](https://github.com/yt-dlp/yt-dlp/releases)
1. PyPI, "`yt-dlp 2026.12.12` Package (`2026-12-13`)", verified `2026-12-20`, [https://pypi.org/project/yt-dlp/](https://pypi.org/project/yt-dlp/)
1. PyPI, "`httpx v0.29.0` HTTP Client (`2026-11-26`)", verified `2026-12-20`, [https://pypi.org/project/httpx/](https://pypi.org/project/httpx/)
1. PyPI, "`tenacity v9.2.1` Retry Library (`2026-10-07`)", verified `2026-12-20`, [https://pypi.org/project/tenacity/](https://pypi.org/project/tenacity/)
1. Python Software Foundation, "`json` — JSON Encoder and Decoder (`JSONDecodeError`)", verified `2026-12-20`, [https://docs.python.org/3/library/json.html](https://docs.python.org/3/library/json.html)
1. EveryInfra, "VK Live Capability Catalog (`/api/v1/social/catalog?platform=vk`)", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=vk](https://api.everyinfra.com/api/v1/social/catalog?platform=vk)
1. EveryInfra, "YouTube Live Capability Catalog (`/api/v1/social/catalog?platform=youtube`)", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog?platform=youtube](https://api.everyinfra.com/api/v1/social/catalog?platform=youtube)
1. EveryInfra, "Unified Social API Catalog (`/api/v1/social/catalog`)", verified `2026-12-20`, [https://api.everyinfra.com/api/v1/social/catalog](https://api.everyinfra.com/api/v1/social/catalog)
1. EveryInfra, "OpenAPI 3.1 Specification", verified `2026-12-20`, [https://api.everyinfra.com/openapi.json](https://api.everyinfra.com/openapi.json)
1. IETF RFC 9110 & RFC 9457, "HTTP Semantics & Problem Details for HTTP APIs", [https://www.rfc-editor.org/rfc/rfc9457.html](https://www.rfc-editor.org/rfc/rfc9457.html)

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [yt-dlp VK JSON Error & YouTube 429 Fix (2026)](https://everyinfra.com/en/blog/yt-dlp-vk-json-error-youtube-429-fix). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

Pay-per-call pricing (no monthly lock-in): [everyinfra.com/en/pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2&utm_content=bottom).

### Interactive Browser Utility (MIT, Zero Login)

- **[YouTube / TikTok SRT & WebVTT Batch Cleaner & Converter (Tool #11)](https://everyinfra.github.io/everyinfra-browser-extension/youtube-tiktok-srt-vtt-batch-converter.html?ref=c1-hashnode-d-b2)**: Clean timestamps, strip duplicate rolling captions, export RAG Markdown/JSON, and calculate flat USD video transcript cost in browser (zero signup).
- Explore all **14 zero-login utilities** in the **[EveryInfra Open Browser Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-hashnode-d-b2)**.
