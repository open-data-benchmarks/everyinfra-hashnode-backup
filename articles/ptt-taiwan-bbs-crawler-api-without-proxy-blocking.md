---
title: "PTT API Tutorial: Taiwan BBS Data Without Cloud IP Blocks or Proxies"
slug: ptt-taiwan-bbs-crawler-api-without-proxy-blocking
canonical_url: https://everyinfra.com/en/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking
hashnode_url: https://everyinfra.hashnode.dev/ptt-taiwan-bbs-crawler-api-without-proxy-blocking
synced_at: 2026-12-23T03:10:59+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [PTT API Tutorial: Taiwan BBS Data Without Cloud IP Blocks or Proxies](https://everyinfra.com/en/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **中文完整版:** [everyinfra.com/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking](https://everyinfra.com/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking](https://everyinfra.com/es/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking](https://everyinfra.com/ja/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
> - **Free Zero-Login Utility:** [Social JSON Instant Viewer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html?ref=c1-hashnode-b-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)

> **Verified `2026-12-22 13:41–13:46 SGT` Cloud Gateway & Repository Summary:** [`PyPtt`](https://github.com/PyPtt/PyPtt) requires a registered PTT account and explicitly warns that it only runs in a non-cloud environment because PTT blocks cloud datacenter IPs, while [`jwlin/ptt-web-crawler`](https://github.com/jwlin/ptt-web-crawler) relies on self-managed proxies, manual `over18` cookies, and BeautifulSoup HTML selectors (`div.r-ent`, `div.push`). Against `POST https://api.everyinfra.com/api/v1/social` on `2026-12-22`, [`ptt/hot_boards`](https://everyinfra.com/en/ptt-api/hot_boards?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) returned `128` live boards (`#1 Gossiping` at `4,519` online users) in `1,043.5 ms` (`$0.003`), [`ptt/board_posts`](https://everyinfra.com/en/ptt-api/board_posts?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) returned `20` `Stock` threads in `857.5 ms` (`$0.012792`), [`ptt/search`](https://everyinfra.com/en/ptt-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) matched `20` `Tech_Job` `'AI'` posts in `805.4 ms` (`$0.012792`), [`ptt/post_detail`](https://everyinfra.com/en/ptt-api/post_detail?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) returned full `Stock` post `M.1797904950.A.55B` plus all `304` embedded push, boo, and arrow floor comments in `510.6 ms` (`$0.000639`), and an empty `board_posts` call triggered `HTTP 422 missing_param` in `133.3 ms` (`$0.00`).

Engineering teams monitoring Taiwan retail equities, semiconductor supply-chain rumors, career sentiment, or consumer brand discussions on PTT (`ptt.cc`) hit an infrastructure bottleneck as soon as they move a prototype script from a home workstation onto AWS, GCP, Azure, or an OVH container. **EveryInfra** publishes six synchronous HTTPS endpoints under [`/ptt-api`](https://everyinfra.com/en/ptt-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) inside a unified catalog of `145` platforms, `1,274` data capabilities, and `17` search tools verified via [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) on `2026-12-22`. Rather than maintaining rotating Taiwan residential proxies, Telnet/WebSocket login sessions, or fragile HTML DOM parsers, a single Bearer token and a `$10` non-expiring USD balance return clean JSON directly from cloud compute environments.

Search demand captured through DataForSEO's [Google Ads Search Volume API](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) on `2026-12-22` reflects steady engineering interest despite PTT's regional specialization: in Taiwan, the Traditional Chinese query for `"PTT crawler"` averages **`40` monthly searches** alongside **`30` monthly searches** for `ptt api`, while US searches add another **`10` monthly searches** for `ptt api`. Following EveryInfra's `2026-11-30` shift to clear per-page and per-call USD billing, teams can pair PTT monitoring with cross-community social pipelines such as [`/threads-api`](https://everyinfra.com/en/threads-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and our `2026-12-21` [Threads 25-endpoint scraping guide](https://everyinfra.com/en/blog/threads-scraping-api-25-endpoints?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), check single top-up bonus tiers (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`; API calls bill at list price and balances never expire) on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4), and create a spend-capped key in the [API Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4#quickstart).

![Screenshot of four live OVH production API receipts captured on 2026-12-22 between 13:41 and 13:46 SGT for EveryInfra PTT Taiwan BBS endpoints: card 1 shows ptt/hot_boards HTTP 200 in 1,043.5 ms ($0.003) returning 128 boards led by Gossiping with 4,519 online users; card 2 shows ptt/board_posts on Stock and ptt/search on Tech_Job HTTP 200 in 857.5 ms ($0.012792); card 3 shows ptt/post_detail HTTP 200 in 510.6 ms ($0.000639) returning Stock post M.1797904950.A.55B with 181 likes and all 304 embedded floor comments; card 4 shows missing board HTTP 422 validation guard in 133.3 ms billing $0.](https://everyinfra.com/articles/ptt-taiwan-bbs-crawler-api-without-proxy-blocking/img-01-ptt-taiwan-bbs-receipts.webp)

*Dec 22, 2026 13:41–13:46 SGT live OVH gateway receipt snapshot verifying single-call 304-comment retrieval at $0.000639 and $0 HTTP 422 schema protection.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)

To see how clean cloud ingestion looks before comparing open-source libraries, examine the Python 3 standard-library collector below. Built purely on [`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`urllib.error`](https://docs.python.org/3/library/urllib.error.html), [`json`](https://docs.python.org/3/library/json.html), and [`csv`](https://docs.python.org/3/library/csv.html) with [`os`](https://docs.python.org/3/library/os.html), [`time`](https://docs.python.org/3/library/time.html), and [`pathlib`](https://docs.python.org/3/library/pathlib.html), it searches a target board using PTT operators, paginates with `next_page_token` inside the `24`-hour validity window, halts immediately on `HTTP 422` validation errors per [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), backs off only on `429` or `503`, and calls `ptt/post_detail` once per thread to capture both full article body and every floor comment in a single `$0.000639` request.

```text
#!/usr/bin/env python3
"""Cloud-safe PTT Taiwan BBS collector using Python 3 stdlib only."""
import csv
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def call_ptt(action: str, params: dict, max_retries: int = 3) -> dict:
    """Invoke EveryInfra PTT sync endpoint; never retry 4xx schema or auth errors."""
    payload = json.dumps({"platform": "ptt", "action": action, "params": params}).encode("utf-8")
    for attempt in range(max_retries):
        req = urllib.request.Request(
            API_URL,
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "everyinfra-ptt-collector/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            err_raw = exc.read().decode("utf-8", errors="replace")
            if exc.code in (400, 401, 402, 422):
                raise RuntimeError(f"Non-retryable HTTP {exc.code} on ptt/{action}: {err_raw}") from exc
            if attempt == max_retries - 1:
                raise RuntimeError(f"Failed HTTP {exc.code} on ptt/{action}: {err_raw}") from exc
            retry_after = exc.headers.get("Retry-After")
            wait_sec = float(retry_after) if retry_after and retry_after.isdigit() else 2.0 * (2**attempt)
            time.sleep(wait_sec)
    raise RuntimeError("Unexpected retry exit")


def collect_board_pages(action: str, base_params: dict, max_pages: int = 2) -> list[dict]:
    """Fetch board_posts or search pages passing unchanged base_params + 24h page_token."""
    rows: list[dict] = []
    params = dict(base_params)
    for _ in range(max_pages):
        res = call_ptt(action, params)
        batch = res.get("results") or []
        if not batch:
            break
        rows.extend(batch)
        token = res.get("next_page_token")
        if not token:
            break
        params = {**base_params, "page_token": token}
    return rows


def export_board_and_floors(board: str, keyword: str, out_dir: Path, max_details: int = 5) -> None:
    """Search board threads, fetch post_detail (body + all comments in 1 call), export CSVs."""
    out_dir.mkdir(parents=True, exist_ok=True)
    posts = collect_board_pages("search", {"board": board, "keyword": keyword}, max_pages=1)
    posts = [p for p in posts if not p.get("is_pinned") and p.get("url")][:max_details]

    post_rows: list[list[object]] = []
    floor_rows: list[list[object]] = []
    for item in posts:
        detail_resp = call_ptt("post_detail", {"url": item["url"]})
        post = detail_resp.get("results") or {}
        if not post:
            continue
        post_rows.append([
            post.get("id", ""),
            post.get("community_name", board),
            post.get("title_category", ""),
            post.get("title", ""),
            post.get("author_id", ""),
            post.get("author_location", ""),
            post.get("like_count", 0),
            post.get("boo_count", 0),
            post.get("arrow_count", 0),
            post.get("net_push_score", 0),
            post.get("comment_count", 0),
            post.get("posted_at", ""),
            post.get("url", ""),
        ])
        for cm in post.get("comments") or []:
            floor_rows.append([
                post.get("id", ""),
                cm.get("floor_number", ""),
                cm.get("sentiment", ""),
                cm.get("author_id", ""),
                cm.get("text", ""),
                cm.get("posted_at_label", ""),
                cm.get("is_creator", False),
            ])

    with (out_dir / "ptt_posts.csv").open("w", newline="", encoding="utf-8") as pf:
        w = csv.writer(pf)
        w.writerow([
            "id", "board", "title_category", "title", "author_id", "author_location",
            "like_count", "boo_count", "arrow_count", "net_push_score", "comment_count", "posted_at", "url",
        ])
        w.writerows(post_rows)

    with (out_dir / "ptt_floors.csv").open("w", newline="", encoding="utf-8") as ff:
        w = csv.writer(ff)
        w.writerow(["post_id", "floor_number", "sentiment", "author_id", "text", "posted_at_label", "is_creator"])
        w.writerows(floor_rows)
    print(f"Exported {len(post_rows)} posts and {len(floor_rows)} embedded floor comments.")


if __name__ == "__main__":
    export_board_and_floors(board="Tech_Job", keyword="AI", out_dir=Path("./ptt_data"), max_details=5)
```

Notice one subtle reliability detail in the collector above: rather than firing separate `ptt/comments` requests after `ptt/post_detail`, it reads `post.get("comments")` directly from the `post_detail` payload. That design removes extra round-trips, avoids empty-list edge cases on brand-new posts, and fixes your full post-plus-comment cost at `$0.000639` per thread regardless of whether the thread has `5` or `304` floor replies.

## Architecture Comparison Across PyPtt, ptt-web-crawler, and Cloud REST

Evaluating PTT data pipelines strictly by Python package popularity misses the transport and IP-reputation divide separating desktop hobby bots from cloud-deployed analytics jobs. Cross-reading the primary repository documentation for [`PyPtt/PyPtt`](https://github.com/PyPtt/PyPtt), [`PyPtt` on PyPI](https://pypi.org/project/PyPtt/), and [`jwlin/ptt-web-crawler`](https://github.com/jwlin/ptt-web-crawler) against EveryInfra's live [PTT catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=ptt) on `2026-12-22` clarifies why two classic open-source tools fail in cloud servers for completely different reasons.

| Evaluation Dimension (`2026-12-22` Verified) | `PyPtt` ([GitHub](https://github.com/PyPtt/PyPtt) / [PyPI](https://pypi.org/project/PyPtt/)) | `jwlin/ptt-web-crawler` ([GitHub](https://github.com/jwlin/ptt-web-crawler)) | EveryInfra [`/ptt-api`](https://everyinfra.com/en/ptt-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) |
| --- | --- | --- | --- |
| **Transport & Access Model** | Interactive Telnet/WebSocket BBS login (`ptt_id` + `ptt_pw` + optional OTP) | Unauthenticated HTTPS HTML fetch (`requests.get` + `cookies={'over18': '1'}`) | Stateless cloud HTTPS JSON (`POST /api/v1/social`, Bearer token) |
| **Cloud Datacenter IP Compatibility** | **Blocked**: docs specify non-cloud environment because PTT blocks cloud IPs | Unmanaged; AWS/GCP/OVH datacenter egress requires self-hosted proxy pools | **Built-in cloud execution**; zero local residential proxy setup |
| **Account & Concurrency Constraints** | Requires registered PTT account; shared `PyPtt.API` raises thread conflict errors | Single-threaded loop (`time.sleep(0.1)` per page); targets Python `2.7` / `3.4–3.6` | No PTT account needed; concurrent stateless HTTPS requests |
| **HTML & Over-18 Maintenance** | Parses interactive BBS screens (`get_post`, `get_post_list`, AID resolution) | Fragile DOM scraping (`div.r-ent`, `div.article-metaline`, `div.push`, `span.push-tag`) | Gateway-maintained schema + automatic `over18` handling |
| **Search & Write Capabilities** | Rich bot writes (`post`, `comment`, `mail`, `give_money`, `bucket`) + multi-filter read | Index range `-i START END` or `-a ARTICLE_ID` only; no native board search operators | **Read-only JSON** with native `author:`, `recommend:`, `thread:` search |
| **Direct Cost & Failure Guard** | Free LGPL-3.0 library; caller covers local hardware/IP & account risk | Free MIT code; caller pays residential proxy & maintenance engineering | `$0.000639` `post_detail`, `$0.003` boards, `$0.012792` lists; `422` costs **`$0.00`** |

Digging into the primary docs reveals exact operational friction in both open-source baselines. On [`PyPtt`'s README](https://github.com/PyPtt/PyPtt/blob/master/README.md) and [`PyPtt` FAQ](https://pyptt.cc/faq.html), the system requirements explicitly state in Traditional Chinese that a non-cloud environment is required because PTT blocks cloud IPs—specifically noting that Colab, GCP, Azure, and AWS instances fail to connect to PTT due to anti-bot login protection. Furthermore, [`PyPtt`'s login documentation](https://pyptt.cc/api/login_logout.html) and [exceptions reference](https://pyptt.cc/exceptions.html) show that accounts with two-step verification halt at an OTP prompt requiring `submit_otp()`, while [`PyPtt.Service`](https://pyptt.cc/service.html) merely serializes calls sequentially over one logged-in session rather than providing parallel throughput across multiple threads (sharing a single `PyPtt.API` instance across threads throws `MultiThreadOperated`).

![Horizontal bar chart showing Dec 22, 2026 live OVH latency in milliseconds and USD per-call cost across four EveryInfra PTT Taiwan BBS cloud endpoints: ptt/hot_boards at 1,043.5 ms ($0.0030 for 128 live boards), ptt/board_posts at 857.5 ms ($0.0128 for 20 Stock threads), ptt/search at 805.4 ms ($0.0128 for 20 Tech_Job AI threads), and ptt/post_detail at 510.6 ms ($0.000639 returning full post text plus 304 floor comments in one call).](https://everyinfra.com/articles/ptt-taiwan-bbs-crawler-api-without-proxy-blocking/fig-01-ptt-bbs-endpoints-latency.light.svg)

*Live OVH measured latency and unit pricing (bar chart) for cloud HTTPS PTT endpoints with built-in over-18 bypass and zero datacenter IP blocks.*

By contrast, inspecting [`crawler.py`](https://github.com/jwlin/ptt-web-crawler/blob/master/PttWebCrawler/crawler.py) in `jwlin/ptt-web-crawler` exposes a different maintenance profile. Its [README](https://github.com/jwlin/ptt-web-crawler/blob/master/README.md) still lists Python `2.7` and `3.4–3.6` with CLI flags `-b BOARD_NAME -i START_INDEX END_INDEX` or `-a ARTICLE_ID`. Inside `PttWebCrawler.parse()`, the script hardcodes `cookies={'over18': '1'}`, loops sequentially with `time.sleep(0.1)`, strips `div.article-metaline` and `div.push` nodes from `#main-content`, extracts IP strings via regex matching the Traditional Chinese origin line, and slices `span.push-tag`, `span.push-userid`, `span.push-content`, and `span.push-ipdatetime`. Whenever PTT updates web markup, throttles a cloud server subnet, or requires board search filtering like `recommend:50` or `author:`, engineers end up bolting proxy middleware and custom parser patches onto an aging codebase.

## Verified OVH Production Receipts and Six-Endpoint Catalog Routing

Between `13:41` and `13:46` Singapore time (`SGT`) on `2026-12-22`, EveryInfra's live [PTT availability monitor](https://api.everyinfra.com/api/v1/social/availability?platform=ptt) and [dedicated PTT OpenAPI schema](https://api.everyinfra.com/openapi/ptt.json) (`https://api.everyinfra.com/openapi.json` overall) were benchmarked directly from an OVH cloud server against `POST https://api.everyinfra.com/api/v1/social`. Every capability operated synchronously with built-in `over18` handling—meaning restricted boards like `Gossiping` loaded directly from cloud compute without local cookies, residential proxy pools, or PTT login credentials.

| Endpoint / Probe (`2026-12-22 13:41–13:46 SGT`) | Verified Request Params | HTTP Status & Latency | Request ID & Unit Cost | Verified Output & Field Structure |
| --- | --- | --- | --- | --- |
| [`ptt/hot_boards`](https://everyinfra.com/en/ptt-api/hot_boards?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | `{}` (optional `category`, `keyword`) | `HTTP 200` · `1,043.5 ms` | `req_f138bb746d354cdb` · **`$0.003`** | **`128` boards**; `#1 Gossiping` (`online_count=4,519`, `is_hot=true`, General category) |
| [`ptt/board_categories`](https://everyinfra.com/en/ptt-api/board_categories?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | `{}` or `class_id` (optional `limit`) | Catalog verified sync | **`$0.003`** / call | Recursive `node_type` (`group` -> `class_id` folder, `board` -> board `id`) |
| [`ptt/board_posts`](https://everyinfra.com/en/ptt-api/board_posts?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | `{"board": "Stock"}` (+ `page_token`) | `HTTP 200` · `857.5 ms` | `req_9e5dd99a0bf84439` · **`$0.012792`** | **`20` posts**; `title_category`, `push_score`, `is_pinned`, `is_reply`, UTC `posted_at` |
| [`ptt/search`](https://everyinfra.com/en/ptt-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | `{"board": "Tech_Job", "keyword": "AI"}` | `HTTP 200` · `805.4 ms` | `req_cfcdb626c55f4bc6` · **`$0.012792`** | **`20` matched posts**; `M.1797561422.A.E3F` (`2026-12-18`), `author:`, `recommend:`, `thread:` |
| [`ptt/post_detail`](https://everyinfra.com/en/ptt-api/post_detail?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | `url` (`.../M.1797904950.A.55B.html`) | `HTTP 200` · `510.6 ms` | `req_f1d83286bb2c49f4` · **`$0.000639`** | Full body + **`304` embedded floor comments** (`like_count=181`, floor 1 tag push) |
| [`ptt/comments`](https://everyinfra.com/en/ptt-api/comments?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | `url` (+ `sentiment`, `author_id`, `page_token`) | `HTTP 200` · `1,119.0 ms` (`M.1797904950.A.55B`) | `req_fd584b6e8f244d15` · **`$0.000639`** | **`50`** floor items + `next_page_token` cursor (`[]` on zero-reply `M.1797917623.A.3C7`, `req_00f7327f8833481c`) |
| `ptt/board_posts` `422` Guard | `params={}` (missing `board`) | `HTTP 422` · `133.3 ms` | `req_dcf7fac2891345b7` · **`$0.00`** | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) `missing_param`, `fault="request"`, `retryable=false` |

Two architectural findings from the `2026-12-22` receipts save substantial money and debugging time in production. First, **always call [`ptt/post_detail`](https://everyinfra.com/en/ptt-api/post_detail?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`$0.000639`, `510.6 ms`) rather than pairing a separate body scrape with [`ptt/comments`](https://everyinfra.com/en/ptt-api/comments?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)**. On live `Stock` thread [`M.1797904950.A.55B`](https://www.ptt.cc/bbs/Stock/M.1797904950.A.55B.html), a single `ptt/post_detail` invocation returned the complete article prose, `author_location`, `image_urls`, `links`, `like_count: 181`, `boo_count`, `arrow_count`, `net_push_score`, and the full **`304`-item `comments[]` array** sorted by `floor_number` (`1..304`, each carrying `tag`, `sentiment` mapped to `push`/`boo`/`arrow`, `author_id`, `text`, `posted_at_label`, and `is_creator`) for one `$0.000639` charge. By comparison, calling [`ptt/comments`](https://everyinfra.com/en/ptt-api/comments?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) on that same `304`-comment thread (`req_fd584b6e8f244d15`, `1,119.0 ms`, `$0.000639`) paged `50` comments per request with a `next_page_token` cursor (roughly `7` paid calls to walk all `304` floors, or `[]` via `req_00f7327f8833481c` on zero-reply post `M.1797917623.A.3C7`). Reserve `ptt/comments` strictly for massive threads where you want server-side `sentiment` (`push`/`boo`/`arrow`) or `author_id` filtering without fetching post prose.

Second, pay close attention to PTT's native search syntax and fixed page sizes documented in the [PTT catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=ptt). Because PTT offers no global cross-board search engine, `board` (case-insensitive board name such as `Stock`, `Gossiping`, or `Tech_Job`, or a full board URL) is mandatory on both `board_posts` and `search`. Inside `ptt/search`, the `keyword` string (maximum `100` characters) natively accepts PTT board operators: `author:<ptt_id>` to isolate every post by one user, `recommend:<threshold>` (such as `recommend:50`) to filter high-engagement discussions, and `thread:<title>` to pull full reply chains sharing a subject line—up to `100` historical pages deep via `next_page_token`. Both `board_posts` and `search` ignore any `limit` override (`limit_ignored: true`) because PTT's web index serves fixed `~20`-row pages (with page `1` of `board_posts` also including `is_pinned` bottom announcements), and `push_score` normalizes PTT's exploded (`100+` pushes) label to numeric `100` while preserving the original string in `push_score_label`.

## End-to-End Ingestion Workflow, cURL Checks, and SQLite Queries

Before scheduling recurring cron jobs, engineers can audit live schemas without an API key, verify one-call `304`-floor detail extraction via `cURL`, and compute thread-level sentiment ratios in local SQLite. Per [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) and [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), every malformed request returns `HTTP 422` (`missing_param` or invalid URL format) with `retryable: false` and a ready-to-run `example` JSON block at `$0.00`, letting client pipelines isolate permanent syntax bugs from transient `429` or `503` backpressure.

```bash
# 1. Inspect public PTT catalog, OpenAPI schema, and live 24h availability (no auth required)
curl -fsS "https://api.everyinfra.com/api/v1/social/catalog?platform=ptt" | head -c 400
curl -fsS "https://api.everyinfra.com/api/v1/social/availability?platform=ptt" | head -c 400
curl -fsS "https://api.everyinfra.com/openapi/ptt.json" | head -c 400

# 2. Discover 128 busiest boards including over-18 Gossiping ($0.003)
curl -fsS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"ptt","action":"hot_boards","params":{}}'

# 3. Search Stock board using PTT native recommend:50 operator ($0.012792)
curl -fsS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"ptt","action":"search","params":{"board":"Stock","keyword":"recommend:50"}}'

# 4. Fetch full post body + all 304 embedded floor comments in one call ($0.000639)
curl -fsS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"ptt","action":"post_detail","params":{"url":"https://www.ptt.cc/bbs/Stock/M.1797904950.A.55B.html"}}'

# 5. Verify instant HTTP 422 pre-billing validation guard ($0.00)
curl -i -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"ptt","action":"board_posts","params":{}}'
```

Once the collector writes `ptt_posts.csv` and `ptt_floors.csv`, loading them into [`sqlite3`](https://docs.python.org/3/library/sqlite3.html) lets analysts isolate polarized threads—where high `boo_count` debates diverge sharply from raw `comment_count`—and track unique floor commenters or original-poster (`is_creator`) follow-up replies:

```text
-- Summarize Stock/Tech_Job push vs boo sentiment and unique floor participation in SQLite
SELECT
    p.board,
    p.id,
    p.title_category,
    p.like_count,
    p.boo_count,
    p.net_push_score,
    COUNT(f.floor_number) AS captured_floors,
    COUNT(DISTINCT f.author_id) AS unique_commenters,
    SUM(CASE WHEN f.is_creator = 1 THEN 1 ELSE 0 END) AS op_floor_replies
FROM ptt_posts AS p
LEFT JOIN ptt_floors AS f ON f.post_id = p.id
GROUP BY p.id
ORDER BY p.net_push_score DESC, captured_floors DESC;
```

In production pipelines, persist `next_page_token` locally only within the current backfill run because tokens expire after `24` hours, and always pass identical filter fields (`board`, `keyword`) alongside `page_token` on subsequent pages. When discovering lesser-known niche boards outside the top `128` returned by `ptt/hot_boards` (`https://www.ptt.cc/bbs/Gossiping/index.html` ranked `#1`), walk `ptt/board_categories` (`$0.003` per call) recursively wherever `node_type == "group"`, storing the resulting `node_type == "board"` identifiers in a static board registry refreshed weekly.

## Monthly Cost, TCO Math, and Decision Boundaries vs PyPtt Telnet Automation

Cost predictability on PTT workloads depends on separating broad index scans (`$0.012792` per `20`-post page) from deep thread extraction (`$0.000639` per full post plus embedded floor comments). Modeling two realistic engineering schedules highlights how inexpensive deep floor collection remains compared to running residential proxies and self-hosted scraper infrastructure:

| Monthly Workload Profile (`2026-12-22` USD Rates) | Board Scans & Search Calls | `post_detail` Calls (`body + all floors`) | Monthly EveryInfra Bill | Effective Cost / Thread+Floors |
| --- | --- | --- | --- | --- |
| **Daily Signal Tracker** (`10` `board_posts`/day + `50` `post_detail`/day) | `300` calls × `$0.012792` = **`$3.84`** | `1,500` calls × `$0.000639` = **`$0.96`** | **`$4.80 / mo`** (`$10` min lasts `>2` mos) | `$0.000639` per thread |
| **Mid-Scale Equity & Tech Radar** (`50` `search`/day + `300` `post_detail`/day) | `1,500` calls × `$0.012792` = **`$19.19`** | `9,000` calls × `$0.000639` = **`$5.75`** | **`$24.94 / mo`** (`$0/mo` seat fee) | `$0.000639` per thread |
| **High-Volume Archive (`$500–$5,000` Single Top-Up)** | `+$75` bonus (`$500`), `+$200` (`$1K`), `+$750` (`$3K`), `+$1,500` (`$5K`) | Non-expiring bonus credit added at top-up; calls billed at list price | `$100 -> +$10`, `$500 -> +$75`, `$1K -> +$200`, `$3K -> +$750`, `$5K -> +$1,500` | `$0.000639` list / thread |

Clear operational boundaries separate where [`PyPtt`](https://github.com/PyPtt/PyPtt), [`jwlin/ptt-web-crawler`](https://github.com/jwlin/ptt-web-crawler), and EveryInfra [`/ptt-api`](https://everyinfra.com/en/ptt-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) each belong:

- **Keep `PyPtt` on non-cloud residential or on-premises hardware** whenever your application acts on behalf of an authenticated PTT user: submitting new posts (`post`), replying (`reply_post`), pushing or booing comments (`comment`), deleting posts (`del_post`), exchanging private station mail (`mail`/`get_mail`), transferring P-coins (`give_money`), listening to real-time waterballs (`get_waterball`), or executing board-moderator operations (`bucket`, `mark_post`, `set_board_title`). EveryInfra `/ptt-api` is strictly read-only on public PTT web boards and never posts, votes, or logs into personal accounts.
- **Keep `jwlin/ptt-web-crawler` (upgraded to Python 3)** only if you already maintain Taiwan local egress outside cloud datacenters, require zero external API billing for simple sequential `-i START END` dumps, and are willing to patch BeautifulSoup selectors whenever page markup changes.
- **Choose EveryInfra [`/ptt-api`](https://everyinfra.com/en/ptt-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)** when running cloud-hosted quantitative stock sentiment monitors, Taiwan tech recruiting trackers, or multi-platform social intelligence alongside [`/threads-api`](https://everyinfra.com/en/threads-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and our [Threads 25-endpoint guide](https://everyinfra.com/en/blog/threads-scraping-api-25-endpoints?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)—delivering instant `over18` access, `510.6 ms` full post-and-comment retrieval at `$0.000639`, `HTTP 422` validation at `$0.00`, and transparent USD billing under [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) and [API Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4#quickstart).

## FAQ

### Why does PyPtt fail on AWS, GCP, Azure, or Google Colab?

Per the system requirements documented on [`github.com/PyPtt/PyPtt`](https://github.com/PyPtt/PyPtt) and the [`PyPtt` FAQ](https://pyptt.cc/faq.html), PTT blocks interactive logins originating from cloud datacenter IP ranges to deter automated bots. Running `PyPtt` reliably requires non-cloud residential or campus/on-premises IPs plus an active PTT account (`ptt_id`/`ptt_pw` and optional OTP handling), whereas EveryInfra [`/ptt-api`](https://everyinfra.com/en/ptt-api?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) exposes cloud-accessible HTTPS JSON endpoints with zero PTT login or proxy management.

### Should I call `ptt/post_detail` or `ptt/comments` to collect PTT push, boo, and arrow replies?

Use [`ptt/post_detail`](https://everyinfra.com/en/ptt-api/post_detail?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`$0.000639` per call) by default whenever you need both thread content and floor replies. In live OVH verification on `2026-12-22`, `ptt/post_detail` (`req_f1d83286bb2c49f4`, `510.6 ms`) returned `Stock` post `M.1797904950.A.55B` together with all `304` embedded `comments[]` floor records (`like_count: 181`, floor `1` tag push). Calling `ptt/comments` on the same thread (`req_fd584b6e8f244d15`, `1,119.0 ms`, `$0.000639`) returned `50` comments per `next_page_token` cursor page (`results: []` on zero-reply `M.1797917623.A.3C7`), making it useful when filtering long threads server-side by `sentiment` (`push`/`boo`/`arrow`) or `author_id`.

### How do PTT search operators and `over18` boards work on `/ptt-api`?

Both [`ptt/hot_boards`](https://everyinfra.com/en/ptt-api/hot_boards?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`$0.003` for `128` boards, including `#1 Gossiping` at `4,519` online users) and board listing/detail calls handle PTT's `over18` cookie barrier automatically on the server. Because PTT lacks site-wide search, [`ptt/search`](https://everyinfra.com/en/ptt-api/search?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) (`$0.012792` per `20`-row page) requires `board` and accepts PTT operators inside `keyword` (`<= 100` chars) such as `author:<account>`, `recommend:50`, and `thread:<title>`, paginating up to `100` pages via `24`-hour `next_page_token`.

### How are PTT endpoints priced and what happens on invalid parameters?

EveryInfra bills strictly at catalog list rates in USD from a `$10` non-expiring minimum balance (with single top-up bonus tiers of `$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, and `$5,000 -> +$1,500`): `ptt/post_detail` and `ptt/comments` cost `$0.000639`, `ptt/hot_boards` and `ptt/board_categories` cost `$0.003`, and `ptt/board_posts` and `ptt/search` cost `$0.012792` per page. In our `2026-12-22` OVH validation test, omitting `board` triggered `HTTP 422 missing_param` (`req_dcf7fac2891345b7`) in `133.3 ms` with `$0.00` billed before execution.

Verification note: Drafted with AI assistance and verified by engineering staff on `2026-12-22` SGT. EveryInfra catalog totals (`145` platforms, `1,274` capabilities, `17` search tools) and live OVH PTT receipts—`ptt/hot_boards` (`req_f138bb746d354cdb`, `1,043.5 ms`, `128` boards, `$0.003`), `ptt/board_posts` (`req_9e5dd99a0bf84439`, `857.5 ms`, `20` posts, `$0.012792`), `ptt/search` (`req_cfcdb626c55f4bc6`, `805.4 ms`, `20` posts, `$0.012792`), `ptt/post_detail` (`req_f1d83286bb2c49f4`, `510.6 ms`, `M.1797904950.A.55B` with `304` embedded comments, `$0.000639`), and `HTTP 422` validation guard (`req_dcf7fac2891345b7`, `133.3 ms`, `$0.00`)—were captured between `13:41` and `13:46` SGT on `2026-12-22`. `PyPtt`, `jwlin/ptt-web-crawler`, Python 3 standard library docs, RFC 9457/9110, and DataForSEO search-demand figures (`40/mo` TW query, `30/mo` TW `ptt api`, `10/mo` US `ptt api`) were read on `2026-12-22`.

## References

1. EveryInfra, "PTT API Capability Catalog (`hot_boards`, `board_categories`, `board_posts`, `search`, `post_detail`, `comments`)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=ptt
1. EveryInfra, "PTT Live Availability Telemetry", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/availability?platform=ptt
1. EveryInfra, "PTT OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi/ptt.json
1. EveryInfra, "Full Social OpenAPI 3.1 Schema", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. EveryInfra, "Live Platform Stats JSON (`145` platforms, `1,274` capabilities, `17` search tools)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. PyPtt Repository, "`PyPtt/PyPtt`: Pure Python PTT SDK & Cloud IP Restriction Notice", accessed December 22, 2026, https://github.com/PyPtt/PyPtt
1. PyPtt README, "System Requirements & Feature List (`README.md`)", accessed December 22, 2026, https://github.com/PyPtt/PyPtt/blob/master/README.md
1. PyPI Package Registry, "`PyPtt` Distribution Metadata (`Python >= 3.11`, LGPL-3.0)", accessed December 22, 2026, https://pypi.org/project/PyPtt/
1. PyPtt Documentation, "FAQ — Cloud Environment Restrictions (`Colab`, `GCP`, `Azure`, `AWS`)", accessed December 22, 2026, https://pyptt.cc/faq.html
1. PyPtt Documentation, "APIs Index (`get_post`, `post`, `comment`, `mail`, `bucket`)", accessed December 22, 2026, https://pyptt.cc/api/index.html
1. PyPtt Documentation, "`login`, `submit_otp`, `logout` Reference", accessed December 22, 2026, https://pyptt.cc/api/login_logout.html
1. PyPtt Documentation, "`PyPtt.Service` Threading & `call_interval` Guide", accessed December 22, 2026, https://pyptt.cc/service.html
1. PyPtt Documentation, "Exceptions Reference (`MultiThreadOperated`, `LoginError`, `ConnectError`)", accessed December 22, 2026, https://pyptt.cc/exceptions.html
1. `jwlin/ptt-web-crawler`, "PTT Web Crawler Repository", accessed December 22, 2026, https://github.com/jwlin/ptt-web-crawler
1. `jwlin/ptt-web-crawler`, "Source Code (`PttWebCrawler/crawler.py`: `over18` cookie & BeautifulSoup DOM parsing)", accessed December 22, 2026, https://github.com/jwlin/ptt-web-crawler/blob/master/PttWebCrawler/crawler.py
1. `jwlin/ptt-web-crawler`, "CLI Documentation (`README.md`: `-b`, `-i`, `-a` options)", accessed December 22, 2026, https://github.com/jwlin/ptt-web-crawler/blob/master/README.md
1. PTT BBS Stock Board, "Thread `M.1797904950.A.55B` (`304` Floor Comments Live Target)", verified December 22, 2026, https://www.ptt.cc/bbs/Stock/M.1797904950.A.55B.html
1. DataForSEO Docs, "Google Ads Search Volume Live API", verified December 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`urllib.error` — Exception classes raised by `urllib.request`", https://docs.python.org/3/library/urllib.error.html
1. Python 3 Standard Library, "`json` — JSON encoder and decoder", https://docs.python.org/3/library/json.html
1. Python 3 Standard Library, "`csv` — CSV File Reading and Writing", https://docs.python.org/3/library/csv.html
1. Python 3 Standard Library, "`sqlite3` — DB-API 2.0 interface for SQLite databases", https://docs.python.org/3/library/sqlite3.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [中文版](https://everyinfra.com/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [Español](https://everyinfra.com/es/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [日本語](https://everyinfra.com/ja/blog/ptt-taiwan-bbs-crawler-api-without-proxy-blocking?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
- [Free Companion Tool: Social JSON Instant Viewer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html?ref=c1-hashnode-b-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-b-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b4)
