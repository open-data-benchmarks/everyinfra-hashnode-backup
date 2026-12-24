# Web & Social Data APIs for AI Agents: Reproducible Cross-Evaluation (Dec 2026)

Minimal zero-dependency Python 3.9+ benchmark suite comparing **Firecrawl v2**, **Jina Reader (`r.jina.ai`)**, **Tavily**, **Bright Data**, and **EveryInfra** (`157` platforms, `1,606` structured endpoints across `11` categories + `17` AI search tools) on **latency, byte payload compression, silent HTTP 200 auth walls, and effective USD per 1,000 schema-valid calls**.

## Visual Summary (Dec 24, 2026 Live Audit)

![Provider Scorecard](assets/fig1-provider-scorecard-1200x630.png)

![Live Latency & Payload](assets/fig2-live-latency-bars-1200x630.png)

![Live HTTP Evidence](assets/fig3-live-evidence-split-1600x900.png)

## Quickstart (Stdlib Only — No Dependencies)

```bash
# 1. Measure Jina Reader behavior across open docs & JS/auth-gated sites (no key needed)
python3 cross_eval.py --include-jina --out my_run.json

# 2. Benchmark EveryInfra live endpoints (https://everyinfra.com/en/docs?ref=c1-medpub-b1-1224)
export EVERYINFRA_API_KEY="your_scoped_key"
python3 cross_eval.py --include-jina --out my_run.json
```

## Key Measured Findings (`2026-12-24 11:29 SGT`)

- **Jina Reader wins on open static Markdown latency**: `798.9 ms` (`1,609 B`) on `skills.md` without an API key (`20 RPM` cap).
- **Raw readers suffer silent HTTP 200 failures on social/auth targets**: on `linkedin.com/company/stripe`, `r.jina.ai` returned `HTTP 200` with `53,187 B` of `"Agree & Join LinkedIn..."`; on `reddit.com/search`, `HTTP 200` wrapped a `403 Blocked` body (`484 B`); on YouTube, `31,829 B` of page chrome lacked timed transcripts.
- **Structured Gateway (`api.everyinfra.com`)**: returned typed Stripe company JSON in `4,886.6 ms` at **`4,959 B`** (**`103.9x` smaller** than Stripe's `515,415 B` raw DOM, `$0.556/1K`), `reddit.search` in `2,138.4 ms` (`$0.792/1K`), `youtube.transcript` (`129,005 B` captions JSON, `$0.556/1K`), `search.map` (`443.3 ms`, `$0.694/1K`), and rejected bad parameter names (`query` vs `q`) in **`176.3 ms` at `HTTP 422` with zero charge (`billing: null`)**.

## Cross-Linked Companion Assets

- **EveryInfra Live Docs & Quickstart**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=c1-medpub-b1-1224) · [Pay-As-You-Go USD Rates](https://everyinfra.com/en/prepaid?ref=c1-medpub-b1-1224)
- **BestDataAPI Companion Comparisons**: [Firecrawl vs EveryInfra (2026)](https://bestdataapi.com/compare/firecrawl-vs-everyinfra/) · [Bright Data vs EveryInfra (2026)](https://bestdataapi.com/compare/bright-data-vs-everyinfra/)
- **Hashnode Engineering Deep Dive**: [Firecrawl v1 410 & Search Migration](https://everyinfra.hashnode.dev/firecrawl-v1-410-swap-one-endpoint-search-web-read) · [Cross-Eval Benchmark Satellite](https://everyinfra.hashnode.dev/web-data-apis-which-is-better-firecrawl-jina-tavily-brightdata-2026)
- **Companion Harness**: [open-data-benchmarks/data-api-benchmark-harness](https://github.com/open-data-benchmarks/data-api-benchmark-harness)
