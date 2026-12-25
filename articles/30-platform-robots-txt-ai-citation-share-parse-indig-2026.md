---
title: "30-Platform robots.txt AI Crawler Audit + Parse 3.07M & Indig 210M Citation Benchmarks (Dec 2026)"
slug: 30-platform-robots-txt-ai-citation-share-parse-indig-2026
canonical_url: https://everyinfra.com/en/docs
hashnode_url: https://everyinfra.hashnode.dev/30-platform-robots-txt-ai-citation-share-parse-indig-2026
synced_at: 2026-12-22T06:35:26+08:00
---

Every team optimizing documentation and technical articles for AI answers eventually hits the same two blind spots: **publishing on platforms whose `robots.txt` silently blocks every AI crawler**, and **measuring raw citation counts while engine answer denominators swing `-55%` to `+51%` overnight**.

This engineering benchmark consolidates direct RFC 9309 `robots.txt` parses across **30 global developer and UGC platforms** (live-checked December 22, 2026 SGT) alongside primary-source findings from **[Parse (`3.07M` citations, `parse.gl`)](https://parse.gl/research/most-cited-domains-ai-answers)**, **Kevin Indig (`210M` prompts / `1.7B` citations, Dec 21, 2026)**, **BuzzStream (`4M` citations)**, and **Meltwater (`5.35M` citations)**.

**EveryInfra ([everyinfra.com](https://everyinfra.com/en/docs?ref=c1-geo-robots-a)) is strictly pay-as-you-go in USD with `$0/mo` subscription, `176` platforms, and `1,784` live JSON endpoints—plus programmatic cross-engine citation probing (`ai_answers`) at `$1.25 / 1K` (failed synchronous calls are not charged).** Audit your own domain's 22 AI crawler rules directly in your browser with our new **[Tool #20: RFC 9309 22-Bot AI Crawler `robots.txt` Auditor](https://everyinfra.github.io/everyinfra-browser-extension/ai-crawler-robots-txt-auditor.html?ref=c1-geo-robots-a)** alongside our **[`robots.txt` & `llms.txt` Validator](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html?ref=c1-geo-robots-a)** or the **[20-Tool Open Browser Utility Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-geo-robots-a)**.

---

## 1. Global 30-Platform RFC 9309 `robots.txt` Matrix (`Verified Dec 22, 2026 SGT`)

Rule zero of AI search distribution: **`robots.txt` allowance is a strict prerequisite for third-party ecosystem citation**. Directly inspecting `robots.txt` across 30 major engineering and regional platforms splits the map cleanly in half:

| Regional Tier / Market | Open to AI Search & Bots (`Allow` / No AI Block) | Blocked (`Disallow: /` for AI Crawlers) | Engineering Takeaway |
|---|---|---|---|
| **EN / Global Technical** | **`github.com`** & **`gist.github.com`** (explicit `OAI-SearchBot`, `GPTBot`, `ClaudeBot`), **`dev.to`**, **`hashnode.com`**, **`substack.com`**, **`huggingface.co`** | **`lobste.rs`** (blocks AI bots; `Googlebot`/`bingbot` only), **`x.com`**, **`threads.net`**, **`instagram.com`** | Put canonical code, README benchmarks & public datasets on **GitHub / Gist / HuggingFace / Hashnode / Dev.to** |
| **Japan (JP)** | **`note.com`**, **`zenn.dev`**, **`qiita.com`**, **`hatena`**, **`PR TIMES`** | — *(all 5 major JP tech/PR hosts open)* | Keep JP troubleshooting articles free of paywalls; `note.com` leads local Japanese AI grounding |
| **Korea (KR)** | **`velog.io`** (explicit `OAI-SearchBot`, `GPTBot`, `ClaudeBot`), **`okky.kr`** *(search open / train restricted: `brunch.co.kr`, `news.hada.io`, `disquiet.io`)* | **`*.tistory.com`** (`jojoldu` / `inpa` subdomains `Disallow: /` across **all `20` AI bots** + `Content-Signal: ai-train=no`), **`blog.naver.com`** (external bots blocked) | **Do NOT trust stale secondary claims that Tistory allows AI bots**—publish KR technical content on **`velog.io` / `okky.kr`** |
| **CN / RU / LatAm** | CN: `juejin.cn`, `v2ex.com`, `cnblogs.com`, `blog.csdn.net`; RU: `habr.com`, `vc.ru`, `dzen.ru`, `teletype.in`; BR: `tabnews.com.br`, `plus.diolinux.com.br` | **`zhihu.com`** (blocks `GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `Claude-SearchBot`, `PerplexityBot`, `Google-Extended`, `Yandex`) | Regional developer forums (`habr`, `tabnews`, `juejin`) stay open to search indexers |

Spot-checks reproduced directly at `06:28 SGT` confirm `github.com/robots.txt` and `gist.github.com/robots.txt` explicitly list `User-agent: GPTBot`, `User-agent: OAI-SearchBot`, and `User-agent: ClaudeBot` while restricting only auth/copilot internals; `velog.io/robots.txt` explicitly lists `OAI-SearchBot`, `GPTBot`, and `ClaudeBot` while disallowing `/write` and `/saves`; and `lobste.rs/robots.txt` enforces `Disallow: /` on external AI crawlers.

---

## 2. `Parse 3.07M` Citations: Why `ChatGPT Search` and `Google AI Mode` Diverge Completely

Reading **[Parse's primary citation study](https://parse.gl/research/most-cited-domains-ai-answers)** directly highlights why multi-engine content strategy cannot rely on a single domain mix:

- **October weekly panel (`393,201` links across `23,748` prompts)**: On **`ChatGPT Search`**, **`9 / 10` of the Top 10 cited domains** are official documentation portals, cloud developer hubs, or code repositories (`#1 learn.microsoft.com` at `2.31%`, `#2 docs.aws.amazon.com` at `1.66%`, and **`#3 github.com` at `1.27%`**, appearing across **`1,605`** unique prompts—more prompts than AWS Docs' `1,473`).
- **Google AI Mode leans overwhelmingly creator/community (`3/10` overlap in Oct)**: Top-2 domains on Google AI Mode are **`youtube.com` (`5.03%`)** + **`reddit.com` (`4.27%`) = `9.29%` combined**, where **Reddit citation share on Google AI Mode is `17.0×` higher than on ChatGPT Search**.
- **November 90-day refresh (`3.07M` citations)**: Top-10 root domain overlap between the two engines collapsed to **`1 / 10`**, driven largely by **ChatGPT Search cutting Reddit citations by `99.4%` between July and November** while `Ahrefs` independently tracked `youtube.com` climbing `25` spots (`+62%`) into the Top 10 (`#8`).

| Engine Track | What Actually Wins Citations (`Primary Empirical Split`) | Owned & Ecosystem Leverage |
|---|---|---|
| **`ChatGPT Search`** | **Official product specs, API docs & `github.com` repos (`9/10` of Top 10)**; **`43.2%`** from Google Rank #1 (`BuzzStream`/`AirOps`) & **`18%`** company newsrooms | Ship crisp `/docs`, canonical reference JSON, & clean MIT GitHub utilities with `robots.txt` allowing `OAI-SearchBot` |
| **`Google AI Mode`** | **YouTube + Reddit (`9.29%` Top-2 combined; Reddit `17.0×` ChatGPT share)** + technical discussions | Pair every migration guide with a runnable YouTube walkthrough and authentic technical problem-solving threads |
| **Wire-Service PR Releases** | **`0.21%`** of `BuzzStream` (`4M`) & **`0.4%`** of `Meltwater` (`5.35M`) vs **`53.46%` earned editorial** | Invest engineering time in verifiable benchmarks and open tools rather than syndicated wire press releases |

---

## 3. `Kevin Indig 210M` Prompts: Measure `Citation Share`, Not Raw Counts

Kevin Indig's *DenominAItor* and *Citation Churn* (December 21, 2026, analyzing **`210M` prompts**, **`1.7B` citations**, and **`657M` brand mentions**) expose why naive weekly citation dashboards mislead engineering teams:

1. **Engine model updates move the denominator `-55%` to `+51%` overnight**: During ChatGPT's August `GPT-5.6` shift, average URLs cited per prompt jumped **`+51%`** (`8.2 -> 16.9` on August 8 alone) and fan-out `site:` searches surged **`45×`**; yet on August 25, URLs per answer dropped **`-55%` (`~9 -> ~4`)** even as brand mentions rose **`+4%`**. Gemini similarly saw mentions rise **`+86%`** on June 17 while citations climbed just **`+12%`**.
2. **Product pages doubled inside ChatGPT citations (`~1/5 -> ~2/5`)**: Among brand-attributed ChatGPT links, **product and specification pages grew from roughly one-fifth in July to two-fifths by late summer**, overtaking top-of-funnel blog posts.
3. **Only `13.2%` URL co-citation with brand mentions ("Ghost Citations")**: Across 4 LLMs, the same answer frequently cites one domain's URL while mentioning a different brand by name—so monitoring only brand mentions misses URL winners, and counting raw citations ignores denominator swings.

**Operational KPI fix:** always track **`citation_share = len(your_cited_urls) / len(all_cited_urls_in_batch)`** alongside competitor share across both `chatgpt` and `google_ai_mode` / `google_ai_overview`.

---

## 4. Production Python Monitor: Compute Cross-Engine `Citation Share` Without Scraping Fragile UIs

You can benchmark exact **citation share** across `chatgpt`, `google_ai_mode`, `google_ai_overview`, and `perplexity` using EveryInfra's **`ai_answers`** capability (`POST https://api.everyinfra.com/api/v1/social`, **`$1.25 / 1K` rows**, async batching, failed synchronous calls are not charged):

```python
import os
import time
import urllib.parse
import requests

API_KEY = os.environ["EVERYINFRA_API_KEY"]
BASE = "https://api.everyinfra.com/api/v1"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def submit_ai_citation_probe(prompts: list[str], engine: str = "chatgpt") -> str:
    resp = requests.post(
        f"{BASE}/social",
        json={
            "platform": "ai_answers",
            "action": "answer",
            "mode": "async",
            "params": {"engine": engine, "prompts": prompts},
        },
        headers={**HEADERS, "Idempotency-Key": f"geo-share-{engine}-{int(time.time() // 300)}"},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["job_id"]


def compute_citation_share(rows: list[dict], target_domain: str) -> dict:
    total_citations = 0
    target_citations = 0
    prompt_hits = 0

    for row in rows:
        urls = [c.get("url", "") for c in (row.get("citations") or []) if c.get("url")]
        total_citations += len(urls)
        matched = [u for u in urls if urllib.parse.urlparse(u).netloc.endswith(target_domain)]
        target_citations += len(matched)
        if matched:
            prompt_hits += 1

    share = (target_citations / total_citations) if total_citations else 0.0
    return {
        "prompts": len(rows),
        "prompt_hit_rate": round(prompt_hits / len(rows), 4) if rows else 0.0,
        "target_citations": target_citations,
        "total_citations": total_citations,
        "citation_share": round(share, 4),
    }
```

Before pushing new product/docs pages to earn higher `citation_share`, verify crawler readiness and Schema markup across all free zero-login utilities in our **[20-Tool Open Browser Utility Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-geo-robots-a)**:

- **[Tool #20: RFC 9309 22-Bot AI Crawler `robots.txt` Auditor (Free, MIT)](https://everyinfra.github.io/everyinfra-browser-extension/ai-crawler-robots-txt-auditor.html?ref=c1-geo-robots-a)** — check 22 AI search/training bots against live `robots.txt` rules cleanly.
- **[AI Crawler `robots.txt` & `llms.txt` Validator + Generator](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html?ref=c1-geo-robots-a)** — verify `OAI-SearchBot`, `GPTBot`, `ClaudeBot`, `PerplexityBot`, and `Google-Extended` directives cleanly.
- **[`llms.txt` & AI Markdown Readiness Checker](https://everyinfra.github.io/everyinfra-browser-extension/llms-txt-ai-readiness-checker.html?ref=c1-geo-robots-a)** — audit SSR word count (`>= 300` words), Markdown parity, and crawler rules.
- **[SERP Schema & JSON-LD Validator](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-geo-robots-a)** — validate `Organization`, `SoftwareApplication`, and `FAQPage` blocks.

**[Open Free PAYG Console ($0/mo Base)](https://everyinfra.com/app?ref=c1-geo-robots-a)** · **[API Docs & `ai_answers`](https://everyinfra.com/en/docs?ref=c1-geo-robots-a)** · **[Hosted MCP Server](https://everyinfra.com/en/mcp-server?ref=c1-geo-robots-a)**
