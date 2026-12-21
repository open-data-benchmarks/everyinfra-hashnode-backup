---
title: "MCP 2026-07-28 Spec Audit: 30 Live Probing Checks"
slug: mcp-2026-spec-production-readiness
canonical_url: https://everyinfra.com/en/blog/mcp-2026-spec-production-readiness
hashnode_url: https://everyinfra.hashnode.dev/mcp-2026-spec-production-readiness
synced_at: 2026-12-22T00:14:26+08:00
---

**Protocol Readiness TL;DR:** EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription. When validating MCP servers built for the `2026-07-28` specification (`server/discover`, `-32020` header/body parity checks, and stateless `job_id` polling), 38 protocol/error checks cost **`$0`** while live data `tools/call` probes totaled `$0.011805` (`0.11s` 4xx median vs `0.73s` paid calls). Review the [EveryInfra MCP Server Integration Guide](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) before shipping production agent connectors.

> The returned counts, charges and cost per 1,000 items in this article were measured before 2026-11-30, when one call with `limit` could return many items for a single charge. Since 2026-11-30, list endpoints return one page per call and bill per page; page size and price are on each endpoint's docs page and in the endpoint catalog.

On November 9, 2026, the current MCP spec version is still 2026-07-28. Under SEP-3398, merged on October 27, the next version moves to late March 2027. Since September, the spec did not change much. The implementations changed.

On November 9, we checked 30 protocol behaviors of the EveryInfra remote MCP endpoint `https://api.everyinfra.com/mcp` against the spec text. 2 of them fall into a case that the spec does not define. In this case, the header has an old version and the body `_meta` has the new version. The TypeScript SDK handles the same case in the opposite way. For the practical part only, go to the section "An MCP integration verification checklist you can copy." That table has the 30 checks, with one curl command in each row. Change the address to your own server. Then run the commands.

> **Key points**
>
> - The current MCP spec is still 2026-07-28, and SEP-3398 moves the next release to late March 2027.
> - 8 of the last 100 items in the spec repository say that the spec text has a gap or is ambiguous.
> - 14 of the last 100 items in the TypeScript SDK repository are about routing old and new versions.
> - Our 30 protocol checks: 26 conform, 2 are lenient but allowed, and 2 hit a case the spec does not define.
> - Public reports show 2026-07-28 feature gaps in the claude.ai connector and in Claude Code, so test per client and per feature.
> - 13 of 51 requests were charged ($0.011805 in total), and no error or empty result was charged.

This article replaces our September 5, 2026 article with the same URL. That article made three claims. A published spec does not mean that a service has migrated. A roadmap item is not a usable feature. Integration verification must check the version, the permissions, and the business result as separate items. All three claims are still correct, and we keep them here.

Two parts are out of date. The first article only explained what the spec said, with no tests. It also said that the changes did "not mean EveryInfra has shipped them," because nobody had tested our endpoint against 2026-07-28 at that time. Two months later, we can answer that question with real requests. Every statement in this article about the EveryInfra endpoint comes from raw responses that we recorded on November 9.

![Illustration of three clear glass layers, one above the other like floors of a building. The layers hold three objects (plugs and cables for the protocol, a turnstile with a badge reader for identity, a desk with a stamped document and a teal coin tray for the result and the charge). One vertical light beam goes through all three layers.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/img-layers.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Integration verification has three layers: protocol, identity, and business result. A test of only the bottom layer proves only that you are connected.*

## What still holds from the September article, and what changed

The first article came out five weeks after the 2026-07-28 release, and it checked only the spec text. We took each claim in that article and compared it with the official text as of today. The core claims are still correct. Three types of content needed a change.

The first type is detail that was not exact. For example, the first article said that `Mcp-Name` applies to "applicable methods." The changelog is more specific. Every Streamable HTTP POST must send `Mcp-Method`. `tools/call`, `resources/read`, and `prompts/get` must also send `Mcp-Name` ([changelog, minor change 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).

The second type is content that the first article did not include but that has a large effect on integrations. Before the release, the error codes were renumbered to `-32020` and `-32022`. The `ping` method was removed. Roots and Sampling entered the deprecation period.

The third type is the timeline. The first article said "watch the roadmap." Today we know that the next version is not in December 2026. It is in late March 2027. The table below shows each claim and the result of our check.

| Claim in the first article (2026-09-05) | Result of today's check | Source |
| --- | --- | --- |
| 2026-07-28 is released, and the stateless core is the main change | Still correct. It is the current version on November 9 | [Versioning page](https://modelcontextprotocol.io/specification/versioning) |
| Roadmap directions (agent identity, result shapes, progressive discovery) are not usable features | Still correct. The five priorities from August 22 are all still in progress | [Roadmap](https://modelcontextprotocol.io/development/roadmap) |
| The initialize handshake and protocol sessions are gone, and state across calls uses explicit handles | Still correct. Our test shows that `Mcp-Session-Id` is ignored and GET returns 405 | [Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| `Mcp-Method` and `Mcp-Name` must match the body | Still correct. Added the exact error: a mismatch returns 400 and `-32020` | [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) |
| List responses carry `ttlMs` and `cacheScope` | Still correct. Added scope: this also covers `resources/read` and template lists, and the fields are required | Same changelog |
| RFC 9207 `iss` protects against authorization server mix-up | Still correct. Added detail: servers SHOULD return it, and clients MUST validate it when it is present | [Authorization page](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) |
| These changes do not mean EveryInfra has shipped them | Out of date. On November 9 the endpoint works with 2026-07-28 and also accepts three older versions | Tests 1 to 5 in this article |
| Watch the roadmap for the next step | Needs an update. SEP-3398 moves the next release from December to late March 2027 | [SEP-3398](https://modelcontextprotocol.io/seps/3398-release-cycle-updates) |

For a team that plans an upgrade, the last row means this. Until at least March 2027, 2026-07-28 is the only version to align with. You do not need a migration window for a December release. In these five months, most problems will come from differences between implementations.

## MCP spec updates since September: what changed and what did not

First, what did not change. The official versioning page says that the current version is 2026-07-28. The version string marks "the last date when backwards-incompatible changes were made," and the current version can still get backwards-compatible changes ([versioning page](https://modelcontextprotocol.io/specification/versioning)). On November 9, the draft changelog has only one entry. It restores optional `_meta` fields that were lost by accident on some input request types ([draft changelog](https://modelcontextprotocol.io/specification/draft/changelog)). The related issue #3468 was opened on October 29, 2026 and closed on November 6 ([#3468](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3468)).

The deprecation register still has an empty "removed" column. Roots, Sampling, Logging, the old HTTP+SSE transport, and dynamic client registration are all still in the deprecation period. Each stays for at least 12 months ([deprecated features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated), [feature lifecycle policy](https://modelcontextprotocol.io/community/feature-lifecycle)). So if your server still uses Sampling, it is not broken today. But you must plan for its removal in a later version.

Now, what changed. The largest change is the release cycle. SEP-3398 was opened on September 28, 2026 and merged on October 27 ([SEP-3398 text](https://modelcontextprotocol.io/seps/3398-release-cycle-updates), [merge record](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3398)). The table shows the rules that it sets.

| Item | Before SEP-3398 | After SEP-3398 |
| --- | --- | --- |
| Status | Opened 2026-09-28 | Merged 2026-10-27 |
| Release cadence | No fixed calendar | Every six months, normally the last Tuesday of March and September |
| Cycle length | Not defined | Eight months, so two cycles overlap |
| Entry rule for proposals | Not defined | Final and merged before the soft freeze |
| Next release | Planned for December 2026 | Late March 2027 (the last Tuesday is 2027-03-30) |

The SEP says that the release manager confirms each exact date in the cycle calendar. So we write only "late March," not a fixed day. For planning, the result is clear: there is no new version to migrate to in 2026.

The second change is SDK tiers. On October 30, the official blog said that the Ruby SDK is now Tier 1. The same post lists the other Tier 1 SDKs: TypeScript, Python, C#, Go, and Rust ([Ruby SDK Tier 1 post](https://blog.modelcontextprotocol.io/posts/ruby-sdk-tier-1/)). In the July 28 release post, the Rust SDK only had "beta support" for the new spec ([2026-07-28 release post](https://blog.modelcontextprotocol.io/posts/2026-07-28/)). Tier 1 requires a 100% pass rate on the conformance tests, and Tier 2 requires 80%. The test suite is in the [conformance repository](https://github.com/modelcontextprotocol/conformance), and the rules are on the [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers).

The Ruby post also gives numbers that you can check. The SDK passes all 67 server conformance scenarios and all 50 client scenarios. Support for 2026-07-28 starts at [version 1.2.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.2.0). Another proposal, SEP-3405, wants tiers to come directly from conformance results. It was opened on September 30 and is not merged ([SEP-3405](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3405)). For a buyer, the useful rule is simple: ask which conformance results an SDK publishes for each spec version that you need.

The third change is the list of new proposals. The events extension, SEP-3415, was opened on October 5 ([PR](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)). It matches the roadmap item about server-initiated messages. SEP-3498 was opened on November 2 ([PR](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3498)), and it wants to separate the data model from the transport representation.

The roadmap page lists five priorities ([roadmap](https://modelcontextprotocol.io/development/roadmap)). They are agent messaging primitives, HTTP-native transport, agent identity and enterprise security, improved primitives, and SDK developer experience. These are directions, not features that you can use. The warning in the first article still applies.

![Timeline from May 2026 to April 2027 with one event per row. Gray rows show spec events: the release candidate (May 21), the release (July 28), the roadmap (August 22), SEP-3398 (October 27), and Ruby SDK Tier 1 (October 30). Teal rows show implementation reports: claude.ai (September 13), Claude Code (October 15), #3449 (October 22), the _meta fix (November 6), and #3159 (November 7). The last row is the next release on March 30, 2027, calculated from SEP-3398. Title: 11 events from the release candidate to the next release.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-09-mcp-timeline.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

We selected the events on this timeline. So use it to find dates, not as proof. The proof that the spec is stable and the implementations change is in the counts in the next section.

After September, the draft changed in one place only (#3468). In the same period, the spec repository got 17 template reports about the spec or the docs. The TypeScript SDK repository got 14 items about how to route old and new versions. So integration verification must watch the differences between implementations.

## What implementers report: the last 100 items in the spec and SDK repositories

We did not want to say "implementations are still catching up" from memory. So we used the EveryInfra `github/repository_issues` capability to get the 100 newest issues and pull requests in the spec repository. The call ran on November 9, 2026 at 00:18 SGT, cost $0.000958, and returned 100 rows. The items cover September 30 to November 8, and 71 of them are pull requests. We wrote the classification rules before we applied them.

Bot accounts, dependency titles, and CI titles go to the dependencies and CI group. Titles that start with SEP or contain the word Proposal go to the proposals group. Issues that use the repository template for broken things go to the template reports group. Titles that start with docs, or that have a documentation label, go to the doc fixes group. All other items go to the other group.

![Horizontal bar chart of the 100 issues and pull requests opened in the spec repository from September 30 to November 8, 2026. The groups are (dependency updates and CI 44, template reports about the spec or docs 17 in teal, blog and community and other 18, doc fixes 14, SEPs and proposals 7). Title: 17 of the last 100 items are template reports about the spec or docs.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-04-spec-repo-mix-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The 17 template reports matter most to us, because the template makes the reporter choose a problem type. Here are the counts by the type that each reporter chose. "The spec does not cover an obvious case" has 5. "The spec is ambiguous or contradicts itself" has 3.

"The JSON Schema and the text disagree" has 3. "The docs are wrong or misleading" has 3. "The schema is wrong," "conflict with a referenced RFC," and "the example is wrong" have 1 each. So more than three months after the release, 8 reports still point at gaps or ambiguity in the spec text. They do not point at a bug in one implementation.

![Horizontal bar chart of the 17 template reports by type. The types are (spec misses an obvious case 5 in teal, docs wrong or misleading 3, JSON Schema and text disagree 3, spec ambiguous or contradictory 3 in teal, RFC conflict 1, wrong schema 1, wrong example 1). Title: 8 of 17 problem reports say the spec has a gap or is ambiguous.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-05-template-issues-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Four of these reports have a direct effect on integration verification. The table shows each one with the test that it suggests.

| Issue | Opened | What the spec does not settle | What to test |
| --- | --- | --- | --- |
| [#3449](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3449) | 2026-10-22, still open | Which error comes first when the version is unsupported and `Mcp-Method` is missing. The report proposes the version check first | Send both faults in one request and record the error code |
| [#3487](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3487) | 2026-10-31 | Whether notification POSTs need the headers. A note conflicts with the "every POST must" rule | Send a notification with and without headers |
| [#3488](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3488) | 2026-10-31 | Error responses may omit `id`, which differs from [JSON-RPC 2.0](https://www.jsonrpc.org/specification) | Confirm that your client accepts an error with no `id` |
| [#3492](https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3492) | 2026-11-01, 8 comments | How a client that forces tool calls treats tools that are not marked read-only | Do not use annotations as the only safety check |

For an integrator, these questions are practical. Two implementations that both claim to follow the spec can return different errors for the same request. Your client must read the error code, not only the HTTP status, to choose the next step.

The SDKs are also catching up. We used the async mode of our MCP endpoint to get the 100 newest items in the TypeScript SDK repository. They cover October 20 to November 8. We sent the job at 00:22 SGT, got a `job_id`, and then got the result with `everyinfra_get_job`. The cost was $0.000958.

We grouped the items by title keywords. Streams, cancellation, and timeouts have 17. Schemas and data types have 15. Routing between old and new versions has 14. Authorization and tokens have 9. Header and parameter validation has 8, caching has 3, and the other 34 are docs, tests, dependencies, and Windows support.

![Horizontal bar chart of the 100 newest TypeScript SDK issues and pull requests (October 20 to November 8, 2026) by topic. The topics are (other items such as docs and tests 34, streams and cancellation and timeouts 17, schemas and data types 15, routing old and new versions 14 in teal, authorization and tokens 9, header and parameter validation 8 in teal, caching 3). Title: 14 of the last 100 TypeScript SDK items are about version routing.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-06-ts-sdk-topics-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Three TypeScript SDK reports show the problems most clearly. Each one matches an item in integration verification.

| Issue | Opened | Reported behavior | Verification item |
| --- | --- | --- | --- |
| [#3159](https://github.com/modelcontextprotocol/typescript-sdk/issues/3159) | 2026-11-07 | A stateless endpoint with SDK defaults sends a non-`initialize` request with a pre-2026 version in `_meta` into the new path and returns 400. Without `_meta`, the request works | Version routing |
| [#3126](https://github.com/modelcontextprotocol/typescript-sdk/issues/3126) | 2026-10-29 | `Mcp-Param-*` header checks and scope challenges run only with the high-level `McpServer`. With the low-level `Server`, they are skipped with no warning | Header validation |
| [#3150](https://github.com/modelcontextprotocol/typescript-sdk/issues/3150) | 2026-11-04 | The client parses with plain `JSON.parse`, so integers larger than 2^53 change value. The Go SDK had a similar problem and fixed it | Data accuracy |

The #3126 report is a warning for server authors who use the low-level API for more control. You can lose a protocol check and not see any error. The #3150 report matters if your server sends large numeric IDs, for example from a database. Test those IDs in a full round trip before you trust a client with them.

The last set of numbers comes from server authors' own repositories. At 00:33 SGT we used `github/search_issues` to search for "Mcp-Session-Id 2026-07-28." The call cost $0.001917 and returned 30 items from 29 repositories. 18 of them are pull requests. All 30 are still open. By creation month, 1 is from August, 3 from September, 19 from October, and 7 from November.

This one page does not show the month of the migration peak. The search gives only the top 30 results by relevance, and all of them are open. Migration pull requests from July and August that are already merged and closed cannot be in this page.

So after the red team review, at 02:44 SGT, we searched again with the same keyword plus `is:closed`. The call also cost $0.001917. The table compares the two pages.

| Page | Items | Repositories | Pull requests | Created Aug / Sep / Oct / Nov | Closed Oct / Nov |
| --- | --- | --- | --- | --- | --- |
| Open (00:33 SGT) | 30 | 29 | 18 | 1 / 3 / 19 / 7 | Not closed |
| Closed (02:44 SGT) | 30 | 27 | 19 (18 merged) | 0 / 0 / 8 / 22 | 6 / 24 |

The two pages together have 60 items, and only 4 were created from July to September. This is still a sample sorted by relevance, not a census. It supports only this conclusion: after October, many servers still change their code, and most of the merges happened in November. It does not show that nobody migrated in July or August.

Five titles in the two pages say that they keep the old version next to the new one (2 open, 3 merged). Examples are the open item "Support MCP spec 2026-07-28 alongside the session-based spec" and the merged item "serve MCP 2026-07-28 clients alongside 2025-era ones." So many servers chose to support both eras, not to switch at one time.

## "Supports MCP": which version does that mean? The client side

The first article asked whether two endpoints that both say "supports MCP" really speak the same protocol. Today we have real examples. On September 13, 2026, a developer reported a problem in Anthropic's claude-ai-mcp repository. The claude.ai connector sends 2026-07-28 requests and handles a normal `resultType: "complete"`. But when the server returns `input_required` with only `requestState` and no `inputRequests`, the connector shows "Error occurred during tool execution" and does not retry. The same server works with the official TypeScript client ([claude-ai-mcp #1027](https://github.com/anthropics/claude-ai-mcp/issues/1027)).

The spec allows this state-only shape. Each time, the server must include at least one of `inputRequests` or `requestState`, and the client must send `requestState` back without changes ([MRTR page](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)). MRTR means multi round-trip requests: the server can ask for more input or keep state between round trips. So in this case the server followed the spec, and the client did not support the full pattern.

On October 15, a feature request in the Claude Code repository asked for support of the 2026-07-28 tasks extension `io.modelcontextprotocol/tasks`. The author says that a server now has three poor options. It can keep a call open with progress notifications (with a direct connection, Claude Code 2.1.299 stays for about 10 minutes). Through the claude.ai connector, the call drops after about 240 seconds. Or the server can create its own `start_*` and `get_*` tools and let the model poll ([claude-code #102347](https://github.com/anthropics/claude-code/issues/102347)).

The same request lists more gaps. VS Code only has a tasks client from the 2025-11-25 era ([vscode #308961](https://github.com/microsoft/vscode/issues/308961)). Codex has an open request for the same feature ([codex #48617](https://github.com/openai/codex/issues/48617)). The TypeScript SDK tasks implementation is also still open ([typescript-sdk #2189](https://github.com/modelcontextprotocol/typescript-sdk/issues/2189), opened May 29). The table below shows each public record as we read it on November 9.

| Client or component | Status with 2026-07-28 (from public records) | Record date | What it means for an integrator |
| --- | --- | --- | --- |
| claude.ai connector | Sends 2026-07-28 requests. Shows state-only `input_required` as an error | 2026-09-13 | Do not depend on MRTR continuation for slow writes, or complete on the first request |
| Claude Code | No tasks extension. A direct connection stays open for about 10 minutes with progress notifications | 2026-10-15 | Use explicit handles for slow jobs, or keep each call short |
| VS Code | Only a tasks client from the 2025-11-25 era, which blocks the chat | Opened 2026-04-10, still open | Do not assume that the tasks extension works |
| Codex | Open request for tasks extension support | 2026-09-27 | Same as above |
| TypeScript SDK | Tasks extension not finished. Open version routing bugs | 2026-05-29, 2026-11-07 | If you build a server with it, test dual-era routing yourself |

Each row comes from a public GitHub record, and each status is as we read it on November 9. These statuses will change. The table does not rank products. It shows one fact.

"Client supports 2026-07-28" usually means that the client sends requests in the new format. It does not mean that the client implements optional or advanced parts such as MRTR continuation, the tasks extension, or subscription streams. If your service uses those parts, test each cell of the "client × feature" grid.

A Reddit thread shows the same thing. On October 23, a post in r/mcp asked if the free web version of Gemini supports MCP 2026-07-28. The author's server supports 2026-07-28 with OAuth. Claude and ChatGPT can connect to it.

Gemini on the web finishes OAuth and then says that the URL "doesn't appear to be a valid MCP server" ([thread](https://www.reddit.com/r/mcp/comments/1xddkxo/does_the_free_gemini_on_the_web_support_mcp/)). We cannot make a statement about Gemini. But the spec gives a way to troubleshoot.

A server that supports only the new version SHOULD list its supported versions in the error that it returns for `initialize`. An old client has no way to move forward to the new version. So that error can be the only message that it shows to the user ([versioning and compatibility page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)). If your server speaks only the new version and does not write that error, an old client shows only a general "not a valid server" message. That is a support ticket that you can prevent with one sentence in an error.

## How we tested: criteria first, then real requests

Before the test, we fixed the criteria. Each expected value comes from the 2026-07-28 spec text, from five pages: Streamable HTTP, versioning and compatibility, tools, discovery, and MRTR. Each result gets one of three verdicts: "conforms," "lenient but allowed by the spec," or "the spec does not define this case." We did not change an expected value after we saw a result. The system under test is the EveryInfra remote MCP endpoint `https://api.everyinfra.com/mcp`. We also called the REST API `POST https://api.everyinfra.com/api/v1/social` with the same key. This let us compare the result and the charge for one job on MCP and on REST.

![Animated flow with six boxes in two rows of three, which light up in order. The boxes are: version (server/discover); tool list (ttlMs and cacheScope); headers (a mismatch returns 400); business result (tools/call); task handle (job_id to get_job); charge (0 for failures and empty results). A teal dot moves between the boxes in order.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-02-verify-flow.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

We sent the requests in three batches. From 00:16 to 00:17 SGT, we sent 19 protocol probes with no key. They covered discovery, versions, headers, sessions, notifications, and unknown methods. From 00:17 to 00:23 SGT, we sent business calls with a key and a second set of probes.

These included Reddit search, Reddit comments, and GitHub data for the spec and SDK repositories. They also included a wrong key, a fake handle, an async job, and old-version calls. At 00:33 SGT, we ran a retest. It confirmed that the tool list hash and the order of the Reddit results did not change, and it added one cross-repository GitHub search.

The three batches have 51 HTTP requests in total, and 13 of them were charged. The five test groups below follow the spec sections. Each group first gives the spec rule and then the real response that we got. All probes use only curl, so you can run them again.

Here is the full first request. It has no key and only asks which versions the server supports. In 2026-07-28, `server/discover` is a method that every server must implement ([discovery page](https://modelcontextprotocol.io/specification/2026-07-28/server/discover)). Each request must carry the version, the client capabilities, and the client info in `_meta`.

```bash
curl -s https://api.everyinfra.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2026-07-28' \
  -H 'Mcp-Method: server/discover' \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{
        "io.modelcontextprotocol/protocolVersion":"2026-07-28",
        "io.modelcontextprotocol/clientCapabilities":{},
        "io.modelcontextprotocol/clientInfo":{"name":"bl01-probe","version":"1.0"}}}}'
```

## Test 1: version negotiation

At 00:16:24 SGT, this request returned 200 with `resultType: "complete"`. The `supportedVersions` field was `["2026-07-28","2025-11-25","2025-06-18","2025-03-26"]`, and the server identity was in the result `_meta`. So the endpoint is a "dual-era" implementation as the spec describes it. It handles new-version requests as stateless, and old versions can still use the `initialize` handshake.

At the same time, we set the header and `_meta` to the version `2099-01-01`, which does not exist. The server returned 400 with error code `-32022`, and `data.supported` listed the same four versions. That is the `UnsupportedProtocolVersionError` shape that the spec requires.

One detail is worth a note. In our first `server/discover` request, we forgot `clientCapabilities` in `_meta`. At 00:16:12 SGT we got 400 and `-32602`. The message was "clientCapabilities must be an object (use {} for none)." The changelog says that every request must carry two items in `_meta`: the version and the client capabilities. So this behavior is strict but correct. For a client author, this message is much more useful than a general "invalid params." It names the field and it gives the fix.

On the old-version side, at 00:23:10 SGT we sent `initialize` with `2025-06-18` and got the same version back. We also sent `initialize` with `2024-11-05`, which is not in the supported list. The server returned 200 and offered `2025-11-25`. That is the standard negotiation in the old handshake. The client can then decide to continue or to stop. A client that cannot use `2025-11-25` must close the connection and tell the user why.

At 00:23:11 SGT we tested the case from #3449: the version header says `2099-01-01`, which is not supported, and there is no `Mcp-Method`. The endpoint returned `-32022` (unsupported version). So it checks the version first, as #3449 proposes. The spec does not define this order today. We mark this item as "conforms," but the checklist says that the basis is a proposal, not current text.

![Screenshot of real responses from the EveryInfra MCP endpoint, in four parts. Part 1: server/discover with MCP-Protocol-Version 2099-01-01 returns HTTP 400, and error code -32022 with the supported list (2026-07-28, 2025-11-25, 2025-06-18, 2025-03-26) has a teal box. Part 2: Mcp-Method says tools/list while the body says tools/call, and HTTP 400 with error code -32020 has a teal box. Part 3: a tools/call with a key runs reddit/search, and count 4 with charged_usd 0.000556 has a teal box. Part 4: a tools/call with the old version 2025-11-25 finds nothing, and count 0, charged_usd 0.0, and reason empty_result_refunded have teal boxes. Balance and quota fields are removed.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/img-mcp-responses.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Four real round trips: unsupported version, header mismatch, a normal data call, and an empty result with no charge. Balance and quota fields are removed. Captured on November 9, 2026, Singapore time.* [EveryInfra API real responses, 2026-11-09 00:16–00:22 SGT](https://api.everyinfra.com/mcp)

## Test 2: the Mcp-Method header and the body must match

This is one of the largest transport changes in 2026-07-28. The method name and the tool name are copied into HTTP headers. Then gateways, rate limiters, and firewalls can route and count requests from the headers, without parsing the body ([release post](https://blog.modelcontextprotocol.io/posts/2026-07-28/)). The cost is that there are now "two sources of truth." A load balancer routes by header, and the server executes by body.

If the two do not match, that is a security problem. So the spec says that a server that processes the body must reject a request when a header and the body do not match. It must return 400 and `-32020` (HeaderMismatch).

![Screenshot of section 6.5 Server Validation on the MCP spec 2026-07-28 Streamable HTTP page. The text says that a server that processes the request body must reject requests where a header value does not match the body value, so that a load balancer does not route by header while the server executes by body. The server must return 400 Bad Request and JSON-RPC error code -32020 HeaderMismatch. Two items in the Validation failure conditions list have teal boxes: a required header among MCP-Protocol-Version, Mcp-Method, and Mcp-Name is missing; a header value does not match the body value. The note box at the bottom also has a teal box: intermediaries that apply policy from mirrored headers should check that MCP-Protocol-Version shows a version that requires header and body validation, and should reject rather than trust unvalidated headers when the version is older or the header is missing. The example error response is cut out.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/img-spec-server-validation.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Spec text: a header and body mismatch must return 400 and -32020. When the version is older, intermediaries should not trust these headers. Captured on November 9, 2026, Singapore time.* [MCP spec 2026-07-28, Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

We built 6 requests where the header and the body do not match. We also sent 1 valid request that changes only the letter case of the header names. All 7 results match the spec. At 00:16:25 SGT, a request with no `Mcp-Method` got 400 and `-32020`. The message was "Mcp-Method header is required." In the same second, we sent `tools/list` in the header and `tools/call` in the body. That request got 400, and the message showed both values.

At 00:16:49 to 00:16:50 SGT, we tested `tools/call`. A request with no `Mcp-Name` got 400. A request with `Mcp-Name: everyinfra_list_capabilities` and `params.name: everyinfra_call_api` in the body got 400 with "Mcp-Name header does not match body params.name."

At 00:23:10 SGT we tested letter case. Header names in lowercase worked and returned 200, because HTTP header names are not case-sensitive. A header value in uppercase, `TOOLS/LIST`, got 400, because the spec says that header values are case-sensitive. In the same second, a request with `2026-07-28` in the version header and no version in `_meta` also got 400 and `-32020`.

These checks matter because of a case from the first article. A read-only account writes a query in the header but asks for a change in the body. Under 2026-07-28, that request is stopped before it reaches business logic. In this test we had no tool that changes data.

So we can prove only one thing: the header and body check blocks the request. The question "can a read-only account call a write action" belongs to the authorization layer. We cover it in a later section.

Two items fall into a case that the spec does not define. At 00:16:24 and 00:16:49 SGT, we put the old version `2025-11-25` in the header and the new version `2026-07-28` in `_meta`. We sent this with `server/discover` and with `tools/list`. Both returned 200 in the old format (no `resultType` field in the result).

So the header wins. The literal rule says that the version header must match the version in `_meta`, or the server returns `-32020`. But that rule is on the 2026-07-28 transport page, and the header says 2025-11-25. The old version has no `_meta` version field at all.

The note box at the bottom of the screenshot gives intermediaries a direction: when the version is older, do not trust the mirrored headers. For the server itself, the spec does not say which version a dual-era server must use for this mixed request. This is the case from TypeScript SDK #3159 on November 7, but in the opposite direction. The SDK sends a request with an old version in `_meta` into the new path and rejects it.

Our endpoint sends a request with an old version header into the old path and accepts it. Both choices have a basis in the spec. So we mark these two items as "the spec does not define this case," not as "does not conform."

Our advice is specific. Clients must not send this mixed request. If you build a gateway, follow the note in the screenshot. Do not use `Mcp-Method` for authorization decisions when the version header is old. And if you build a dual-era server, write down which choice you made and test it, because your clients may come from either SDK family.

![Stacked horizontal bar chart of the 30 protocol checks in five groups. The groups are (version negotiation 7 all conform, headers 11 with 7 conform and 2 lenient but allowed and 2 not defined by the spec, sessions and streams and Origin 6 all conform, tool list caching 3 all conform, authentication and tool errors 3 all conform). Conform is teal. Title: 30 protocol checks, 26 conform, 2 fall where the spec is not clear.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-03-probe-verdicts-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The two "lenient but allowed" items are also in the header group. The first is a request with no version header. The spec lets a server that supports old clients treat it as 2025-03-26, and the endpoint did that (00:16:50 SGT, the tool list came back in the old format). The second is `Accept` with only `application/json`. The spec says that a client must list both JSON and the event stream type. That is a rule for clients, so a server that accepts the request does not break the spec (00:23:11 SGT).

## Test 3: sessions, streams, and Origin

2026-07-28 removed protocol-level sessions. It also removed the separate GET event stream and stream resumption. For a server that supports only the new version, the spec gives three rules for old traffic. Return 405 for GET or DELETE. Ignore `Mcp-Session-Id` if a request has it, and do not create or echo a session ID. Also ignore `Last-Event-ID` ([Streamable HTTP, backward compatibility section](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).

At 00:16:24 SGT we sent a GET to the endpoint. It returned 405 with a message that says the server has no server-initiated stream and that clients must POST JSON-RPC. At 00:16:50 SGT we added `Mcp-Session-Id: abc123` to a `tools/list` request. It returned 200, and the response headers had no session ID. In the same second, we sent a `notifications/cancelled` notification. It returned 202 with no body, which matches the rule "accept a notification with 202."

The `ping` method was removed in 2026-07-28, but we sent one anyway. It returned 404 and `-32601` (method not found), the same result as a made-up method `foo/bar`. The spec says that a method that is not implemented must return 404 with `-32601`. This error is different from a 404 that means "this URL is not an MCP endpoint." Clients that use `ping` as a health check must change to a real method. `server/discover` is a good choice.

At 00:23:10 SGT we tested Origin. A request with `Origin: https://evil.example` returned 403 with error code `mcp_origin_forbidden`. The spec says that servers must validate the Origin of all requests and return 403 when it is not valid. This rule protects against DNS rebinding. The first article did not mention it, but it is very important for servers that run locally, on a developer laptop.

| Check (spec rule) | Test time (SGT) | Response | Verdict |
| --- | --- | --- | --- |
| GET returns 405 | 00:16:24 | 405, says POST only | Conforms |
| Ignore `Mcp-Session-Id`, do not echo | 00:16:50 | 200, no session ID in headers | Conforms |
| Accept a notification with 202 and no body | 00:16:50 | 202 | Conforms |
| `ping` is removed | 00:16:50 | 404, `-32601` | Conforms |
| Unknown method returns 404 and `-32601` | 00:16:50 | 404, `-32601` | Conforms |
| Invalid Origin returns 403 | 00:23:10 | 403 | Conforms |

All items in this group conform. But one point from the first article is now more specific. The spec also removed stream resumption. The changelog says that when a response stream breaks, the request in progress is lost.

The client must send it again with a new request ID ([changelog, major change 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog)). For tools that cost money or have side effects, this rule is related to one question. Does a retry run the job twice? We return to it in test 5 and in the section on handles.

## Test 4: tool list caching

2026-07-28 requires `ttlMs` (a freshness hint in milliseconds) and `cacheScope` (`public` or `private`) on list results such as `tools/list`. The scope tells shared intermediaries whether they can cache the result. The spec also recommends a stable tool order, so that clients can cache the list and model prompt caches get more hits ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [tools page](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). The tools page has one more sentence that is easy to miss. The tool list must not change by connection, but it can change by the authorization that a request carries.

At 00:16:24 SGT, `tools/list` with no key returned the full tool catalog (10 tools on the current MCP endpoint), `ttlMs` 300000 (5 minutes), and `cacheScope: "public"`. We sorted the tool array and took a hash. We took the hash again at 00:16:50 SGT, with a key at 00:22:34 SGT, and in the retest at 00:33:02 SGT. All four hashes are the same.

This answers half of a question from the first article. A catalog can be cached, but you cannot guess permissions from the cache. With or without a key, the tool list is the same, so `public` is safe. A shared cache does not show one user's tools to another user. The real permission check happens at call time, and the wrong-key test in the next section is the evidence.

One part can be confusing. The HTTP headers of the same response say `cache-control: private, no-store`. This is not a contradiction, because the two fields control different layers. `ttlMs` and `cacheScope` are MCP hints for clients and for MCP-aware intermediaries. HTTP `cache-control` controls general HTTP caches, for example a CDN.

The spec does not require the two to agree. But if you build a gateway, decide which one your cache follows. The roadmap item on HTTP-native transport plans to add ETags, so that tool call results can carry a version too ([roadmap](https://modelcontextprotocol.io/development/roadmap)). That work may make the relation between the two layers clear.

## Test 5: business results and charges

When the protocol layer works, the most important warning from the first article still applies. HTTP 200 does not mean that the job is done. In MCP, a tool failure goes in the result as `isError`, not as a protocol error. So "no key," "wrong key," and "handle not found" are all HTTP 200 on MCP. We checked each case.

At 00:16:50 SGT, we called `everyinfra_call_api` with no key. It returned 200 with `isError: true`, the text "no API key provided," and the sentence "Nothing was charged." At 00:22:34 SGT we called it with a wrong key. It also returned 200 with `isError` and the error code `invalid_key`. Then we sent the same job on REST.

At 00:17:36 SGT, `POST /api/v1/social` with no key returned 401 and the error code `missing_key`. So for the same "not authenticated" case, REST uses the HTTP status code and MCP uses `isError` in the result. Both are correct. But if your monitoring counts success only by HTTP status code, it counts every MCP authentication failure as a success.

Parameter errors work the same way. At 00:17:36 SGT we sent a REST request with `keyword` spelled as `keywrd`. It returned 422 with the error code `missing_param`. The next-step hint says "`keywrd` is not a parameter here," and it gives an example request that works.

Nothing was charged. This is the public EveryInfra rule: check authentication first, then parameters. An unknown parameter returns 422. It is not ignored, and the call is not charged as if it were valid.

For the paid calls, we checked three things. Do MCP and REST give the same result? Is an empty result free? Can you look up an async job by its handle?

At 00:17:07 SGT, we called `reddit/search` on MCP with the keyword "MCP spec 2026-07-28" and a limit of 10. It returned 4 posts and charged $0.000556. At 00:17:31 SGT, the same parameters on REST returned the same 4 posts in the same order and charged $0.000556. At 00:33:02 SGT, a retest on MCP returned the same 4 posts again.

The vote counts changed a little across the three reads. The second post read 5, 4, and 3, and the third post read 6, 5, and 5. Comment counts did not change. These are live counts on the platform.

So do not use vote counts as a key for deduplication or comparison. At 00:22:47 SGT we sent a keyword that has no results, with the old version 2025-11-25. It returned `count: 0`, `charged_usd: 0.0`, and the reason `empty_result_refunded`. An empty result is free on old-version calls too.

| Case | Time (SGT) | Path | HTTP status | Business result | Charge |
| --- | --- | --- | --- | --- | --- |
| No key | 00:16:50 | MCP | 200 | `isError`, not authenticated | $0 |
| No key | 00:17:36 | REST | 401 | `missing_key` | $0 |
| Wrong key | 00:22:34 | MCP | 200 | `isError`, `invalid_key` | $0 |
| Misspelled parameter | 00:17:36 | REST | 422 | `missing_param`, with example | $0 |
| `reddit/search`, normal | 00:17:07 | MCP | 200 | 4 posts | $0.000556 |
| Same | 00:17:31 | REST | 200 | Same 4 posts | $0.000556 |
| Empty result | 00:22:47 | MCP (2025-11-25) | 200 | 0 posts, `empty_result_refunded` | $0 |
| Rate limit | 00:18:38 | REST | 429 | `rate_limited`, retry after 22 seconds | $0 |

The rate limit row comes from our own mistake. At about 00:18 SGT we sent more than 10 requests in one minute. The test key allows 10 requests per minute, so three `github/repository` calls returned 429. The response headers had `retry-after: 22` and `x-ratelimit-limit-requests: 10`.

The body said "Nothing was charged" and `retryable: true`. We waited as the response told us and sent the calls again, and all three worked. For an agent, a retryable error with a clear number of seconds is important. Without it, an agent can use its full quota in one minute of fast retries.

![Dot chart with a log scale of seconds on the horizontal axis. The first row has 13 protocol errors (4xx) between 0.09 and 0.3 seconds. The second row has 17 protocol calls with no data between 0.10 and 0.20 seconds. The third row has 11 paid data calls in teal, from 0.54 to 6.5 seconds. Title: protocol errors return in a median of 0.11 seconds, data calls in 0.73 seconds.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/fig-08-latency-scatter.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The chart has 41 dots: the 30 protocol probes and the 11 paid data calls in the second batch. The table shows the 10 requests that are not in the chart, and why.

| Requests not in the chart | Count | Reason |
| --- | --- | --- |
| REST 401 (no key), REST 422 (bad parameter) | 2 | Free business request, not a probe or a data call. |
| 429 rate limit responses | 3 | Free business request, not a probe or a data call. |
| Job lookup, empty result on the old version | 2 | Free business request, not a probe or a data call. |
| Retests at 00:33 SGT | 3 | Repeat of earlier requests. |

Free business requests are not protocol probes and not data calls. In any group, they would change the median.

This chart puts response time into three groups. Protocol errors have a median of 0.11 seconds. Protocol success with no data (discovery, tool lists, notifications) has a median of about 0.12 seconds. Paid data calls have a median of 0.73 seconds, and the slowest, Reddit comments, took about 6.5 seconds.

We measured total time with curl from Singapore, so network time is included. The result shows that protocol rejections happen before business logic. They do not touch data and they are not charged, so they take about one network round trip. If your monitoring shows protocol errors that take as long as data calls, the error probably happens too late in your stack.

## MCP server stateless: where state goes now (a task handle test)

The first article said that stateless removes the protocol session, not the business responsibility. Today the spec says this more clearly. The tools page says that without a protocol session, a server cannot connect two calls through hidden state on a connection. When state must cross calls, a tool that creates something returns an explicit handle, and later calls send the handle back as an argument. The page lists four rules for handles.

On a server with authentication, a handle is only a name, so each call must check the caller's permissions again. A handle must be opaque. Its lifetime must be in the tool description. An expired or unknown handle must return a clear error ([tools page](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).

![Illustration in three steps. First, a robot arm hands a card through a counter window, and a cabinet holds the matching card in one teal drawer. Later, the same arm comes back with the card, and the counter opens the teal drawer.](https://everyinfra.com/articles/mcp-2026-spec-production-readiness/img-explain.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*An explicit handle works like a claim ticket. The ticket is only a name, so the server must still check the caller when the result is collected.*

The EveryInfra `job_id` is this type of handle. At 00:22:34 SGT we called `github/repository_issues` through MCP with `"mode":"async"` in the arguments. The result came back at once with a `job_id`, a `poll_url`, and the status `succeeded`, and it charged $0.000958. At 00:22:46 SGT we used `everyinfra_get_job` with this `job_id` and got 100 rows.

The result had `billing_state: "charged"` and `refund_state: "not_applicable"`, and the lookup itself was free. In the same second, we sent a made-up `job_id`. It returned `isError` and `not_found`. The hint says that the ID does not exist under this key. It may have expired, or it may belong to another key. This matches two spec rules: an unknown handle returns a clear error, and a handle is checked against the caller.

The r/mcp thread from October 23 asks the same question ([thread](https://www.reddit.com/r/mcp/comments/1xd8ei4/how_are_you_all_handling_multistep_tool_state/), 8 comments). How do you keep multi-step tool state under the new stateless spec? We used `reddit/comments` to get the comments (00:17:36 SGT, 7 comments, $0.000556). The answers agree on a few methods. Each multi-step task is a row in a database.

The first call returns a run ID, and each later call sends it back, so any instance can handle it. The ID only finds the state. It does not prove an approval, so approval state and the proposal version stay on the server.

The thread adds one more method. For tools with side effects, derive the idempotency key from the event (for example "order 4821 shipped"), and do not make a random key for each call. Then a retry after a timeout gets the first result and does not run the job again. This matches the removal of stream resumption in the spec. When a stream breaks, you send the request again. Whether the retry runs the job twice depends on your idempotency key, not on the protocol.

There is one more MRTR security rule that the first article did not cover. The `requestState` in an `input_required` result goes through the client. The spec says that a server must treat it as input that an attacker can control. If it affects authorization, resource access, or business logic, the server must protect its integrity, for example with an HMAC.

To prevent replay, the spec recommends three items in it ([MRTR page](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)). They are the caller identity, a short lifetime, and a digest of the original request. If you plan to use MRTR for "confirm before execute," use these rules as your acceptance criteria.

## Authorization: what to check in addition to RFC 9207

The first article said that "connected" must not hide identity problems, and it cited RFC 9207. Today we read the full authorization page again, and there is more to check than `iss`. Authorization is optional in 2026-07-28. But when you add authorization to the HTTP transport, the server must implement protected resource metadata ([RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728)). The client must send the `resource` parameter in the authorization request and the token request to name the target server ([RFC 8707](https://www.rfc-editor.org/rfc/rfc8707)). The server must confirm that the token was issued for it ([authorization page](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)).

For `iss`, the authorization server SHOULD include it in the authorization response. When it is present, the client MUST validate it as [RFC 9207](https://www.rfc-editor.org/rfc/rfc9207) section 2.4 describes, before it exchanges the code. The authorization page also says that a future version will probably change SHOULD to MUST. For client registration, [dynamic client registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591) is now deprecated. The preferred method is a client ID metadata document.

The EveryInfra remote MCP endpoint uses an API key in the `Authorization: Bearer` header, so the OAuth steps do not apply to it. The roadmap section on agent identity names this as the current state: many MCP servers use pasted API keys and long-lived tokens ([roadmap](https://modelcontextprotocol.io/development/roadmap)). The roadmap plans [DPoP (RFC 9449)](https://www.rfc-editor.org/rfc/rfc9449), workload identity federation, and token exchange. For an integrator, this means two separate check lists.

| Service type | Check | Source (spec 2026-07-28 unless noted) |
| --- | --- | --- |
| OAuth | The client sends `resource` in the authorization and token requests | [RFC 8707](https://www.rfc-editor.org/rfc/rfc8707), authorization page |
| OAuth | The server rejects tokens issued for another audience | Authorization page |
| OAuth | The client validates `iss` when it is present | [RFC 9207](https://www.rfc-editor.org/rfc/rfc9207) section 2.4, published 2022-03-01 |
| OAuth | The client registers with a client ID metadata document, not only dynamic registration | Deprecated features page, read 2026-11-09 |
| API key | The key is only in a request header, never in a URL query string | Authorization page (tokens must not go in a URI query string) |
| API key | A wrong-key response shows no data and has no charge | Our test 5 on 2026-11-09 |
| API key | The permissions and the billing owner of each key are clear | Your own account model |

The last point is about high-impact actions, which the first article stressed. In the `tools/list` we read on November 9, `everyinfra_call_api` had `readOnlyHint: false` and `destructiveHint: true`, because it spends money. Since 2026-11-21 it is marked `readOnlyHint: true` and `destructiveHint: false`, and each call is still charged. `everyinfra_list_capabilities` is read-only and free. The spec says that clients must treat annotations from untrusted servers as untrusted.

Issue #3492 discusses exactly this: how should a client that forces tool calls treat a tool that is not marked read-only? For an integrator, annotations can help a client decide when to show a confirmation. They cannot replace authorization checks on the server.

## An MCP integration verification checklist you can copy

Here are the five test groups in one table. You can run each row with one curl command. Each pass criterion comes from the spec text. The "EveryInfra result" column shows our test of the EveryInfra endpoint on November 9, 2026. Put your own service in the last column.

| Check | How to test | Pass criterion | EveryInfra result |
| --- | --- | --- | --- |
| Version discovery | Send `server/discover` | 200, lists `supportedVersions` | 4 versions, includes 2026-07-28 |
| Unsupported version | Send version `2099-01-01` | 400, `-32022`, lists supported versions | Conforms |
| Old client | Send `initialize` with 2025-11-25 | Dual-era: success. New-only: error that lists supported versions | Success |
| Missing method header | Send no `Mcp-Method` | 400, `-32020` | Conforms |
| Header and body mismatch | Header says A, body says B | 400, `-32020` | Conforms (method, tool name, missing version) |
| Old version in header, new version in body | Different versions on each side | Not defined. Record the behavior, and do not send this from clients | Uses the old version |
| Session header | Send `Mcp-Session-Id` | Ignored, not echoed | Conforms |
| GET request | Send GET | 405 | Conforms |
| Origin | Send an invalid Origin | 403 | Conforms |
| Tool list caching | Get the list with and without credentials | Has `ttlMs` and `cacheScope`. When `public`, both lists match | 300000, `public`, hashes match |
| Authentication failure | Call a tool with no or wrong credentials | Clear failure, no data, no charge | MCP `isError`, REST 401 |
| Parameter error | Misspell a parameter name | Clear error, not ignored | REST 422 with example |
| Empty result | Search for a word that has no results | No charge | `empty_result_refunded` |
| Handle | Get a result by handle after an async call, then try a fake handle | Real handle works. Fake handle gives a clear error | Conforms |
| Rate limit | Send more than the per-minute limit | 429 with retry seconds, no charge | `retry-after: 22` |

This table has no latency or throughput rows on purpose. Those depend on your network and load, so there is no general pass criterion. It also has no OAuth rows, because our endpoint uses keys. If your service uses OAuth, add three rows from the previous section: `resource`, audience, and `iss`. The first article said "list each real combination separately." This table is the server column of that grid. For the client column, use the table in the section on what "supports MCP" means.

## Configuration example: Claude Code and a direct request

Here is how to add the EveryInfra remote MCP server in Claude Code. It follows the [Claude Code MCP docs](https://code.claude.com/docs/en/mcp): a remote server uses `--transport http`, and the key goes in `--header`. We did not run Claude Code on our test machine for this article. So this block is a configuration example, not a test. The tested part is the direct requests above.

```bash
# Configuration example: keep the key in an environment variable, not in a config file
export EVERYINFRA_API_KEY=your_key
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp \
  --header "Authorization: Bearer ${EVERYINFRA_API_KEY}"
claude mcp get everyinfra   # show the connection status
```

With no client, a full data call looks like this. The `platform` and `action` values come from the free catalog `GET https://api.everyinfra.com/api/v1/social/catalog`. The capability pages are [Reddit search](https://everyinfra.com/en/reddit-api/search?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), [Reddit comments](https://everyinfra.com/en/reddit-api/comments?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), [GitHub repository issues](https://everyinfra.com/en/github-api/repository_issues?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), and [GitHub repository](https://everyinfra.com/en/github-api/repository?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

```bash
curl -s https://api.everyinfra.com/mcp \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2026-07-28' -H 'Mcp-Method: tools/call' -H 'Mcp-Name: everyinfra_call_api' \
  -d '{"jsonrpc":"2.0","id":7,"method":"tools/call","params":{"name":"everyinfra_call_api",
       "arguments":{"platform":"reddit","action":"search","params":{"keyword":"MCP spec 2026-07-28","limit":10}},
       "_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",
                "io.modelcontextprotocol/clientCapabilities":{},
                "io.modelcontextprotocol/clientInfo":{"name":"my-app","version":"1.0"}}}}'
```

Check these fields in the response. They match `response_fields` in the catalog. `count` is the number of rows. Each row in `results` has `id`, `url`, `title`, `text`, `community`, `like_count`, `comment_count`, and `posted_at`. `billing.charged_usd` is the actual charge in USD for this call.

`billing.reason` says `empty_result_refunded` for an empty result. For setup in each client, see the [MCP server page](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) and [remote MCP setup and verification](https://everyinfra.com/en/guides/remote-mcp-setup?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). For error types and how an agent can fix its own calls, see [API errors and self-healing](https://everyinfra.com/en/guides/api-errors-self-healing?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

## Cost: what this verification run cost

38 of the 51 requests had no charge. 19 of them are protocol probes with no key. 8 are calls with a key that failed or were free (wrong key, fake handle, job lookup, empty result, tool list). 3 are rate limit responses. 2 are REST errors (no key and a bad parameter).

6 are protocol probes in the second batch. The 13 paid calls cost $0.011805 in total. The table below shows each capability. You can check each price on the [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication) and in the free catalog. The Reddit platform page is [here](https://everyinfra.com/en/reddit-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), and the GitHub platform page is [here](https://everyinfra.com/en/github-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

| Capability | Paid calls | Price per call (USD) | Subtotal (USD) |
| --- | --- | --- | --- |
| `reddit/search` | 3 | $0.000556 | $0.001668 |
| `reddit/comments` | 1 | $0.000556 | $0.000556 |
| `github/repository` (six Tier 1 SDK repositories; not used in the final text) | 6 | $0.000958 | $0.005748 |
| `github/repository_issues` | 2 | $0.000958 | $0.001916 |
| `github/search_issues` | 1 | $0.001917 | $0.001917 |
| Total | 13 |  | $0.011805 |
| Extra search after the red team review (`github/search_issues`, `is:closed`, not part of the 51 requests) | 1 | $0.001917 | $0.001917 |
| Total with the extra search | 14 |  | $0.013722 |

The lesson is that protocol verification costs almost nothing. The money goes to the data that you get to check business results. If you run the checklist before each release, the protocol part costs $0. For the business part, call the lowest-price capability 3 to 5 times. At $0.000556 per call, that is less than $0.003 per release. Compare that with one production incident where errors were counted as success because "it was connected." That is cheap insurance.

## Limits and things to watch

| Area | Tested in this article | Not tested |
| --- | --- | --- |
| Time and version | 2026-11-09, 00:16 to 00:33 SGT, against spec 2026-07-28 | Draft changes after 2026-11-09 |
| Server protocol behavior | 30 checks on Streamable HTTP | MRTR continuation, tasks extension, `subscriptions/listen`, `x-mcp-header` |
| Clients | None directly | Claude, ChatGPT, Gemini, Codex, VS Code (public records only) |
| Authorization | API key path | OAuth flows |
| Data sets | Samples of 100, 100, 30, and 30 items | A full census of the ecosystem |

First, we tested only the server side. For clients (Claude, ChatGPT, Gemini, Codex, VS Code), we cite only public GitHub records and forum posts. We did not sign in and test each client, and each row in that table has a record date. Second, the 30 checks cover basic Streamable HTTP behavior. They do not cover MRTR continuation, the tasks extension, `subscriptions/listen` streams, or `x-mcp-header` custom headers, because our endpoint does not use these features. The tool list has no `x-mcp-header` annotation, and the capabilities have no subscriptions.

Third, we tested only the key path for authorization. Fourth, the two "not defined" verdicts can change with the spec. If a later version or an erratum defines the order for dual-era servers, we will test again against the new text. A dual-era server that you build today may need a change at that time, so keep the decision in one place in your code.

One more note is about the data. The three GitHub data sets that we classified are samples. We took the newest 100 items from the spec repository and from the TypeScript SDK repository. We also took one page of 30 open results and one page of 30 closed results from the cross-repository search. The classification rules use titles and template fields, and they are fixed in code.

We did not review each item by hand. The data shows directions (the spec fills gaps, the SDKs fix version routing, many servers still change their code after October). It is not a census of the ecosystem.

## Recent changes

| Date | Change | What it means for you |
| --- | --- | --- |
| 2026-11-07 | TypeScript SDK #3159: requests with an old version in `_meta` go into the new path and are rejected | If you build a dual-era endpoint with this SDK, test mixed requests before you upgrade |
| 2026-11-06 | Spec issue #3468 closed, and the draft restores `_meta` on some input requests | This is the only draft change after September. 2026-07-28 has no new incompatible change |
| 2026-10-30 | The Ruby SDK reaches Tier 1, so six languages are now Tier 1 | When you choose an SDK, ask for 100% conformance on both spec versions |
| 2026-10-27 | SEP-3398 merged. Releases come in March and September, and the next one is in late March 2027 | For at least five months, align only with 2026-07-28 |
| 2026-10-22 | #3449 asks which comes first, a version error or a header error | When a client gets 400, read the error code before it retries or falls back to an old version |
| 2026-10-15 | The Claude Code request for the tasks extension is opened, and it is still open | Use explicit handles for slow jobs, and do not depend on the tasks extension |

## FAQ

**What is the latest MCP spec version, and are there MCP spec updates after September?**

On November 9, 2026, the current version is still 2026-07-28. The draft has one schema fix (optional `_meta` restored on some types) and no new incompatible change. Under SEP-3398, merged on October 27, the next version comes in late March 2027. (Common search phrases: "mcp spec updates" and "mcp spec versions." Basis: [versioning page](https://modelcontextprotocol.io/specification/versioning), [draft changelog](https://modelcontextprotocol.io/specification/draft/changelog), [SEP-3398](https://modelcontextprotocol.io/seps/3398-release-cycle-updates).)

**Should an MCP server be stateless, and where does multi-step state go?**

Under 2026-07-28 the protocol is stateless, but your business can still have state. One tool returns an explicit handle, and later calls send the handle back as an argument. The state lives on the server, for example in a database row. The handle only finds it, and each call checks the caller's permissions again.

Add an idempotency key derived from the event for actions with side effects. The EveryInfra `job_id` that we tested is this type of handle, and a fake handle returns a clear `not_found`. (Common search phrases: "mcp server stateless vs stateful" and "should mcp server be stateless," and the [r/mcp thread from October 23](https://www.reddit.com/r/mcp/comments/1xd8ei4/how_are_you_all_handling_multistep_tool_state/). Basis: [tools page](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).)

**A client cannot connect to my 2026-07-28 server and says it is "not a valid MCP server." What do I check?**

First, find out if the client sends new-version requests or the old `initialize`. If your server supports only the new version, the spec recommends that the `initialize` error lists the supported versions. If it does not, an old client can show only a general error. A safer method is to support the old handshake too, as the EveryInfra endpoint does. (Question from: [r/mcp thread "Does the free Gemini on the web support MCP 2026-07-28?"](https://www.reddit.com/r/mcp/comments/1xddkxo/does_the_free_gemini_on_the_web_support_mcp/). Basis: [versioning and compatibility page](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).)

**Are the Mcp-Method and Mcp-Name headers required in the MCP 2026-07-28 protocol?**

Yes. Every Streamable HTTP POST must send `MCP-Protocol-Version` and `Mcp-Method`. `tools/call`, `resources/read`, and `prompts/get` must also send `Mcp-Name`. If a header is missing or does not match the body, the server must return 400 and `-32020`. The endpoint returned 400 and `-32020` for all 6 of our mismatched requests. The valid request with lowercase header names returned 200. (Common search phrases: "mcp 2026-07-28 protocol" and "mcp 2026-07-28 specification." Basis: [Streamable HTTP page](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).)

**Does Claude support MCP 2026-07-28?**

Claude products send requests in the 2026-07-28 format, but public records show that some features are missing. A September 13 report says that the claude.ai connector does not retry a state-only `input_required`. A Claude Code request for the tasks extension was opened on October 15 and is still open. When you integrate, test each "client × feature" cell. (Common search phrases: "mcp 2026-07-28 claude" and "mcp 2026-07-28 anthropic." Basis: [claude-ai-mcp #1027](https://github.com/anthropics/claude-ai-mcp/issues/1027), [claude-code #102347](https://github.com/anthropics/claude-code/issues/102347).)

## Get started

First, open the [data market playground](https://everyinfra.com/en/market?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) to read the catalog for free and make one test call. For a quick start, see the [docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart). Then run `server/discover` and `tools/list` with the curl commands above, to confirm that your network and proxy do not change the request headers. Then call the lowest-price capability once and compare `charged_usd` with this article.

## References

1. Versioning, MCP specification, read 2026-11-09, https://modelcontextprotocol.io/specification/versioning
1. Key Changes (2026-07-28 changelog), MCP specification, 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/changelog
1. Streamable HTTP, MCP specification 2026-07-28, read 2026-11-09, https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
1. Versioning and Compatibility, MCP specification 2026-07-28, read 2026-11-09, https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
1. Deprecated Features, MCP specification 2026-07-28, read 2026-11-09, https://modelcontextprotocol.io/specification/2026-07-28/deprecated
1. Feature Lifecycle, MCP community, read 2026-11-09, https://modelcontextprotocol.io/community/feature-lifecycle
1. Roadmap, MCP, read 2026-11-09, https://modelcontextprotocol.io/development/roadmap
1. SEP-3398: Release Cycle Updates, MCP, merged 2026-10-27, https://modelcontextprotocol.io/seps/3398-release-cycle-updates
1. SEP-3398 merge record, GitHub, 2026-10-27, https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3398
1. SDK Tiering System, MCP community, read 2026-11-09, https://modelcontextprotocol.io/community/sdk-tiers
1. Discovery (server/discover), MCP specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/server/discover
1. Multi Round-Trip Requests, MCP specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
1. Tools, MCP specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/server/tools
1. Authorization, MCP specification 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
1. Changelog (draft), MCP specification, read 2026-11-09, https://modelcontextprotocol.io/specification/draft/changelog
1. The 2026-07-28 Specification, MCP blog, 2026-07-28, https://blog.modelcontextprotocol.io/posts/2026-07-28/
1. The New MCP Roadmap, MCP blog, 2026-08-22, https://blog.modelcontextprotocol.io/posts/mcp-roadmap/
1. The Official Ruby SDK for MCP Reaches Tier 1, MCP blog, 2026-10-30, https://blog.modelcontextprotocol.io/posts/ruby-sdk-tier-1/
1. Ruby SDK v1.2.0 release page, GitHub, https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.2.0
1. MCP conformance test suite, GitHub, https://github.com/modelcontextprotocol/conformance
1. SEP-3405: Conformance-Driven SDK Tiers, GitHub, 2026-09-30, https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3405
1. SEP-3415: Events Extension, GitHub, 2026-10-05, https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415
1. SEP-3498: Separating Data Model from Transport Representation, GitHub, 2026-11-02, https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3498
1. Issue #3449: order of version errors and header errors, GitHub, 2026-10-22, https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3449
1. Issue #3468: input requests lost _meta, GitHub, 2026-10-29 to 2026-11-06, https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3468
1. Issue #3487: header rules for notification POSTs conflict, GitHub, 2026-10-31, https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3487
1. Issue #3488: error responses without id, GitHub, 2026-10-31, https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3488
1. Issue #3492: tool annotations and forced tool calls, GitHub, 2026-11-01, https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3492
1. typescript-sdk issue #3159: old _meta version routed to the new path, GitHub, 2026-11-07, https://github.com/modelcontextprotocol/typescript-sdk/issues/3159
1. typescript-sdk issue #3126: header validation only on McpServer, GitHub, 2026-10-29, https://github.com/modelcontextprotocol/typescript-sdk/issues/3126
1. typescript-sdk issue #3150: large integers change value, GitHub, 2026-11-04, https://github.com/modelcontextprotocol/typescript-sdk/issues/3150
1. typescript-sdk issue #2189: tasks extension implementation, GitHub, 2026-05-29, https://github.com/modelcontextprotocol/typescript-sdk/issues/2189
1. claude-ai-mcp issue #1027: connector does not retry input_required, GitHub, 2026-09-13, https://github.com/anthropics/claude-ai-mcp/issues/1027
1. claude-code issue #102347: support the tasks extension, GitHub, 2026-10-15, https://github.com/anthropics/claude-code/issues/102347
1. vscode issue #308961: tasks client blocks the chat, GitHub, 2026-04-10, https://github.com/microsoft/vscode/issues/308961
1. codex issue #48617: support MCP tasks, GitHub, 2026-09-27, https://github.com/openai/codex/issues/48617
1. RFC 9207: OAuth 2.0 Authorization Server Issuer Identification, IETF, 2022-03, https://www.rfc-editor.org/rfc/rfc9207
1. RFC 8707: Resource Indicators for OAuth 2.0, IETF, 2020-02, https://www.rfc-editor.org/rfc/rfc8707
1. RFC 9728: OAuth 2.0 Protected Resource Metadata, IETF, 2025-04, https://datatracker.ietf.org/doc/html/rfc9728
1. RFC 7591: OAuth 2.0 Dynamic Client Registration Protocol, IETF, 2015-07, https://datatracker.ietf.org/doc/html/rfc7591
1. RFC 9449: OAuth 2.0 Demonstrating Proof of Possession (DPoP), IETF, 2023-09, https://www.rfc-editor.org/rfc/rfc9449
1. JSON-RPC 2.0 Specification, JSON-RPC Working Group, https://www.jsonrpc.org/specification
1. Connect Claude Code to tools via MCP, Claude Code docs, Anthropic, read 2026-11-09, https://code.claude.com/docs/en/mcp
1. r/mcp: How are you all handling multi-step tool state under the new 2026-07-28 stateless spec?, Reddit, 2026-10-23, https://www.reddit.com/r/mcp/comments/1xd8ei4/how_are_you_all_handling_multistep_tool_state/
1. r/mcp: Does the free Gemini on the web support MCP 2026-07-28?, Reddit, 2026-10-23, https://www.reddit.com/r/mcp/comments/1xddkxo/does_the_free_gemini_on_the_web_support_mcp/
1. EveryInfra capability catalog (free), read 2026-11-09, https://api.everyinfra.com/api/v1/social/catalog

### Free Zero-Login Engineering Utilities (MIT Open-Source)

Verify agent configurations and test payload conversions locally in your browser without creating an account:
- **[MCP Config (`mcp.json`) Validator & Generator](https://everyinfra.github.io/everyinfra-browser-extension/mcp-config-validator.html)** — lint and export `mcp.json` across Claude Desktop, Cursor, and Windsurf.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — convert HTTP cURL commands into Remote MCP calls and REST client code.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — model per-1K PAYG USD spend vs. monthly recurring subscriptions ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [MCP Spec 2026-07-28 Integration Verification: 30 Live Checks](https://everyinfra.com/en/blog/mcp-2026-spec-production-readiness). This article was written with AI assistance; numbers come from direct API runs and cited vendor references.*

Next step: Explore live payloads and USD rates on [EveryInfra MCP Server Docs](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) or jump straight to the [EveryInfra Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart).