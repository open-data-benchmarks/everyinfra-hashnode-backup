---
title: "2027 AI Citation Technical Checklist: SSR Word Count, Robots.txt & JSON-LD Validation"
slug: 2027-ai-citation-checklist-ssr-robots-jsonld
canonical_url: https://everyinfra.com/en/docs
hashnode_url: https://everyinfra.hashnode.dev/2027-ai-citation-checklist-ssr-robots-jsonld
synced_at: 2026-12-22T04:02:04+08:00
---

Open `GEOAIPilot`'s 36-rule evidence table (`zenodo.25428439`) and you find a blunt surprise: **only 4 technical checks earn `Grade A` empirical evidence**—while **`llms.txt` (`w=3`) and Open Graph meta tags score `Grade D`**. Worse, `ModalCube`'s 200-run benchmark found that **68 out of 142 domain citations (`47.9%`) never mention the vendor's brand name inside the AI answer body**.

**EveryInfra ([everyinfra.com](https://everyinfra.com/en/docs?ref=c1-geo-chk-2027-a)) is strictly pay-as-you-go in USD with `$0/mo` subscription, `138` platforms, and `1,142` live JSON endpoints.**

**Last verified:** December 22, 2026 (`03:59 SGT`) via live HTTP & DOM inspection of `https://everyinfra.com/en` (**`HTTP 200`**, **`59.8 ms` fetch**, **`6,493` no-JS SSR words**, **`4` JSON-LD scripts**, `0` `noindex/noai`) plus live `GET /api/v1/social/catalog?compact=1`. Test your own site right now with **[llms.txt & AI Readiness Checker (Tool #9)](https://everyinfra.github.io/everyinfra-browser-extension/llms-txt-ai-readiness-checker.html?ref=c1-geo-chk-2027-a)** and **[JSON-LD Schema Validator (Tool #12)](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-geo-chk-2027-a)**.

## TL;DR: Ship the 4 Grade-A Signals Before Touching `llms.txt`

- **4 Grade-A checks decide whether AI crawlers can even read you (`GEOAIPilot`)**: ① `robots.txt` allowing major AI bots (`w=6`), ② no `noindex`/`noai` headers or meta directives (`w=4`), ③ **no-JS SSR HTML body `>= 300` words (`w=6`)**, and ④ fast **`HTTP 200` (`< 2s`, `w=3`)**.
- **Separate 3 tracking columns (`ModalCube`, `CC BY 4.0`, `200` runs)**: Stop logging a single "AI citation" metric. Track **Mention** (`brand text`), **Citation** (`footer link`), and **Mention-to-URL Exact Match**—and strip `"AI Mode reply for..."` noise (`8/64` Google AIO scrapes mixed in AI Mode replies, inflating apparent mention rate from `33.9%` to `40.6%`).
- **SSR hygiene is the ticket in, not the differentiator (`iReclam`, `773` firms)**: Branded recall averages `82–84%`, unbranded recommendation drops to **`7.0%`**, and `93%` of `641` companies are never recommended—yet technical site scores between recommended vs non-recommended firms only differ by **`70.7` vs `66.3`**. Structured JSON-LD entities + external consensus close the gap.

**Free Browser Validators (`MIT`, Zero Login):** [Tool #9: `robots.txt` & `llms.txt` Readiness Checker](https://everyinfra.github.io/everyinfra-browser-extension/llms-txt-ai-readiness-checker.html?ref=c1-geo-chk-2027-a) | [Tool #12: JSON-LD Schema Validator](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-geo-chk-2027-a) | [Start Free Console](https://everyinfra.com/app?ref=c1-geo-chk-2027-a)

---

## 1. What Three 2026–2027 Open Benchmarks Actually Measure

| Benchmark / Source | Sample Scope | Key Finding That Changes Engineering Priorities | Practical Takeaway |
|---|---|---|---|
| **`GEOAIPilot` `rules.csv`** (`zenodo.25428439`) | `36` technical signals ranked by empirical evidence | Only **4 signals** reach **Grade A**: AI bots unblocked in `robots.txt`, no `noindex/noai`, **`>= 300` no-JS words**, `HTTP 200` (`llms.txt` & `og:` are **Grade D**) | Fix SSR HTML rendering & crawler access **before** polishing `llms.txt` |
| **`ModalCube` Whitepaper** (`CC BY 4.0`) | `17` industries × `68` prompts × `200` answers | `71.0%` (`142/200`) cite domains, yet **`68/142` (`47.9%`) omit company names**; specs cite standards bodies **`86.3%`** (`42.9%` of links) | Track **3 separate columns** (`Mention`, `Citation`, `Exact-Match`) + isolate AI Mode noise |
| **`iReclam` Study** (`doi:10.5281/zenodo.25460362`) | `773` firms × `112` answers (`641` core companies) | Branded recall `82–84%` vs unbranded pick **`7.0%`**; tech score `70.7` vs `66.3` (`93%` never picked) | Pass SSR checks first, then ship `Organization`/`FAQPage` schema & directory proofs |

---

## 2. Live SSR & Schema Audit Benchmark (`Dec 22, 2026 03:59 SGT`)

Using raw unauthenticated `GET` fetches (zero headless JS execution), `https://everyinfra.com/en` and `https://everyinfra.com/robots.txt` scored cleanly across all 4 Grade-A gates plus structured JSON-LD entities:

| Audit Dimension | Live Measured Value (`03:59 SGT`) | Grade-A / Schema Target | Status |
|---|---|---|---|
| **Origin HTTP & Fetch Speed** | **`HTTP 200` in `59.8 ms`** | `HTTP 200`, `< 2,000 ms` | Pass (`33x` faster than 2s limit) |
| **No-JS Static HTML Word Count** | **`6,493` words** (`h1=1`, `h2=18`) | `>= 300` words without JS | Pass (`21.6x` floor) |
| **Crawler Directives (`robots.txt`)** | `User-Agent: *` `Allow: /` + `Agentmap` | Major AI crawlers unblocked (`ClaudeBot`, `GPTBot`, `OAI-SearchBot`, `PerplexityBot`, `Google-Extended`) | Pass (`0` `noindex`/`noai`) |
| **Embedded JSON-LD Entities** | **`4` `<script type="application/ld+json">`** | `Organization`, `WebSite`, `ItemList`, `FAQPage` | Pass |
| **Markdown Agent Manifest** | `everyinfra.com/llms.txt` (`HTTP 200`) | Coding-agent convenience index (`Grade D` bonus) | Live |

Notice why **`4` JSON-LD blocks** paired with `6,493` plain HTML words matter: even when an LLM only captures snippets or crawls raw HTML without hydrating Next.js/React bundles, pricing semantics (`$0/mo`, USD per `1,000` calls), endpoint schemas (`138` platforms, `1,142` APIs), and `Organization` identity remain directly readable.

---

## 3. Drop-In Python Grade-A SSR + JSON-LD + `robots.txt` CI Gate

Drop this standard-library check into CI so an empty SPA fallback bundle (`< 300` static words) or accidental `Disallow: /` never silently drops AI visibility:

```python
import json
import re
import time
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser


class TextAndSchemaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = False
        self.in_jsonld = False
        self.words: list[str] = []
        self.jsonld_types: list[str] = []
        self._buf: list[str] = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if tag in ("script", "style", "noscript"):
            self.skip = True
            if tag == "script" and attr_map.get("type") == "application/ld+json":
                self.in_jsonld = True
                self._buf = []

    def handle_endtag(self, tag):
        if tag == "script" and self.in_jsonld:
            try:
                data = json.loads("".join(self._buf))
                if isinstance(data, dict) and data.get("@type"):
                    self.jsonld_types.append(str(data["@type"]))
            except json.JSONDecodeError:
                pass
            self.in_jsonld = False
        if tag in ("script", "style", "noscript"):
            self.skip = False

    def handle_data(self, data):
        if self.in_jsonld:
            self._buf.append(data)
        elif not self.skip:
            self.words.extend(data.split())


def audit_geo_grade_a(base_url: str, path: str = "/en") -> dict:
    url = base_url.rstrip("/") + path
    t0 = time.monotonic()
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
        status = r.status
        html_body = r.read().decode("utf-8", "replace")
    elapsed_ms = round((time.monotonic() - t0) * 1000, 1)

    parser = TextAndSchemaParser()
    parser.feed(html_body)

    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(base_url.rstrip("/") + "/robots.txt")
    rp.read()
    bots = ["ClaudeBot", "GPTBot", "OAI-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended"]
    bot_access = {b: rp.can_fetch(b, url) for b in bots}
    noindex = bool(re.search(r"noindex|noai|noimageai", html_body, re.I))

    return {
        "url": url,
        "http_200": status == 200,
        "fetch_ms": elapsed_ms,
        "under_2s": elapsed_ms < 2000,
        "no_js_words": len(parser.words),
        "grade_a_words_ok": len(parser.words) >= 300,
        "noindex_noai": noindex,
        "bots_allowed": bot_access,
        "jsonld_types": parser.jsonld_types,
    }


if __name__ == "__main__":
    print(json.dumps(audit_geo_grade_a("https://everyinfra.com", "/en"), indent=2))
```

---

## 4. Auditing 3-Column Citation Rates Across Live AI Answer Engines

Once your SSR HTML passes all 4 Grade-A checks locally, measure actual multi-engine visibility cleanly across ChatGPT, Perplexity, Gemini, Copilot, and Google AI Overviews using `POST https://api.everyinfra.com/api/v1/social` (`platform="ai_answers"`, `action="answer"`, **`$0.00125 / row`** = **`$1.25 / 1K` USD**):

- Store **3 separate boolean flags per response row**: `brand_mentioned`, `domain_cited`, and `exact_match` (`brand_mentioned and domain_cited and target_slug_in_url`).
- Flag rows containing `"AI Mode reply for"` separately so Google AI Mode leakage does not inflate your baseline tracking.
- Always pass an **`Idempotency-Key`** header when polling async jobs so 5-minute UTC retry boundaries never double-charge.

Verify your `robots.txt`, `/llms.txt`, and JSON-LD markup interactively before deploying:
- **[Tool #9: `llms.txt` & AI Bot Readiness Checker](https://everyinfra.github.io/everyinfra-browser-extension/llms-txt-ai-readiness-checker.html?ref=c1-geo-chk-2027-a)**
- **[Tool #12: JSON-LD Schema Validator (`SoftwareApplication`, `FAQPage`, `Product`, `TechArticle`, `Organization`, `HowTo`)](https://everyinfra.github.io/everyinfra-browser-extension/serp-schema-jsonld-validator.html?ref=c1-geo-chk-2027-a)**

**[Open Free PAYG Console ($0/mo Base)](https://everyinfra.com/app?ref=c1-geo-chk-2027-a)** · **[Explore Docs & `/api/v1/search` (`read`: `$0.694/1K`)](https://everyinfra.com/en/docs?ref=c1-geo-chk-2027-a)**
