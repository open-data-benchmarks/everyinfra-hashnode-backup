---
title: "Pydantic AI MCP Guide: v2.83.0 Data & Guardrails"
slug: pydanticai-everyinfra-mcp-guide
canonical_url: https://everyinfra.com/en/blog/pydanticai-everyinfra-mcp-guide
hashnode_url: https://everyinfra.hashnode.dev/pydanticai-everyinfra-mcp-guide
synced_at: 2026-12-27T02:18:04+08:00
---

> **Verified Platform Baseline (`2026-12-26` · `176` Platforms / `1,820` Capabilities [`Data APIs 156/1,751 · SEO / GEO 20/69`] · `17` AI Search Tools):**  
> `$0/mo` flat USD Pay-As-You-Go · **Failed synchronous calls are not charged** · Year-End Top-Up Bonus (`+5pp`, Dec 25, 2026 – Jan 3, 2027): `$100 + $15` · `$500 + $100` · `$1,000 + $250` · `$3,000 + $900` · `$5,000 + $1,750` (non-expiring principal + bonus).  
> Quick Start: [**Open Console (`/app`)**](https://everyinfra.com/app?ref=c1-hashnode-c-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) · [**API Docs (`/en/docs`)**](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) · [**USD Pricing (`/en/pricing`)**](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)

> EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription.

**TL;DR:** Benchmark PydanticAI v2.83.0 with EveryInfra MCP: live field coverage, 'none' authority framing, ToolOutputLimits spills, and Pydantic v2 validation.

| Golden Set Probe (`2026-12-19 22:45 SGT`) | HTTP Status | Field Non-Empty Rate | False-Charge Rate | Live Latency | `billing.charged_usd` |
| --- | --- | --- | --- | --- | --- |
| `MCP POST /mcp` (`tools/list` catalog check) | **`200`** | `10/10` tool definitions (`13,994B`) | `0%` (keyless read-only) | **`0.151s`** | **`$0.000000`** |
| `trustpilot/reviews` (`supabase.com` · `20` items) | **`200`** | `rating` `20/20` · `text` `20/20` | `0%` (zero stub rows) | **`2.398s`** | **`$0.001389`** |
| `amazon/reviews` (`dp/B09B8V1LZ3` · `10` items) | **`200`** | `rating` `10/10` · `text` `10/10` | `0%` (full review body) | **`16.944s`** | **`$0.001389`** |
| `amazon/search` (`mechanical keyboard` · `10` items) | **`200`** | `rating` `10/10` · `price` `9/10` | `0%` (`1` variant null price) | **`17.594s`** | **`$0.002236`** |
| `telegram/channel_posts` (`telegram` · `20` items) | **`200`** | `text` `20/20` · `url` `20/20` | `0%` (all timestamps set) | **`1.310s`** | **`$0.000556`** |
| `youtube/transcript` (`aircAruvnKk` · `50.9KB`) | **`200`** | Full `text` + `segments` | `0%` (triggers `Spill` guard) | **`5.229s`** | **`$0.000556`** |
| `400 unknown` / `422 missing` (guard probes) | **`400` / `422`** | Returns `did_you_mean` / `example` | **`0%`** (rejected before queue) | **`0.204s` / `0.170s`** | **`$0.000000`** |

Connecting a typed Python agent framework to live web and social data endpoints typically breaks in four predictable ways: unisolated tool descriptions and server instructions leaking prompt injections into system context, multi-kilobyte transcripts and review batches overflowing message history, parameter guesswork or empty results burning through model request quotas, and strict downstream `BaseModel` validation failing whenever a marketplace item omits a single nullable attribute such as `price`. On `2026-12-19` at `13:25:09Z`, the [PydanticAI `v2.83.0` release](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0) shipped a cohesive set of runtime controls directly addressing each failure mode: support for Google's `gemini-helium` model launched the day before (`2026-12-18`) on both `GoogleModel` and `GoogleInteractionsModel` ([`#18650`](https://github.com/pydantic/pydantic-ai/pull/18650)), single bridge-tool encapsulation for MCP servers lowered to `'none'` authority with catalogs framed as data ([`#14985`](https://github.com/pydantic/pydantic-ai/pull/14985)), shared `request_limit` accounting across model calls and MCP sampling ([`#18372`](https://github.com/pydantic/pydantic-ai/pull/18372)), and OpenTelemetry trace telemetry whenever `ToolOutputLimits` condenses a large result ([`#13151`](https://github.com/pydantic/pydantic-ai/pull/13151)). Between `22:45` and `22:47` SGT on `2026-12-19`, we ran a nine-probe Golden Set evaluation against the [EveryInfra Remote MCP service](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and data endpoints to measure column-by-column field coverage, `'none'`-authority framing behavior, and zero-dollar validation boundaries in production.

> [!KEY] - **Authority Isolation Against Tool-Catalog Injection**: Calling `.with_authority('none')` on EveryInfra's [MCP Capability](https://pydantic.dev/docs/ai/capabilities/mcp/) (`#14985`) removes all `10` raw tool schemas from trusted instruction space, exposes a single framework-authored bridge tool (`call_mcp_6c48f2e7_tool`, derived from the SHA-256 prefix of capability `id='everyinfra'`), and delivers the `13,994`-byte catalog inside a `<pyai:data>` block so remote text stays strictly informational. - **Lossless Spill Protection Above 10,000 Characters**: In live testing, `youtube/transcript` returned **`50,859` bytes**, `trustpilot/reviews` returned **`25,528` bytes**, and `amazon/reviews` returned **`22,979` bytes**—every single one exceeding the default `10,000`-character band in [ToolOutputLimits](https://pydantic.dev/docs/ai/harness/tool-output-limits/). Using `Spill` instead of bare `Truncate` persists full JSON intact in `.pydantic-ai-harness/tool-output/`, records `pydantic_ai.tool_output_limits.action="spill"` on the `execute_tool` span (`#13151`), and leaves `ModelRetry` errors completely untouched. - **Nullable Schema Tolerance & Guarded Quotas**: Our `amazon/search` probe achieved `10/10` on `rating` and `asin` while recording `9/10` on `price` because one variant listing carried no direct price, confirming that downstream models need `price: float | None = None`. Paired with `$0.000000` handling on `400 did_you_mean`, `422 missing_param`, `403 scope_denied`, and failed synchronous calls settle at `$0`, agents self-heal without squandering API balance or `UsageLimits(request_limit=...)` steps. (pre-Dec 23 probe)

![PydanticAI v2.83.0 and EveryInfra MCP control flow chart: on the left, a PydanticAI v2.83.0 Agent running gemini-helium (#18650) enforces shared UsageLimits(request_limit) across model and MCP sampling calls (#18372); upper Path A uses MCP(...).with_authority('none') (#14985) to route all 10 tools behind one call_mcp_6c48f2e7_tool bridge with the catalog framed in <pyai:data>; lower Path B uses MCPToolset over Streamable HTTP (/mcp) paired with ToolOutputLimits Spill above 10,000 characters and trace span telemetry (#13151); both paths converge on EveryInfra's stateless 400/422/$0 refund boundary and Pydantic v2 BaseModel validation plus Pydantic Evals regression scoring.](https://everyinfra.com/articles/pydanticai-everyinfra-mcp-guide/fig-03-pydanticai-authority-flow.en.light.svg)

*Layered control plane: untrusted MCP catalogs isolate inside #14985 data frames, oversized JSON spills safely via ToolOutputLimits, and malformed requests fail fast at $0.*

---

## Column-by-Column Field Coverage: `price`, `rating`, `transcript`, and `text`

Checking only for `HTTP 200` status codes masks silent extraction rot in production pipelines. Web scrapers routinely return `200 OK` payloads containing empty strings or null fields after a target layout shift, causing strict [Pydantic v2.14.4](https://github.com/pydantic/pydantic/releases/tag/v2.14.4) `BaseModel` parsers downstream to throw `ValidationError` only after inference tokens have already been spent. To ground schema design in observed production telemetry, we executed concurrent Golden Set probes between `22:45` and `22:47` SGT on `2026-12-19` across merchant reviews, marketplace product search, channel feeds, and video transcripts, inspecting every column for non-empty completion, payload byte size, and exact USD billing.

Live gateway metadata from [EveryInfra Stats](https://api.everyinfra.com/api/v1/stats.json) confirms **`121` active platforms, `873` structured data capabilities, and `17` search tools** served under uniform parameter rules documented in the [compact capability catalog](https://api.everyinfra.com/api/v1/social/catalog?compact=1) and public [OpenAPI specification](https://api.everyinfra.com/openapi.json). The five high-frequency capabilities audited in our Golden Set scored as follows:

1. **Merchant Reviews via [`trustpilot/reviews`](https://everyinfra.com/en/trustpilot-api/reviews?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)** (full endpoint list on [Trustpilot API](https://everyinfra.com/en/trustpilot-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)): We probed full `20`-review pages for both `supabase.com` and `pipedrive.com`. On `supabase.com`, EveryInfra responded in **`2.398` seconds** with `25,528` bytes and settled **`$0.001389`** (`$1.3889 / 1K`), delivering **`20/20` non-empty completion** across all `11` core columns: `id`, `url`, `title`, `text`, `rating`, `language`, `is_verified`, `country`, `author_review_count`, `posted_at`, and `rating_scale`. On `pipedrive.com`, the `11.290`-second response (`35,249` bytes, also `$0.001389`) likewise returned `20/20` populated records extending through `2026-12-18`.
1. **E-Commerce Reviews & Product Listings via [`amazon/reviews`](https://everyinfra.com/en/amazon-api/reviews?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), `amazon/search`, and `amazon/profile`** (see [Amazon API](https://everyinfra.com/en/amazon-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)): Querying `amazon/reviews` for ASIN `B09B8V1LZ3` completed in `16.944` seconds (`22,979` bytes, `$0.001389`, containing verified purchase entries dated `2026-12-13`), returning **`10/10` non-empty values** for `url`, `title`, `text`, `rating`, `country`, `posted_at`, and `rating_scale`. Running `amazon/search` (`keyword="mechanical keyboard"`) took `17.594` seconds for `10` product rows at `$0.002236` (`rows_per_unit=10`): `asin`, `title`, `rating`, and `url` hit `10/10`, whereas **`price` and `currency` scored `9/10`** because one multi-variant or out-of-stock listing returned `null` for direct price. Following up with `amazon/profile` on the same ASIN (`7.684` seconds, `$0.001389`) returned populated `price`, `currency`, `rating`, and `rating_count` fields, demonstrating why search-list models must treat `price` as nullable rather than required.
1. **Long-Form Video & Short-Form Captions via [`youtube/transcript`](https://everyinfra.com/en/youtube-api/transcript?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and `tiktok/transcript`** (video catalog on [YouTube API](https://everyinfra.com/en/youtube-api?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)): Fetching the transcript for `aircAruvnKk` took **`5.229` seconds**, returned **`50,859` bytes**, and billed **`$0.000556`** (`$0.5556 / 1K`), populating `id`, `url`, `title`, `text`, `segments`, and `language` completely. Across invalid-input probes (`422 missing_param` / `400 unknown_capability`), failed synchronous calls settle at **`$0.000000`**, preventing silent billing waste.
1. **Messaging Channel Posts via [`telegram/channel_posts`](https://everyinfra.com/en/telegram-api/channel_posts?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)**: Reading `@telegram` completed in **`1.310` seconds** across `20` messages (`16,180` bytes, `$0.000556`), delivering **`20/20` non-empty completion** for `id`, `url`, `text`, and `posted_at`, alongside `view_count` and `link_preview_url` metadata.

![Live Golden Set and PydanticAI v2.83.0 telemetry receipt board captured at 2026-12-19 22:45-22:47 SGT: top-left panel confirms MCP tools/list returned 10 tools in 13,994 bytes at 0.151s wrapped behind #14985 bridge tool call_mcp_6c48f2e7_tool; top-right panel audits column-level non-empty rates across trustpilot/reviews (20/20), amazon/reviews (10/10), amazon/search (10/10 rating and 9/10 price), telegram/channel_posts (20/20), and youtube/transcript (50,859 bytes); bottom-left panel records $0.000000 billing on 400 unknown_capability, 422 missing_param, within 0.17s at $0; bottom-right panel shows ToolOutputLimits Spill at 10,000 characters emitting pydantic_ai.tool_output_limits.action="spill" and optional Pydantic v2 price tolerance. (pre-Dec 23 probe)](https://everyinfra.com/articles/pydanticai-everyinfra-mcp-guide/img-01-pydanticai-golden-set.webp)

*2026-12-19 22:45 SGT Golden Set verification board: field coverage, $0 guardrail responses, and Harness spill telemetry verified on live traffic.* [EveryInfra Live API & Remote MCP Telemetry · 2026-12-19 22:45 SGT](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)

The matrix below maps every audited field column against observed Golden Set completion rates and the corresponding `Pydantic v2` typing rule:

| Core Field Column | `trustpilot/reviews` (`20` rows) | `amazon/reviews` (`10` rows) | `amazon/search` (`10` rows) | `telegram/channel_posts` (`20` rows) | `youtube/transcript` (`1` video) | Downstream Pydantic v2 Schema Rule |
| --- | --- | --- | --- | --- | --- | --- |
| **`text` / `transcript`** | **`20/20`** (`text`) | **`10/10`** (`text`) | `10/10` (`title`) | **`20/20`** (`text`) | Complete (`50.9KB` + `segments`) | Route responses over `10KB` through `ToolOutputLimits` `Spill` |
| **`rating` / `scale`** | **`20/20`** (`rating` + `rating_scale`) | **`10/10`** (`rating` + `rating_scale`) | **`10/10`** (`rating` + `rating_scale`) | N/A (channel feed) | N/A (captions) | Type as `Optional[float] = Field(default=None, ge=0, le=5)` |
| **`price` / `currency`** | N/A (merchant reviews) | N/A (review rows) | **`9/10`** (`1` variant null) | N/A (channel feed) | N/A (captions) | Must stay `price: Optional[float] = None`; never require non-null |
| **`url` / `id` / `posted_at`** | **`20/20`** populated | **`10/10`** (`url`/`posted_at`) | **`10/10`** (`asin`/`url`) | **`20/20`** populated | Complete (`id`/`url`/`posted_at`) | Normalize as `str` / `HttpUrl` keys for idempotent deduping |

![Bar chart comparing live Golden Set response payload sizes (KB) against the default ToolOutputLimits 10,000-character (~10 KB) spill line: captionless tiktok/transcript sits at 1.01 KB below the threshold, while MCP tools/list (13.99 KB), telegram/channel_posts (16.18 KB), amazon/reviews (22.98 KB), trustpilot/reviews (25.53 KB), and youtube/transcript (50.86 KB) all exceed the 10 KB band, proving Spill must replace raw Truncate to keep JSON valid. (pre-Dec 23 probe)](https://everyinfra.com/articles/pydanticai-everyinfra-mcp-guide/fig-01-pydanticai-golden-set-chart.en.light.svg)

*Live payload sizes vs. ToolOutputLimits threshold: five core capabilities exceed 10,000 characters on a single call, making lossless Spill mandatory for JSON integrity.*

![Horizontal bar chart showing live Golden Set probe latencies (seconds) for PydanticAI v2.83.0 against EveryInfra: MCP tools/list 0.151s ($0), 422 missing_param 0.170s ($0), 400 unknown_capability 0.204s ($0), telegram/channel_posts 1.310s ($0.00056), tiktok/transcript empty refund 1.392s ($0), trustpilot/reviews 2.398s ($0.00139), youtube/transcript 5.229s ($0.00056), and amazon/reviews 16.944s ($0.00139). (pre-Dec 23 probe)](https://everyinfra.com/articles/pydanticai-everyinfra-mcp-guide/fig-02-pydanticai-latency-bar-chart.en.light.svg)

*Latency vs. zero-charge guardrails: schema mistakes and discovery resolve in under 0.21 seconds at $0 before touching slow scrape queues.*

Two operational patterns stand out from the payload distribution and latency ladder. First, excluding captionless refunds (`1,008` bytes), every production response lands between **`13.99 KB` and `50.86 KB`**, meaning unguarded conversation history quickly multiplies input token consumption within two or three tool turns. Second, invalid capability guesses and parameter typos fail fast in **`0.15–0.20` seconds** at `$0`: sending `amazon/product` instead of `amazon/reviews` immediately returned `HTTP 400` in `0.204s` with `did_you_mean: ["product_stock"]` and all `17` valid actions, while passing `channel` instead of `username` to `telegram/channel_posts` returned `HTTP 422` in `0.170s` with a ready-to-run `"example"` payload. Heavy page scrapes concentrate in `amazon/reviews` (`16.944s`) and `amazon/search` (`17.594s`), where generous HTTP timeouts or `mode="async"` job polling keep agent loops responsive. For related multi-agent fan-out benchmarks, review our [Gemini Helium Remote MCP benchmarks](https://everyinfra.com/en/blog/gemini-helium-remote-mcp-parallel-data-tools?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and the [Web Data API Price Index](https://everyinfra.com/en/research/web-data-api-price-index?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3).

---

## `v2.83.0` Security & Truncation Rules: `#14985` `'none'` Authority & `ToolOutputLimits`

In earlier agent loops, connecting a remote MCP endpoint injected every server-authored tool description, JSON schema, and instruction string straight into the model's highest-privilege instruction prefix. When endpoints come from third-party catalogs or user-supplied configuration, unverified prose inside tool descriptions creates a prompt-injection vector while dozens of schemas inflate prefix tokens. Building on `v2.80.0` (`2026-12-09`) and `v2.82.0` (`2026-12-16`), `pydantic-ai v2.83.0` (`2026-12-19`) combines capability authority lowering, lossless spill tracing, and shared request budgets into a single composable architecture.

### Rule 1: `#14985` Single Bridge Tool & `<pyai:data>` Framing at `'none'` Authority

As documented in [PydanticAI MCP Capability](https://pydantic.dev/docs/ai/capabilities/mcp/), [`#14985`](https://github.com/pydantic/pydantic-ai/pull/14985), and [`#14477`](https://github.com/pydantic/pydantic-ai/pull/14477), wrapping EveryInfra's remote endpoint with `MCP('https://api.everyinfra.com/mcp', id='everyinfra', ...).with_authority('none')` triggers three protective transformations at runtime:

- **Single Framework-Authored Gate Tool**: Instead of exposing `everyinfra_call_api`, `everyinfra_search`, and the remaining `8` server tools directly, the model receives exactly one gate tool named **`call_mcp_6c48f2e7_tool`** (where `6c48f2e7` equals the first 8 hex characters of the SHA-256 hash of `id='everyinfra'`). Its description is written entirely by Pydantic AI rather than the remote server.
- **Catalog & Instructions Isolated Inside `<pyai:data>`**: The `13,994`-byte catalog and server guidance returned during EveryInfra's `/mcp` handshake render inside a `<pyai:data>` frame tagged with a no-authority notice (`#14477`). The model reads the catalog as inert reference data and invokes target actions by passing tool name plus raw JSON arguments through the gate tool. Policy hooks, `allowed_tools` filters, and `tool_calls_limit` keep matching the server's actual tool names; when human approval (`DeferredToolResults`) pauses a run, preserving `pydantic_ai.gated_invocation`, `pydantic_ai.gate_tool`, and `pydantic_ai.gate_namespace` in request metadata ensures safe resumption, while multi-server deployments using `tool_prefix` continue routing cleanly without invalidating prompt caches.
- **Compatibility with `GoogleModel`, `GoogleInteractionsModel`, and `CodeMode`**: Under [`#18650`](https://github.com/pydantic/pydantic-ai/pull/18650) and the [Google models guide](https://pydantic.dev/docs/ai/models/google/), `v2.83.0` supports `gemini-helium` across both `GoogleModel` and `GoogleInteractionsModel`. Keep two constraints in mind: provider-native `MCPServerTool` (`native=True`) requires `GoogleInteractionsModel` (`GoogleModel` raises an explicit hint to switch), and any `MCP` capability lowered to `'none'` or `'user'` disables provider-native MCP as well as `CodeMode` / `ToolBridge` execution (`run_code`), ensuring remote tool calls always pass through your local `MCPToolset` gate with credentials kept inside your own process. Custom `WrapperCapability` implementations must likewise clone modified tool definitions via `dataclasses.replace` so `description_authority` stays intact.

### Rule 2: `#13151` `ToolOutputLimits` Bands & OpenTelemetry Span Visibility

Shipped in [Pydantic AI Harness](https://pypi.org/project/pydantic-ai-harness/), `ToolOutputLimits` evaluates tool outputs once upon arrival and defaults to **`Spill(then=Truncate())`** at **`10,000` characters**. For structured data endpoints, bare `Truncate` creates avoidable damage: slicing a `50,859`-byte `youtube/transcript` or `25,528`-byte `trustpilot/reviews` payload mid-array leaves invalid JSON behind, pushing the model into wasteful retries. Configuring `Spill` writes the intact payload to `.pydantic-ai-harness/tool-output/` in the workspace and hands the model a compact handle, top-level schema sketch, and preview slice alongside `read_tool_result` and `grep_tool_result`.

With [`#13151`](https://github.com/pydantic/pydantic-ai/pull/13151), every reduction becomes observable directly on the `execute_tool` span via five attributes—`pydantic_ai.tool_output_limits.action`, `original_size`, `reduced_size`, `size_unit`, and `fallback_from` (plus `pydantic_ai.tool_output_limits.content.*` for separate text blocks). Chaining `Summarize(then=Spill(then=Truncate()))` logs fallback exceptions at `WARNING` on `pydantic_ai_harness.tool_output_limits` before gracefully stepping down. Crucially, the [ToolOutputLimits specification](https://pydantic.dev/docs/ai/harness/tool-output-limits/) exempts `ModelRetry` and raised tool exceptions entirely, guaranteeing EveryInfra's `400 did_you_mean` and `422 example` hints always arrive intact.

### Rule 3: `#18372` Shared `request_limit` & `#18418` / `#18435` Transport Hardening

Complex agent workflows can spawn MCP sampling requests (`sampling/createMessage`) or delegate runs sharing a parent `RunUsage`. In `v2.83.0`, [`#18372`](https://github.com/pydantic/pydantic-ai/pull/18372) reserves both model requests and concurrent MCP sampling calls against a single shared `UsageLimits(request_limit=...)`, raising `UsageLimitExceeded` before exceeding the ceiling. Companion fixes `#18418` (restricting config-file `MCP` `url` entries to `http(s)://` and requiring `MCP(local=MCPToolset('server.py'))` for scripts) and `#18435` (trimming `MCPToolset` HTTP connection error URLs to origin-only) protect secrets embedded in query strings or paths.

The runnable Python example below combines `'none'`-authority MCP gating, `ToolOutputLimits` `Spill` protection, `UsageLimits`, and `gemini-helium` ([model card](https://aistudio.google.com/docs/models/gemini-helium.md)):

```text
import asyncio
import os
from pydantic_ai import Agent, UsageLimits
from pydantic_ai.capabilities import LocalWorkspace, MCP
from pydantic_ai_harness import ToolOutputLimits
from pydantic_ai_harness.tool_output_limits import Band, Spill, Truncate

EVERYINFRA_KEY = os.environ["EVERYINFRA_API_KEY"]

# 1. Lower EveryInfra MCP to 'none' authority (#14985):
#    Exposes single bridge tool `call_mcp_6c48f2e7_tool` and frames catalog as <pyai:data>
everyinfra_mcp = MCP(
    "https://api.everyinfra.com/mcp",
    id="everyinfra",
    authorization_token=f"Bearer {EVERYINFRA_KEY}",
).with_authority("none")

# 2. Configure ToolOutputLimits (#13151):
#    Spill JSON payloads > 10,000 chars losslessly so youtube/transcript (50KB+) is never severed
output_guard = ToolOutputLimits(
    bands=[
        Band(over=10_000, action=Spill(then=Truncate(max_chars=4_000))),
    ]
)

# 3. Pair with gemini-helium (#18650) and shared request_limit (#18372)
agent = Agent(
    "google:gemini-helium",
    instructions=(
        "Use the MCP bridge tool to inspect capabilities first, then collect evidence. "
        "Read large spilled tool results selectively using read_tool_result or grep_tool_result."
    ),
    capabilities=[
        LocalWorkspace("."),
        everyinfra_mcp,
        output_guard,
    ],
)


async def run_guarded_research(brand_domain: str) -> str:
    result = await agent.run(
        f"Fetch 20 Trustpilot reviews for {brand_domain} and summarize recurring latency complaints.",
        usage_limits=UsageLimits(request_limit=12, tool_calls_limit=10),
    )
    return result.output


if __name__ == "__main__":
    print(asyncio.run(run_guarded_research("supabase.com")))
```

---

## Downstream `Pydantic v2` Validation & Typed `MCPToolset` Integration

Internal microservices with trusted endpoints often favor explicit lifecycle management and per-tenant HTTP headers over `'none'`-authority lowering. Following the [PydanticAI MCP Client documentation](https://pydantic.dev/docs/ai/mcp/client/), `MCPToolset` wraps [FastMCP `v4.2.10`](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.10) (`2026-12-15`) and the [MCP Python SDK `v2.4.0`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) (`2026-12-18`) over the standard [MCP Streamable HTTP transport](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports). Passing a `RunContext[Deps]` callback to `headers=` isolates each tenant's Bearer credential into its own MCP session, while `403 scope_denied` responses (`0.129s`, `$0` billed when a data-only subkey attempts a search call) prevent accidental cross-product billing.

On the economics side, [Pydantic AI on PyPI](https://pypi.org/project/pydantic-ai/) remains MIT-licensed open source, while model inference and live data calls follow usage pricing. Public `2026-12-19` rates for `gemini-helium` stand at `$1.50 / 1M` input tokens and `$7.50 / 1M` output tokens (including thinking tokens), while Google's native Search and Maps Grounding cost `$14.00 / 1K` calls beyond the `5,000/month` free pool with a `1,500/day` Search ceiling—verify current quotas and terms on Google's **official pricing** page. Routing extraction through EveryInfra's USD pay-as-you-go endpoints (see [transparent pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3) and [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3)) bills **`$0.5556 / 1K`** for `youtube/transcript` and `telegram/channel_posts`, **`$1.3889 / 1K`** for `trustpilot/reviews` and `amazon/reviews`, and **`$2.2361 / 1K`** for `amazon/search`, while failed synchronous calls (including `400`/`422`/`403`/`503` guardrails) are not charged (`$0.000000`). Across `1,000` monthly brand-monitoring runs (`1` transcript, `1` Trustpilot page, `1` Telegram feed, and `1` Amazon search per run), EveryInfra data charges total **`$4.74`**, and spilling `25KB–50KB` payloads keeps `gemini-helium` token intake compact (estimated `4K` input tokens = `$6.00` + `1.5K` output tokens = `$11.25` for roughly `$21.99` end-to-end without daily caps).

The snippet below wires per-tenant `MCPToolset` headers, tolerant `Pydantic v2` models allowing `9/10` nullable `price` rows, and `ModelRetry` recovery on empty outputs:

```text
import asyncio
import json
import os
from dataclasses import dataclass
from pydantic import BaseModel, Field, ValidationError
from pydantic_ai import Agent, ModelRetry, RunContext
from pydantic_ai.mcp import MCPToolset


@dataclass
class TenantDeps:
    everyinfra_token: str


class GoldenProductItem(BaseModel):
    asin: str
    title: str
    url: str
    rating: float | None = Field(default=None, ge=0.0, le=5.0)
    # amazon/search showed 9/10 price coverage in live test; keep price optional
    price: float | None = Field(default=None, ge=0.0)
    currency: str | None = None


class MarketBrief(BaseModel):
    platform: str
    items_checked: int = Field(ge=1)
    priced_items: int = Field(ge=0)
    products: list[GoldenProductItem]
    billing_note: str


def tenant_headers(ctx: RunContext[TenantDeps]) -> dict[str, str]:
    return {"Authorization": f"Bearer {ctx.deps.everyinfra_token}"}


# Typed MCPToolset over Streamable HTTP (https://ai.pydantic.dev/mcp/client/)
everyinfra_toolset = MCPToolset(
    "https://api.everyinfra.com/mcp",
    headers=tenant_headers,
)

analyst_agent = Agent(
    "google-interactions:gemini-helium",
    deps_type=TenantDeps,
    output_type=MarketBrief,
    toolsets=[everyinfra_toolset],
    instructions=(
        "Call `everyinfra_call_api` to inspect Amazon search or Trustpilot reviews. "
        "If an error response includes `did_you_mean` or `example`, adjust arguments immediately."
    ),
)


@analyst_agent.output_validator
def check_non_empty_coverage(ctx: RunContext[TenantDeps], out: MarketBrief) -> MarketBrief:
    if not out.products:
        raise ModelRetry("Returned products list cannot be empty; check tool arguments or example.")
    return out


def parse_raw_amazon_search(payload_json: str) -> list[GoldenProductItem]:
    """Local defensive parser tolerating null prices while catching structural breaks."""
    raw = json.loads(payload_json)
    if "error" in raw:
        err = raw["error"]
        raise ValueError(f"{err.get('code')}: {err.get('message')} | fix={err.get('example') or err.get('did_you_mean')}")
    parsed: list[GoldenProductItem] = []
    for row in raw.get("results") or []:
        try:
            parsed.append(GoldenProductItem.model_validate(row))
        except ValidationError:
            continue
    return parsed


async def main() -> None:
    deps = TenantDeps(everyinfra_token=os.environ["EVERYINFRA_API_KEY"])
    async with analyst_agent:
        res = await analyst_agent.run(
            "Search Amazon for 'mechanical keyboard' and extract structured items.",
            deps=deps,
        )
        print(res.output.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
```

---

## Pydantic Evals Golden Dataset & Read-Only Catalog Discovery Commands

Before shipping SDK upgrades to production, turn your Golden Set assertions into a repeatable regression suite with [Pydantic Evals](https://pydantic.dev/docs/ai/evals/quick-start/) so every CI run verifies non-empty counts, nullable field handling, and zero-charge guard compliance automatically.

```text
import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import Evaluator, EvaluatorContext

EVERYINFRA_KEY = os.environ["EVERYINFRA_API_KEY"]


@dataclass
class ProbeSpec:
    platform: str
    action: str
    params: dict
    expect_status: int
    expect_charged: bool


class GoldenCoverageEvaluator(Evaluator[ProbeSpec, dict]):
    def evaluate(self, ctx: EvaluatorContext[ProbeSpec, dict]) -> dict[str, bool]:
        out = ctx.output
        status_ok = out.get("status") == ctx.inputs.expect_status
        billing = out.get("billing") or {}
        charge_ok = bool(billing.get("charged", False)) == ctx.inputs.expect_charged
        return {"status_match": status_ok, "billing_guard_ok": charge_ok}


def run_probe_sync(spec: ProbeSpec) -> dict:
    req = urllib.request.Request(
        "https://api.everyinfra.com/api/v1/social",
        data=json.dumps({"platform": spec.platform, "action": spec.action, "params": spec.params}).encode(),
        headers={"Authorization": f"Bearer {EVERYINFRA_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = json.loads(r.read().decode())
            return {"status": r.status, "billing": body.get("billing"), "count": len(body.get("results") or [])}
    except urllib.error.HTTPError as e:
        body = json.loads(e.read().decode())
        return {"status": e.code, "billing": None, "error": body.get("error")}


golden_dataset = Dataset(
    name="everyinfra_pydanticai_golden_set",
    cases=[
        Case(
            name="trustpilot_supabase",
            inputs=ProbeSpec("trustpilot", "reviews", {"company": "supabase.com"}, 200, True),
        ),
        Case(
            name="tiktok_captionless_refund",
            inputs=ProbeSpec("tiktok", "transcript", {"url": "https://www.tiktok.com/@tiktok/video/7106594312292453675"}, 200, False),
        ),
        Case(
            name="telegram_422_missing_param",
            inputs=ProbeSpec("telegram", "channel_posts", {"channel": "telegram"}, 422, False),
        ),
    ],
    evaluators=[GoldenCoverageEvaluator()],
)

if __name__ == "__main__":
    report = golden_dataset.evaluate_sync(run_probe_sync)
    report.print()
```

Prior to launching automated pipelines, inspect live schemas, uniform USD pricing and top-up bonus tiers, and the `13,994`-byte MCP catalog using three keyless discovery commands alongside the official [ai.pydantic.dev/mcp/client](https://ai.pydantic.dev/mcp/client/) guide and EveryInfra [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3):

```bash
# 1. Inspect live platform counts, uniform USD rates, and top-up bonus tiers (176 platforms / 1,820 capabilities (Data APIs 156/1,751 · SEO / GEO 20/69) / 17 AI search tools)
curl -s https://api.everyinfra.com/api/v1/stats.json

# 2. Check required parameters and per-1K USD rates for a target platform
curl -s "https://api.everyinfra.com/api/v1/social/catalog?platform=trustpilot"

# 3. Verify Streamable HTTP /mcp tools/list payload size without credentials (13,994 bytes / 10 tools)
curl -s -X POST https://api.everyinfra.com/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

To wire this setup into your own codebase, provision a key on the [EveryInfra Remote MCP service](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), review uniform per-endpoint USD rates and single-transaction top-up bonus tiers (`+$15` on `$100` up to `+$1,750` on `$5,000`, Holiday `+5pp` Dec 25, 2026 – Jan 3, 2027) on [transparent pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3), and cross-check async polling schemas in [Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3).

---

## Frequently Asked Questions

### When should you choose `MCP(...).with_authority('none')` over `MCPToolset`?

Choose `MCP(...).with_authority('none')` whenever tool configs originate from user-supplied files, public registries, or multi-tenant environments where external tool prose should never enter high-privilege instructions. Pick `MCPToolset` directly inside trusted backend services when you want typed FastMCP client lifecycles, custom OAuth handling, or per-user `headers` callbacks.

### Why does `MCP(...).with_authority('none')` expose only `call_mcp_<hash>_tool` in `v2.83.0`?

Because remote servers author their own tool descriptions and `instructions`, PR `#14985` lowers untrusted servers to a single framework-described bridge tool and renders their tool catalog inside `<pyai:data>` frames, cutting off instruction injection paths while keeping `allowed_tools` and approval hooks intact.

### Why does `Truncate` alone break `youtube/transcript` and `trustpilot/reviews`?

In our `2026-12-19` telemetry, `youtube/transcript` produced `50,859` bytes and `trustpilot/reviews` produced `25,528` bytes—well above the default `10,000`-character `ToolOutputLimits` ceiling. Hard-chopping JSON in half breaks syntax and triggers retries; `Spill` saves complete JSON losslessly while `#13151` logs exact reduction metrics on `execute_tool` spans.

### Will an occasional missing `price` in `amazon/search` crash Pydantic v2 parsing?

Only if `price` is declared as a non-nullable `float`. Because live `amazon/search` returned `10/10` ratings alongside `9/10` prices, modeling `price: float | None = None` handles out-of-stock or range-priced variants cleanly while `amazon/profile` supplies full SKU detail when needed.

Verification note: PydanticAI `v2.83.0` features and dependency release notes were verified against official repositories and docs on `2026-12-19`; EveryInfra Golden Set coverage, latency, and USD billing figures were captured via live gateway probes at `2026-12-19 22:45–22:47 SGT`, with human review and AI-assisted editing and formatting.

## References

1. Pydantic AI, "Release v2.83.0 (`2026-12-19`): `#18650`, `#14985`, `#18372`, `#13151`", `2026-12-19`, [https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0)
1. Pydantic AI, "PR #14985: Call an MCP server at 'none' authority through one bridge tool per server", `2026-12-19`, [https://github.com/pydantic/pydantic-ai/pull/14985](https://github.com/pydantic/pydantic-ai/pull/14985)
1. Pydantic AI, "PR #18650: Support gemini-helium on GoogleModel and GoogleInteractionsModel", `2026-12-19`, [https://github.com/pydantic/pydantic-ai/pull/18650](https://github.com/pydantic/pydantic-ai/pull/18650)
1. Pydantic AI, "PR #18372: Reserve model requests and MCP sampling requests against a shared request_limit", `2026-12-19`, [https://github.com/pydantic/pydantic-ai/pull/18372](https://github.com/pydantic/pydantic-ai/pull/18372)
1. Pydantic AI, "PR #13151: Show in traces when ToolOutputLimits shortens a tool result", `2026-12-19`, [https://github.com/pydantic/pydantic-ai/pull/13151](https://github.com/pydantic/pydantic-ai/pull/13151)
1. Pydantic AI Docs, "MCP Client (`MCPToolset`, Streamable HTTP, StdioTransport, per-user headers)", `2026-12-19`, [https://pydantic.dev/docs/ai/mcp/client/](https://pydantic.dev/docs/ai/mcp/client/)
1. Pydantic AI Docs, "MCP Capability (`with_authority('none')`, `call_mcp_<hash>_tool`, `tool_prefix`)", `2026-12-19`, [https://pydantic.dev/docs/ai/capabilities/mcp/](https://pydantic.dev/docs/ai/capabilities/mcp/)
1. Pydantic AI Harness Docs, "Tool Output Limits (`Spill`, `Truncate`, `Summarize`, Trace Telemetry)", `2026-12-19`, [https://pydantic.dev/docs/ai/harness/tool-output-limits/](https://pydantic.dev/docs/ai/harness/tool-output-limits/)
1. Pydantic AI Docs, "Google Models (`GoogleModel` vs `GoogleInteractionsModel`)", `2026-12-19`, [https://pydantic.dev/docs/ai/models/google/](https://pydantic.dev/docs/ai/models/google/)
1. Pydantic Evals Docs, "Quick Start (`Dataset`, `Case`, `Evaluator`)", `2026-12-19`, [https://pydantic.dev/docs/ai/evals/quick-start/](https://pydantic.dev/docs/ai/evals/quick-start/)
1. Pydantic, "Release v2.14.4 (`2026-11-19`)", `2026-11-19`, [https://github.com/pydantic/pydantic/releases/tag/v2.14.4](https://github.com/pydantic/pydantic/releases/tag/v2.14.4)
1. FastMCP, "Release v4.2.10 (`2026-12-15`)", `2026-12-15`, [https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.10](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.10)
1. Model Context Protocol Python SDK, "Release v2.4.0 (`2026-12-18`)", `2026-12-18`, [https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0)
1. Google AI Studio, "Gemini Helium (`gemini-helium`) Model Card & Grounding Pricing", `2026-12-18`, [https://aistudio.google.com/docs/models/gemini-helium.md](https://aistudio.google.com/docs/models/gemini-helium.md)
1. EveryInfra, "Public Platform Statistics & Top-Up Bonus Tiers (`GET /api/v1/stats.json`)", `2026-12-19`, [https://api.everyinfra.com/api/v1/stats.json](https://api.everyinfra.com/api/v1/stats.json)

---

*Originally published on the EveryInfra blog: [Pydantic AI MCP Guide: v2.83.0 Data & Guardrails](https://everyinfra.com/en/blog/pydanticai-everyinfra-mcp-guide). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

**Compare live schemas & USD rates:** [Open Trustpilot](https://everyinfra.com/en/trustpilot-api/reviews?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3&utm_content=bottom) · [Prepaid USD Access ($0/mo)](https://everyinfra.com/en/prepaid?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-c-b3&utm_content=bottom)

---

### Deploy with EveryInfra (`176` Platforms / `1,820` Capabilities + `17` AI Search Tools)

- **Canonical Original:** [Pydantic AI MCP Guide: v2.83.0 Data & Guardrails](https://everyinfra.com/en/blog/pydanticai-everyinfra-mcp-guide?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)
- **Billing & Safeguards:** `$0/mo` Pay-As-You-Go in USD; **Failed synchronous calls are not charged**; Year-End Holiday Top-Up Bonus (`Dec 25, 2026 – Jan 3, 2027`, `+5pp` on every tier): `$100+$15` · `$500+$100` · `$1,000+$250` · `$3,000+$900` · `$5,000+$1,750`
- **Links:** [Generate Bearer Key (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b3&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3) | [API Documentation (`/en/docs`)](https://everyinfra.com/en/docs?ref=c1-hashnode-c-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-c-b3)
