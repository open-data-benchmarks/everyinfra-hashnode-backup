---
title: "Dual-MCP Competitor Research: Box MCP + Web Data"
slug: box-mcp-server-competitor-research
canonical_url: https://everyinfra.com/en/blog/box-mcp-server-competitor-research
hashnode_url: https://everyinfra.hashnode.dev/box-mcp-server-competitor-research
synced_at: 2026-12-22T00:14:22+08:00
---

> **Architecture Pattern — Private Context + Live Public Signals:** Pairing `mcp.box.com` internal briefs with `api.everyinfra.com/mcp` public reviews cross-checks product claims at `$0.2856–$0.3356` per full competitor sweep. EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription. See live MCP endpoints on [EveryInfra MCP Server](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

Pairing Box MCP (`https://mcp.box.com`) with EveryInfra MCP (`https://api.everyinfra.com/mcp`) cross-checks private docs against public reviews for $0.2856–$0.3570/month across 20 rivals. Box supports `https://mcp.box.com` on all plans and deprecates the legacy self-hosted repo across Claude, ChatGPT, and Grok Build. Our 160 live reviews pulled December 16, 2026 show a 2.78–3.40 star gap between G2 (4.13–4.65) and Trustpilot (1.25–1.40). All external reviews come from live [G2 data API](https://everyinfra.com/en/g2-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) calls, while Box setups are doc-verified configuration examples.

> **Key takeaways**
>
> - The hosted `box mcp server url` (`https://mcp.box.com`) supports all Box plans; December 2026 docs list 57 tools (38 On, 16 Off, 3 Agent published-only).
> - Published apps (Claude, ChatGPT, Figma) with personal OAuth pay `$0` extra for API calls; custom clients meter every call and Enterprise AI Units.
> - On December 16, 2026 (03:15–03:22 SGT), 18 live EveryInfra calls returned 197 records for `$0.017518`, including one empty Reddit call auto-refunded to `$0.000000`.
> - Across 78 `g2/reviews` rows with body text (2 Notion rows omit `text` and `responses`), `text` mirrors `what_do_you_like_best`. Parsing `responses.what_do_you_dislike` lifts Dropbox pricing complaints from 0/20 in `text` (2 free-plan praises) to 12/20 (60%).
> - Monitoring 20 rivals weekly (`$0.003570`/rival across G2, Trustpilot, Reddit) costs `$0.2856` (4 weeks) or `$0.3570` (5 weeks); `$10` lasts 28–35 months.

1. 
1. 
1. 
1. 

## What is the official box mcp server url, and why is self-hosting deprecated in 2026?

The official hosted `box mcp server url` is `https://mcp.box.com`. Box developer guides register it under the server ID `box-remote-mcp` ([Box MCP Server Developer Overview](https://developer.box.com/guides/box-mcp)). Early 2025 tutorials pointed developers to a local Python repository, [box-community/mcp-server-box](https://github.com/box-community/mcp-server-box), running via local stdio with `uv`. Box now marks that self-hosted server deprecated. Both the [Self-Hosted Box MCP Deprecation Guide](https://developer.box.com/guides/box-mcp/self-hosted) and [box/mcp-server-box-remote](https://github.com/box/mcp-server-box-remote) direct every new deployment to `https://mcp.box.com`.

Per `box/mcp-server-box-remote`, `https://mcp.box.com` exposes OAuth resource and authorization metadata ([MCP 2026-07-28 authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), IETF [RFC 9728](https://datatracker.ietf.org/doc/rfc9728/)). Unlike the stateless [MCP 2026-07-28 core specification](https://modelcontextprotocol.io/specification/2026-07-28), Box still meters stateful session initialization. It routes browser sign-in through `https://account.box.com/api/oauth2/authorize` and exchanges tokens at `https://api.box.com/oauth2/token` ([Box MCP Setup Guide](https://developer.box.com/guides/box-mcp/setup)). Users authenticate with their own corporate Box accounts and inherit existing folder permissions. Teams never upload confidential PDF rate cards or product roadmaps into a third-party AI file store ([Box MCP Overview](https://docs.box.com/en/box-mcp)).

Keeping internal documents inside Box solves only half of competitive intelligence. The [G2 2026 Buyer Behavior Report](https://company.g2.com/news/buyer-behavior-2026) (July 22, 2026) surveyed over 1,000 B2B buyers and 50 executive leaders. It found 82% of buyers asked an AI chatbot for software recommendations in the prior 24 months. Software review sites still led shortlist creation at 38%, edging out AI chatbots at 37%. Evaluation is now the longest buying stage, with IT security reviews driving the biggest delay (39% overall; 50% in large enterprises). Static battlecards stored in Box quickly miss fresh billing complaints, sync regressions, and admin friction.

![Isometric architecture illustration without embedded text: on the left, a sealed enterprise vault with an OAuth keycard gate and write-guardrail barrier holding internal pricing binders and product specifications represents the hosted Box MCP server; on the right, a read-only public signal collector gathering G2 review cards, Trustpilot star meters, and Reddit threads represents the EveryInfra remote MCP server; two separate conduits feed a single central AI host desk divided by a teal partition so private internal files never enter external requests.](https://everyinfra.com/articles/box-mcp-server-competitor-research/fig-01-iso-dual-mcp-vault.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Running `https://mcp.box.com` and `https://api.everyinfra.com/mcp` side by side inside one AI client closes that gap without merging trust zones. Box MCP serves as the permission-gated internal record for product specs, commercial terms, and win-loss notes. [EveryInfra Remote MCP](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) supplies structured external data across 138 public platforms and 1,784 capabilities, including `g2/reviews`, `trustpilot/reviews`, and `reddit/search`.

The AI host compares both streams in working memory to draft updated battlecards. Box OAuth tokens stay strictly isolated from the EveryInfra Bearer API key. Our [Claude Custom Connector guide](https://everyinfra.com/en/blog/claude-custom-connector-remote-mcp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) and [Notion MCP workflow](https://everyinfra.com/en/blog/notion-mcp-shared-agent-memory-social-data?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) use a similar split. Box adds tighter governance via Shield labels and write Guardrails.

| Architecture layer | Hosted Box MCP (`https://mcp.box.com`) | EveryInfra Remote MCP (`https://api.everyinfra.com/mcp`) | Operational boundary in dual-MCP sessions |
| --- | --- | --- | --- |
| Data scope | Private enterprise files, rate cards, security docs, Box Hubs | Public reviews (G2, Trustpilot), community threads (Reddit), transcripts (YouTube) across 176 platforms /1,784 capabilities | Internal specs stay private inside the host context; external calls accept only public competitor names, domains, or keywords |
| Authentication model | End-user OAuth 2.0 / 2.1 (`root_readwrite`, `ai.readwrite`, `docgen.readwrite`) | Bearer API Key (`Authorization: Bearer <KEY>`) | Box OAuth tokens stay bound to Box endpoints; EveryInfra keys touch only public web endpoints |
| Exposed tool surface | 57 documented tools (38 default On, 16 default Off, 3 Box Agent tools published-only) | 10 remote MCP tools (`everyinfra_list_capabilities`, `everyinfra_call_api`, `everyinfra_get_job`, `everyinfra_search`, etc.) | Filter to a 6-tool read-only allowlist or enable on-demand loading to prevent 67 schemas from bloating context |
| Write safety & governance | 10 write tools support MCP Guardrails (Enterprise Advanced); read controls rely on Box Shield Smart Access | Strictly read-only public data collection (`readOnlyHint: true`, `destructiveHint: false`) | Lock Box writes to one draft folder or disable Box write tools completely during automated monitoring |
| Pricing mechanics | Published app + personal OAuth: `$0` extra API calls and personal daily Agent quota; custom apps meter API calls and AI Units | Pay-per-successful-page in USD (`g2/reviews` `$0.001389`, `trustpilot/reviews` `$0.001389`, `reddit/search` `$0.000792`), auto-refund on empty results | External data monitoring for 20 competitors stays under `$0.36/month`; primary spend sits in AI host seats and Box AI Units |

## What changed in the December 2026 Box MCP toolset, Box Agent, and MCP Guardrails?

Starting in October 2026, Box shipped three major GA updates to `https://mcp.box.com`. On October 22, 2026, Box launched [MCP Guardrails (GA)](https://support.box.com/hc/en-us/articles/56701418458387-New-MCP-Guardrails-for-the-Box-MCP-Server-Oct-2026) for Enterprise Advanced tenants to enforce boundaries on write tools. On December 1, 2026, [Box AI Content Marking (GA)](https://support.box.com/hc/en-us/articles/58139284222611-Box-AI-content-marking-now-available-Dec-2026) began attaching persistent `Box AI content` metadata to AI-edited files. It also emits `METADATA_INSTANCE_CREATE` or `UPDATE` audit events without visible watermarks. On December 11, 2026, Box shipped [Box Agent through the Box MCP Server (GA)](https://support.box.com/hc/en-us/articles/58466119042835-Box-Agent-through-the-Box-MCP-Server-Dec-2026) and [File version and task tools (GA)](https://support.box.com/hc/en-us/articles/58466337053971-File-version-and-task-tools-in-the-Box-MCP-Server-Dec-2026). External MCP clients can now invoke `ask_box_agent`, `ask_custom_agent`, and `list_custom_agents` directly.

![Screenshot of the official Box MCP Server Available Tools reference page with two teal highlight boxes: the upper box marks Files and folders write tools showing upload_file as Default On with Guardrails Yes and move_file plus upload_file_version as Default Off with Guardrails Yes; the lower box marks the Box Agent and custom agents table showing ask_box_agent, ask_custom_agent, and list_custom_agents as On for published integrations only.](https://everyinfra.com/articles/box-mcp-server-competitor-research/img-doc-box-mcp-tools.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Box official MCP tools reference checked on December 16, 2026, detailing default toggle states, Guardrails eligibility, and published-integration rules.* [Box MCP Server Available Tools screenshot](https://docs.box.com/en/box-mcp/tools)

Our row-by-row audit of [Box MCP Available Tools](https://docs.box.com/en/box-mcp/tools) on December 16, 2026 counts **57 tools across eight categories**. Thirty-eight start On, **16 start Off** (requiring admin activation), and **3 Box Agent tools start On for published integrations only**. The December 11, 2026 release note also introduces `List File Versions`, `Promote File Version` (Off), `Create Task`, and `Update Task` (Off). [Scalekit's September 23, 2026 comparison](https://www.scalekit.com/blog/box-mcp-vs-api) flagged those 16 default-off tools as the main cause of confusion during initial rollouts. External sharing (`add_file_shared_link`, `add_folder_shared_link`), collaborator mutations (`create_collaboration`, `update_collaboration`), and file moves (`move_file`, `move_folder`) all start Off. Custom metadata writes (`set_file_metadata`, `set_folder_metadata`), version uploads (`upload_file_version`), and transfer URLs (`get_upload_url`, `get_download_url`) also start disabled.

| Tool category | Total tools | Default On | Default Off | On for published only | Guardrails-enabled write tools | Role in competitive research |
| --- | --- | --- | --- | --- | --- | --- |
| User & Auth | 1 | 1 | 0 | 0 | 0 | `who_am_i` verifies the active OAuth corporate identity before querying private folders |
| Files & Folders (Read) | 6 | 5 | 1 | 0 | 0 | `get_file_content` reads rate cards and battlecards; `get_file_preview` renders MCP Apps previews; `get_download_url` starts Off |
| Files & Folders (Write) | 14 | 5 | 9 | 0 | 6 | `upload_file`, `copy_file`, `copy_folder` start On with Guardrails; `move_file`, `move_folder`, `upload_file_version` start Off |
| Search | 5 | 5 | 0 | 0 | 0 | `search_files_keyword` locates current pricing PDFs; `search_files_metadata` runs SQL-like queries over tagged battlecards |
| Collaboration (Read / Write) | 8 | 4 | 4 | 0 | 4 | Read comments and tasks (`list_file_comments`, `list_tasks`); `create_file_comment` starts On; all sharing and collaborator writes start Off with Guardrails |
| Box AI | 9 | 9 | 0 | 0 | 0 | `ai_qa_single_file` (1 MB text cap), `ai_qa_multi_file` (up to 25 files), `ai_extract_structured_from_fields` for pricing tables |
| Box Agent & Custom Agents | 3 | 0 | 0 | 3 | 0 | `ask_box_agent` (Enterprise Plus+), `ask_custom_agent` and `list_custom_agents` (Enterprise Advanced); stateless per call |
| Hubs & Doc Gen | 11 | 9 | 2 | 0 | 0 | `list_hubs` and `get_hub_items` query competitive knowledge Hubs; `create_docgen_batch` (default Off) generates client briefs |
| **Total** | **57** | **38** | **16** | **3** | **10** | Plus Dec 11, 2026 GA version-promotion and task tools rolling into the catalog |

![Stacked horizontal bar chart breaking down the 57 Box MCP Server tools documented in December 2026 across 8 categories by governance state: Files and Folders has 20 tools (10 Default On, 10 Default Off, 6 Guardrail write tools), Box AI has 9 (all Default On), Collaboration has 8 (4 Default On, 4 Default Off, 4 Guardrail write tools), Hubs has 7 (6 On, 1 Off), Search has 5 (all On), Doc Gen has 4 (3 On, 1 Off), Box Agent has 3 (all On for published integrations only), and User and Auth has 1 (Default On). Totals: 38 Default On, 16 Default Off, 3 published-only, 10 Guardrails-supported write tools.](https://everyinfra.com/articles/box-mcp-server-competitor-research/fig-05-box-mcp-tools-governance.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Every request to `https://mcp.box.com` passes three checks in [Box Permission-Aware Access](https://developer.box.com/guides/box-mcp/permission-aware-access). Those layers are **user identity × OAuth scopes × Box content permissions** (collaborators, folder inheritance, and Shield labels). Admins control tools globally or per integration, with no per-user or per-group toggles ([Manage Tool Access](https://docs.box.com/en/box-mcp/admin-controls)). Disabling a tool mid-session blocks calls immediately and returns `Tool has been disabled by the enterprise admin`.

Admin precedence rules set two boundaries on write protection. **MCP Guardrails apply strictly to 10 write tools, never to reads**. Turning a write tool Off globally and On inside one integration disables global Guardrails for that integration ([Box MCP Admin Controls](https://docs.box.com/en/box-mcp/admin-controls)).

| Guardrail write tool | Category | Default | Primary risk controlled |
| --- | --- | --- | --- |
| `upload_file` | Files & Folders | On | Restrict destination folder (allowlist) or block externally accessible targets (denylist) |
| `copy_file` / `copy_folder` | Files & Folders | On | Prevent copying classified files into unapproved folders |
| `move_file` / `move_folder` | Files & Folders | Off | Block autonomous reorganization outside approved trees |
| `upload_file_version` | Files & Folders | Off | Restrict full-file overwrites to vetted draft locations |
| `add_file_shared_link` / `add_folder_shared_link` | Collaboration | Off | Stop creation of open or external share links |
| `create_collaboration` / `update_collaboration` | Collaboration | Off | Enforce Managed and External User Criteria on invites |

Enabled globally, Guardrails enforce three rules in [Advanced Guardrails in Box AI](https://docs.box.com/en/box-ai/admins/guardrails-in-box-ai). They cover Content Restrictions (folder, Hub, or label allowlists and denylists), Managed User Criteria, and External User Criteria. Only denylist mode (`Don't allow on specific items`) exposes the toggle blocking externally accessible items. To block reads of confidential M&A memos or unannounced pricing, configure [Box Shield Smart Access policies](https://docs.box.com/en/box-shield/shield-smart-access-policies/about-smart-access). Smart Access supports up to 26 rules (25 labels plus 1 unclassified fallback) in monitor-only or enforced mode.

Three practical constraints govern the December 2026 Box Agent tools. First, plan gating is strict ([Box AI Features in Business Plans](https://docs.box.com/en/box-ai/box-ai-features-in-business-plans)). Free, Developer, Business, Business Plus, and Enterprise plans exclude Box Agent MCP tools. Enterprise Plus unlocks `ask_box_agent`, while Enterprise Advanced unlocks `ask_custom_agent` and `list_custom_agents`. Admins must also enable `AI via API/MCP/A2A/CLI`, `AI Home`, and `AI Studio` ([Configuring Box AI](https://docs.box.com/en/box-ai/admins/configuring-box-ai)). Second, **Box Agent MCP tools carry zero conversation memory**, so each `ask_box_agent` prompt must pass file IDs, criteria, and output format.

Third, text-size ceilings silently truncate oversized files. [Box AI Limits and Pricing](https://developer.box.com/guides/box-ai/limits-and-pricing) (December 9, 2026) caps API prompts at 10,000 characters and single-file text at 2 MB (25 files max). The MCP reference narrows `ai_qa_single_file` and `ai_extract_freeform` further to **1 MB** of text. Split large annual PDF decks into per-competitor briefs before querying them via Box AI tools.

## How do dual-MCP setups differ across Claude, ChatGPT, Grok Build (formerly Cursor), and the Anthropic API?

Client setups follow two distinct tracks. Claude (Web/Desktop/Cowork) and ChatGPT (Apps/Plugins) connect as **published Integrations Center apps**. They need no custom client secret and incur zero extra Box API call fees. Claude Code, Grok Build (formerly Cursor), and Anthropic Messages API pipelines connect via **Custom Box MCP Server** credentials. Box admins must register exact redirect URIs, and each tool call incurs Box API metering.

On November 30, 2026, SpaceXSI rebranded Cursor desktop (acquired in August 2026) as **Grok Build** ([Grok Build announcement](https://grok.com/news/cursor-is-now-grok-build)). Grok Build stays compatible with `.cursor/mcp.json` and adds `/import-claude` to migrate MCP setups. Box updated its guide to [Grok Build (formerly Cursor)](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/grok-build) in its supported platforms directory ([Box Supported AI Platforms](https://docs.box.com/en/box-mcp/supported-ai-platforms)).

| AI host | Box MCP app category | Box auth & redirect URI | EveryInfra MCP setup | Box API call billing | Box AI / Agent billing | Best fit for competitive research |
| --- | --- | --- | --- | --- | --- | --- |
| **Claude (Web / Desktop / Cowork)** | Published (`Claude` in Admin Console) | End-user Box OAuth; supports verified-domain restriction | Custom remote connector (`https://api.everyinfra.com/mcp`, HTTPS 443, Bearer key; Free limited to 1 custom connector) | Included (`$0` extra) | Matches Box Web App; Agent uses personal daily quota | Interactive PMM and SE battlecard reviews with MCP Apps inline Box file previews |
| **ChatGPT (Apps / Plugins)** | Published (`ChatGPT MCP Server`) | End-user Box OAuth; Enterprise supports domain restriction via OpenAI Support | Add and manage connected apps and custom MCP plugins inside `Settings > Plugins` | Included (`$0` extra) | Matches Box Web App; Agent uses personal daily quota | GTM managers running ad-hoc `@Box` + public review cross-checks |
| **Claude Code (CLI)** | Custom (`Custom Box MCP Server`) | Admin-issued Client ID/Secret; `http://localhost:PORT/callback` | `claude mcp add --transport http everyinfra ...` (`type: http` mandatory) | 1 billable API call per tool call (plus init and `tools/list`) | Always consumes enterprise AI Units | Analysts automating local CSV exports, script generation, and diff reports |
| **Grok Build (formerly Cursor)** | Custom (`Custom Box MCP Server`) | Admin-issued Client ID/Secret; `cursor.com/agents/mcp/oauth/callback` or `localhost:8787/callback` | `.cursor/mcp.json` with `url`, `headers`, and `${env:VAR}` interpolation | 1 billable API call per tool call | Always consumes enterprise AI Units | Engineering teams mapping competitor feature complaints directly to code repos |
| **Anthropic Messages API** | Custom (`Custom Box MCP Server`) | Server-injected user OAuth token inside `mcp_servers` array | Second entry in `mcp_servers` with Bearer token + `MCPToolset` allowlist | 1 billable API call per tool call | Always consumes enterprise AI Units | Unattended weekly cron jobs with pinned tool definitions (`mcp-client-2026-09-15`) |

Box and EveryInfra parameters align with December 2026 docs from Box, Anthropic, OpenAI, and Grok Build. We did not run live calls against a paid Box Enterprise tenant. Treat all Box snippets as verified configuration examples; EveryInfra endpoints and tool names reflect live calls on December 16, 2026.

### Configuration example 1: Claude (Web / Desktop) and ChatGPT visual connectors

For Claude, a Box admin opens `Admin Console > Integrations`, filters by `MCP`, and sets **Claude** to `Available to all users`. End users then click `+ > Connectors > Add connectors`, search **Box**, and complete OAuth sign-in ([Box Setup for Claude](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/claude)). Claude Enterprise admins can enable [verified-domain connector restrictions](https://support.claude.com/en/articles/15402193-restrict-verified-domain-connectors-to-your-enterprise) to block personal accounts. They can also deploy [Claude Auto-connect](https://support.claude.com/en/articles/15537633-auto-connect-your-organization-s-apps-to-claude) (December 11, 2026) via Okta, WorkOS, or Descope. Next, add `https://api.everyinfra.com/mcp` with your Bearer key under `Add custom connector` ([Claude Custom Connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)). Anthropic sends remote MCP traffic over HTTPS 443; Free plans allow 1 custom connector, and `On demand` mode helps above 10 connectors ([Claude Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities)).

ChatGPT uses a parallel flow. The Box admin enables `ChatGPT MCP Server`, and users connect **Box** in `Apps` or `Settings > Plugins` ([Box Setup for ChatGPT](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/chatgpt); [Connected Apps](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt)). Users then invoke Box in chat via `+ > More` or `@Box`. OpenAI's [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) and [Custom MCP Servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) cover connecting trusted custom MCP servers and managing workspace permissions across Chat, Work, and Codex. For Deep Research or Company Knowledge, [OpenAI's MCP docs](https://platform.openai.com/docs/mcp) expect `search` and `fetch` tools returning `structuredContent`.

### Configuration example 2: Claude Code CLI dual-MCP registration

For Claude Code, open `Admin Console > Integrations > Custom Box MCP Server > Add Integration Credentials`. Set the redirect URI to `http://localhost:8080/callback` and copy the Client ID and Secret ([Box Setup for Claude Code](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/claude-code)). Next, register both remote endpoints from your terminal. Per [Claude Code MCP docs](https://code.claude.com/docs/en/mcp), JSON configs with a `url` must include `"type": "http"` (or `"streamable-http"`). Otherwise, Claude Code treats the entry as stdio and skips it:

```bash
# 1. Add hosted Box MCP (paste the Box Client Secret when prompted to trigger browser OAuth)
claude mcp add-json box-mcp \
  '{"type":"http","url":"https://mcp.box.com","oauth":{"clientId":"YOUR-BOX-CLIENT-ID","callbackPort":8080}}' \
  --client-secret

# 2. Add EveryInfra remote MCP
# Note: Your shell expands ${EVERYINFRA_API_KEY} in double quotes and writes the plaintext key to local ~/.claude.json (not committed to git).
# For a shared repo .mcp.json, write literal "Bearer ${EVERYINFRA_API_KEY}" manually so Claude Code expands it at runtime.
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp \
  --header "Authorization: Bearer ${EVERYINFRA_API_KEY}"

# 3. Launch Claude Code and run /mcp to verify both box-mcp and everyinfra are connected
```

An October 10, 2026 `r/mcp` thread ([r/mcp thread](https://www.reddit.com/r/mcp/comments/1x2oit3/box_mcp_works_great/), *Box MCP works great*) tracks community deployment feedback. The [MCP 2026-07-28 authorization spec](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) deprecates Dynamic Client Registration (DCR) in favor of static credentials and Client ID Metadata Documents (CIMD). If authorization fails, disable DCR and enter static Box credentials first. Then verify that your local callback port matches the Box Admin Console redirect URI exactly.

### Configuration example 3: Grok Build (formerly Cursor) `mcp.json`

[Grok Build MCP docs](https://cursor.com/docs/mcp) confirm that `.cursor/mcp.json` works in Agents Window and Terminal UI. It supports `${env:VAR}` interpolation and MCP Apps widgets. First, register `https://www.cursor.com/agents/mcp/oauth/callback` (Web) and `http://localhost:8787/callback` (Desktop) in `Custom Box MCP Server`. Then open `Settings > Tools and MCPs > Add Custom MCP` and save this config ([Box Setup for Grok Build](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/grok-build)):

```text
{
  "mcpServers": {
    "box": {
      "url": "https://mcp.box.com",
      "auth": {
        "CLIENT_ID": "${env:BOX_MCP_CLIENT_ID}",
        "CLIENT_SECRET": "${env:BOX_MCP_CLIENT_SECRET}"
      }
    },
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:EVERYINFRA_API_KEY}"
      }
    }
  }
}
```

### Configuration example 4: Anthropic Messages API with strict read-only tool allowlists

For scheduled server reporting, the [Messages API MCP Connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) accepts multiple `mcp_servers` in one request. Use `MCPToolset` to allowlist tools, enable `defer_loading`, and pin catalogs ([Box Setup for Messages API](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/anthropic-messages-api)). Send HTTP header `anthropic-beta: mcp-client-2026-09-15` with every request. Inject both `authorization_token` values in server code, since `${...}` placeholders in JSON do not auto-expand:

```text
{
  "model": "claude-sonnet-4-5",
  "max_tokens": 2048,
  "mcp_servers": [
    {
      "type": "url",
      "url": "https://mcp.box.com",
      "name": "box-remote-mcp",
      "authorization_token": "${BOX_USER_OAUTH_ACCESS_TOKEN}"
    },
    {
      "type": "url",
      "url": "https://api.everyinfra.com/mcp",
      "name": "everyinfra",
      "authorization_token": "${EVERYINFRA_API_KEY}"
    }
  ],
  "tools": [
    {
      "type": "mcp_toolset",
      "mcp_server_name": "box-remote-mcp",
      "default_config": { "enabled": false },
      "configs": {
        "search_files_keyword": { "enabled": true },
        "get_file_content": { "enabled": true },
        "ai_extract_structured_from_fields": { "enabled": true }
      }
    },
    {
      "type": "mcp_toolset",
      "mcp_server_name": "everyinfra",
      "default_config": { "enabled": false },
      "configs": {
        "everyinfra_list_capabilities": { "enabled": true },
        "everyinfra_call_api": { "enabled": true },
        "everyinfra_get_job": { "enabled": true }
      }
    }
  ]
}
```

Allowlisting cuts 67 combined schemas (57 from Box plus 10 from EveryInfra) down to 6 read-only tools. Note that `ai_extract_structured_from_fields` deducts enterprise AI Units on every Messages API call. On November 24, 2026, Anthropic reported in [Skills over MCP and Tool Search](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) that Tool Search cuts multi-server schema context overhead by over 85%. EveryInfra's compact `tools/list` JSON-RPC response measures 14,016 bytes (18,135 bytes formatted with 2-space indentation across the current 10-tool surface). Exposing only three data tools saves substantial prompt tokens on every turn.

## What does a live dual-MCP round-trip return? Evidence from 18 real API calls

At 03:13 SGT on December 16, 2026, we queried the free [EveryInfra public capabilities catalog](https://api.everyinfra.com/api/v1/social/catalog) (176 platforms, 1,784 capabilities) and MCP `tools/list` (full tool catalog; currently 10 tools). We then ran **18 live EveryInfra calls across four SGT windows**: 03:15, 03:17–03:18, 03:19–03:20, and 03:21–03:22 on December 16, 2026. The batch spanned `g2/reviews`, `trustpilot/reviews`, `reddit/search`, `youtube/search`, and `youtube/transcript`. Those 18 calls returned 197 items (17 billed calls plus 1 auto-refunded empty search) for **`$0.017518`**.

![Animated 8-second workflow diagram showing five stations of a dual-MCP competitor research loop: Station 1 connects Box MCP (OAuth) and EveryInfra MCP (Bearer key) in parallel inside the AI host; Station 2 reads private internal pricing sheets and battlecards from Box without sending private text externally; Station 3 calls everyinfra_call_api for g2/reviews ($0.001389), trustpilot/reviews ($0.001389), and reddit/search ($0.000792); Station 4 cross-checks internal claims against G2 what_do_you_dislike and Trustpilot billing complaints; Station 5 writes a weekly draft to a Guardrails-scoped Box folder. Center callout reads $0.00357 per competitor per week, $0.29 per month for 20 competitors (4 weeks).](https://everyinfra.com/articles/box-mcp-server-competitor-research/fig-02-dual-mcp-flow.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

EveryInfra's `everyinfra_call_api` tool uses the same `POST https://api.everyinfra.com/api/v1/social` contract. See [G2 Reviews API](https://everyinfra.com/en/g2-api/reviews?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), [Trustpilot Reviews API](https://everyinfra.com/en/trustpilot-api/reviews?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), and [Reddit Search API](https://everyinfra.com/en/reddit-api/search?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) for full specs. The catalog verified on December 16, 2026 SGT defines these exact parameters and `response_fields`:

| Capability | Unit price | Page size | Required / optional params | Key `response_fields` |
| --- | --- | --- | --- | --- |
| `g2/reviews` | `$0.001389` | 20 (`max_limit: 100`) | `url` (slug or path); `sort`, `page_token` | `id`, `title`, `text`, `rating`, `rating_scale`, `responses`, `author_business_size`, `product_name`, `posted_at` |
| `trustpilot/reviews` | `$0.001389` | 20 (`max_limit: 200`) | `company` (domain); `lang`, `date`, `sort`, `stars`, `verified_only` | `id`, `title`, `text`, `rating`, `language`, `is_verified`, `source`, `country`, `reply_text`, `posted_at` |
| `reddit/search` | `$0.000792` | 10 (`max_limit: 100`) | `keyword`; `date_range`, `sort`, `include_post_text`, `page_token` | `id`, `url`, `title`, `text`, `community`, `like_count`, `comment_count`, `posted_at`, `flair`, `domain` |

Any team can reproduce our exact pulls from the command line:

```bash
# 1. Fetch latest 20 G2 reviews for Dropbox ($0.001389 per page)
curl -s -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"platform":"g2","action":"reviews","params":{"url":"dropbox","sort":"newest"}}'

# 2. Fetch latest 20 Trustpilot reviews for Box ($0.001389 per page)
curl -s -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"platform":"trustpilot","action":"reviews","params":{"company":"box.com","sort":"newest"}}'

# 3. Search Reddit for real-world Box MCP deployment discussions ($0.000792 per page)
curl -s -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer ${EVERYINFRA_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"platform":"reddit","action":"search","params":{"keyword":"box mcp","date_range":"past_year","sort":"relevance"}}'
```



| Window (Dec 16, 2026 SGT) | Capability | Target & key params | Rows returned | Saved JSON (indent=2) | Charged (USD) | Key observation |
| --- | --- | --- | --- | --- | --- | --- |
| 03:15 SGT | `youtube/search` | `keyword="box mcp server"` | 10 | 10.4 KB | `$0.000778` | Located top-viewed official Box demos and CTO interview |
| 03:15 SGT | `trustpilot/reviews` | `company="dropbox.com", sort="newest"` | 20 | 27.8 KB | `$0.001389` | EN mean 1.40/5; 18/20 rated 1–2 stars |
| 03:15 SGT | `reddit/search` | `keyword="dropbox enterprise pricing", past_year` | 0 | 1.7 KB | `$0.000000` | Empty result auto-refunded (`empty_result_refunded`) |
| 03:17 SGT | `youtube/transcript` × 3 | 3 official Box videos (Claude demo, architecture, CTO security) | 3 | 101.2 KB | `$0.001668` | Captured MCP Apps inline preview steps & 3 security threats |
| 03:18 SGT | `trustpilot/reviews` × 2 | `box.com` (EN) & `dropbox.com` (`lang="es"`) | 40 | 57.8 KB | `$0.002778` | Box EN mean 1.25/5; Dropbox ES mean 1.35/5 |
| 03:18 SGT | `reddit/search` × 3 | `box enterprise`, `dropbox business`, `box mcp` | 5 | 7.1 KB | `$0.002376` | Surfaced enterprise Box MCP admin threads & truck-rental noise |
| 03:19–03:20 SGT | `g2/reviews` × 2 | `url="dropbox"`, `url="notion"` (`sort="newest"`) | 40 | 71.2 KB | `$0.002778` | Dropbox mean 4.18/5; Notion raw mean 4.125/5 (4.13 rounded, 4.12 via Python `round()`, 4.34 excluding 1 empty 0-star row) |
| 03:20 SGT | `reddit/search` × 2 | `keyword="dropbox"`, `keyword="notion"` (`past_month`) | 19 | 10.0 KB | `$0.001584` | Notion 10 threads totaled 1,209 upvotes & 836 comments |
| 03:20 SGT | `trustpilot/reviews` | `company="notion.so", sort="newest"` | 20 | 32.1 KB | `$0.001389` | Notion mean 1.35/5; highest billing/refund density in set |
| 03:21–03:22 SGT | `g2/reviews` × 2 | `url="egnyte"`, `url="box"` (`sort="newest"`) | 40 | 83.8 KB | `$0.002778` | Egnyte mean 4.28/5; Box mean 4.65/5 |
| **Total (4 windows)** | **5 capabilities / 18 calls** | **4 enterprise content platforms + Box official videos** | **197 rows** | **403.1 KB** | **`$0.017518`** | **17 billed calls + 1 automatic empty-result refund** |

Two sanitized live payloads from December 16, 2026 SGT show the response structure (reviewer name redacted). Dropbox `g2/reviews` (`req_998dd256d45644e9`, 03:19:35 SGT) returned three `responses` fields, and `reddit/search` (`req_8ee3531ef0104dbc`, 03:15:28 SGT) returned `empty_result_refunded`:

```text
// A. g2/reviews live response (2026-12-16 03:19:35 SGT, 20 items, charged_usd: 0.001389)
{
  "id": "req_998dd256d45644e9",
  "platform": "g2",
  "action": "reviews",
  "count": 20,
  "results": [
    {
      "record_type": "review",
      "id": "14414065",
      "title": "Super reliable for sharing large ad creatives with clients",
      "rating": 4.5,
      "rating_scale": 5,
      "author_business_size": "Small Business (50 or fewer emp.)",
      "posted_at": "2026-12-15T05:50:02.894000-06:00",
      "responses": {
        "what_do_you_like_best": "Honestly, the desktop folder setup is what makes it work so well for me...",
        "what_do_you_dislike": "The pricing jumps up pretty quickly once you run out of base storage, especially when you are storing heavy 4K ad shoots and paying for multiple team seats...",
        "what_problems_is_it_solving": "We used to waste hours digging through buried email threads..."
      }
    }
  ],
  "billing": { "charged": true, "charged_usd": 0.001389 }
}

// B. reddit/search empty-result auto-refund (2026-12-16 03:15:28 SGT, charged_usd: 0.0)
{
  "id": "req_8ee3531ef0104dbc",
  "platform": "reddit",
  "action": "search",
  "count": 0,
  "results": [],
  "billing": {
    "charged": false,
    "charged_usd": 0.0,
    "reason": "empty_result_refunded"
  }
}
```

![Sanitized screenshot of live EveryInfra API JSON responses from December 16, 2026 SGT with personal reviewer names removed: the top teal box highlights responses.what_do_you_dislike inside a 4.5-star Dropbox G2 review citing rapid pricing increases for 4K assets and team seats; the bottom teal box highlights the zero-result reddit/search billing object showing charged false, charged_usd 0.0, and reason empty_result_refunded.](https://everyinfra.com/articles/box-mcp-server-competitor-research/img-api-g2-dislike-response.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Live EveryInfra response structure verified on December 16, 2026 SGT: structured G2 dislike fields and zero-result automatic refund.* [EveryInfra live API response screenshot](https://api.everyinfra.com/api/v1/social/catalog)

Pairing those live transcripts with our API pulls shows the Claude UX. Box's January 30, 2026 demo ([YouTube video](https://www.youtube.com/watch?v=uN7GcF8is3o), 185,881 views; transcript pulled at 03:17 SGT) shows `get_file_preview` in action. That tool triggers the [MCP Apps extension](https://modelcontextprotocol.io/extensions/apps/overview), rendering a scrollable `ui://` document viewer inside a sandboxed iframe ([Box MCP Apps blog](https://blog.box.com/mcp-apps-claude-box-mcp-server-blog-post)). An analyst inspects the internal PDF pricing table in chat while the model pulls `g2/reviews` and `trustpilot/reviews` JSON on the next turn.

## Why do G2 and Trustpilot diverge by up to 3.40 stars, and what three data traps break naive prompts?

Scores across our **160 live reviews** and **24 Reddit threads** diverge sharply between G2 and Trustpilot. On G2, latest-20 means range from **4.13 to 4.65** (Box 4.65, Egnyte 4.28, Dropbox 4.18, Notion 4.125). Notion rounds to 4.13 (4.12 in Python `round()`), or **4.34** across 19 rows excluding one bodyless 0-rating record. On Trustpilot, the same vendors drop to **1.25 to 1.40** (Box 1.25, Dropbox EN 1.40, Dropbox ES 1.35, Notion 1.35)—a **+2.78 to +3.40 star gap**. Note that Dropbox's Spanish Trustpilot page has fewer reviews, so its 20 items span three years (2023-06-05 to 2026-10-20). Across all four Trustpilot pages (80 rows), **18 of 20 (90%)** are 1- or 2-star ratings. None carry a `Verified` badge (`0/20`) or a vendor reply (`0/20`).

![Dumbbell comparison chart contrasting mean scores of the latest 20 live G2 reviews versus the latest 20 live Trustpilot reviews pulled on December 16, 2026 SGT (5-point scale): Box scores 4.65 on G2 versus 1.25 on Trustpilot (+3.40 gap); Dropbox EN scores 4.18 versus 1.40 (+2.78 gap); Dropbox ES scores 1.35 on Trustpilot (+2.83 below G2); Notion scores 4.13 (exact 4.125; 4.34 excluding one 0-rating stub) versus 1.35 (+2.78 gap); Egnyte appears as a G2 baseline at 4.28.](https://everyinfra.com/articles/box-mcp-server-competitor-research/fig-03-g2-vs-trustpilot-gap.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

| Product | G2 latest-20 mean | G2 rating split (5 / 4.5 / 4 / ≤3.5) | G2 company size (SMB / Mid / Ent) | G2 `what_do_you_dislike` filled | Trustpilot latest-20 mean | Trustpilot 1–2★ share | Trustpilot verified / vendor replies | G2 − Trustpilot gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Box** | **4.65** | 12 / 4 / 2 / 2 | 13 / 5 / 2 (65% / 25% / 10%) | 20/20 (100%) | **1.25** (EN, Nov 2025–Oct 2026) | 18/20 (90%) | 0/20 / 0/20 | **+3.40 stars** |
| **Dropbox (EN)** | **4.18** | 7 / 5 / 4 / 4 | 16 / 2 / 2 (80% / 10% / 10%) | 20/20 (100%) | **1.40** (EN, Oct–Dec 2026) | 18/20 (90%) | 0/20 / 0/20 | **+2.78 stars** |
| **Dropbox (ES)** | 4.18 (same G2 set) | Same | Same | Same | **1.35** (ES, Jun 2023–Oct 2026; ES 14, CO 2, CR 2, DO 1, CL 1) | 18/20 (90%) | 0/20 / 0/20 | **+2.83 stars** |
| **Notion** | **4.13** (4.125 raw; 4.34 excl. 0★ stub) | 7 / 2 / 9 / 2 | 16 / 4 / 0 (80% / 20% / 0%) | 18/20 (90%) | **1.35** (EN, Sep–Dec 2026) | 18/20 (90%) | 0/20 / 0/20 | **+2.78 stars** |
| **Egnyte** | **4.28** | 7 / 4 / 6 / 3 | 14 / 4 / 2 (70% / 20% / 10%) | 20/20 (100%) | Not pulled (G2 control set) | — | — | — |

Platform mechanics explain why agents should never average G2 and Trustpilot into one score. [Trustpilot's TrustScore documentation](https://help.trustpilot.com/s/article/TrustScore-and-star-rating-explained?language=en_US) weights recency and frequency against seven neutral 3.5-star baseline reviews. [Trustpilot's Verified badge rules](https://help.trustpilot.com/s/article/Why-are-some-reviews-marked-Verified?language=en_US) restrict `Verified` tags to automated merchant invitations or validated purchase proofs. Meanwhile, [Trustpilot Guidelines for Businesses (v7.3)](https://legal.trustpilot.com/for-businesses/guidelines-for-businesses) (September 2026) ban incentivized review solicitation.

When B2B vendors focus review outreach on G2 and ignore Trustpilot, Trustpilot fills with organic escalations (79 of 80 rows carry `source: "Organic"`, plus 1 `BasicLink`). Notion's 20 reviews mentioned `support` 22 times, `refund` 17, `charge` 16, and `billing` 14. Box's 20 reviews mentioned `account` 15 times, `cancel` 10, `refund` 9, and `customer service` 8.

| Trustpilot sample (20 rows) | Billing / cancel / refund rows | Support rows | Lockout / delete rows | Top geographies |
| --- | --- | --- | --- | --- |
| `box.com` (EN) | 8/20 | 8/20 | 6/20 | US 11, GB 6, AU 1, SE 1, DE 1 |
| `dropbox.com` (EN) | 9/20 | 8/20 | 9/20 | US 5, GB 4, CA 3, AU 3, NL 2 |
| `dropbox.com` (ES, `lang="es"`) | 6/20 | 11/20 | 5/20 | ES 14, CO 2, CR 2, DO 1, CL 1 |
| `notion.so` (EN) | 12/20 | 10/20 | 8/20 | GB 4, LT 2, BR 1, EE 1, DE 1 |

Each channel answers a different sales question: G2 measures day-to-day product strengths and feature gaps, whereas Trustpilot surfaces post-purchase billing, cancellation, and account-lockout hazards.



### Trap 1: G2's `text` field mirrors praise only—skipping `responses.what_do_you_dislike` hides 60% of Dropbox pricing complaints

Across **78 of 80** live `g2/reviews` records with review text (2 Notion stubs omit `text` and `responses`), top-level `text` duplicates `responses.what_do_you_like_best` verbatim. Asking Claude or ChatGPT to summarize `text` skips the structured dislike section entirely. Yet **78 of 80 (97.5%)** records populate `responses.what_do_you_dislike` (20/20 on Box, Dropbox, and Egnyte; 18/20 on Notion). On Dropbox, `text` holds **0 of 20** pricing complaints (only 2 positive free-plan mentions). Reading `responses.what_do_you_dislike` reveals **12 of 20 (60%)** paid pricing complaints (15/20 including free caps) and **10 of 20** sync issues. Box `what_do_you_dislike` surfaces **7 of 20** sync or speed issues and **3 of 20** paid pricing complaints (4/20 with free caps). Egnyte `what_do_you_dislike` logs **4 of 20** pricing complaints, and Notion logs **1 of 20** pricing plus **7 of 20** speed/offline issues.

![Grouped horizontal bar chart comparing pricing and plan complaint counts detected when reading only top-level text versus parsing responses.what_do_you_dislike across 20 live G2 reviews per vendor (December 16, 2026 SGT), alongside sync/speed dislike counts: Dropbox jumps from 0 complaints in text to 12 paid pricing complaints in dislike (15 including free storage limits; 10 sync complaints), Box from 1 to 3 (4 including free storage limit; 7 sync/speed complaints), Egnyte from 0 to 4 (6 sync/performance), and Notion from 0 to 1 (7 speed/offline).](https://everyinfra.com/articles/box-mcp-server-competitor-research/fig-04-g2-dislike-hidden-signals.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

| Source & product sample | Saved JSON size | Field quirk observed in live JSON | Billing / pricing signal | Product / admin signal | Prompt rule for the AI host |
| --- | --- | --- | --- | --- | --- |
| `g2/reviews` (Dropbox, 20 rows) | 38.9 KB (~9,731 tokens) | `text` equals `what_do_you_like_best`; `author_job_title` key omitted; no summary row | 0/20 complaints in `text` (2 free-plan praises) vs **12/20** in `what_do_you_dislike` (15/20 incl. free caps) | `sync` hits 23 times; 10/20 sync/speed complaints in `dislike` | Extract `responses.what_do_you_dislike` and `author_business_size`; ignore duplicate `text` |
| `g2/reviews` (Box, 20 rows) | 39.1 KB (~9,772 tokens) | 20/20 include 3-part `responses`; 13/20 SMB, only 2/20 Enterprise (>1,000 emp.) | 1/20 complaints in `text` vs 3/20 paid pricing in `what_do_you_dislike` (4/20 incl. free cap) | `ai` hits 13 times, `permission` 6; 7/20 offline/sync/speed complaints | Segment findings by `author_business_size` so SMB feedback is not labeled Enterprise |
| `trustpilot/reviews` (Box / Dropbox / Notion) | 27.8–32.1 KB (~6,960–8,030 tokens) | `is_verified` is `false` on all 20 rows and `reply_text` is omitted; `lang="es"` isolates Spanish reviews | 6–12/20 billing/cancel/refund mentions (Notion peaks at 12/20) | 5–11/20 support or lockout complaints per 20-review page | Label explicitly as unverified organic escalation data, never overall CSAT |
| `reddit/search` (`box mcp` / `notion` / `dropbox`) | 1.7–5.7 KB (~420–1,440 tokens) | All non-stopword terms must match (0 rows = auto-refund); `dropbox` 9 rows omitted timestamps/likes keys | Tracks churn narratives (Notion 10 threads: 1,209 upvotes, 836 comments) | Surfaces Box public-link MCP invisibility & lack of in-place `.docx` edits | Pair generic brand words like `box` with product context (`box mcp`) and filter by `community` |

### Trap 2: Generic brand words on Reddit pull unrelated industries

At 03:18 SGT, `reddit/search` with `keyword="box enterprise"` returned one thread from `r/BoxTruckStartup`: *Penske Box Truck or Enterprise*. That post compares moving trucks, unrelated to Box cloud storage. Narrowing to `keyword="box mcp"` returned three threads, including two enterprise IT reports. A November 13, 2026 `r/ClaudeAI` thread ([r/ClaudeAI admin discussion](https://www.reddit.com/r/ClaudeAI/comments/1xvkkew/claude_enterprise_admin_thoughts_on_the_box_mcp/)) tracks enterprise admin discussion of Box MCP. Per Box's Permission-Aware Access and Tools docs, MCP search honors collaborator permissions rather than open share links. Box MCP also omits in-place `.docx` or `.xlsx` editors, requiring full replacement via default-off `upload_file_version`. Qualify short brand names and whitelist relevant subreddits (`SaaS`, `sysadmin`, `ClaudeAI`, `mcp`, `Notion`, `dropbox`) before summarizing Reddit data.

| Live `reddit/search` query | `date_range` | Rows | Charged | Top communities | Signal vs noise |
| --- | --- | --- | --- | --- | --- |
| `box mcp` | `past_year` | 3 | `$0.000792` | `ClaudeAI` (2), `mcp` (1) | High signal: community deployment & enterprise admin threads |
| `notion` | `past_month` | 10 | `$0.000792` | `Notion` (8), `degoogle`, `SaaS` | High signal: 1,209 upvotes, 836 comments |
| `dropbox` | `past_month` | 9 | `$0.000792` | `dropbox` (2), `DropboxOfficial` (2) | Mixed: sync & migration threads; omitted dates/likes keys |
| `dropbox business` | `past_year` | 1 | `$0.000792` | `dropboxbusiness` (1) | Narrow German thread (3 upvotes, 5 comments) |
| `box enterprise` | `past_year` | 1 | `$0.000792` | `BoxTruckStartup` (1) | Off-topic noise (box-truck rental comparison) |
| `dropbox enterprise pricing` | `past_year` | 0 | `$0.000000` | — | Zero rows; automatic full refund |

### Trap 3: Twenty competitors of raw JSON reach 1.2–1.7 MB and crowd out the context window

We estimate roughly 1 token per 4 bytes of English JSON (actual counts depend on the model tokenizer). Saved with 2-space indentation and `billing`/`quota` envelopes (1 KB = 1,000 B), `g2/reviews` files measure 32.3–44.7 KB (~8,070–11,180 tokens). Saved `trustpilot/reviews` files measure 27.8–32.1 KB (~6,960–8,030 tokens), and `reddit/search` files measure 1.7–5.7 KB (~420–1,440 tokens). One competitor consumes roughly 62 to 83 KB (~15,500 to 20,600 tokens). Pulling 20 competitors inside one uncompacted chat dumps **1.2 to 1.7 MB (about 310,000 to 410,000 tokens)** into the window, filling context and hurting recall. Compress each competitor into a 150-word brief right after fetching, or pre-extract key fields in Python before comparing Box docs:

```text
import json
import os
import urllib.request

API_URL = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]

def call_ei(platform: str, action: str, params: dict) -> dict:
    payload = json.dumps({"platform": platform, "action": action, "params": params}).encode()
    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode())

def collect_competitor_brief(g2_slug: str, domain: str, reddit_query: str) -> dict:
    g2 = call_ei("g2", "reviews", {"url": g2_slug, "sort": "newest"})
    tp = call_ei("trustpilot", "reviews", {"company": domain, "sort": "newest"})
    rd = call_ei("reddit", "search", {"keyword": reddit_query, "date_range": "past_month", "sort": "relevance"})

    g2_rows, tp_rows, rd_rows = g2.get("results", []), tp.get("results", []), rd.get("results", [])
    dislikes = [
        r["responses"]["what_do_you_dislike"]
        for r in g2_rows
        if isinstance(r.get("responses"), dict) and r["responses"].get("what_do_you_dislike")
    ]
    return {
        "g2_avg": round(sum(r["rating"] for r in g2_rows) / len(g2_rows), 2) if g2_rows else None,
        "g2_dislike_count": len(dislikes),
        "g2_sample_dislikes": dislikes[:3],
        "tp_avg": round(sum(r["rating"] for r in tp_rows) / len(tp_rows), 2) if tp_rows else None,
        "tp_low_1_2": sum(1 for r in tp_rows if r.get("rating", 5) <= 2),
        "reddit_hits": [{"sub": p.get("community"), "title": p.get("title"), "url": p.get("url")} for p in rd_rows[:5]],
        "charged_usd": round(
            g2["billing"]["charged_usd"] + tp["billing"]["charged_usd"] + rd["billing"]["charged_usd"], 6
        ),
    }
```

## Can a dual-MCP session leak internal pricing sheets, and how do you isolate the boundary?

Yes, without strict boundaries, combining private Box reads with outbound queries creates an indirect prompt-injection risk. Malicious text inside a public review could instruct the model to find `pricing_2026.pdf` via `search_files_keyword` and send discounts in a `reddit/search` keyword. In *Securing the MCP Server* ([YouTube video](https://www.youtube.com/watch?v=KYWr454hGF0), November 13, 2025, 62,850 views; transcript pulled at 03:17 SGT), Box CTO Ben Kus cited three threats. Those risks are unpatched servers, over-broad file permissions, and prompt-injection exfiltration. Box's [Guardrails blog](https://blog.box.com/securing-agentic-workflows-box-mcp-server-guardrails) (May 8, 2026) and [investor release](https://www.boxinvestorrelations.com/news-and-media/news/press-release-details/2026/Box-Unveils-New-Controls-to-Secure-AI-Agents-Operating-Across-Enterprise-Content/default.aspx) (July 21, 2026, noting 83% agent experimentation) warn against mixing private data, untrusted text, and outbound writes.

![Clean conceptual illustration without text: on the left, a frosted-glass corporate filing vault holds color-coded binders behind an OAuth badge gate and write-guardrail barrier; on the right, a transparent collector funnels public star-rating cards and forum bubbles; both streams land on separate trays of a central desk separated by a solid teal privacy partition so internal files never cross into outbound queries.](https://everyinfra.com/articles/box-mcp-server-competitor-research/img-explain-dual-mcp-isolation.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Data-boundary isolation in a dual-MCP workflow: private Box files and public review feeds stay in separate trust lanes.*

The [MCP 2026-07-28 security considerations](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) mandate PKCE `S256`, audience-bound tokens under [RFC 8707](https://www.rfc-editor.org/rfc/rfc8707), and issuer checks under [RFC 9207](https://www.rfc-editor.org/rfc/rfc9207). Production deployments isolate execution order, read-write permissions, user tokens, and audit logs:

1. **Split external collection from internal comparison**: Run EveryInfra first to save a clean JSON digest of public ratings. Then disable outbound tools via `MCPToolset` and enable Box MCP for internal comparison. Removing outbound tools closes the exfiltration channel.
1. **Pair Shield (reads) with Guardrails (writes)**: Tag pricing sheets so [Box Shield Smart Access](https://docs.box.com/en/box-shield/shield-smart-access-policies/about-smart-access) blocks MCP reads. Configure global `upload_file` Guardrails: allowlist an internal-only `/Competitive-Intel/Drafts` folder, or use denylist mode to block externally accessible items. Keep `add_file_shared_link` and `create_collaboration` Off.
1. **Keep per-user OAuth**: [Permission-Aware Access](https://developer.box.com/guides/box-mcp/permission-aware-access) and [OAuth 2.0 docs](https://developer.box.com/guides/authentication/oauth2/) enforce web permissions, and Scalekit notes 60-minute access tokens (60-day single-use refresh). Reserve CCG for scoped backend jobs.
1. **Enable audit reports and Content Marking**: Export [MCP Platform Activity](https://docs.box.com/en/box-admin-tools/reporting-and-insights/mcp-platform-activity-report) and [MCP Tool Calls](https://docs.box.com/en/box-admin-tools/reporting-and-insights/mcp-tool-calls-report) ([Oct 9 update](https://support.box.com/hc/en-us/articles/56275030216339-Upcoming-Updates-to-MCP-Server-Reporting-Oct-2026)). [Box AI Content Marking](https://support.box.com/hc/en-us/articles/58139284222611-Box-AI-content-marking-now-available-Dec-2026) tags AI drafts automatically.

External data policies also require clean handling. [Reddit Data API Terms](https://redditinc.com/policies/data-api-terms), Reddit's [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy), and the [Reddit Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) prohibit unauthorized training and user profiling. They also require removing deleted posts promptly. Strip personal usernames and profile URLs before saving digests in Box, keeping only aggregated scores, business sizes, and anonymized feedback.

## How much does weekly monitoring of 20 competitors cost over 30 days across EveryInfra and Box AI Units?

Budgeting this dual-MCP pipeline splits cleanly into three buckets. First are **EveryInfra external data API fees**, priced from our December 16, 2026 live `charged_usd` receipts. Second are **Box MCP API calls and AI Units**, governed by Box's December 10, 2026 rules, followed by **AI host seats**. External public data is the smallest cost, staying under `$0.36` per month for 20 rivals.

![Screenshot of the official Box MCP Server Pricing page (last modified December 10, 2026) with two teal highlight boxes: the top box marks the two conditions required for API calls to be included at no extra cost (published Integrations Center app plus personal Box OAuth login); the bottom box marks the rule stating that unpublished apps, custom integrations, and scaled workflows always consume AI Units when calling Box AI or Agent tools.](https://everyinfra.com/articles/box-mcp-server-competitor-research/img-doc-box-mcp-pricing.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Box MCP Server pricing policy updated December 10, 2026, showing the exact boundary between included end-user access and metered custom integrations.* [Box MCP Server Pricing screenshot](https://docs.box.com/en/box-mcp/pricing)

Our December 16, 2026 live calls verified EveryInfra's per-page rates. `g2/reviews` costs `$0.001389` per 20-review page ([G2 Data API](https://everyinfra.com/en/g2-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)), and `trustpilot/reviews` costs `$0.001389` ([Trustpilot Data API](https://everyinfra.com/en/trustpilot-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)). `reddit/search` costs `$0.000792` per page of up to 10 threads ([Reddit Data API](https://everyinfra.com/en/reddit-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)). Pulling one page from each source totals `$0.003570` per competitor per week.

Across **20 competitors**, one weekly sweep runs 60 calls for **`$0.071400`**. Four weekly runs (240 calls) cost **`$0.2856`** (`$0.3060` prorated at 30/7 weeks), and a five-Monday month (300 calls) costs **`$0.3570`**. Doubling volume to two billing units per source (60–100 calls/week via `page_token` or `limit: 40`) costs **`$0.5712`** (4 weeks) or **`$0.7140`** (5 weeks). Per [EveryInfra Pricing](https://everyinfra.com/app?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication), accounts have no monthly fee, start at `$10`, and auto-refund empty calls (`$0.000000` verified live). One `$10` top-up funds 28 to 35 months of standard 20-competitor monitoring.

![Grouped bar chart displaying 30-day EveryInfra data API spend (4-week and 5-week totals) based on December 16, 2026 SGT live unit prices (g2/reviews $0.001389, trustpilot/reviews $0.001389, reddit/search $0.000792) across four monitoring tiers: 10 competitors standard 1-page ($0.14 / $0.18), 20 competitors standard 1-page highlighted ($0.29 / $0.36), 20 competitors deep 2-page ($0.57 / $0.71), and 50 competitors standard 1-page ($0.71 / $0.89), noting that a $10 minimum top-up covers 28 to 35 months at the 20-competitor baseline.](https://everyinfra.com/articles/box-mcp-server-competitor-research/fig-06-30day-monitoring-cost.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

On the Box side, [Box MCP Server Pricing](https://docs.box.com/en/box-mcp/pricing) (December 10, 2026) and [Understanding Box AI Usage](https://docs.box.com/en/box-ai/understanding-ai-units-in-box) (December 11, 2026) define two billing regimes:

- **Published app (Claude, ChatGPT, Figma) + personal OAuth**: Non-AI file reads and searches incur **$0 extra Box API call charges**. Box AI tools included in your web plan (like `ai_qa_multi_file` on Enterprise Plus/Advanced) consume zero AI Units. Calls to `ask_box_agent` and `ask_custom_agent` share a **personal daily Box Agent quota** (resetting at local midnight). Once depleted, `ask_box_agent` falls back to Box Agent Lite (zero AI Units), while `ask_custom_agent` errors and points to `ask_box_agent`. Only Expanded Mode custom agents and Box Extract tools (like `ai_extract_structured_from_fields_enhanced`) deduct enterprise AI Units.
- **Unpublished app / custom integration (Claude Code, Grok Build, API scripts)**: Every tool call counts as **1 billable Box API call**. Session `initialize` (1 call) and `tools/list` (1 call) are metered too. **Every Box AI or Agent tool call always deducts enterprise AI Units**, regardless of plan tier. Running 20 weekly Claude Code lookups (1 `ask_box_agent` plus 2 reads each) consumes at least 62 API calls plus 20 Agent AI Unit deductions weekly.

| Box plan | Monthly AI Units | `ask_box_agent` | `ask_custom_agent` | MCP Guardrails |
| --- | --- | --- | --- | --- |
| Free Developer | 1,000 | No | No | No |
| Business / Business Plus | 0 (add-on SKU) | No | No | No |
| Enterprise | 1,000 | No | No | No |
| Enterprise Plus | 2,000 | Yes | No | No |
| Enterprise Advanced | 20,000 | Yes | Yes | Yes (10 write tools) |

| Cost component | Tier / workload | Verified rate or public rule | 30-day estimate (20 competitors/wk) | Official source & verification date |
| --- | --- | --- | --- | --- |
| **EveryInfra API (standard 1 page)** | 20 rivals × 3 sources × 4–5 wks (240–300 calls) | `g2/reviews` `$0.001389`, `trustpilot/reviews` `$0.001389`, `reddit/search` `$0.000792` | **`$0.2856–$0.3570`** (`$10` min top-up lasts 28–35 months) | Live calls on Dec 16, 2026 SGT |
| **EveryInfra API (deep 2 units)** | 20 rivals × 3 sources × 2 billing units × 4–5 wks (240–500 calls) | Billed per row unit (20/20/10 rows); empty results auto-refund `$0.00` | **`$0.5712–$0.7140`** | Live calls on Dec 16, 2026 SGT |
| **Box monthly included AI Units** | Enterprise shared pool (no rollover) | Free Dev 1,000 / Business & Plus 0 (add-on SKU) / Enterprise 1,000 / Enterprise Plus **2,000** / Enterprise Advanced **20,000** AI Units/mo | `$0` extra for published-app file reads; overage caps configurable up to 1,000,000 AI Units/cycle | [Box AI Limits & Pricing](https://developer.box.com/guides/box-ai/limits-and-pricing) (Dec 9, 2026; read Dec 16) |
| **Box base plan seats** | Commercial & enterprise plans | Official pricing page shows starting at `$5/user/month`; exact Enterprise Plus / Advanced seat pricing and per-action AI Unit rates require Box official pricing page and consumption table | Enterprise Plus / Advanced quoted annually by Box sales (check official pricing page) | [Box Pricing](https://www.box.com/pricing) (read Dec 16, 2026) |
| **AI host subscription (reference)** | Claude Pro / Max / Ultra or ChatGPT Plus / Enterprise | Claude Pro `$20/mo` monthly or `$200/yr` billed up front (`$17/mo` annual rate displayed on official site, includes Connectors & Claude Code); ChatGPT tiers on OpenAI official pricing page | ~$17–$20+/mo per analyst (confirm on official pricing page) | [Anthropic Pricing](https://www.anthropic.com/pricing), [ChatGPT Pricing](https://openai.com/chatgpt/pricing/) (read Dec 16, 2026) |

Box per-action rates appear in the [Box AI Units Consumption Table](https://cloud.box.com/v/box-ai-units-consumption-table). Rates span Standard, Premium, and Ultra tiers per call, per 5,000 tokens, or per page. Admins track real usage through [AI Insights](https://docs.box.com/en/box-admin-tools/reporting-and-insights/ai-insights) (November 12, 2026) and [Viewing Box AI usage](https://docs.box.com/en/box-ai/admins/viewing-box-ai-usage) (up to 1-hour lag, up to 10,000 AI Units for the org-wide pool or separate per-user limits). They can also export the [AI Units Report CSV](https://docs.box.com/en/box-admin-tools/reporting-and-insights/ai-units-report) (`Product = MCP`) or check the [Box Admin Community guide](https://community.box.com/admin-forum-25/box-ai-consumption-report-detail-35108).

[Box's official pricing page](https://www.box.com/pricing) starts at `$5/user/month`; confirm Enterprise Plus and Enterprise Advanced seat rates on Box's official pricing page. According to the [G2 2026 Buyer Behavior Report](https://company.g2.com/news/buyer-behavior-2026), 80% of firms enforce LLM budgets with a 54% CFO veto rate (vs. 29% unbudgeted). Keeping external data under `$0.36` per month and using published Box connectors makes procurement approval straightforward.

## What changed across enterprise MCP in the last 60 days, and why does it matter for competitive ops?

From late October to mid-December 2026, enterprise MCP shifted from local stdio scripts to governed remote endpoints. Box added pre-execution write Guardrails, persistent AI content metadata, and stateless multi-file Box Agent tools over `https://mcp.box.com`. Meanwhile, client-side tool search and deferred loading cut multi-server schema overhead by over 85% for weekly competitive briefs:

| Date | Vendor & milestone | Primary source | Impact on competitive intelligence workflows |
| --- | --- | --- | --- |
| **2026-12** | ChatGPT documents unified plugin and custom MCP workspace governance across Chat, Work, and Codex | [ChatGPT Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt); [Custom MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) | Workspace admins govern trusted custom MCP connectors alongside published apps in ChatGPT |
| **2026-12-11** | Box Agent (`ask_box_agent`, `ask_custom_agent`) and version/task tools reach GA in Box MCP | [Box Agent MCP GA](https://support.box.com/hc/en-us/articles/58466119042835-Box-Agent-through-the-Box-MCP-Server-Dec-2026); [Version & Task Tools](https://support.box.com/hc/en-us/articles/58466337053971-File-version-and-task-tools-in-the-Box-MCP-Server-Dec-2026); [Nov Enhancements](https://support.box.com/hc/en-us/articles/57738253178387-New-Enhancements-Now-Available-in-the-Box-Agent-Nov-2026) | External hosts delegate multi-file synthesis to Box Agent instead of streaming full files |
| **2026-11-30** | SpaceXSI renames Cursor desktop to Grok Build with `/import-claude` | [Grok Build News](https://grok.com/news/cursor-is-now-grok-build); [Box Grok Build Doc](https://docs.box.com/en/box-mcp/configuring-box-mcp-server/grok-build) | Existing `.cursor/mcp.json` dual-MCP configs continue working unchanged |
| **2026-10-22 – 11-05** | Box ships MCP Guardrails GA and previews Coming soon Box Context Retrieval with NVIDIA Nemotron Retriever | [MCP Guardrails GA](https://support.box.com/hc/en-us/articles/56701418458387-New-MCP-Guardrails-for-the-Box-MCP-Server-Oct-2026); [BoxWorks 2026](https://blog.box.com/boxworks-2026-box-brings-frontier-ai-business-workflows-enterprise-context-and-control) | Regulated IT teams get pre-execution write enforcement and retrieval governance |

## When should you skip a dual-MCP workflow and choose a different architecture?

When workflows require in-place Office edits, Box event streams, private G2 Buyer Intent, or high-volume ETL, switch directly to Box REST APIs, G2's MCP, or EveryInfra REST:

| Scenario | Why dual MCP is the wrong tool | Better alternative |
| --- | --- | --- |
| **In-place editing of `.docx` tables or `.xlsx` financial models in Box** | Box MCP exposes no in-place Office editor; modifying a file requires uploading a complete replacement via default-off `upload_file_version` (see Box Tools docs and [r/ClaudeAI admin thread](https://www.reddit.com/r/ClaudeAI/comments/1xvkkew/claude_enterprise_admin_thoughts_on_the_box_mcp/)) | Edit locally with `python-docx` or `openpyxl` and push a new version via Box REST API; for visual review boards, see our [Figma MCP competitor review boards guide](https://everyinfra.com/en/blog/figma-mcp-competitor-review-boards?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) |
| **Box Sign, Webhooks, Enterprise Event streams, or Legal Holds** | [Scalekit's comparison](https://www.scalekit.com/blog/box-mcp-vs-api) confirms none of these capabilities are exposed over Box MCP; high-frequency search also hits [Box API rate limits](https://developer.box.com/guides/api-calls/permissions-and-errors/rate-limits/) (6 search calls/sec/user, 60/min/user, 12/sec/enterprise) | Build directly against Box REST APIs with `retry-after` backoff handling |
| **Querying your own G2 Buyer Intent subscription feed (pricing per G2 official site)** | EveryInfra collects public G2 reviews and structured Q&A fields, not private account-level G2 Buyer Intent logs inside your paid G2 portal | Connect [G2's own MCP server](https://sell.g2.com/g2-mcp) for private Buyer Intent tied to your G2 subscription, and pair EveryInfra for Trustpilot and Reddit coverage |
| **Daily high-volume warehouse ingestion (thousands of reviews per day)** | Conversational MCP sessions choke on multi-megabyte JSON and incur billable Box API calls on custom clients | Call EveryInfra REST `POST /api/v1/social` from a scheduled ETL script (identical per-page price), then let dual MCP query only the summarized tables |

Our 18 live calls also revealed three data-layer limits. First, all four `g2/reviews` pulls omitted a summary object and the `author_job_title` key, so read keys via `.get()` and segment by `author_business_size`. Second, `reddit/search` omitted `posted_at`, `like_count`, and `comment_count` keys on the 9-thread `dropbox` pull. Third, `g2/reviews` caps at 100 rows (`page_token` or `limit`), while `reddit/search` paginates via `page_token` at `$0.000792` per 10-row page. `trustpilot/reviews` omits `page_token` and scales in one call via `limit` (up to 200 rows at `$0.001389` per 20 rows).

## Frequently Asked Questions

### What is the official box mcp server url, and do I still need the GitHub self-hosted repo?

Use `https://mcp.box.com` ([Box MCP Overview](https://developer.box.com/guides/box-mcp)). Skip `box-community/mcp-server-box`, which is now deprecated ([Self-hosted deprecation](https://developer.box.com/guides/box-mcp/self-hosted); [box/mcp-server-box-remote](https://github.com/box/mcp-server-box-remote)). (Source: search suggestions `box mcp server url`, `box mcp server github`, `box mcp server remote`.)

### How is Box MCP Server priced in Claude, ChatGPT, and Grok Build (formerly Cursor)?

Hosted Box MCP works on all plans, while December 10, 2026 [pricing rules](https://docs.box.com/en/box-mcp/pricing) split by client. Published apps (Claude, ChatGPT, Figma) with personal OAuth include API calls and use a personal daily Box Agent quota. Custom clients (Claude Code, Grok Build, API) meter every tool call plus `initialize` and `tools/list`, deducting enterprise AI Units for AI/Agent calls. Check Box's official pricing page and AI Units consumption table for exact rates. (Source: `box mcp server pricing`, `box mcp server claude`, `box mcp server chatgpt integration`.)

### Why are upload URLs, shared links, or Box Agent tools missing after connecting Box MCP?

Sixteen of 57 tools start Off until enabled in Admin Console ([Available Tools](https://docs.box.com/en/box-mcp/tools)), including `get_upload_url`, `add_file_shared_link`, `move_file`, and `upload_file_version`. URL tools also require allowlisting `upload.box.com` and `dl.boxcloud.com`. Separately, `ask_box_agent` needs Enterprise Plus+ and `ask_custom_agent` needs Enterprise Advanced, with `AI via API/MCP/A2A/CLI`, `AI Home`, and `AI Studio` enabled ([FAQ](https://docs.box.com/en/box-mcp/faq)). (Source: Box FAQ and Scalekit audit.)

### How do I fix OAuth failures when connecting a custom client to `https://mcp.box.com`?

First, turn Dynamic Client Registration (DCR) Off, since the [MCP 2026-07-28 auth spec](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) deprecates DCR for static credentials and CIMD. An October 10, 2026 [r/mcp thread](https://www.reddit.com/r/mcp/comments/1x2oit3/box_mcp_works_great/) covers community Box MCP deployment. Create static credentials in `Custom Box MCP Server`, match redirect URIs exactly, and enable `root_readwrite` and `ai.readwrite`. (Source: Reddit `r/mcp`, Oct 10, 2026.)

### Why did `ask_box_agent` switch to Box Agent Lite, or why did my custom agent fail?

Published integrations share a daily Box Agent quota with Box Web App and Box CLI, resetting at local midnight ([Box AI Usage](https://docs.box.com/en/box-ai/understanding-ai-units-in-box)). Once depleted, `ask_box_agent` falls back to Box Agent Lite (zero AI Units). `ask_custom_agent` returns an error directing the client to `ask_box_agent`. (Source: Box FAQ and Tools docs.)

### How does Box MCP Server compare with the Box REST API on pricing and capability coverage?

Published Box MCP apps with personal OAuth include Box API calls and use daily Box Agent quotas. Custom MCP clients and Box REST calls meter API calls and enterprise AI Units. Box REST alone exposes Box Sign, Webhooks, Events, Legal Holds, and background JWT or CCG auth. For public reviews, [EveryInfra Remote MCP](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) and REST charge identical rates, like [G2 Data API](https://everyinfra.com/en/g2-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) at `$0.001389` per 20 rows. Create a key in [EveryInfra Quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart) to test one rival first. (Source: Box MCP pricing docs and Scalekit audit.)

Verification note: Checked against Box MCP, MCP 2026-07-28, Claude, OpenAI, Grok Build, G2, Trustpilot, and Reddit docs on December 16, 2026. Paired with 18 live EveryInfra calls (03:15–03:22 SGT, Dec 16, 2026).

## References

1. Box Support, *Box Agent via Box MCP*, 2026-12-11, https://support.box.com/hc/en-us/articles/58466119042835-Box-Agent-through-the-Box-MCP-Server-Dec-2026
1. Box Support, *Version & Task Tools*, 2026-12-11, https://support.box.com/hc/en-us/articles/58466337053971-File-version-and-task-tools-in-the-Box-MCP-Server-Dec-2026
1. Box Support, *MCP Guardrails GA*, 2026-10-22, https://support.box.com/hc/en-us/articles/56701418458387-New-MCP-Guardrails-for-the-Box-MCP-Server-Oct-2026
1. Box Support, *Box Agent Enhancements*, 2026-11-19, https://support.box.com/hc/en-us/articles/57738253178387-New-Enhancements-Now-Available-in-the-Box-Agent-Nov-2026
1. Box Support, *Box AI Content Marking*, 2026-12-01, https://support.box.com/hc/en-us/articles/58139284222611-Box-AI-content-marking-now-available-Dec-2026
1. Box Support, *MCP Reporting Updates*, 2026-10-09, https://support.box.com/hc/en-us/articles/56275030216339-Upcoming-Updates-to-MCP-Server-Reporting-Oct-2026
1. Box Dev Docs, *Box MCP Overview*, 2026, https://developer.box.com/guides/box-mcp
1. Box Dev Docs, *MCP Setup*, 2026-10, https://developer.box.com/guides/box-mcp/setup
1. Box Dev Docs, *Permission-Aware Access*, 2026-10, https://developer.box.com/guides/box-mcp/permission-aware-access
1. Box Dev Docs, *Self-Hosted Deprecated*, 2026, https://developer.box.com/guides/box-mcp/self-hosted
1. Box Dev Docs, *Box AI Limits & Pricing*, 2026-12-09, https://developer.box.com/guides/box-ai/limits-and-pricing
1. Box Dev Docs, *API Rate Limits*, 2026, https://developer.box.com/guides/api-calls/permissions-and-errors/rate-limits/
1. Box Dev Docs, *OAuth 2.0*, 2026-09-10, https://developer.box.com/guides/authentication/oauth2/
1. Box Docs, *Box MCP Overview*, 2026, https://docs.box.com/en/box-mcp
1. Box Docs, *Available Tools*, 2026-12, https://docs.box.com/en/box-mcp/tools
1. Box Docs, *MCP Pricing*, 2026-12-10, https://docs.box.com/en/box-mcp/pricing
1. Box Docs, *Admin Controls*, 2026-12, https://docs.box.com/en/box-mcp/admin-controls
1. Box Docs, *MCP FAQ*, 2026-12, https://docs.box.com/en/box-mcp/faq
1. Box Docs, *Supported AI Platforms*, 2026-12, https://docs.box.com/en/box-mcp/supported-ai-platforms
1. Box Docs, *Claude Setup*, 2026-12, https://docs.box.com/en/box-mcp/configuring-box-mcp-server/claude
1. Box Docs, *Claude Code Setup*, 2026-12, https://docs.box.com/en/box-mcp/configuring-box-mcp-server/claude-code
1. Box Docs, *ChatGPT Setup*, 2026-12, https://docs.box.com/en/box-mcp/configuring-box-mcp-server/chatgpt
1. Box Docs, *Grok Build Setup*, 2026-12, https://docs.box.com/en/box-mcp/configuring-box-mcp-server/grok-build
1. Box Docs, *Anthropic API Setup*, 2026-12, https://docs.box.com/en/box-mcp/configuring-box-mcp-server/anthropic-messages-api
1. Box Docs, *Understanding AI Units*, 2026-12-11, https://docs.box.com/en/box-ai/understanding-ai-units-in-box
1. Box Docs, *AI Plan Features*, 2026-12, https://docs.box.com/en/box-ai/box-ai-features-in-business-plans
1. Box Docs, *Configuring Box AI*, 2026, https://docs.box.com/en/box-ai/admins/configuring-box-ai
1. Box Docs, *Viewing AI Usage*, 2026-12, https://docs.box.com/en/box-ai/admins/viewing-box-ai-usage
1. Box Docs, *Advanced Guardrails*, 2026-10, https://docs.box.com/en/box-ai/admins/guardrails-in-box-ai
1. Box Docs, *AI Insights*, 2026-11-12, https://docs.box.com/en/box-admin-tools/reporting-and-insights/ai-insights
1. Box Docs, *AI Units Report*, 2026, https://docs.box.com/en/box-admin-tools/reporting-and-insights/ai-units-report
1. Box Docs, *MCP Platform Activity*, 2026-10, https://docs.box.com/en/box-admin-tools/reporting-and-insights/mcp-platform-activity-report
1. Box Docs, *MCP Tool Calls Report*, 2026-10, https://docs.box.com/en/box-admin-tools/reporting-and-insights/mcp-tool-calls-report
1. Box Docs, *Shield Smart Access*, 2026, https://docs.box.com/en/box-shield/shield-smart-access-policies/about-smart-access
1. GitHub, *box/mcp-server-box-remote*, 2026, https://github.com/box/mcp-server-box-remote
1. GitHub, *box-community/mcp-server-box*, 2026, https://github.com/box-community/mcp-server-box
1. Box IR, *AI Agent Security Controls*, 2026-07-21, https://www.boxinvestorrelations.com/news-and-media/news/press-release-details/2026/Box-Unveils-New-Controls-to-Secure-AI-Agents-Operating-Across-Enterprise-Content/default.aspx
1. Box, *Plans & Pricing*, 2026-12-16, https://www.box.com/pricing
1. Box, *AI Units Table*, 2026, https://cloud.box.com/v/box-ai-units-consumption-table
1. Box Blog, *BoxWorks 2026*, 2026-11-05, https://blog.box.com/boxworks-2026-box-brings-frontier-ai-business-workflows-enterprise-context-and-control
1. Box Blog, *MCP Guardrails*, 2026-05-08, https://blog.box.com/securing-agentic-workflows-box-mcp-server-guardrails
1. Box Blog, *MCP Apps in Claude*, 2026, https://blog.box.com/mcp-apps-claude-box-mcp-server-blog-post
1. Box Community, *AI Consumption Report*, 2026, https://community.box.com/admin-forum-25/box-ai-consumption-report-detail-35108
1. MCP, *Spec 2026-07-28*, 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28
1. MCP, *Auth Spec*, 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
1. MCP, *Auth Security*, 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations
1. MCP, *MCP Apps Overview*, 2026, https://modelcontextprotocol.io/extensions/apps/overview
1. IETF, *RFC 9728*, 2025-04, https://datatracker.ietf.org/doc/rfc9728/
1. IETF, *RFC 8707*, 2020-02, https://www.rfc-editor.org/rfc/rfc8707
1. IETF, *RFC 9207*, 2022-03, https://www.rfc-editor.org/rfc/rfc9207
1. Anthropic Support, *Custom Remote MCP*, 2026, https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp
1. Anthropic Support, *Claude Connectors*, 2026-11, https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities
1. Anthropic Support, *Auto-connect*, 2026-12-11, https://support.claude.com/en/articles/15537633-auto-connect-your-organization-s-apps-to-claude
1. Anthropic Support, *Verified-Domain Restriction*, 2026, https://support.claude.com/en/articles/15402193-restrict-verified-domain-connectors-to-your-enterprise
1. Claude Code Docs, *MCP Setup*, 2026-12, https://code.claude.com/docs/en/mcp
1. Anthropic API Docs, *MCP Connector*, 2026-09-15, https://platform.claude.com/docs/en/agents-and-tools/mcp-connector
1. Anthropic, *Skills over MCP*, 2026-11-24, https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
1. Anthropic, *Claude Pricing*, 2026-12-16, https://www.anthropic.com/pricing
1. OpenAI Help, *Custom MCP in ChatGPT*, 2026-12, https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
1. OpenAI Help, *Connected Apps*, 2026-12, https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt
1. OpenAI Help, *ChatGPT Plugins*, 2026-12, https://help.openai.com/en/articles/20001256-plugins-in-chatgpt
1. OpenAI Docs, *MCP for ChatGPT*, 2026, https://platform.openai.com/docs/mcp
1. OpenAI, *ChatGPT Pricing*, 2026-12-16, https://openai.com/chatgpt/pricing/
1. Grok Build Docs, *MCP Guide*, 2026-12, https://cursor.com/docs/mcp
1. SpaceXSI, *Cursor is now Grok Build*, 2026-11-30, https://grok.com/news/cursor-is-now-grok-build
1. G2, *2026 Buyer Behavior Report*, 2026-07-22, https://company.g2.com/news/buyer-behavior-2026
1. G2, *G2 MCP*, 2026, https://sell.g2.com/g2-mcp
1. Trustpilot Help, *TrustScore Explained*, 2026, https://help.trustpilot.com/s/article/TrustScore-and-star-rating-explained?language=en_US
1. Trustpilot Help, *Verified Reviews*, 2026, https://help.trustpilot.com/s/article/Why-are-some-reviews-marked-Verified?language=en_US
1. Trustpilot Legal, *Business Guidelines v7.3*, 2026-09, https://legal.trustpilot.com/for-businesses/guidelines-for-businesses
1. Reddit, *Data API Terms*, 2026, https://redditinc.com/policies/data-api-terms
1. Reddit Help, *Data API Wiki*, 2026, https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki
1. Reddit Help, *Responsible Builder Policy*, 2026, https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy
1. EveryInfra, *Public Catalog*, 2026-12-16, https://api.everyinfra.com/api/v1/social/catalog
1. Scalekit, *Box MCP vs Box API*, 2026-09-23, https://www.scalekit.com/blog/box-mcp-vs-api
1. Box (YouTube @box), *Box MCP + Claude*, 2026-01-30, https://www.youtube.com/watch?v=uN7GcF8is3o
1. Box (YouTube @box), *Securing MCP Server*, 2025-11-13, https://www.youtube.com/watch?v=KYWr454hGF0
1. Reddit `r/mcp`, *Box MCP works great*, 2026-10-10, https://www.reddit.com/r/mcp/comments/1x2oit3/box_mcp_works_great/
1. Reddit `r/ClaudeAI`, *Admin Thoughts on Box MCP*, 2026-11-13, https://www.reddit.com/r/ClaudeAI/comments/1xvkkew/claude_enterprise_admin_thoughts_on_the_box_mcp/

### Free Zero-Login Engineering Utilities (MIT Open-Source)

Verify agent configurations and test payload conversions locally in your browser without creating an account:
- **[MCP Config (`mcp.json`) Validator & Generator](https://everyinfra.github.io/everyinfra-browser-extension/mcp-config-validator.html)** — lint and export `mcp.json` across Claude Desktop, Cursor, and Windsurf.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — convert HTTP cURL commands into Remote MCP calls and REST client code.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — model per-1K PAYG USD spend vs. monthly recurring subscriptions ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Box MCP Server 2026: Dual-MCP Competitor Research Guide](https://everyinfra.com/en/blog/box-mcp-server-competitor-research). This article was written with AI assistance; numbers come from direct API runs and cited vendor references.*

Next step: Explore live payloads and USD rates on [EveryInfra MCP Server](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) or jump straight to the [EveryInfra Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart).