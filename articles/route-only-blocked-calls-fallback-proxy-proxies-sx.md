---
title: "Fallback proxy: route only the blocked calls through a residential exit — Architecture & Cost"
slug: route-only-blocked-calls-fallback-proxy-proxies-sx
canonical_url: https://everyinfra.com/en/blog/route-only-blocked-calls-fallback-proxy-proxies-sx
hashnode_url: https://everyinfra.hashnode.dev/route-only-blocked-calls-fallback-proxy-proxies-sx
synced_at: 2026-12-22T00:14:19+08:00
---

*Run this workflow against live data in seconds via [Amazon API](https://everyinfra.com/en/amazon-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2&utm_content=top).*

> **Key finding:** Try direct, detect the block, retry through a Proxies.sx residential or mobile exit. We tested the Python code on 30 URLs and fixed what it misses.

A fallback proxy cuts residential bandwidth by 95%, dropping 600 GB of monthly traffic to 30 GB when 5% of targets block direct calls. EveryInfra is the data API we use in this guide, we build it, and the fallback proxy method comes from Proxies.sx. Most pages an AI agent fetches answer plain server requests, so routing every call through residential IPs wastes money. On December 16, 2026, we ran the Proxies.sx Python script and probed 30 URLs directly across two exits. We compared those costs against [EveryInfra per-call pricing](https://everyinfra.com/app?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication) without running live traffic through a Proxies.sx account.

1. Run the original Python script with a proxy stub to verify direct routing, 403 detection, and host caching.
1. Probe 30 URLs across two exits and two header sets for 360 direct requests across three rounds.
1. Audit Proxies.sx gateway docs against the original draft and record ten technical, limit, and pricing updates.
1. Build a six-rule detector upgrade that cuts missed blocks on 232 holdout requests from 40 to 3.
1. Call six EveryInfra search capabilities live on December 16, 2026 for $0.008348 total plus one 422 test.

> **Key points**
>
> - Routing only the blocked 5% of 100,000 daily requests cuts monthly proxy traffic from 600 GB to 30 GB.
> - In 348 scored direct probes across 30 URLs, the original `looks_blocked()` missed 61 blocks and raised 3 false alarms on Wikipedia.
> - Our six-rule `looks_blocked_v2()` cut holdout misses from 40 to 3 and false alarms from 2 to 0 on 232 unseen requests.
> - Eleven of 18 protected sites blocked both datacenter and home exits on every try, showing IP swaps alone fail.
> - Six live EveryInfra calls on December 16, 2026 returned parsed JSON from blocked targets for $0.000556 to $0.002236 per call.

![Illustration of cardboard boxes on a conveyor belt with green checkmarks, while one open box in the center holds a padlocked iron gate under a magnifying glass.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/img-200-but-blocked.webp)

*Status 200 does not guarantee usable data: Walmart Robot or human pages, Google JavaScript redirects, and Booking.com 202 challenges slip past status-only checks.*

## How does a fallback proxy route blocked requests?

A fallback proxy sends every request directly from your server first and routes only blocked targets through a residential or mobile exit. Most URLs an AI agent fetches never need a proxy at all. Documentation pages, public JSON APIs, and small sites answer plain cloud server requests without complaint. Trouble starts with a small set of guarded targets: marketplaces, travel sites, search pages, and domains behind bot managers. Those servers answer a datacenter IP with HTTP 403, HTTP 429, or a challenge page.

The usual fix pushes every request through a residential proxy pool. That setup gets traffic off your cloud IP range, yet you pay per GB for open pages that worked directly. A fallback proxy solves that waste in four clear steps. First, fetch the URL directly from your server. Second, check the response for HTTP 403, 429, or 503, or for challenge markers in the body. Third, if the target blocks you, retry the same URL once through a proxy in the expected country.

Fourth, store the blocked hostname in memory so later calls to that host go straight to the proxy. Because a metered pool bills only bytes crossing its gateway, you pay solely for the retry and cached hosts. Open targets remain on cheap server bandwidth. Host caching also saves latency when an agent crawls fifty pages on one guarded marketplace. The script pays the failed direct round-trip only on the first URL.

Picking the right routing model depends on the share of open sites versus guarded platforms in your workload. Teams often jump from direct requests to an all-proxy setup after their first 403 spike. They rarely measure what fraction of their traffic actually hits bot managers. Logging the `route` outcome for one day reveals whether your blocked slice is 2%, 5%, or 60%. That ratio decides whether a fallback proxy saves thousands of dollars or whether structured data APIs fit better.

| Fetching strategy | Open targets route | Protected targets route | Billing unit | Main operational risk |
| --- | --- | --- | --- | --- |
| Direct only | Datacenter server | Datacenter server | Server bandwidth | Immediate 403, 429, and silent 200 blocks |
| All-proxy | Metered residential pool | Metered residential pool | Per GB (every request) | Paying residential rates for open pages |
| Fallback proxy | Datacenter server | Residential or mobile pool | Per GB (blocked slice only) | Silent challenge pages fooling weak detectors |
| Hybrid (Direct + API + Proxy) | Datacenter server | Data API for covered platforms, proxy for long tail | Per call + long-tail GB | Maintaining two client paths and a routing table |

The fallback pattern works well when an AI agent explores unpredictable URLs across the open web. One research task might read a Python manual, open an RFC spec, check a blog, and search a retail site. You cannot list every open blog in advance, yet runtime routing separates open hosts from guarded hosts automatically. Once you log one day of traffic, you hold exact numbers for which domains trigger fallbacks.

## How do you configure the Proxies.sx gateway and country exits?

You configure the Proxies.sx fallback route by encoding pool, country, session, and rotation tokens inside the proxy username on `gw.proxies.sx`. One credential covers HTTP on port 7000 and SOCKS5 on port 7001. Both pages—[Proxies.sx residential proxies](https://www.proxies.sx/residential-proxies) and [mobile proxies](https://proxies.sx/mobile-proxies)—document this single-gateway setup. Instead of managing static IP lists, your scraper switches routing behavior by formatting one username string.

```text
psx_<account_id>-peer-<country>[-sid-<session_name>][-rot-sticky]
```

Each token between hyphens instructs the gateway how to select an exit device. The `peer` token selects the residential and mobile device pool. Two-letter country codes like `us`, `de`, or `gb` pick the exit country, while `any` lets the gateway choose. The `-sid-<name>` token names a session using up to 64 characters of `a-z`, `0-9`, and `_`. Omit hyphens inside the session name because the gateway splits tokens on `-`. Adding `-rot-sticky` pins one device across connections, whereas omitting `-sid-` starts a fresh session on every request.

The password must be the proxy password from your Proxies.sx dashboard, not your account login password. Accounts without a dashboard proxy password receive HTTP 407 on every call. On December 16, 2026 at 20:23 SGT, we audited the original draft against two official documents. We checked the [Proxies.sx Pool Gateway Access contract](https://agents.proxies.sx/pool/skill.md) and the [Proxies.sx rotation cookbook](https://agents.proxies.sx/pool/rotation-cookbook.md). That audit uncovered key technical details that prevent silent routing errors.

First, `peer` is a mixed residential and mobile pool, not a residential-only guarantee. If your target requires residential IPs only, append `-iptype-residential` to the username. Second, omitting `-rot-` while keeping `-sid-` does not disable rotation. The contract states that `-sid-` without `-rot-` defaults to `auto10`, which can switch endpoints after 10 minutes. Any pinned session also ends after one hour of idle time unless you pass `-ttl-`.

Third, the username parser never rejects a misspelled optional token by default. Instead, it skips bad tokens silently and logs them in the `X-Psx-Corrections` response header. A typo can quietly route traffic into a different country or price tier without raising an exception. Append `-parse-strict` so the gateway rejects invalid tokens immediately during testing. Fourth, check country aliases carefully: `germany` aliases to `de`, while `ge` routes to Georgia. On the dedicated `mbl` pool, only six countries exist: `us`, `gb`, `fr`, `nl`, `pl`, and `ge`.

| Token or rule | Original draft | Official Proxies.sx docs (December 16, 2026) | Impact on your scraper |
| --- | --- | --- | --- |
| Pool `peer` | Residential and mobile pool | Mixed pool; add `-iptype-residential` for residential only | Stops mobile exits when residential IPs are required |
| Omitting `-rot-` | Not specified | Defaults to `auto10` (10 min); 1-hour idle timeout without `-ttl-` | Prevents unexpected mid-task endpoint switches |
| Sticky behavior | Pins device, not IP | Pins modem hardware; mobile carriers can rotate IPs in minutes | Use `peer-<cc>` + `-rot-sticky`, Reserved IP (`-pin-lease-`), or Private modem |
| Bad optional tokens | Not mentioned | Skipped silently and logged in `X-Psx-Corrections` | Add `-parse-strict` to fail fast on typos |
| Country code `ge` | Not mentioned | `germany` aliases to `de`; `ge` is Georgia; `mbl` has 6 countries | Avoids sending German traffic to Georgia |
| Concurrent connections | 500 per account | 2,000 per account default; max 32 parallel per sticky `sid` | Higher account ceiling, strict per-session cap |
| Session cap | 1,000 default | Cookbook lists 5,000 default; verify your account setting | Check your dashboard limit before scaling |

We queried the public [Proxies.sx pool stock endpoint](https://api.proxies.sx/v1/gateway/pool/stock) at 20:22 SGT (12:22:45 UTC) on December 16, 2026. The public pool reported 1,986 routable endpoints total: 1,862 in `peer` and 124 in `mbl`. That matches the contract note of about 2,000 public devices. On the same day at 12:21:01 UTC, the mobile proxies page listed 122 eligible mobile modem routes across 5 countries and 212 devices on sale. Proxies.sx states explicitly that routes do not equal unique public IPs because mobile modems cycle through shared carrier addresses.

| Country code | Peer routes (December 16, 2026 12:22 UTC) | Mobile (`mbl`) routes | Pricing tier on Proxies.sx |
| --- | --- | --- | --- |
| `us` (United States) | 426 | 40 | Premium ($4.00/GB list) |
| `vn` (Vietnam) | 305 | 0 | Standard ($2.40/GB list) |
| `pl` (Poland) | 245 | 31 | Premium ($4.00/GB list) |
| `ca` (Canada) | 191 | 0 | Premium ($4.00/GB list) |
| `ar` (Argentina) | 126 | 0 | Standard ($2.40/GB list) |
| `mx` (Mexico) | 90 | 0 | Standard ($2.40/GB list) |
| `id` (Indonesia) | 67 | 0 | Standard ($2.40/GB list) |
| `nl` (Netherlands) | 45 | 28 | Premium ($4.00/GB list) |
| `es` (Spain) | 39 | 0 | Standard ($2.40/GB list) |
| `cl` (Chile) | 32 | 0 | Standard ($2.40/GB list) |
| `co` (Colombia) | 31 | 0 | Standard ($2.40/GB list) |
| `fr` (France) | 30 | 0 | Premium ($4.00/GB list) |
| `gb` (United Kingdom) | Below top 12 | 22 | Premium ($4.00/GB list) |
| `ge` (Georgia) | Below top 12 | 3 | Premium ($4.00/GB list) |

![Horizontal bar chart showing the top 12 countries by routable endpoints in the Proxies.sx peer pool at 12:22 UTC on December 16, 2026: US 426, Vietnam 305, Poland 245, Canada 191, Argentina 126, Mexico 90, Indonesia 67, Netherlands 45, Spain 39, Chile 32, Colombia 31, and France 30. US, Poland, Canada, Netherlands, and France are $4.00 per GB Premium countries, while the rest are $2.40 per GB. Routes do not equal unique public IPs.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/fig-07-peer-stock-bar.en.light.svg)

Proxies.sx pricing depends on both exit country and top-up volume, so $4.00/GB is only the base rate. On December 16, 2026, the [Proxies.sx pricing by country page](https://www.proxies.sx/pricing) listed two country rates. Premium countries (including the US) cost $4.00 per GB, and all other countries cost $2.40 per GB. Buying 250 GB or more in a single balance order drops the rate to $2.40/GB. The mobile proxies page (dated November 20, 2026, with pricing fetched December 16, 2026 at 12:45:23 UTC) shows five volume tiers from $4.00/GB down to $2.40/GB. Check the Proxies.sx official pricing page for current rates before budgeting.

| Volume tier | Price per GB (USD) | Notes (December 16, 2026) |
| --- | --- | --- |
| 1–24 GB | $4.00 | Base list rate for Premium countries |
| 25–49 GB | $3.60 | Volume tier on mobile proxies page |
| 50–99 GB | $3.20 | Volume tier on mobile proxies page |
| 100–249 GB | $2.80 | Volume tier on mobile proxies page |
| 250+ GB | $2.40 | Bulk balance tier and non-Premium rate |

![Screenshot of the Proxies.sx mobile proxies metered pricing table showing 1 to 24 GB at $4.00 per GB, 25 to 49 GB at $3.60, 50 to 99 GB at $3.20, 100 to 249 GB at $2.80, and 250 GB or more at $2.40, with the first and last tiers highlighted in teal and pricing fetched timestamp 2026-12-16 12:45:23 UTC below the table.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/img-shot-psx-mobile-pricing.webp)

*Proxies.sx public metered pricing table captured on December 16, 2026; check the official pricing page for current rates.* [Screenshot of Proxies.sx mobile proxies page](https://proxies.sx/mobile-proxies)

## What does the 40-line Python fallback script do?

The 40-line script tries each URL directly, checks for block signals, retries blocked calls via `gw.proxies.sx:7000`, and caches blocked hostnames. Below is the exact Proxies.sx code block, left unchanged so you can run it directly and compare it against our v2 detector.

```text
import os
import requests
from urllib.parse import urlsplit

ACCOUNT = os.environ["PSX_ACCOUNT"]          # e.g. psx_12345
PASSWORD = os.environ["PSX_PROXY_PASSWORD"]  # the proxy password from the dashboard
BLOCK_STATUS = {403, 429, 503}
CHALLENGE_MARKERS = ("captcha", "cf-chl", "access denied", "are you a robot")
blocked_hosts = set()

def proxy_for(country, session):
    user = f"{ACCOUNT}-peer-{country}-sid-{session}-rot-sticky"
    url = f"http://{user}:{PASSWORD}@gw.proxies.sx:7000"
    return {"http": url, "https": url}

def looks_blocked(resp):
    if resp.status_code in BLOCK_STATUS:
        return True
    head = resp.text[:4000].lower()
    return any(marker in head for marker in CHALLENGE_MARKERS)

def fetch(url, country="us", session="agent_run_0001", timeout=30):
    host = urlsplit(url).hostname
    if host not in blocked_hosts:
        resp = requests.get(url, timeout=timeout)
        if not looks_blocked(resp):
            return resp, "direct"
        blocked_hosts.add(host)
    resp = requests.get(url, proxies=proxy_for(country, session), timeout=timeout)
    return resp, "proxy"

if __name__ == "__main__":
    for u in ["https://example.com/", "https://httpbin.org/status/403"]:
        r, route = fetch(u)
        print(route, r.status_code, u)
```

The second URL always returns 403 to trigger the fallback path while `example.com` stays direct. On December 16, 2026 at 20:25 SGT, we ran this script locally with a stub replacing the proxy HTTP call. The call to `example.com` returned HTTP 200 and 577 bytes on the `direct` route. The call to `httpbin.org/status/403` returned 403, triggered `looks_blocked()`, and cached `httpbin.org` in `blocked_hosts`. Our stub recorded gateway `gw.proxies.sx:7000` with username `psx_12345-peer-us-sid-agent_run_0001-rot-sticky`, and a second call went straight to the stub.

Five `requests` behaviors matter before you deploy this script into scheduled jobs. First, Python [`urllib.parse.urlsplit()`](https://docs.python.org/3/library/urllib.parse.html) lowercases `.hostname` automatically, keeping mixed-case domains unified in `blocked_hosts`. Second, `requests` 2.34.2 (released May 14, 2026 on [PyPI](https://pypi.org/project/requests/)) sets no timeout by default. Both the [Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) and [Advanced Usage](https://requests.readthedocs.io/en/latest/user/advanced/) docs warn callers to pass an explicit `timeout`. Production jobs should pass a `(connect, read)` tuple like `(5, 25)` so hung sockets abort quickly.

Third, `requests` reads `HTTP_PROXY` and `HTTPS_PROXY` environment variables by default. Use a `requests.Session()` with `session.trust_env = False` so your direct step stays truly direct. Fourth, switching to SOCKS5 on port 7001 ([RFC 1928](https://www.rfc-editor.org/rfc/rfc1928.html)) requires `requests[socks]` and the `socks5h://` scheme so the proxy resolves DNS remotely. For quick shell tests, pass the same proxy URL via `-x` or `--proxy` as shown in the [curl manpage](https://curl.se/docs/manpage.html). Fifth, [`requests/utils.py`](https://github.com/psf/requests/blob/main/src/requests/utils.py) sends `python-requests/<version>` as its default `User-Agent`. In our test, Wikipedia blocked that default on both exits.

## How did we test direct access across 30 URLs?

We probed 30 URLs across two exits and two header profiles over three timed rounds on December 16, 2026, logging 360 direct requests. Our harness imported the unmodified original script to run the direct step and evaluate `looks_blocked()` on every response. We did not run live traffic through Proxies.sx because we hold no Proxies.sx account. Instead, we compared a Hong Kong datacenter server (AS979) against a Singapore home broadband line (AS4817) to measure raw IP and header effects.

Our 30 URLs covered three groups: 11 open developer and reference sites (`example.com`, Python docs, `httpbin.org/get`, Wikipedia, GitHub API, PyPI, MDN, RFC Editor, Hacker News, `gov.uk`, and Requests docs), 1 control URL (`httpbin.org/status/403`), and 18 protected targets. The 18 protected sites spanned ecommerce, travel, search, real estate, and jobs or reviews. They included Amazon, Walmart, eBay, Etsy, Temu, AliExpress, Booking.com, Expedia, Tripadvisor, and Airbnb. The remaining eight were Google, Bing, DuckDuckGo, Zillow, Indeed, G2, Glassdoor, and Yelp. Each exit tested both default `python-requests/2.31.0` headers and browser-like `User-Agent`, `Accept`, and `Accept-Language` headers with a 1-second pause between calls.

Three rounds ran on December 16, 2026 in Singapore time. Round 1 ran at 20:28:55–20:30:17 SGT, Round 2 at 20:50:28–20:51:51 SGT, and Round 3 at 21:12:47–21:14:09 SGT. Each round ran 120 calls, giving 360 total requests and 348 scored requests after excluding the 12 `httpbin.org/status/403` controls. Before Rounds 2 and 3 ran, we froze our ground-truth usability rule. A response counted as usable only when status equaled 200 and the body held real page content. Any challenge shell, `enablejs` gate, anomaly page, `/blocked` URL, or tiny script redirect counted as blocked.

| Target site | DC + default UA | DC + browser UA | Home + default UA | Home + browser UA | Observed block response |
| --- | --- | --- | --- | --- | --- |
| 10 open sites (excl. Wikipedia) | 30/30 | 30/30 | 30/30 | 30/30 | Usable 200 on every attempt |
| Wikipedia | 0/3 | 3/3 | 0/3 | 0/3 | 403 (126 B) on default UA; 429 Wikimedia Error on home + browser |
| `httpbin.org/status/403` (control) | 0/3 | 0/3 | 0/3 | 0/3 | Expected 403 control |
| Amazon search | 0/3 | 3/3 | 0/3 | 0/3 | 503 (2,671 B) default; home + browser hit 503 or 2,243 B AkamaiGHost refresh |
| Walmart search | 0/3 | 0/3 | 0/3 | 3/3 | 200 "Robot or human?" (~3.2 KB, HUMAN); missed by original check |
| eBay | 0/3 | 0/3 | 0/3 | 0/3 | 403 error page (1.7 KB) |
| Etsy | 0/3 | 0/3 | 0/3 | 0/3 | 403 (796 B, DataDome) |
| Temu | 0/3 | 0/3 | 0/3 | 1/3 | 200 ~1.4 KB obfuscated JS (`__cf_bm`); home + browser got 78 KB once |
| AliExpress | 3/3 | 3/3 | 3/3 | 3/3 | Usable 200 on every attempt (~139 KB) |
| Booking.com | 0/3 | 0/3 | 0/3 | 0/3 | 202 ~8.9 KB AWS WAF challenge; missed by original check |
| Expedia | 0/3 | 0/3 | 0/3 | 0/3 | 429 "Bot or Not?" with Akamai `_abck` and `bm_sz` cookies |
| Tripadvisor | 0/3 | 0/3 | 0/3 | 0/3 | 403 (~0.6 KB, DataDome) |
| Airbnb | 3/3 | 3/3 | 3/3 | 0/3 | Home + browser hit 200 "Redirecting to www.airbnb.com.sg" (~0.6 KB) |
| Google search | 0/3 | 0/3 | 0/3 | 0/3 | 200 meta refresh to `/httpservice/retry/enablejs` (0 results) |
| Bing search | 3/3 | 3/3 | 3/3 | 3/3 | Usable 200 on every attempt (~50 KB) |
| DuckDuckGo | 0/3 | 0/3 | 0/3 | 0/3 | 202 anomaly page (~15.1 KB); missed by original check |
| Zillow | 0/3 | 3/3 | 0/3 | 3/3 | 403 denied on default UA; 200 (~117 KB) on browser UA |
| Indeed | 0/3 | 0/3 | 0/3 | 0/3 | 403 "Security Check" or "Blocked" (Cloudflare `cf-mitigated`) |
| G2 | 0/3 | 0/3 | 0/3 | 0/3 | 403 (~1.1 KB, DataDome) |
| Glassdoor | 0/3 | 0/3 | 0/3 | 0/3 | 403 (~2.8 KB, Cloudflare) |
| Yelp | 0/3 | 0/3 | 0/3 | 0/3 | 403 (~0.8 KB, DataDome) |

![Heatmap of 30 URLs across 4 direct combinations (datacenter default headers, datacenter browser headers, home broadband default headers, home broadband browser headers), showing usable responses out of 3 rounds. Ten open sites score 3/3 across all columns while Wikipedia scores 0/3 on default headers and home browser headers. Among 18 protected targets, AliExpress and Bing score 3/3 everywhere, Airbnb scores 3/3 except 0/3 on home browser, Amazon scores 3/3 only on datacenter browser, Walmart scores 3/3 only on home browser, Zillow scores 3/3 on both browser columns, Temu scores 1/3 on home browser, and 11 sites score 0/3 across every column.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/fig-01-direct-access-heat.en.light.svg)

Open targets confirmed why fallback routing saves money: 10 of 11 open sites answered 30/30 on every combination. Only Wikipedia failed, illustrating how headers alone trigger blocks. The [Wikimedia Foundation User-Agent Policy](https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy) states that default values like `python-requests/x` get blocked. On December 15, 2026, [Wikimedia Enterprise](https://enterprise.wikimedia.com/wikimedia-api-rate-limits/) confirmed enforcement starting in August and September 2025. That policy blocks default Python headers and caps unidentified clients at 10 requests per minute. Likewise, the [GitHub REST API docs](https://docs.github.com/en/rest/using-the-rest-api/getting-started-with-the-rest-api) require a `User-Agent` header.

Across the 18 protected targets (54 calls per column), a single residential IP did not beat the datacenter IP overall. Datacenter default headers got 9 usable pages, datacenter browser headers got 15, home default got 9, and home browser got 13 plus 5 redirects. Browser headers matched or beat IP changes on Zillow (0/3 to 3/3 on both exits) and Amazon (0/3 to 3/3 on datacenter). Home broadband outperformed datacenter on Walmart (3/3 vs. 0/3) and once on Temu (1/3), yet failed on Amazon and hit a regional redirect on Airbnb.

Eleven of 18 protected sites returned zero usable pages across all four combinations: eBay, Etsy, Booking.com, Expedia, Tripadvisor, Google, DuckDuckGo, Indeed, G2, Glassdoor, and Yelp. Switching from a Hong Kong datacenter IP to a Singapore residential line unlocked none of those 11 domains. Four test boundaries apply to these findings. We tested one static home IP rather than a rotating residential pool, and we ran three rounds per cell. We also used one search query per site and plain HTTP without a JavaScript browser.

## Why does status 200 miss 61 blocked pages, and how does v2 fix it?

Status-only block detection fails because modern bot defenses return HTTP 200 or HTTP 202 challenge shells instead of 403 errors. Across all 348 scored direct requests, the original `looks_blocked()` caught 118 blocks, missed 61 blocks, and raised 3 false alarms. Every missed block returns useless challenge HTML as `"direct"` success, skips the proxy retry, and never updates `blocked_hosts`.

Six guarded targets exposed specific gaps in the original four-line detector:

- **Walmart** returned HTTP 200 with title `Robot or human?` (~3.2 KB), placing `"captcha"` past character 4,000.
- **Booking.com** returned HTTP 202 with an 8.9 KB AWS WAF challenge script outside `{403, 429, 503}`.
- **DuckDuckGo** returned HTTP 202 with a 15.1 KB anomaly page, slipping past the same status filter.
- **Google search** returned HTTP 200 (`Google Search`, 47.5 KB) with a meta refresh to `/httpservice/retry/enablejs`.
- **Temu** returned HTTP 200 with a 1.4 KB untitled obfuscated script shell carrying Cloudflare's `__cf_bm` cookie.
- **Airbnb** returned HTTP 200 on the home line with a 0.6 KB redirect to `www.airbnb.com.sg`.

The raw `"captcha"` substring check also caused false alarms on open sites. On Wikipedia (datacenter with browser headers, HTTP 200, 48 KB), MediaWiki embeds `wgConfirmEditCaptchaNeeded...` inside the first 4,000 characters. Scanning raw HTML for `"captcha"` flagged normal Wikipedia articles as blocked three times, which would route open encyclopedia traffic through paid residential proxies.

We designed `looks_blocked_v2()` using only Round 1 logs and vendor documentation, then validated it on unseen Rounds 2 and 3 (232 holdout requests). [AWS WAF documentation](https://docs.aws.amazon.com/waf/latest/developerguide/waf-captcha-and-challenge-actions.html) states that Challenge actions return HTTP `202 Request Accepted` ([MDN HTTP 202](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202)) with `x-amzn-waf-action: challenge`, and CAPTCHA returns `405`. [Cloudflare's challenge response guide](https://developers.cloudflare.com/cloudflare-challenges/challenge-types/challenge-pages/detect-response/) (May 5, 2026) documents `cf-mitigated: challenge` as the sole valid mitigation header value. Our v2 check adds those vendor headers, HTML title matching, `/blocked` URLs, Google `enablejs`, and tiny untitled script shells. It drops raw `"captcha"` body scanning completely.

At 21:18 SGT we ran the function below once on the home line against 7 URLs with both header sets. It flagged the Walmart 200 challenge, the Booking.com 202, the Google `enablejs` page, the DuckDuckGo 202, and the Wikipedia 403 and 429. It passed the real 1.37 MB Walmart page, `example.com`, and Bing.

```text
import re
from urllib.parse import urlsplit

BLOCK_STATUS = {202, 403, 405, 429, 503}
BLOCK_TITLE = re.compile(r"robot or human|bot or not|access denied|attention required|just a moment|"
                         r"security check|access to this page has been denied|blocked", re.I)
CHALLENGE_MARKERS = ("/httpservice/retry/enablejs",   # Google: "turn on JavaScript" page
                     "anomaly.js",                    # DuckDuckGo anomaly page
                     "awswafcookiedomainlist")        # AWS WAF challenge script

def looks_blocked_v2(resp):
    if resp.status_code in BLOCK_STATUS:
        return True
    if resp.headers.get("cf-mitigated") == "challenge" or resp.headers.get("x-amzn-waf-action"):
        return True
    if "/blocked" in urlsplit(resp.url).path:
        return True
    body = resp.text.lower()
    m = re.search(r"<title[^>]*>(.*?)</title>", body, re.S)
    title = m.group(1).strip() if m else ""
    if BLOCK_TITLE.search(title) or any(k in body for k in CHALLENGE_MARKERS):
        return True
    # a few KB of obfuscated script and no title: a JS challenge, not a page
    return len(resp.content) < 5000 and not title and "_0x" in body
```

On the unseen 232 holdout requests (Rounds 2 and 3), `looks_blocked_v2()` raised caught blocks from 79 to 116. Missed blocks dropped from 40 to 3, and false alarms dropped from 2 to 0. Across all 348 scored requests, caught blocks rose from 118 to 174. Missed blocks fell from 61 to 5, and false alarms fell from 3 to 0.

| Dataset | Detector version | Blocked and caught | Blocked but missed | False alarms | Passed usable pages |
| --- | --- | --- | --- | --- | --- |
| All 3 rounds (348 requests) | Original `looks_blocked()` | 118 | 61 | 3 | 166 |
| All 3 rounds (348 requests) | Upgraded `looks_blocked_v2()` | 174 | 5 | 0 | 169 |
| Holdout Rounds 2–3 (232 requests) | Original `looks_blocked()` | 79 | 40 | 2 | 111 |
| Holdout Rounds 2–3 (232 requests) | Upgraded `looks_blocked_v2()` | 116 | 3 | 0 | 113 |

![Grouped bar chart on the 232 unseen holdout requests from Rounds 2 and 3: original looks_blocked() caught 79 blocks, missed 40 blocks, and raised 2 false alarms, while the six-rule v2 detector caught 116 blocks, missed 3, and raised 0 false alarms.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/fig-03-detector-check-bar.en.light.svg)

Only five blocks slipped past v2 across all 348 requests (three in the holdout set). Three were Airbnb's 0.6 KB regional redirect (`Redirecting to www.airbnb.com.sg`), and two were Amazon's 2,243-byte AkamaiGHost meta-refresh pages. Neither carried an error status, challenge header, or block title. Production fallback pipelines must add one final rule after v2: validate parsed data. If your search parser extracts zero products or zero listings from a 200 page, treat it as blocked.

## Which bot managers block plain HTTP clients, and how large are blocked pages?

Eleven of our 18 protected targets exposed identifiable bot-management headers or cookies. We classified vendors strictly from live response headers and cookies. DataDome used `x-datadome` and `datadome` cookies, while Cloudflare used `cf-ray`, `cf-mitigated`, and `__cf_bm`. HUMAN used `_px` and PerimeterX shells, Akamai used `_abck` and `bm_sz`, and AWS WAF returned the 202 script. Seven sites (Amazon, eBay, AliExpress, Airbnb, Google, Bing, and DuckDuckGo) showed no single commercial vendor marker.

Modern defenses inspect far more than IP reputation. [DataDome's Protection API](https://docs.datadome.co/reference/validate-request) (December 8, 2026) and [JavaScript Tag docs](https://docs.datadome.co/docs/javascript-tag) (November 13, 2026) pair `X-DataDome` headers with browser telemetry. All four DataDome targets (Etsy, Tripadvisor, G2, and Yelp) returned 403 across every combination. [Cloudflare Challenges](https://developers.cloudflare.com/cloudflare-challenges/) (April 15, 2026) and [Cloudflare HTTP headers](https://developers.cloudflare.com/fundamentals/reference/http-headers/) (December 8, 2026) combine edge cookies with [JA3/JA4 TLS fingerprinting](https://developers.cloudflare.com/bots/additional-configurations/ja3-ja4-fingerprint/) (May 6, 2026). Even Proxies.sx warns on its mobile proxies page that a carrier IP does not remove a TLS fingerprint.

[HUMAN Security challenge docs](https://docs.humansecurity.com/applications/customize-challenge-page) describe the challenge pages behind the "Robot or human?" and "Access to this page has been denied" blocks we saw on Walmart and Zillow. [Akamai Bot Manager docs](https://techdocs.akamai.com/cloud-security/docs/detection-methods) explain the `_abck` sensor telemetry seen on Expedia, while [AWS WAF ChallengeAction](https://docs.aws.amazon.com/waf/latest/APIReference/API_ChallengeAction.html) enforces JavaScript token checks on Booking.com. Proxies.sx's [May 26, 2026 decision tree](https://www.proxies.sx/blog/ai-agent-blocked-decision-tree-2026) reaches the same conclusion. It advises testing one clean mobile IP first. If you remain blocked, you face a TLS/JA4 fingerprint problem or a site access policy problem.

| Bot manager | Sites in 18 targets | Targets observed | Observed markers | Direct usable (all 4 combos) |
| --- | --- | --- | --- | --- |
| DataDome | 4 | Etsy, Tripadvisor, G2, Yelp | `x-datadome`, `datadome` cookie | 0/48 |
| Cloudflare | 3 | Temu, Indeed, Glassdoor | `cf-ray`, `cf-mitigated`, `__cf_bm` | 1/36 (Temu Round 3 home + browser) |
| HUMAN (PerimeterX) | 2 | Walmart, Zillow | `_px` cookies, Robot or human? shell | 9/24 (browser UA required) |
| Akamai | 1 | Expedia | `_abck`, `bm_sz` cookies, 429 page | 0/12 |
| AWS WAF | 1 | Booking.com | HTTP 202 challenge script | 0/12 |
| Unidentified | 7 | Amazon, eBay, AliExpress, Airbnb, Google, Bing, DuckDuckGo | Mixed 503, 403, 202, enablejs, redirects | 36/84 |

![Horizontal bar chart grouping the 18 protected targets by detected bot-management vendor from response headers and cookies: DataDome 4 (Etsy, Tripadvisor, G2, Yelp), Cloudflare 3 (Temu, Indeed, Glassdoor), HUMAN 2 (Walmart, Zillow), Akamai 1 (Expedia), AWS WAF 1 (Booking.com), and unidentified 7.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/fig-04-bot-vendor-bar.en.light.svg)

Payload weight determines your per-GB proxy bill directly, so we logged compressed wire bytes across all 348 scored calls. For the 46 usable responses on protected targets, median transfer size was 135,724 bytes (~136 KB) and maximum size reached 440,241 bytes. Median usable pages spanned almost a ninefold range: Airbnb 433 KB, Walmart 207 KB, Amazon 190 KB, AliExpress 139 KB, Zillow 117 KB, Temu 78 KB, and Bing 50 KB. Meanwhile, the 123 usable open-site responses had a median size of just 6,621 bytes (~6.6 KB).

Blocked responses also consume measurable bandwidth. Across 165 blocked responses on protected sites, median wire size was 2,671 bytes (~2.7 KB) with a peak of 48,480 bytes. Google's `enablejs` page weighed 47.5 KB, Expedia's 429 block weighed 27.6 KB, and DuckDuckGo's anomaly page weighed 15.1 KB. Indeed's block weighed 10.6 KB, and Booking.com's AWS WAF shell weighed 8.9 KB. At the small end, Tripadvisor, Etsy, and Yelp returned 0.6 KB to 0.8 KB blocks.

| Target site | Usable median wire bytes | Blocked median wire bytes | Bandwidth takeaway |
| --- | --- | --- | --- |
| Airbnb | 433,295 B (433 KB) | — (612 B redirect) | More than double the 200 KB estimate |
| Walmart | 206,972 B (207 KB) | 3,173 B (3.2 KB) | Matches the 200 KB estimate |
| Amazon | 189,590 B (190 KB) | 2,671 B (2.7 KB) | Matches the 200 KB estimate |
| AliExpress | 139,398 B (139 KB) | — (all 12 usable) | Passed direct without proxy |
| Zillow | 116,991 B (117 KB) | 5,832 B (5.8 KB) | Browser headers cleared 403 blocks |
| Temu | 78,020 B (78 KB) | 1,387 B (1.4 KB) | Single usable response in Round 3 |
| Bing | 49,899 B (50 KB) | — (all 12 usable) | Lightest usable protected page |
| Google | — (0 usable) | 47,518 B (47.5 KB) | Heavy `enablejs` redirect shell |
| Expedia | — (0 usable) | 27,630 B (27.6 KB) | Heavy Akamai 429 block page |
| DuckDuckGo | — (0 usable) | 15,109 B (15.1 KB) | HTTP 202 anomaly page |
| Indeed | — (0 usable) | 10,623 B (10.6 KB) | Cloudflare block page |
| Booking.com | — (0 usable) | 8,861 B (8.9 KB) | AWS WAF 202 challenge script |
| Glassdoor / eBay / G2 | — (0 usable) | 1,081–2,799 B (1.1–2.8 KB) | Compact 403 block responses |
| Yelp / Etsy / Tripadvisor | — (0 usable) | 572–823 B (0.6–0.8 KB) | Compact DataDome 403 pages |

![Horizontal log-scale bar chart of median wire bytes transferred: usable pages span Airbnb 433 KB, Walmart 207 KB, Amazon 190 KB, AliExpress 139 KB, Zillow 117 KB, Temu 78 KB, and Bing 50 KB, while blocked responses span Google 47.5 KB, Expedia 27.6 KB, DuckDuckGo 15.1 KB, Indeed 10.6 KB, Booking.com 8.9 KB, down to Tripadvisor 0.6 KB.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/fig-05-page-bytes-bar.en.light.svg)

The [Proxies.sx Pool Gateway Access contract](https://agents.proxies.sx/pool/skill.md) makes the billing rule explicit. Once a route opens, every byte in both directions counts toward your bill. That includes blocked responses from the target, cut-off transfers, and every retry. Our byte figures also reflect plain `requests` HTML only, without browser images or JavaScript bundles. A headless browser over residential proxies also downloads images, scripts, and fonts, so its per-page bandwidth is higher.

## How should you choose Proxies.sx session names and sticky routing?

Your session name (`-sid-<name>`) sets how often exit devices change and how target sites link requests into one visitor session. Picking the wrong scope breaks multi-step logins or concentrates too many domains onto one device. Three naming patterns fit most agent workloads cleanly.

First, assign one `sid` per agent run (such as the run ID) for multi-step tasks like login followed by page views. Second, assign one `sid` per target host when scraping many domains in parallel so each site sees a steady visitor. Third, mint a fresh `sid` after a block on the proxy route so the gateway picks a new device.

Many engineers assume sticky sessions hold one public IP for hours, yet the [Proxies.sx contract](https://agents.proxies.sx/pool/skill.md) explains an important nuance. Sticky routing pins the modem hardware, not the IP address. Cellular networks share IPv4 addresses via Carrier-Grade NAT ([RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html)) and reassign public addresses on their own schedule. On the `mbl` and `any` pools, a carrier can rotate a modem's public IP within minutes even with `-rot-sticky`.

If your task demands one stable IP address across hours, the contract lists three supported paths. Target `peer-<cc>` with `-iptype-residential`, `-sid-`, and `-rot-sticky` to pin a fixed residential router. You can also use a Reserved IP (`-pin-lease-`) or rent a Private modem. In every case, verify the IP address visible to your target before assuming it never changed.

Two timeout and concurrency rules from the [Proxies.sx rotation cookbook](https://agents.proxies.sx/pool/rotation-cookbook.md) also shape session design. Passing `-sid-` without `-rot-` uses `auto10`, which can rotate endpoints after 10 minutes. Any pinned session expires after one idle hour unless you add `-ttl-`. In addition, one sticky `sid` on a single modem allows at most 32 parallel connections. Sending 100 concurrent workers through one shared `sid` triggers rate limits even below your account ceiling.

## How do you handle Proxies.sx gateway errors and retry budgets?

Handle gateway refusals by parsing `CODE: message (req: <uuid>)` from HTTPS `CONNECT` errors and matching each code to a fixed action. When Python fetches an HTTPS URL through an HTTP proxy, it establishes a tunnel using the `CONNECT` method in [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). If the gateway rejects the tunnel before reaching the destination, most HTTP clients raise a `ProxyError`. Log the full refusal body so you can separate credential mistakes from temporary pool limits.

On December 16, 2026, we reviewed the [Proxies.sx contract](https://agents.proxies.sx/pool/skill.md) and [rotation cookbook](https://agents.proxies.sx/pool/rotation-cookbook.md). That review corrected two numeric limits from the original draft and added five gateway error codes. First, `E_RATE_LIMITED_CONN` triggers above 2,000 concurrent connections per account by default, not 500. One sticky `sid` on a single modem also enforces a 32-connection parallel cap. Second, `E_SESSION_LIMIT` reflects a cookbook default of 5,000 concurrent sessions rather than 1,000, and the contract advises checking your active account limit.

Five additional gateway codes belong in every production error handler. `E_AUTH_REQUIRED` (HTTP 407, see [MDN HTTP 407](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407)) reports missing proxy credentials. `E_USERNAME_PARSE` (HTTP 400) fires when `-parse-strict` catches a malformed routing token. `E_RATE_LIMITED_AUTH` returns HTTP 429 ([RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html) and [MDN HTTP 429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429)). It locks out an IP for 30 seconds after 10 failed auth attempts in one minute. `E_POOL_BUSY` (503) and `E_GATEWAY_CAPACITY` (503) signal brief gateway congestion where backoff and `Retry-After` headers ([MDN Retry-After](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)) apply.

| Gateway error code | HTTP status | Meaning (official Proxies.sx docs) | Client action |
| --- | --- | --- | --- |
| `E_AUTH_REQUIRED` | 407 | Missing proxy credentials | Stop batch and supply `user:pass` |
| `E_AUTH_INVALID` | 407 | Wrong username or proxy password | Stop batch and fix credentials |
| `E_BALANCE_EXHAUSTED` | 407 | Valid password, empty balance | Stop batch and add balance |
| `E_USERNAME_PARSE` | 400 | Bad routing token under `-parse-strict` | Fix username syntax before retrying |
| `E_RATE_LIMITED_AUTH` | 429 | Over 10 failed auths/min per IP | Pause 30 seconds and fix password |
| `E_RATE_LIMITED_CONN` | 429 | Over 2,000 account connections (or 32 per sticky `sid`) | Lower concurrency or split `sid` |
| `E_SESSION_LIMIT` | 429 | Account session cap reached (cookbook default 5,000) | Reuse `sid` values across calls |
| `E_NO_STOCK_COUNTRY` | 502 | No endpoint for that pool and country | Pause briefly or use `-peer-any` |
| `E_STOCK_DEGRADED` | 502 | Selected endpoint dropped mid-request | Retry once with a fresh `sid` |
| `E_POOL_BUSY` | 503 | Selected pool temporarily busy | Back off briefly or switch country |
| `E_GATEWAY_CAPACITY` | 503 | Gateway temporarily at capacity | Back off with jitter before retrying |
| `E_SSRF_BLOCKED` | 403 | Private, loopback, or cloud-metadata target | Drop URL immediately |

The contract separates gateway refusals from mid-tunnel drops cleanly. Any response with an `E_` code failed before forwarding to the target site. Repeating that request after fixing the cause is safe, and Proxies.sx does not bill refused connections. A connection that drops after opening carries no `E_` code and bills bytes already transferred. If a mid-tunnel drop happens, retry only idempotent requests such as read-only `GET` calls.

Limit retries tightly across every route. Allow one direct try, one proxy try, and at most one more try on a fresh `sid`. Endless retries burn paid bandwidth on repeated block pages. If a target blocks a residential exit too, stop swapping IPs. Inspect your headers, cookies, TLS fingerprint, or request rate instead.

## How much does a fallback proxy cost per month?

Routing only the blocked 5% through a fallback proxy costs $120 per month at $4.00/GB. Sending all 100,000 daily requests through the same residential exits costs $2,400 per month. Using the original draft's baseline of 100,000 daily requests at 200 KB per page equals 20 GB per day, or 600 GB across 30 days.

Sending all 600 GB through Proxies.sx US or Premium exits at $4.00/GB list pricing costs $2,400 per month. Buying at the 250+ GB bulk tier ($2.40/GB) lowers that all-proxy bill to $1,440 per month. With a fallback proxy, 95% of requests stay direct on your own server. Only the blocked 5% (5,000 requests per day, or 150,000 calls per month) crosses the proxy, totaling 1 GB per day or 30 GB per month. At $4.00/GB, 30 GB costs $120 per month. Always verify current tiers on the [Proxies.sx official pricing page](https://www.proxies.sx/pricing).

Real wire bytes shift that proxy estimate depending on which sites fail direct access. In our December 16, 2026 probes, Walmart (207 KB median) and Amazon (190 KB median) matched the 200 KB baseline closely. Airbnb reached 433 KB median, more than doubling proxy transfer to ~65 GB (~$260/month) for 150,000 requests. For a closer look at how HTML payload weight drives bandwidth bills on Amazon, read our [Amazon product page proxy traffic cost breakdown](https://everyinfra.com/en/blog/proxy-traffic-cost-amazon-product-pages?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2). Failed direct attempts run on your server for zero proxy fee. Inside an open proxy tunnel, however, blocked responses and retries bill every byte in both directions.

Next, compare that exact 150,000-call blocked slice against EveryInfra's per-call data API. At our measured rate of $0.001389 per call (`walmart/search`, `booking/search`, `ebay/search`, and `indeed/search` on December 16, 2026), 150,000 calls cost $208.35 per month. If all 150,000 calls target `amazon/search` at $0.002236 per call, monthly spend is $335.40. If all 150,000 calls target `bing/search` at $0.000556 per call, monthly spend is $83.40. On EveryInfra, failed synchronous calls are not charged.

| Monthly option (100,000 req/day, 30 days) | Paid route volume | Unit rate | Monthly cost | Output format |
| --- | --- | --- | --- | --- |
| All traffic via Proxies.sx (list rate) | 600 GB | $4.00/GB | $2,400.00 | Raw HTML |
| All traffic via Proxies.sx (250+ GB tier) | 600 GB | $2.40/GB | $1,440.00 | Raw HTML |
| Fallback proxy: 5% blocked at 200 KB/page | 30 GB | $4.00/GB | $120.00 | Raw HTML |
| Fallback proxy: 5% blocked at 433 KB/page (Airbnb) | ~65 GB | $4.00/GB | ~$260.00 | Raw HTML |
| Blocked 5% via EveryInfra (`booking/search`, `walmart/search`, etc.) | 150,000 calls | $0.001389/call | $208.35 | Parsed JSON fields |
| Blocked 5% via EveryInfra (`amazon/search`) | 150,000 calls | $0.002236/call | $335.40 | Parsed JSON fields |
| Blocked 5% via EveryInfra (`bing/search`) | 150,000 calls | $0.000556/call | $83.40 | Parsed JSON fields |

![Horizontal log-scale bar chart comparing monthly costs for 100,000 requests per day at 200 KB per page over 30 days: all traffic via proxy 600 GB at $4.00 is $2,400, all traffic at the 250 GB tier $2.40 is $1,440, direct first with 5% blocked via proxy 30 GB is $120, and routing the blocked 5% via EveryInfra for 150,000 calls is $208.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/fig-06-monthly-cost-bar.en.light.svg)

The $120 fallback proxy line looks cheaper than $208.35 only when plain Python retrieves 200 KB HTML cleanly on the first residential attempt. Per-call API pricing stays flat regardless of whether HTML weighs 50 KB or 433 KB. It also eliminates headless browser bandwidth, challenge-solving logic, and parser maintenance. Neither estimate includes server compute or engineering hours, so log your actual `route` split for one full day before committing.

## What recent industry shifts affect fallback proxy architectures?

Four shifts between November 16, 2026 and December 15, 2026 are tightening bot defenses and reshaping how agents choose between proxies and structured APIs. First, AI agent traffic has expanded sharply. On December 11, 2026, [HUMAN Security](https://www.humansecurity.com/learn/blog/gartner-market-overview-bot-protection-management/) posted about the Gartner market overview. The post cited 7,851% year-over-year growth in AI agent and agentic browser traffic during 2025. On November 16, 2026, the [Google Cloud GTIG AI Threat Tracker](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) noted that agentic threat activity crossed a significant threshold. Higher automated traffic pushes site operators toward stricter defaults even on residential IPs.

Second, free and default-deny bot filtering now reaches smaller websites. On December 10, 2026, [Spur released Monocle Community](https://www.citybiz.co/article/944351/spur-launches-free-unlimited-ai-bot-detection-monitoring-and-blocking/), providing free unlimited AI bot detection and blocking. On November 24, 2026, [PPC Land reported](https://ppc.land/wall-street-journal-tells-all-bots-to-keep-out-except-more-than-60/) (citing Nieman Lab) a `robots.txt` shift at Dow Jones and Wall Street Journal. Their [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) rules moved to default-deny while allowing over 60 named bots. On December 15, 2026, [Wikimedia Enterprise](https://enterprise.wikimedia.com/wikimedia-api-rate-limits/) detailed its User-Agent enforcement and 10-request-per-minute limit for unidentified traffic.

Third, web infrastructure is adding official agent discovery and cryptographic identity layers. On November 25, 2026, [Cloudflare launched Search for Agents](https://blog.cloudflare.com/search-for-agents/). It adds a one-toggle agent search endpoint that still enforces WAF and AI Crawl Control rules. On December 8, 2026, [Cloudflare announced](https://blog.cloudflare.com/ai-discovery/) that "Share site and page insights" turns on by default on January 15, 2027. Cloudflare noted that over 30% of named crawler requests in November were duplicate fetches.

Meanwhile, the [IETF Web Bot Auth working group](https://datatracker.ietf.org/wg/webbotauth/about/) met at [IETF 127 on November 18, 2026](https://datatracker.ietf.org/meeting/127/session/webbotauth) around [RFC 9421](https://www.rfc-editor.org/rfc/rfc9421.html). The group advanced the November 2, 2026 [Signed-Agent-Metadata draft](https://datatracker.ietf.org/doc/draft-vilgalys-webbotauth-signed-agent-metadata/) and November 21, 2026 [Verification Outcomes draft](https://www.ietf.org/archive/id/draft-suresh-webbotauth-verification-outcome-00.html). We break down these crawler classes in our guide to [AI search, training, and agent traffic](https://everyinfra.com/en/blog/ai-crawlers-search-training-agent-traffic?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2).

Fourth, security disclosures highlight why proxy buyers must audit IP sourcing. On November 18, 2026, [HUMAN Satori disclosed BADBOX 3.0](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/), linking infected TV boxes to 11 residential proxy networks including PXYEDGE (~200,000 claimed nodes). On November 30, 2026, [QiAnXin XLab reported GreedyRat](https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/), tracking over 100,000 daily active hijacked Android TV boxes. One tracked account ran 450,000 nodes (97.9% residential IPs) earning roughly $0.20/GB on bandwidth-sharing apps. Always inspect how any proxy vendor sources peers. Proxies.sx has a separate "Where Our IPs Come From" page that describes its supply as owned modems plus a per-country SDK, linked from its [residential proxies page](https://www.proxies.sx/residential-proxies).

| Date | Source | Development | Impact on fallback proxies |
| --- | --- | --- | --- |
| December 15, 2026 | Wikimedia Enterprise | Published 429 & UA policy (10 req/min unidentified) | Set descriptive User-Agent headers before adding proxies |
| December 11, 2026 | HUMAN Security | 7,851% YoY AI agent traffic growth in 2025 | Stricter WAF rules even on residential IP ranges |
| December 10, 2026 | Spur | Launched free unlimited AI bot blocking (Monocle Community) | Mid-size sites can block scripts at zero vendor cost |
| December 8, 2026 | Cloudflare | AI Discovery default January 15, 2027; >30% duplicate fetches | Cache URLs locally so you never pay twice |
| November 30, 2026 | QiAnXin XLab | GreedyRat botnet: 100,000+ daily hijacked TV boxes, ~$0.20/GB | Audit residential proxy sourcing before buying volume |
| November 25, 2026 | Cloudflare | Search for Agents launched (still gated by WAF rules) | Check for site agent endpoints before HTML scraping |
| November 24, 2026 | Wall Street Journal | `robots.txt` set to default-deny with 60+ whitelisted bots | Inspect `robots.txt` and respect site access rules |
| November 21, 2026 | IETF Web Bot Auth | `draft-suresh-webbotauth-verification-outcome-00` published | Cryptographic identity is replacing spoofable User-Agents |
| November 18, 2026 | IETF 127 & HUMAN | Web Bot Auth session; BADBOX 3.0 tied to 11 proxy networks | Tighter bot verification and higher proxy supply scrutiny |
| November 16, 2026 | Google Cloud GTIG | Agentic threat activity crossed operational threshold | Security teams enforce tougher checks on automated clients |

## When should you use a structured data API instead of a fallback proxy?

When residential IPs still fail JavaScript or TLS checks, move that guarded domain to a structured data API. In our 30-URL benchmark, 11 of 18 protected sites blocked both datacenter and residential home exits completely. Even when a headless browser over residential proxies solves those challenges, bandwidth jumps and HTML parsers break whenever page markup changes.

On December 16, 2026 at 20:23 SGT, the public [EveryInfra capability catalog](https://api.everyinfra.com/api/v1/social/catalog) listed 176 platforms and 1,784 available capabilities. Sixteen capabilities cover hard targets from our benchmark directly. On the same evening, we ran six live calls plus one deliberate parameter-error test against `POST /api/v1/social` across three Singapore time windows (20:25–20:27 SGT, 20:50–20:53 SGT, and 21:12 SGT).

| Time (December 16, 2026 SGT) | Capability | Parameters | HTTP | Elapsed | Items | `charged_usd` |
| --- | --- | --- | --- | --- | --- | --- |
| 20:25:18 SGT | `amazon/search` | `keyword=coffee grinder` | 200 | 67.79 s | 6 | $0.002236 |
| 20:26:30 SGT | `booking/search` | `keyword=Lisbon` | 200 | 83.36 s | 10 | $0.001389 |
| 20:27:54 SGT | `bing/search` | `keyword=coffee grinder` | 200 | 6.13 s | 10 | $0.000556 |
| 20:50:28 SGT | `walmart/search` | `keyword=coffee grinder` | 200 | 109.26 s | 20 | $0.001389 |
| 20:53:08 SGT | `indeed/search` | `keyword=data engineer` | 200 | 98.58 s | 15 | $0.001389 |
| 21:12:48 SGT | `ebay/search` | `keyword=coffee grinder` | 200 | 4.79 s | 20 | $0.001389 |
| 21:12:54 SGT | `amazon/search` | `keyword=coffee grinder`, `country=us` | 422 | 0.92 s | — | $0.000000 |

All six valid calls succeeded for a total spend of $0.008348. Walmart, Booking.com, eBay, and Indeed failed most or all direct HTTP probes on that exact day, yet returned parsed JSON through EveryInfra. At 20:26:30 SGT, `booking/search` for `"Lisbon"` returned 10 properties starting with `toctoctoc lisboa` (rating 9.7, 554 reviews) for $0.001389. Direct Booking.com probes returned only an 8.9 KB HTTP 202 AWS WAF challenge script.

![Screenshot of a live EveryInfra booking/search JSON response for keyword Lisbon returning status 200, count 10, first listing toctoctoc lisboa with rating 9.7 and 554 reviews, and billing charged_usd 0.001389, with count and charged_usd highlighted in teal and account ID and balance masked.](https://everyinfra.com/articles/route-only-blocked-calls-fallback-proxy-proxies-sx/img-shot-everyinfra-booking-response.webp)

*Live booking/search response returning 10 parsed properties for $0.001389 at 20:26 SGT on December 16, 2026, while direct requests hit a 202 challenge page.* [Screenshot of EveryInfra API response, December 16, 2026 20:26 SGT](https://api.everyinfra.com/api/v1/social/catalog)

Two runtime details matter when integrating these calls. First, search latency ranged from 4.79 seconds (`ebay/search`) and 6.13 seconds (`bing/search`) to 109.26 seconds (`walmart/search`), with a median near 76 seconds. Set your HTTP client read timeout to at least 120 seconds for synchronous calls. Second, passing an invalid `country=us` key to `amazon/search` at 21:12:54 SGT returned HTTP 422 in 0.92 seconds. The error body read ``"code": "unknown_param", "message": "`country` is not a parameter of amazon/search Required: keyword. Optional: domain, fast, lang, limit, page_token. See GET /api/v1/social/catalog?platform=amazon"`` with `param` and `catalog_url` fields so AI agents can self-correct.

Run the same `booking/search` call from your terminal by loading your key into an environment variable:

```bash
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"booking","action":"search","params":{"keyword":"Lisbon"}}'
```

The table below maps 16 benchmark sites to their matching EveryInfra capabilities, December 16, 2026 catalog prices, sample `response_fields`, and documentation pages.

| Protected target | Capability | Unit price (USD) | Sample `response_fields` | Documentation page |
| --- | --- | --- | --- | --- |
| Amazon search | `amazon/search` | $0.002236 | `asin`, `title`, `price`, `rating`, `rating_count` | [Amazon Search API](https://everyinfra.com/en/amazon-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Walmart search | `walmart/search` | $0.001389 | `item_id`, `name`, `price`, `was_price`, `rating`, `seller_name` | [Walmart Search API](https://everyinfra.com/en/walmart-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| eBay search | `ebay/search` | $0.001389 | `item_id`, `title`, `price`, `condition`, `shipping`, `seller` | [eBay Search API](https://everyinfra.com/en/ebay-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Etsy search | `etsy/search` | $0.001389 | `listing_id`, `title`, `price`, `rating`, `shop_name` | [Etsy Search API](https://everyinfra.com/en/etsy-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Temu search | `temu/search` | $0.001389 | `product_id`, `title`, `price`, `discount_pct`, `rating` | Catalog endpoint |
| Booking.com | `booking/search` | $0.001389 | `id`, `name`, `type`, `rating`, `review_count`, `address` | [Booking.com Search API](https://everyinfra.com/en/booking-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Expedia | `expedia/search` | $0.001389 | `hotel_id`, `name`, `rating`, `review_count`, `star_rating` | [Expedia Search API](https://everyinfra.com/en/expedia-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Tripadvisor | `tripadvisor/search` | $0.001389 | `id`, `name`, `rating`, `review_count`, `price_level`, `ranking` | [Tripadvisor Search API](https://everyinfra.com/en/tripadvisor-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Airbnb | `airbnb/search` | $0.001389 | `id`, `title`, `property_type`, `price`, `rating` | Catalog endpoint |
| Bing search | `bing/search` | $0.000556 | `rank`, `title`, `url`, `displayed_url`, `text` | [Bing Search API](https://everyinfra.com/en/bing-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Google search | `web/search` | $0.001389 | `title`, `url`, `text`, `rank`, `published_at` | Catalog endpoint |
| Zillow | `zillow/search` | $0.001389 | `zpid`, `status`, `price`, `address`, `city` | [Zillow Search API](https://everyinfra.com/en/zillow-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Indeed | `indeed/search` | $0.001389 | `title`, `company`, `location`, `salary`, `job_type` | [Indeed Search API](https://everyinfra.com/en/indeed-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| G2 | `g2/reviews` | $0.001389 | `aggregate_rating`, `total_reviews`, `title`, `text`, `rating` | [G2 Reviews API](https://everyinfra.com/en/g2-api/reviews?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Glassdoor | `glassdoor/reviews` | $0.001389 | `title`, `pros`, `cons`, `rating`, `job_title` | [Glassdoor Reviews API](https://everyinfra.com/en/glassdoor-api/reviews?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |
| Yelp | `yelp/search` | $0.001389 | `id`, `name`, `rating`, `review_count`, `price_range` | [Yelp Search API](https://everyinfra.com/en/yelp-api/search?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) |

Production pipelines often combine all three lanes inside one router. Open sites stay on direct server calls. Covered high-defense platforms like [Amazon](https://everyinfra.com/en/amazon-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) and [Booking.com](https://everyinfra.com/en/booking-api?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) route to EveryInfra for parsed JSON without bot-manager maintenance. Long-tail websites outside the 121-platform catalog fall back to Proxies.sx residential or mobile exits (see our [Proxies.sx partner page](https://everyinfra.com/en/partners/proxies-sx?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2)). For working multi-route Python pipelines, read our [MangoProxy two-route scraping guide](https://everyinfra.com/en/blog/mangoproxy-everyinfra-setup?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2) and [residential proxy plus data API guide](https://everyinfra.com/en/blog/residential-proxy-data-api-1024proxy?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2). You can also review [when scraping requires proxy IPs](https://everyinfra.com/en/blog/why-web-scraping-needs-proxy-ip-ipfoxy?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2), browse the [EveryInfra Market](https://everyinfra.com/en/market?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2), or start via the [EveryInfra Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-d-b2#quickstart).

## Summary

Try direct requests first, detect real blocks cleanly, retry once via a residential or mobile exit, and cache blocked hosts. That simple pattern keeps AI agents moving past guarded pages while restricting per-GB bills to the small slice that needs another IP.

Before deploying to production, apply three fixes from our December 16, 2026 tests. First, replace the starter detector with `looks_blocked_v2()` plus parser emptiness checks so HTTP 200 and 202 challenges never pass silently. Second, append `-parse-strict` to your Proxies.sx username and cap retries at one direct try, one proxy try, and one fresh `sid`. Third, log your `route` split for one day and compare fallback proxy bandwidth against [EveryInfra per-call pricing](https://everyinfra.com/app?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication) on covered platforms.

## FAQ

**Why do I still get 403 errors even with residential IPs?**

A residential IP removes datacenter IP blocks, yet it does not mask a Python TLS fingerprint (JA3/JA4), default `python-requests` headers, or missing cookies. In our test, 11 of 18 protected sites blocked both datacenter and residential home exits on plain HTTP. Upgrade your request headers first, then check whether the site needs a browser profile or structured API. Question from [Reddit r/proxies](https://www.reddit.com/r/proxies/comments/1q1ues6/getting_403_errors_even_with_residential_ips/).

**Why do requests get blocked on a cloud server when they work locally?**

Cloud servers sit inside known datacenter IP ranges that bot managers filter far more strictly than home broadband networks. Local runs also differ in exit country, cached cookies, and environment proxy variables. Our Walmart probe showed this split clearly: datacenter exits scored 0/3 with browser headers while the home line scored 3/3. Question from [Reddit r/webscraping](https://www.reddit.com/r/webscraping/comments/1ppxqiq/requests_blocked_when_hosted_not_when_running/).

**Why does a proxy work in a browser but fail in a scraper on the same IP?**

A browser negotiates a standard TLS handshake, sends full HTTP/2 headers, runs JavaScript telemetry, and saves challenge cookies. A plain `requests` script can fail TLS/JA4 and JavaScript checks on the exact same exit IP. Log response headers like `cf-mitigated` and classify challenge pages as blocks so your fallback escalates properly. Question from [Reddit r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1x5nowf/proxy_works_in_browser_but_not_scraper_same_ip/).

**Does an HTTP 200 status mean the scrape succeeded?**

Status 200 does not guarantee usable data. Across 348 direct requests, Walmart (`Robot or human?`), Google (`enablejs`), Temu (1.4 KB script), and Airbnb (regional redirect) all returned HTTP 200 with zero listings. Combine `looks_blocked_v2()` with parser checks that treat zero extracted records as a failed fetch. Question from [Reddit r/WebScrapingInsider](https://www.reddit.com/r/WebScrapingInsider/comments/1ulj35e/best_residential_proxies_for_scraping_why_200_ok/).

**How do I disable or bypass environment proxies in Python requests?**

Python `requests` reads `HTTP_PROXY` and `HTTPS_PROXY` from the OS environment automatically, which can silently proxy your direct step. Create a `requests.Session()` with `session.trust_env = False` so only code-level proxies apply. You can also pass `proxies={"http": None, "https": None}` on direct calls. Question from [Stack Overflow](https://stackoverflow.com/questions/28521535/requests-how-to-disable-bypass-proxy).

**Does a sticky proxy session guarantee the same IP address?**

Sticky routing does not guarantee one static IP. On Proxies.sx, `-rot-sticky` pins the modem hardware rather than the public address, and mobile carriers can rotate IPs within minutes under CGNAT. For a stable IP across hours, use `peer-<cc>` with `-iptype-residential` and `-rot-sticky`, a Reserved IP (`-pin-lease-`), or a Private modem. Question from the [Proxies.sx Pool Gateway Access contract](https://agents.proxies.sx/pool/skill.md). Review [EveryInfra pricing](https://everyinfra.com/app?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication) if you prefer skipping proxy sessions on supported platforms.

Verification note: We checked Proxies.sx gateway, cookbook, pricing, mobile, residential, and stock docs on December 16, 2026. We also verified official documentation from Cloudflare, AWS WAF, DataDome, HUMAN Security, Akamai, Python, Requests, Wikimedia, GitHub, curl, and IETF standards. Direct probes and live EveryInfra API calls ran on December 16, 2026 (SGT), and we did not live-test the Proxies.sx proxy route. This article was written with AI assistance and verified by our team.

## References

1. Residential Proxies: Rotating or Sticky, Paid per GB, Proxies.sx, checked December 16, 2026, https://www.proxies.sx/residential-proxies
1. Buy Mobile Proxies, Proxies.sx, November 20, 2026 (pricing fetched December 16, 2026 12:45 UTC), https://proxies.sx/mobile-proxies
1. Pool Gateway Access Contract (`skill.md`), Proxies.sx, checked December 16, 2026, https://agents.proxies.sx/pool/skill.md
1. Pool Rotation Cookbook (`rotation-cookbook.md`), Proxies.sx, checked December 16, 2026, https://agents.proxies.sx/pool/rotation-cookbook.md
1. Public Gateway Pool Stock API, Proxies.sx, December 16, 2026 12:22 UTC, https://api.proxies.sx/v1/gateway/pool/stock
1. Proxy Pricing by Country, Proxies.sx, checked December 16, 2026, https://www.proxies.sx/pricing
1. AI Agent Got Blocked? The 2026 Decision Tree, Proxies.sx Blog, May 26, 2026, https://www.proxies.sx/blog/ai-agent-blocked-decision-tree-2026
1. RFC 9110: HTTP Semantics, IETF, June 2022, https://www.rfc-editor.org/rfc/rfc9110.html
1. RFC 6585: Additional HTTP Status Codes (429 Too Many Requests), IETF, April 2012, https://www.rfc-editor.org/rfc/rfc6585.html
1. RFC 6598: IANA-Reserved IPv4 Prefix for Shared Address Space (CGNAT), IETF, April 2012, https://www.rfc-editor.org/rfc/rfc6598.html
1. RFC 9421: HTTP Message Signatures, IETF, February 2024, https://www.rfc-editor.org/rfc/rfc9421.html
1. RFC 9309: Robots Exclusion Protocol, IETF, September 2022, https://www.rfc-editor.org/rfc/rfc9309.html
1. RFC 1928: SOCKS Protocol Version 5, IETF, March 1996, https://www.rfc-editor.org/rfc/rfc1928.html
1. Web Bot Auth Working Group Charter and Overview, IETF Datatracker, checked December 16, 2026, https://datatracker.ietf.org/wg/webbotauth/about/
1. Reporting Web Bot Auth Verification Outcomes (`draft-suresh-webbotauth-verification-outcome-00`), IETF, November 21, 2026, https://www.ietf.org/archive/id/draft-suresh-webbotauth-verification-outcome-00.html
1. Signed-Agent-Metadata (`draft-vilgalys-webbotauth-signed-agent-metadata`), IETF, November 2, 2026, https://datatracker.ietf.org/doc/draft-vilgalys-webbotauth-signed-agent-metadata/
1. IETF 127 Web Bot Auth Session Materials, IETF, November 18, 2026, https://datatracker.ietf.org/meeting/127/session/webbotauth
1. Requests Advanced Usage (Proxies and Timeouts), Requests Documentation (2.34.2), checked December 16, 2026, https://requests.readthedocs.io/en/latest/user/advanced/
1. Requests Quickstart, Requests Documentation, checked December 16, 2026, https://requests.readthedocs.io/en/latest/user/quickstart/
1. `urllib.parse` — Parse URLs into components, Python Documentation, checked December 16, 2026, https://docs.python.org/3/library/urllib.parse.html
1. `requests` Package Release History, PyPI, May 14, 2026, https://pypi.org/project/requests/
1. `requests/utils.py` (`default_user_agent`), PSF / GitHub, checked December 16, 2026, https://github.com/psf/requests/blob/main/src/requests/utils.py
1. Detect a Challenge Page Response, Cloudflare Docs, May 5, 2026, https://developers.cloudflare.com/cloudflare-challenges/challenge-types/challenge-pages/detect-response/
1. Cloudflare Challenges Overview, Cloudflare Docs, April 15, 2026, https://developers.cloudflare.com/cloudflare-challenges/
1. JA3 and JA4 Fingerprints, Cloudflare Docs, May 6, 2026, https://developers.cloudflare.com/bots/additional-configurations/ja3-ja4-fingerprint/
1. Cloudflare HTTP Request and Response Headers, Cloudflare Docs, December 8, 2026, https://developers.cloudflare.com/fundamentals/reference/http-headers/
1. AWS WAF CAPTCHA and Challenge Action Behavior, AWS Documentation, checked December 16, 2026, https://docs.aws.amazon.com/waf/latest/developerguide/waf-captcha-and-challenge-actions.html
1. AWS WAF `ChallengeAction` API Reference, AWS Documentation, checked December 16, 2026, https://docs.aws.amazon.com/waf/latest/APIReference/API_ChallengeAction.html
1. DataDome JavaScript Tag, DataDome Docs, November 13, 2026, https://docs.datadome.co/docs/javascript-tag
1. DataDome Protection API (`validate-request`), DataDome Docs, December 8, 2026, https://docs.datadome.co/reference/validate-request
1. Customize Challenge Page (Press & Hold), HUMAN Security Docs, checked December 16, 2026, https://docs.humansecurity.com/applications/customize-challenge-page
1. Bot Manager Detection Methods, Akamai TechDocs, checked December 16, 2026, https://techdocs.akamai.com/cloud-security/docs/detection-methods
1. Wikimedia Foundation User-Agent Policy, Wikimedia Foundation, checked December 16, 2026, https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy
1. Wikipedia Error 429: Too Many Requests and API Rate Limits, Wikimedia Enterprise, December 15, 2026, https://enterprise.wikimedia.com/wikimedia-api-rate-limits/
1. Getting Started with the REST API, GitHub Docs, checked December 16, 2026, https://docs.github.com/en/rest/using-the-rest-api/getting-started-with-the-rest-api
1. HTTP Status 429 Too Many Requests, MDN Web Docs, checked December 16, 2026, https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429
1. HTTP Status 407 Proxy Authentication Required, MDN Web Docs, checked December 16, 2026, https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407
1. `Retry-After` HTTP Header, MDN Web Docs, checked December 16, 2026, https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After
1. HTTP Status 202 Accepted, MDN Web Docs, checked December 16, 2026, https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202
1. Making Sites Using Cloudflare Easier to Find, Cloudflare Blog, December 8, 2026, https://blog.cloudflare.com/ai-discovery/
1. Introducing Search for Agents, Cloudflare Blog, November 25, 2026, https://blog.cloudflare.com/search-for-agents/
1. GreedyRat: Large-Scale Malicious Resource Monetization, QiAnXin XLab, November 30, 2026, https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/
1. BADBOX 3.0 Disruption and Residential Proxy Analysis, HUMAN Satori Threat Intelligence, November 18, 2026, https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/
1. Wall Street Journal Tells All Bots to Keep Out, Except More Than 60, PPC Land (citing Nieman Lab), November 24, 2026, https://ppc.land/wall-street-journal-tells-all-bots-to-keep-out-except-more-than-60/
1. GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold, Google Cloud Blog, November 16, 2026, https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold
1. Gartner Market Overview on Bot Protection and Management, HUMAN Security Blog, December 11, 2026, https://www.humansecurity.com/learn/blog/gartner-market-overview-bot-protection-management/
1. Spur Launches Free Unlimited AI Bot Detection, Monitoring, and Blocking, citybiz, December 10, 2026, https://www.citybiz.co/article/944351/spur-launches-free-unlimited-ai-bot-detection-monitoring-and-blocking/
1. EveryInfra Public Social Capability Catalog, EveryInfra, December 16, 2026 20:23 SGT, https://api.everyinfra.com/api/v1/social/catalog
1. curl Command-Line Manpage (`-x`/`--proxy`), curl Project, checked December 16, 2026, https://curl.se/docs/manpage.html
1. Getting 403 Errors Even with Residential IPs, Reddit r/proxies, checked December 16, 2026, https://www.reddit.com/r/proxies/comments/1q1ues6/getting_403_errors_even_with_residential_ips/
1. Requests Blocked When Hosted, Not When Running Locally (With Proxies), Reddit r/webscraping, checked December 16, 2026, https://www.reddit.com/r/webscraping/comments/1ppxqiq/requests_blocked_when_hosted_not_when_running/
1. Proxy Works in Browser But Not Scraper (Same IP, Same Site), Reddit r/WebScrapingInsider, checked December 16, 2026, https://www.reddit.com/r/WebScrapingInsider/comments/1x5nowf/proxy_works_in_browser_but_not_scraper_same_ip/
1. Best Residential Proxies for Scraping: Why 200 OK Is Not Enough, Reddit r/WebScrapingInsider, checked December 16, 2026, https://www.reddit.com/r/WebScrapingInsider/comments/1ulj35e/best_residential_proxies_for_scraping_why_200_ok/
1. Requests: How to Disable / Bypass Proxy, Stack Overflow, checked December 16, 2026, https://stackoverflow.com/questions/28521535/requests-how-to-disable-bypass-proxy

### Free Zero-Login Migration & TCO Utilities (MIT Open-Source)

Benchmark migration savings and test endpoint payloads locally in-browser with zero account setup:
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — calculate true USD TCO vs. fixed monthly seat plans.
- **[AI Crawler `robots.txt` & `llms.txt` Checker](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html)** — audit AI crawler access rules and `/llms.txt` readiness.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — translate brittle cURL commands into normalized JSON / MCP workflows ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Fallback proxy: route only the blocked calls through a residential exit](https://everyinfra.com/en/blog/route-only-blocked-calls-fallback-proxy-proxies-sx). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

Pay-per-call pricing (no monthly lock-in): [everyinfra.com/en/pricing](https://everyinfra.com/app?ref=c1-hashnode-d-b2&utm_source=hashnode&utm_medium=syndication).
