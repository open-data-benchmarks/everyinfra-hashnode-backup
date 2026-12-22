---
title: "AI Search Citations Across 6 Engines: 100-Prompt Study of 2,551 Source Links"
slug: ai-search-citations-6-engines-100-prompts-study
canonical_url: https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study
hashnode_url: https://everyinfra.hashnode.dev/ai-search-citations-6-engines-100-prompts-study
synced_at: 2026-12-23T01:22:51+08:00
---

> **Verified Live Benchmark & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,269` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [AI Search Citations Across 6 Engines: 100-Prompt Study of 2,551 Source Links](https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **中文完整版:** [everyinfra.com/blog/ai-search-citations-6-engines-100-prompts-study](https://everyinfra.com/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **Edición en Español:** [everyinfra.com/es/blog/ai-search-citations-6-engines-100-prompts-study](https://everyinfra.com/es/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **日本語完全版:** [everyinfra.com/ja/blog/ai-search-citations-6-engines-100-prompts-study](https://everyinfra.com/ja/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
> - **Free Zero-Login Utility:** [Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3) · [Generate PAYG API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) · [Search & SEO Hub (`94` Capabilities)](https://everyinfra.com/en/market/search-seo?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)

| Engine (`platform` ID) | Async Job ID (`2026-12-16 13:00–13:12 SGT`) | Answered / Prompts | Failed / Timeout | Answers w/ Citations | Total Citations | Distinct Reg. Domains |
| --- | --- | --- | --- | --- | --- | --- |
| **Perplexity** (`perplexity`) | `job_fb5f4fb2087c678b2a67fcc71f216862` | `100 / 100` | `0` | `100` | `998` | `451` |
| **Copilot** (`copilot`) | `job_6f5141d056d3bb79c08f2d30a28ac6be` | `99 / 100` | `1` | `99` | `303` | `134` |
| **Gemini** (`gemini`) | `job_10f6cd6003a66725a50e3e64a3bd4fd5` | `93 / 100` | `7` | `89` | `461` | `169` |
| **Google AI Overview** (`google_ai_overview`) | `job_349dff58dd2e555f4c777ab28c1611a5` | `93 / 100` | `7` (`2` no overview) | `8` | `17` | `10` |
| **Google AI Mode** (`google_ai_mode`) | `job_cfff56c4bcc652953094f87ec5963fe8` | `91 / 100` | `9` | `91` | `210` | `79` |
| **ChatGPT** (`chatgpt`) | `job_afd837c2ccc0a341f90f5d4ab68f62bf` | `65 / 100` | `35` (unbilled) | `64` | `462` | `190` |
| **All 6 Engines Combined** | Six async `POST /api/v1/social` jobs | **`541 / 600`** | `59` | **`451`** | **`2,551`** | **`759`** (union) |

When B2B buyers ask generative interfaces to shortlist a CRM, an accounting suite, or a residential proxy provider without naming any vendor, the footnote URLs surfaced beneath each synthesis decide which review directories, editorial guides, and vendor pages earn verification clicks. Yet teams monitoring only a single conversational assistant routinely mistake one engine's retrieval bias for market consensus, which is why EveryInfra launched a unified [AI Answers API](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) on `2026-12-12` (followed by a full catalog review on `2026-12-19`). To quantify cross-engine variance directly, we ran a controlled US English benchmark between `13:00` and `13:12` Singapore time (`SGT`) on `2026-12-16` covering `100` unbranded software and infrastructure buyer prompts (`20` categories × `5` intent templates) across all six web-grounded engines, yielding **`541` answered responses**, **`2,551` raw citation links**, and **`759` unique registered domains**. Subsequent live production checks on OVH at `2026-12-22 11:24` `SGT` confirmed `perplexity/answer` returning `10` citations for **`$0.00125`** (`$1.25 / 1,000` answered rows) and an empty-parameter `ai_answers/answer` guard returning `HTTP 422` in `123.6 ms` at `$0` cost; teams can explore endpoints via [`ai_answers/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), test queries interactively with our [AI Visibility Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), or check [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) and [quickstart docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3#quickstart).

To keep comparisons strictly symmetric across engines that format links differently, our measurement protocol divides domain occurrences by the `541` answered responses (`status=ok`) and counts each registered domain at most once per answer. Across the combined pool, `g2.com` leads overall in `101` answered rows (**`18.7%`**), ahead of `pcmag.com` (`81` answers, **`15.0%`**), `zapier.com` (`57`, **`10.5%`**), and `reddit.com` (`51`, **`9.4%`**). Beneath that headline leaderboard, however, **`587` of the `759` cited registered domains (`77.3%`) appeared on only one engine**, and only **`capterra.com`** (`37` answers, **`6.8%`**) received citations across all six platforms. Crucially, both Google AI Mode and Google AI Overview expose root-domain or homepage-level citation patterns in their schema—and Google AI Overview included citations on only `8` of `93` answered prompts—requiring domain-level aggregation rather than URL-level ranking, and prohibiting universal extrapolation beyond this single `2026-12-16` US English unbranded snapshot. EveryInfra's API strictly returns raw answers and citations (`$1.25/1K` answered rows) and never promises to raise or influence any site's AI citation frequency.

> **Dec 16 Six-Engine Benchmark & Dec 22 OVH Verification Summary**
>
> - **Total volume and completion gap**: `600` async calls (`100` prompts × `6` engines) returned **`541` valid answers** and **`2,551` citations** (~`$0.68` total API spend); Perplexity answered `100/100` with `998` citations (`451` domains), Copilot answered `99/100` (`303` citations), while ChatGPT hit `35` timeouts (unbilled) out of `100` and Google AI Overview attached links on only `8/93` answered prompts (`17` citations).
> - **Extreme single-engine skew**: Out of `759` unique domains, `77.3%` (`587`) were cited by just one engine; `pcmag.com` appeared in `37.0%` of Perplexity answers and `26.4%` of Google AI Mode answers versus `0.0%` on ChatGPT, while `toolradar.com` hit `35.4%` on Copilot and `9.2%` on ChatGPT against `0.0%` on Gemini, Google AI Mode, Google AI Overview, and Perplexity.
> - **Google root-homepage schema boundary**: Of `210` citation URLs emitted by Google AI Mode, `200` pointed directly to root homepages (`/`), plus `6` `google.com/goto?url=` redirects and `4` Google/YouTube URLs; combined with Google AI Overview's `8/93` (`8.6%`) citation incidence, domain consolidation is mandatory for cross-engine analysis.
> - **Fresh Dec 22, 2026 11:24 SGT live OVH verification**: `POST /api/v1/social` (`perplexity/answer`, `req_1db32dc2f3f04930`, `job_b555fbe2b5472a9172a1e11a8778e2ee`) returned `HTTP 200` with `10` citations and **`charged_usd: 0.00125`**; calling `ai_answers/answer` with empty params (`req_6679cdf03be24588`) triggered `HTTP 422` (`123.6 ms`, `$0` billed), backed by `145` live platforms, `1,269` capabilities, and `17` search tools.

![Horizontal bar chart displaying the top cited registered domains across 541 answered responses in the Dec 16, 2026 6-engine 100-prompt US buyer study: g2.com at 18.7% (101 answers), pcmag.com at 15.0% (81 answers), zapier.com at 10.5% (57 answers), reddit.com at 9.4% (51 answers), toolradar.com at 7.6% (41 answers), capterra.com at 6.8%, and zdnet.com at 5.9%, annotated with engine-by-engine divergence.](https://everyinfra.com/articles/ai-search-citations-6-engines-100-prompts-study/fig-01-ai-citations-domain-share.light.svg)

*Dec 16, 2026 domain share across 541 answered responses (deduped once per answer): g2.com leads overall while individual engines diverge sharply on editorial and community sites.*

## Experimental Design and Engine Response Gaps

To observe organic source selection without handing search models a brand hint, we structured `100` US English prompts prior to execution by pairing **`20` commercial software and infrastructure categories** (`CRM software`, `project management tool`, `email marketing platform`, `help desk software`, `accounting software`, `payroll service`, `web hosting provider`, `e-commerce platform`, `password manager`, `VPN service`, `video conferencing tool`, `note-taking app`, `website analytics tool`, `SEO tool`, `social media scheduling tool`, `online form builder`, `e-signature software`, `cloud storage service`, `applicant tracking system`, and `residential proxy provider`) with `5` unbranded buyer-intent templates:

- `What is the best {} for a small business?`
- `Which {} would you recommend for a startup with a tight budget?`
- `What are the top 5 {} options in 2026?`
- `What is the most reliable {} according to user reviews?`
- `Which {} is easiest to switch to?`

Every prompt was dispatched between `13:00` and `13:12` `SGT` on `2026-12-16` through async `POST /api/v1/social` jobs targeting the six web-grounded engine interfaces—[ChatGPT API](https://everyinfra.com/en/chatgpt-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Perplexity API](https://everyinfra.com/en/perplexity-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Gemini API](https://everyinfra.com/en/gemini-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Copilot API](https://everyinfra.com/en/copilot-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), [Google AI Mode API](https://everyinfra.com/en/google-ai-mode-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), and [Google AI Overview API](https://everyinfra.com/en/google-ai-overview-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)—saving raw JSON responses verbatim before aggregation. At the platform architecture level, each provider documents distinct retrieval mechanics: OpenAI's [Web Search tool guide](https://platform.openai.com/docs/guides/tools-web-search) and [ChatGPT Search overview](https://openai.com/index/introducing-chatgpt-search/) detail live query execution and inline link rendering; Perplexity's [developer overview](https://docs.perplexity.ai/getting-started/overview) emphasizes citation-backed synthesis; Google's [AI Features optimization guide](https://developers.google.com/search/docs/appearance/ai-features) and [Search generative AI announcement](https://blog.google/products/search/generative-ai-google-search-may-2024/) describe how AI Overviews and search modes surface supporting sites alongside [Gemini API Models](https://ai.google.dev/gemini-api/docs/models) and [Grounding with Google Search](https://ai.google.dev/gemini-api/docs/google-search); and Microsoft's [Copilot overview](https://learn.microsoft.com/en-us/copilot/overview) and [Bing Web Search API docs](https://learn.microsoft.com/en-us/bing/search-apis/bing-web-search/overview) explain Bing-grounded web synthesis.

Execution receipts expose two immediate operational gaps before any domain is even ranked. First, **citation density varies by more than 50x between Perplexity and Google AI Overview**. Perplexity answered all `100` prompts with `0` failures and attached `998` citations (`9.98` mean, `10` median, `451` unique registered domains) alongside concise prose (`398` median characters). Copilot succeeded on `99/100` prompts (`1` timeout) with `303` citations (`3.06` mean, max `5`) and long synthesis (`4,061` median characters). Gemini answered `93/100` prompts (`7` timeouts), carrying citations on `89` responses (`461` total, `4.96` mean, max `12`, `2,728` median characters). Google AI Mode answered `91/100` (`9` timeouts), attaching `210` citations across all `91` valid answers (`2.31` mean) inside the longest answers in the study (`5,288` median characters).

Second, **failure modes and omitted citation blocks distort naive averages**. ChatGPT returned `65` rich answers (`64` cited, `462` citations, `7.11` mean, `8` median across `190` domains) but timed out on `35` prompts—hitting `4/5` timeouts on `website analytics tool` and `3/5` timeouts across seven other categories including `payroll service`, `e-commerce platform`, and `password manager`. Because EveryInfra skips billing on timeouts, those `35` rows incurred `$0`. Meanwhile, Google AI Overview returned `93` `status=ok` rows (`5` timeouts, `2` `no_answer` triggers), yet **`85` of those `93` valid answers contained zero citations**, leaving just `8` cited responses (`17` total citations across `10` domains) where Google chose to attach external cards or review links rather than pure summary text.

## Domain Consolidation Rules and Top Cited Domains

Because Google AI Mode populates citations almost exclusively with root domain homepages (`200` of `210` links were `/` homepages, plus `6` `google.com/goto?url=` redirects and `4` Google Workspace or YouTube URLs) while other engines occasionally cite three or four sub-anchors from the same review article within a single answer, raw citation counts inflate verbose pages. Our calculation pipeline therefore fixes two strict rules: first, **percentages divide by `541` answered rows** (`status=ok` overall, or each engine's answered denominator: `65` for ChatGPT, `93` for Gemini, `91` for AI Mode, `99` for Copilot, `93` for AI Overview, `100` for Perplexity); second, **every URL is normalized to its registered domain** (stripping `www.` and subdomains while keeping multi-part country TLDs like `.co.uk`) and **deduplicated so a domain scores at most `1` per answered prompt**.

Under that uniform denominator (`N=541`), the top ten cited registered domains break down as follows:

| Rank | Registered Domain | Answers Citing (`N=541`) | Overall Share | ChatGPT (`65`) | Gemini (`93`) | AI Mode (`91`) | Copilot (`99`) | AI Overview (`93`) | Perplexity (`100`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `#1` | **`g2.com`** | `101` | **`18.7%`** | `21.5%` (`14`) | `16.1%` (`15`) | `15.4%` (`14`) | `30.3%` (`30`) | `0.0%` (`0`) | `28.0%` (`28`) |
| `#2` | **`pcmag.com`** | `81` | **`15.0%`** | `0.0%` (`0`) | `20.4%` (`19`) | `26.4%` (`24`) | `1.0%` (`1`) | `0.0%` (`0`) | `37.0%` (`37`) |
| `#3` | **`zapier.com`** | `57` | **`10.5%`** | `9.2%` (`6`) | `18.3%` (`17`) | `19.8%` (`18`) | `3.0%` (`3`) | `0.0%` (`0`) | `13.0%` (`13`) |
| `#4` | **`reddit.com`** | `51` | **`9.4%`** | `0.0%` (`0`) | `15.1%` (`14`) | `26.4%` (`24`) | `0.0%` (`0`) | `1.1%` (`1`) | `12.0%` (`12`) |
| `#5` | **`toolradar.com`** | `41` | **`7.6%`** | `9.2%` (`6`) | `0.0%` (`0`) | `0.0%` (`0`) | `35.4%` (`35`) | `0.0%` (`0`) | `0.0%` (`0`) |
| `#6` | **`capterra.com`** | `37` | **`6.8%`** | `13.8%` (`9`) | `4.3%` (`4`) | `2.2%` (`2`) | `9.1%` (`9`) | `1.1%` (`1`) | `12.0%` (`12`) |
| `#7` | **`zdnet.com`** | `32` | **`5.9%`** | `0.0%` (`0`) | `2.2%` (`2`) | `3.3%` (`3`) | `0.0%` (`0`) | `0.0%` (`0`) | `27.0%` (`27`) |
| `#8` | **`techradar.com`** | `30` | **`5.5%`** | `16.9%` (`11`) | `5.4%` (`5`) | `1.1%` (`1`) | `0.0%` (`0`) | `0.0%` (`0`) | `13.0%` (`13`) |
| `#9` | **`forbes.com`** | `23` | **`4.3%`** | `0.0%` (`0`) | `9.7%` (`9`) | `11.0%` (`10`) | `1.0%` (`1`) | `0.0%` (`0`) | `3.0%` (`3`) |
| `#10` | **`google.com`** | `20` | **`3.7%`** | `13.8%` (`9`) | `0.0%` (`0`) | `6.6%` (`6`) | `0.0%` (`0`) | `3.2%` (`3`) | `2.0%` (`2`) |

Recent empirical work on generative search explains why structured comparison and review hubs cluster at the top of commercial buyer queries. A `2026` academic benchmark analyzing `158,099` commercial answers and `468,037` citations—[*What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization*](https://arxiv.org/abs/2610.15033)—found that pages whose titles and headings directly match buyer-question framing earn significantly higher retrieval recall, while a companion framework paper ([*From Citation Selection to Citation Absorption*](https://arxiv.org/abs/2604.25707)) distinguishes source selection during web search from factual absorption in synthesis. Whereas broad consumer studies such as [Ahrefs' study of top-cited Google AI Overviews domains](https://ahrefs.com/blog/most-cited-domains-ai-overviews/) track mixed informational queries across the open web, our `100` unbranded B2B buyer prompts filter heavily toward review marketplaces (`g2.com`, `capterra.com`, `toolradar.com`), editorial software roundups (`pcmag.com`, `zdnet.com`, `techradar.com`, [Zapier](https://zapier.com/)), and peer threads (`reddit.com`, see [Reddit Inc.](https://redditinc.com/)). Ranks `#11–#16` transition immediately into multi-product vendor and vertical outlets: `zoho.com` (`18` answers, `3.3%`), `hostinger.com` (`17`, `3.1%`), `gizmodo.com` (`17`, `3.1%`), `cybernews.com` (`16`, `3.0%`), `thedigitalprojectmanager.com` (`15`, `2.8%`), and `hubspot.com` (`14`, `2.6%`).

## Cross-Engine Citation Skew Across Top Domains

Cross-tabulating all `759` unique registered domains across the six platforms reveals why single-engine brand tracking creates massive blind spots. Exactly **`587` domains (`77.3%`) appeared on only one engine** during the entire 600-request sweep; `104` (`13.7%`) appeared on two engines, `40` (`5.3%`) on three, `23` (`3.0%`) on four, `4` (`0.5%`—`g2.com`, `zapier.com`, `brevo.com`, and `thedigitalprojectmanager.com`) on five, and **just one domain (`capterra.com`, `0.1%`) received citations on all six engines**. Even among the top ten domains, single-platform skew is dramatic:

- **`toolradar.com` concentrates almost exclusively in Copilot**: Accounting for `41` citations overall (`7.6%`), `toolradar.com` appeared in **`35.4%` (`35/99`) of Copilot answers**—beating even `g2.com`'s `30.3%` on Copilot—plus `9.2%` (`6/65`) on ChatGPT, while recording **`0.0%` across Gemini, Google AI Mode, Google AI Overview, and Perplexity**.
- **`pcmag.com` and `zdnet.com` diverge sharply between Perplexity/Google and OpenAI/Microsoft**: `pcmag.com` topped Perplexity at **`37.0%`** (`37/100`), tied for first on Google AI Mode at **`26.4%`** (`24/91`), and ranked first on Gemini at **`20.4%`** (`19/93`), yet dropped to `1.0%` on Copilot (`1/99`) and **`0.0%` (`0/65`) on ChatGPT**. Similarly, `zdnet.com` reached **`27.0%`** (`27/100`) on Perplexity versus **`0.0%` on ChatGPT, Copilot, and Google AI Overview**.
- **`reddit.com` dominates Google AI Mode while vanishing in ChatGPT and Copilot**: Consistent with our earlier findings in [AI citation patterns across community platforms](https://everyinfra.com/en/blog/ai-citation-optimization-reddit-quora-youtube-sources?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), `reddit.com` ranked first alongside `pcmag.com` on Google AI Mode (**`26.4%`**, `24/91`), third on Gemini (**`15.1%`**, `14/93`), and appeared in `12.0%` (`12/100`) of Perplexity responses and `1.1%` (`1/93`) of AI Overviews—yet scored **`0.0%` on both ChatGPT and Copilot** within this `100`-prompt B2B snapshot.
- **`zoho.com` and `techradar.com` highlight ChatGPT's vendor-doc preference**: Within ChatGPT's `65` answered rows, `zoho.com` captured **`18.5%`** (`12/65`)—trailing only `g2.com` (`21.5%`)—thanks to direct product pages spanning CRM, email, and help desk categories, while `techradar.com` hit **`16.9%`** (`11/65`) on ChatGPT and **`13.0%`** (`13/100`) on Perplexity against `0.0%` on Copilot.

![Screenshot of EveryInfra batch telemetry from Dec 16, 2026 (541 answered prompts, 2,551 citations across Perplexity, Copilot, Gemini, Google AI Mode, Google AI Overview, and ChatGPT) alongside Dec 22, 2026 11:24 SGT live OVH verification receipts: perplexity/answer HTTP 200 with 10 citations billed at $0.00125 (req_1db32dc2f3f04930) and ai_answers/answer empty-param HTTP 422 guard in 123.6 ms at $0.00 (req_6679cdf03be24588).](https://everyinfra.com/articles/ai-search-citations-6-engines-100-prompts-study/img-01-ai-citations-6engines-ovh.webp)

*Dec 16, 2026 six-engine batch metrics paired with Dec 22, 2026 11:24 SGT live OVH API verification receipts.* [OVH gateway batch & live receipts](https://api.everyinfra.com/openapi.json)

## Category Leaders and Prompt Wording Effects

Citation volume and domain mix also shift substantially depending on both software category maturity and how the buyer phrases the prompt. Across the `20` categories (up to `30` responses each across six engines) and the `5` prompt templates (up to `120` responses each), clear structural spread emerges:

| Slice Type | Category or Prompt Template | Answered / Calls | Total Citations | Avg Cites / Answer | Top Registered Domains (Answered Hits) |
| --- | --- | --- | --- | --- | --- |
| **Top Category** | `CRM software` | `29 / 30` | `150` | `5.17` | `g2.com` (`8`), `hubspot.com` (`7`), `zapier.com` (`7`), `pcmag.com` (`7`) |
| **Top Category** | `accounting software` | `28 / 30` | `148` | `5.29` | `intuit.com` (`8`), `pcmag.com` (`8`), `business-software.com` (`6`) |
| **Full-Response Cat.** | `help desk software` | `30 / 30` | `135` | `4.50` | `freshworks.com` (`7`), `g2.com` (`7`), `capterra.com` (`6`) |
| **Infra Category** | `residential proxy provider` | `29 / 30` | `121` | `4.17` | `decodo.com` (`7`), `brightdata.com` (`6`), `cybernews.com` (`6`) |
| **Lowest Density Cat.** | `password manager` | `25 / 30` | `92` | `3.68` | `pcmag.com` (`7`), `toolradar.com` (`4`), `zdnet.com` (`4`) |
| **Prompt Template #3** | `What are the top 5 {} options in 2026?` | `104 / 120` | `530` | **`5.10`** | Perplexity `200`, Gemini `117`, ChatGPT `115` citations |
| **Prompt Template #1** | `What is the best {} for a small business?` | `111 / 120` | `551` | `4.96` | Highest response count (`111/120`); Perplexity `200`, ChatGPT `116` |
| **Prompt Template #4** | `What is the most reliable {} according to user reviews?` | `109 / 120` | `479` | `4.39` | Review aggregators and forum threads gain relative weight |
| **Prompt Template #2** | `Which {} would you recommend for a startup with a tight budget?` | `109 / 120` | `472` | `4.33` | Free-tier pricing docs and startup roundups rise |
| **Prompt Template #5** | `Which {} is easiest to switch to?` | `108 / 120` | `419` | **`3.88`** | ChatGPT `59`, Gemini `60`, AI Overview `0` citations |

Mainstream B2B software verticals like `CRM software` (`29/30` answered, `150` citations), `accounting software` (`28/30`, `148` citations, highest category density at `5.29` cites/answer), `help desk software` (`30/30`, `135` citations), and `online form builder` (`29/30`, `131` citations; `g2.com` `12`, `zapier.com` `11`, `jotform.com` `10`) support rich multi-domain ecosystems where direct vendor documentation (`hubspot.com`, `intuit.com`, `freshworks.com`, `jotform.com`) competes directly alongside review aggregators. By contrast, specialized infrastructure categories such as `residential proxy provider` (`29/30` answered, `121` citations) draw fewer mainstream business publications and instead cite vendor docs and proxy-focused review outlets (`decodo.com` `7`, `brightdata.com` `6`, `cybernews.com` `6`). Meanwhile, `password manager` queries recorded the lowest citation average (`25/30` answered, `92` citations, `3.68` per answer) because security media consensus centers on a tight cluster of recurring winners.

Wording effects across the five templates are equally measurable. Asking explicitly for a year-stamped list—`What are the top 5 {} options in 2026?`—produced the highest citation density at **`5.10` citations per answer** (pushing Gemini up to `6.50` cites/answer and ChatGPT to `9.58`), whereas migration-friction prompts (`Which {} is easiest to switch to?`) dropped to **`3.88` citations per answer** (`0` citations across all `19` valid Google AI Overview responses, `4.92` on ChatGPT, and `3.33` on Gemini). Engines rely more heavily on external web lists for ranked roundups and lean more on parametric reasoning for workflow-migration guidance.

## Live OVH Gateway Receipts, Reproducible Code, and Cost Math

Engineering teams building daily brand-visibility monitors or agency client scorecards face fragile scraping overhead when trying to maintain browser sessions across six web UIs simultaneously, while standard LLM completions APIs omit live search citations entirely. EveryInfra's `/api/v1/social` gateway standardizes both individual engine queries and multi-engine batches behind one Bearer key (`145` platforms, `1,269` capabilities, and `17` search tools verified via [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json), [`/openapi.json`](https://api.everyinfra.com/openapi.json), and the [`ai_answers` catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers)). Fresh live verification run on OVH at `2026-12-22 11:24` Singapore time (`SGT`) confirmed exact billing and pre-charge validation:

| Live OVH Probe (`2026-12-22 11:24 SGT`) | Request ID | Job ID / Latency | HTTP Status & Payload | Billed USD | Rate per 1K Rows |
| --- | --- | --- | --- | --- | --- |
| `POST /api/v1/social` (`perplexity/answer`: `"Best API to monitor product prices on Amazon?"`) | `req_1db32dc2f3f04930` | `job_b555fbe2b5472a9172a1e11a8778e2ee` | `HTTP 200` · `status: succeeded`, answer text + **`10` citations** | **`$0.00125`** | **`$1.25 / 1K` rows** |
| `POST /api/v1/social` (`ai_answers/answer` with empty params `{}`) | `req_6679cdf03be24588` | `123.6 ms` | `HTTP 422` (`missing required param: prompts, engines`, [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)) | **`$0.00000`** | **`$0.00`** (unbilled) |

Pricing is strictly linear per answered row: **`$0.00125` per answered row (`$1.25 / 1,000` rows)** with a `$10` non-expiring minimum wallet top-up ([USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)), and unbilled protection on validation errors (`422`) or engine timeouts (`35` ChatGPT timeouts in our Dec 16 batch cost `$0`, bringing total spend for `541` valid answers to `~$0.68`). Translating that unit rate to recurring production monitoring: tracking `20` unbranded buyer prompts daily across all `6` engines equals `120` rows/day—or **`$0.15/day` (`$4.50` per 30-day month)** if every engine responds.

The reproducible Python script below uses standard-library [`urllib.request`](https://docs.python.org/3/library/urllib.request.html) to query [`ai_answers/answer`](https://everyinfra.com/en/ai-answers-api/answer?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) asynchronously (respecting the `prompts × engines <= 100` limit per job by chunking 6-engine batches into slices of `16` prompts) and aggregates unique registered domains per answered row:

```text
import collections
import json
import os
import time
import urllib.error
import urllib.request
from urllib.parse import urlparse

API_KEY = os.environ["EVERYINFRA_API_KEY"]
BASE_URL = "https://api.everyinfra.com"
ENGINES = ["chatgpt", "gemini", "google_ai_mode", "copilot", "google_ai_overview", "perplexity"]
TWO_PART_TLDS = {"co.uk", "com.au", "co.jp", "com.br", "co.in"}


def api_call(path: str, payload: dict | None = None) -> dict:
    """Call EveryInfra REST endpoints; 422 validation errors and timeouts are unbilled."""
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        data=data,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "EveryInfra-Citation-Benchmark/1.0",
        },
        method="POST" if payload is not None else "GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} on {path}: {exc.read().decode('utf-8', 'replace')}") from exc


def registered_domain(url_or_domain: str) -> str:
    """Extract normalized registered domain from citation URL or host."""
    host = urlparse(url_or_domain).hostname if "://" in url_or_domain else url_or_domain
    parts = (host or "").lower().removeprefix("www.").split(".")
    if len(parts) >= 3 and ".".join(parts[-2:]) in TWO_PART_TLDS:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else (host or "")


def fetch_batch_citations(prompts: list[str], engines: list[str] = ENGINES) -> list[dict]:
    """Run async ai_answers/answer jobs keeping prompts * engines <= 100 per batch."""
    batch_size = max(1, 100 // len(engines))
    results: list[dict] = []
    for i in range(0, len(prompts), batch_size):
        chunk = prompts[i : i + batch_size]
        submitted = api_call(
            "/api/v1/social",
            {
                "platform": "ai_answers",
                "action": "answer",
                "mode": "async",
                "params": {"prompts": chunk, "engines": engines, "country": "US"},
            },
        )
        job_id = submitted["job_id"]
        while True:
            job = api_call(f"/api/v1/jobs/{job_id}")
            if job.get("status") in {"succeeded", "failed", "partial", "completed"}:
                results.extend(job.get("results", []))
                break
            time.sleep(10)
    return results
```

Once results settle, apply the exact deduplication helper below to compute per-domain share across `status=ok` answers (note that `copilot` and `perplexity` ignore `country`, and if you prefer querying `100` prompts for one engine per job as in our Dec 16 batch, submit directly to `platform="chatgpt"`, `"perplexity"`, `"gemini"`, `"copilot"`, `"google_ai_mode"`, or `"google_ai_overview"`). Teams pairing answer tracking with general SERP extraction can also review our [web search API benchmark for AI agents](https://everyinfra.com/en/blog/best-web-search-api-for-ai-agents?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3).

```text
def summarize_domain_share(rows: list[dict]) -> tuple[int, list[tuple[str, int, float]]]:
    """Count unique registered domains per answered row; failed rows excluded from N."""
    ok_rows = [r for r in rows if r.get("status") == "ok"]
    counts: collections.Counter[str] = collections.Counter()
    for row in ok_rows:
        seen = {
            registered_domain(c.get("domain") or c["url"])
            for c in (row.get("citations") or [])
            if c.get("domain") or c.get("url")
        }
        counts.update(seen)
    total = len(ok_rows)
    top = [(dom, n, round(n / total, 4)) for dom, n in counts.most_common(15)] if total else []
    return total, top


if __name__ == "__main__":
    sample_prompts = [
        "What is the best CRM software for a small business?",
        "What are the top 5 residential proxy provider options in 2026?",
    ]
    rows = fetch_batch_citations(sample_prompts)
    answered, top_domains = summarize_domain_share(rows)
    print(f"Answered rows: {answered}, Top domains: {top_domains[:5]}")
```

## Methodological Guardrails and Scope Limits

Before feeding these figures into client reports or content prioritization models, three strict constraints apply:

1. **Google domain-only schema and low AI Overview citation incidence**: Both Google AI Mode (`200/210` URLs at `/`) and Google AI Overview document root-domain/homepage citation behavior in their schema, and Google AI Overview carried citations on only `8` of `93` answered prompts (`17` total citations across `10` domains). Cross-engine rankings therefore measure **domain-level visibility**, never URL-level article rank; teams auditing specific page indexing still need [Google Search Console URL Inspection](https://support.google.com/webmasters/answer/9012289).
1. **Single US English unbranded snapshot**: All `600` calls ran once in US English between `13:00` and `13:12` `SGT` on `2026-12-16` using unbranded category templates. Non-US regions, non-English prompts, branded comparison queries, and later retrieval index refreshes can alter citation shares markedly.
1. **Observability only—no ranking guarantees**: EveryInfra's [AI Answers API](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) returns raw engine answers and citations (`$1.25/1K` answered rows = `$0.00125/row`) strictly for measurement. The API never promises to increase, guarantee, or influence AI search citations for any domain.

To run your own multi-engine visibility checks, start directly on the [AI Answers API overview](https://everyinfra.com/en/ai-answers-api?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), run an instant browser spot-check with the [AI Visibility Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3), or connect production jobs via the [quickstart guide](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3#quickstart) and [USD pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3).

## FAQ

**Why keep Google AI Overview in the 541 denominator if only 8 of 93 answered prompts carried citations?**

Excluding the `85` uncited `status=ok` AI Overview responses would falsely inflate citation share percentages on a surface that frequently answers software buyer queries with synthesized text or shopping cards alone. Keeping all `93` valid answers in `N=541` preserves an accurate measure of how often external links actually appear there (`8.6%`).

**Why count registered domains once per answer instead of counting raw citation URLs?**

Google AI Mode returns root homepages on `200` of `210` citations, making sub-path comparison across engines invalid, while engines like Gemini and Perplexity sometimes cite multiple anchors from the same review page in one response. Deduplicating by registered domain once per answer prevents one multi-anchor article from skewing the cross-engine leaderboard.

**How are ChatGPT's 35 timeouts billed and treated in percentage denominators?**

Timeouts returned neither text nor citations and were unbilled by EveryInfra (`$0` charged); total charges for the entire `600`-call sweep landed at roughly `$0.68` across the `541` valid answers. Domain shares divide strictly by answered rows (`541` combined, `65` for ChatGPT) while reporting the `35` timeouts explicitly.

**What batch size and monthly budget apply when monitoring 20 prompts daily across all 6 engines?**

Calling `ai_answers/answer` caps each async job at `prompts × engines <= 100` (so chunk `6`-engine calls into batches of up to `16` prompts, or query each engine platform individually up to `100` prompts per job). Monitoring `20` prompts × `6` engines daily (`120` rows/day) costs `$0.15/day`—or **`$4.50` per 30-day month** at `$1.25/1K` answered rows if all engines reply.

Verification note: This six-engine citation benchmark report used AI assistance to organize charts and tables, followed by manual engineering verification against the raw JSON payloads; the `100`-prompt dataset (`541` answered rows, `2,551` citations, `759` registered domains) reflects six production async jobs run `2026-12-16 13:00–13:12 SGT`, while live billing (`perplexity/answer` `req_1db32dc2f3f04930` at `$0.00125`, `ai_answers/answer` `422` `req_6679cdf03be24588` in `123.6 ms` at `$0`) and catalog counts (`145` platforms / `1,269` capabilities / `17` search tools) were verified on OVH at `2026-12-22 11:24 SGT`.

## References

1. Google Search Central, "Google's Guide to Optimizing for Generative AI Features on Google Search", https://developers.google.com/search/docs/appearance/ai-features
1. Google, "Google I/O 2024: New generative AI experiences in Search", https://blog.google/products/search/generative-ai-google-search-may-2024/
1. Google Search Console Help, "URL Inspection tool", https://support.google.com/webmasters/answer/9012289
1. OpenAI API Docs, "Web search tool guide", https://platform.openai.com/docs/guides/tools-web-search
1. OpenAI, "Introducing ChatGPT search", https://openai.com/index/introducing-chatgpt-search/
1. Perplexity Docs, "Getting Started Overview", https://docs.perplexity.ai/getting-started/overview
1. Google AI for Developers, "Gemini API Models", https://ai.google.dev/gemini-api/docs/models
1. Google AI for Developers, "Grounding with Google Search", https://ai.google.dev/gemini-api/docs/google-search
1. Microsoft Learn, "What is Microsoft Copilot?", https://learn.microsoft.com/en-us/copilot/overview
1. Microsoft Learn, "What is the Bing Web Search API?", https://learn.microsoft.com/en-us/bing/search-apis/bing-web-search/overview
1. Reddit Inc., "Corporate Overview", https://redditinc.com/
1. arXiv:2610.15033, "What Drives AI Citations? Content, Retrieval and Model Knowledge in Generative Engine Optimization", `2026-10`, https://arxiv.org/abs/2610.15033
1. arXiv:2604.25707, "From Citation Selection to Citation Absorption: A Measurement Framework for Generative Engine Optimization", `2026-04`, https://arxiv.org/abs/2604.25707
1. Zapier, "Automate AI Workflows, Agents, and Apps", https://zapier.com/
1. Ahrefs, "The 50 Most-Cited Websites in Google AI Overviews (November 2026)", `2026-11`, https://ahrefs.com/blog/most-cited-domains-ai-overviews/
1. EveryInfra, "OpenAPI 3.1 Specification", verified `2026-12-22`, https://api.everyinfra.com/openapi.json
1. EveryInfra, "AI Answers Capability Catalog (`ai_answers/answer`)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/social/catalog?platform=ai_answers
1. EveryInfra, "Live Platform Catalog Stats (`145` platforms / `1,269` capabilities / `17` search tools)", verified `2026-12-22`, https://api.everyinfra.com/api/v1/stats.json
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. Python Software Foundation, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Read the complete interactive charts and test live endpoints across **`145` platforms (`1,269` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [中文版](https://everyinfra.com/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [Español](https://everyinfra.com/es/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [日本語](https://everyinfra.com/ja/blog/ai-search-citations-6-engines-100-prompts-study?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
- [Free Companion Tool: Free AI Visibility & Citation Checker](https://everyinfra.com/en/free-tools/ai-visibility-checker?ref=c1-hashnode-b-b3)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3) | [Get API Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-b-b3)
