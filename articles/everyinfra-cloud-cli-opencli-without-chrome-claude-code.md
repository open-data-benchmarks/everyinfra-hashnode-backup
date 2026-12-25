---
title: "@everyinfra/cli: Cloud CLI for Claude Code (Zero Chrome)"
slug: everyinfra-cloud-cli-opencli-without-chrome-claude-code
canonical_url: standalone
hashnode_url: https://everyinfra.hashnode.dev/everyinfra-cloud-cli-opencli-without-chrome-claude-code
synced_at: 2026-12-22T00:13:30+08:00
---

EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with `$0/mo` subscription, non-expiring balances, and `176` platforms (`1,784` cloud endpoints) accessible over REST, MCP, and now a zero-dependency open-source CLI (`@everyinfra/cli` for Node.js `>=18` and `everyinfra-cli` on PyPI).

> **Try Live in 30 Seconds (`$0/mo` USD PAYG · `176` platforms /`1,784` APIs):** [Mint an API Key in Console (`/app`)](https://everyinfra.com/app?ref=c1-cli-hn-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-cli-hn-b1) · [Browse Zero-Login Docs](https://everyinfra.com/en/docs?ref=c1-cli-hn-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-cli-hn-b1) · [GitHub Repo (`MIT`)](https://github.com/everyinfra/everyinfra-cli)

![EveryInfra Cloud CLI architecture diagram: Input Validation (Command Format, Parameters, Schema Check) routing through a cloud gateway mesh to clean structured JSON output.](https://social.everyinfra.com/uploads/2026/12/20/83106bec8bcab7b30e940798b551f6f6e.jpg)

Local browser CLIs such as [OpenCLI](https://github.com/jackwener/opencli) (`@jackwener/opencli`) popularized giving AI coding agents direct terminal access to websites by connecting a Chrome extension and a local daemon (`http://127.0.0.1:19825`) to your logged-in Chrome browser. That workflow excels when testing interactively on a personal laptop with sites you only use manually in desktop tabs.

The moment you deploy Claude Code, Cursor, Codex, or OpenClaw inside **headless Linux containers, GitHub Actions, cron jobs, or cloud VMs**, local browser bridges create three hard operational walls:

1. **Desktop Chrome & extension dependency**: CI runners and headless Docker workers lack a persistent logged-in desktop Chrome profile.
2. **Personal session cookie exposure**: granting an autonomous agent `Bash` access over your logged-in Chrome profile reuses your personal social/e-commerce sessions and risks account locks or rate-limit flags.
3. **Zero spend or scope guardrails**: local browser automation has no API-key boundary to restrict which platform group an agent can call or cap its daily USD spend.

We built and open-sourced **`@everyinfra/cli`** ([`everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli)) and **`everyinfra-cli`** ([PyPI `0.1.0`](https://pypi.org/project/everyinfra-cli/)) to solve the stateless, cloud-native half of that workflow—with built-in `SKILL.md`, `--fields` LLM context projection, `--jsonl` streaming, and gateway-enforced USD caps.

![Animated terminal demo of @everyinfra/cli running sandbox provisioning, Xiaohongshu search JSONL output, YouTube transcript extraction, and npx skills installation.](https://raw.githubusercontent.com/everyinfra/everyinfra-cli/main/assets/demo.gif)

---

## Side-by-Side Architecture: Local Browser CLI vs. Cloud CLI

| Engineering Dimension | Local Browser / Cookie CLI (e.g., `OpenCLI`) | **EveryInfra Cloud CLI (`@everyinfra/cli` / `everyinfra-cli`)** |
|---|---|---|
| **Local Chrome & Extension** | Requires Chrome + Browser Bridge extension + localhost daemon (`127.0.0.1:19825`) | **None** — pure `fetch` / stdlib HTTP, zero runtime npm deps (`Node >=18` or Python `uvx`) |
| **Personal Cookies & Accounts** | Executes through your logged-in Chrome session | **None** — stateless cloud execution never touches your personal logins or cookies |
| **Linux Docker / CI / Cron** | Desktop-coupled browser management | **Native** — pass `EVERYINFRA_API_KEY` env var in any container or CI workflow |
| **Platform Surface** | Site adapters over browser DOM/endpoints | **`176` platforms /`1,784` structured APIs**, `9` per-platform video transcripts, `17` web search tools |
| **Agent Token Efficiency** | Adapter-dependent output | Native **`--fields a,b --jsonl`** projection drops unused keys before LLM context ingestion |
| **Retries & Long Jobs** | Browser session state | Automatic `Idempotency-Key`, backoff on `429`/`502`/`503`/`504` (`maxRetries=3`), automatic `202` polling |
| **Cost & Scope Governance** | Uncapped local automation | **Pay-as-you-go USD from `$0.56/1K`** (long-video ASR `$2.50/1K min`), per-key USD spend caps, RPM caps & product-line scopes |

---

## Quickstart: Run via Node.js (`npx`) or Python (`uvx`)

Pick whichever runtime is already in your shell or agent container:

```bash
# Node.js >=18 (npx or global `everyinfra` / `ei` binary)
npx @everyinfra/cli catalog
npm i -g @everyinfra/cli

# Python (zero-install via uvx, or pip install everyinfra-cli)
uvx --from everyinfra-cli everyinfra catalog
```

Install the bundled [`SKILL.md`](https://github.com/everyinfra/everyinfra-cli/blob/main/SKILL.md) so Claude Code, Cursor, Codex, or OpenClaw automatically know when and how to invoke `everyinfra` with compact flags:

```bash
npx skills add everyinfra/everyinfra-cli
```

To test right in the terminal without creating an account first, `everyinfra sandbox` requests a `$0.05` live trial token and saves credentials at `0600` inside `~/.everyinfra/credentials.json` (`EVERYINFRA_CONFIG_DIR` overrides the path cleanly in CI). For team workloads, generate a scoped API key in the [EveryInfra Console](https://everyinfra.com/app?ref=c1-cli-hn-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-cli-hn-b1) and export `EVERYINFRA_API_KEY` or run `everyinfra login <key>`.

---

## Verified Live CLI Runs (`everyinfra-cli v0.1.0`, `2026-12-21 SGT`)

Every command below ran directly against `api.everyinfra.com` using live `everyinfra-cli==0.1.0` (`uvx`) with JSON outputs preserved verbatim (trimmed for readability):

### 1. Discover Supported Platforms & Endpoints Without Auth

```bash
uvx --from everyinfra-cli everyinfra catalog --fields platform,capabilities --jsonl
```

Observed live output (`126` lines total, exit code `0`):

```json
{"platform": "douyin", "capabilities": 62}
{"platform": "tiktok", "capabilities": 46}
{"platform": "instagram", "capabilities": 39}
{"platform": "pinterest", "capabilities": 35}
{"platform": "twitter", "capabilities": 30}
```

### 2. Pull Xiaohongshu (RedNote), E-Commerce & Review Data as Token-Trimmed JSONL

Instead of piping multi-kilobyte nested response objects into Claude Code's context window, `--fields` + `--jsonl` streams clean single-line records ready for `jq` or Unix pipes:

```bash
everyinfra xhs search "AI Agent" --fields title,likes,url --jsonl
```

Observed live JSONL records (`20` lines, exit code `0`):

```json
{"title": "什么是 Agent，通俗易懂版", "url": "https://www.xiaohongshu.com/explore/6a75acbf0000000033034ebc"}
{"title": "终于有人把AI Agent运行全流程讲清晰了！", "url": "https://www.xiaohongshu.com/explore/6b1f559f000000001203b44e"}
{"title": "20分钟全面拆解到底什么是 AI 智能体", "url": "https://www.xiaohongshu.com/explore/6ae5fe31000000001200d7e4"}
{"title": "3分钟大白话讲透AI Agent到底是什么？", "url": "https://www.xiaohongshu.com/explore/69754b1400000000220398a4"}
```

Need dynamic access to e-commerce search trends or B2B review platforms without dedicated shortcut wrappers? Built-in aliases (`pdd`, `1688`, `yt`, `tt`, `dy`, `x`, `bili`, `tp`) and dynamic `everyinfra call <platform> <action>` cover every endpoint in the catalog:

```bash
# Pinduoduo trending keywords ($3.00/1K USD)
everyinfra pdd trending --jsonl
# {"keyword": "袜子", "placeholder_keyword": "手套", "rank": 1, "collected_at": "2026-12-20T18:26:08+00:00", "platform": "pinduoduo"}

# Any platform dynamically via `call` (e.g., Trustpilot reviews -> rating + headline)
everyinfra call trustpilot reviews --param company=notion.so --fields title,rating --jsonl
```

### 3. Extract Per-Platform Video Transcripts (`$0.56/1K` Native Captions)

Rather than hiding platform routing behind an opaque generic endpoint, `everyinfra` exposes dedicated per-platform transcript commands (`yt transcript`, `tiktok transcript`, `douyin transcript`, `bilibili subtitles`, `x transcript`, `reddit transcript`, `facebook transcript`, `linkedin transcript`, `youku subtitles`—all inspectable in [`src/shortcuts.ts`](https://github.com/everyinfra/everyinfra-cli/blob/main/src/shortcuts.ts)):

```bash
everyinfra yt transcript "https://www.youtube.com/watch?v=2TL3DgIMY1g" --compact
```

Observed response (`req_5a1511fa41c64723`, exit code `0`):

```json
{"ok": true, "platform": "youtube", "action": "transcript", "data": {"id": "req_5a1511fa41c64723", "platform": "youtube", "action": "transcript", "results": {"id": "2TL3DgIMY1g", "url": "https://www.youtube.com/watch?v=2TL3DgIMY1g", "title": "Scraping YouTube with OpenAI API (Python, ChatGPT, YouTube Transcript API)", "text": "I hope you enjoy the following class..."}}}
```

---

## Deterministic Gateway Guardrails Observed Live

Unlike local Chrome automation where permissions are binary, EveryInfra API keys enforce explicit scope boundaries, USD spend caps, RPM caps, and IP allowlists at the gateway. During live testing with a key scoped exclusively to `product line: data`, running `everyinfra search ...` failed fast with zero balance deducted:

```json
{
  "ok": false,
  "status": 403,
  "error": {
    "error": {
      "code": "scope_denied",
      "message": "this API key is not allowed to access product line: search; allowed product lines: data",
      "request_id": "req_e7316a7a9de94ce2",
      "fault": "account",
      "retryable": false
    }
  }
}
```

Similarly, transient upstream `HTTP 503` responses return `"fault": "service"`, `"retryable": true`, `"retry_after": 20`, and explicit billing state (`"none was charged"` on `req_7de18865dafb4db1`), while [`EveryInfraClient`](https://github.com/everyinfra/everyinfra-cli/blob/main/src/client.ts) automatically injects `Idempotency-Key` headers and retries transient `429`/`502`/`503`/`504` responses up to three times before failing with a nonzero exit code.

---

## When to Keep a Browser CLI vs. Switch to `@everyinfra/cli`

- **Keep a local Chrome bridge CLI** when an engineer wants ad-hoc interactive clicking inside private behind-login web dashboards on their own workstation.
- **Run `@everyinfra/cli` / `everyinfra-cli`** when Claude Code, Cursor, Codex, or backend cron jobs need public social, e-commerce, review, transcript, or web-search data in **Docker/CI/cloud VMs** without personal cookies, Chrome extensions, or uncapped automation risk—backed by flat PAYG USD billing from `$0.56/1K`, per-key spend limits, and hosted Remote MCP ([`https://everyinfra.com/en/mcp-server`](https://everyinfra.com/en/mcp-server?ref=c1-cli-hn-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-cli-hn-b1)).

## Next Steps

1. **Create a scoped PAYG API key (`$0/mo`, non-expiring USD balance)**: [Open EveryInfra Console](https://everyinfra.com/app?ref=c1-cli-hn-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-cli-hn-b1)
2. **Explore live parameters across all `176` platforms (`1,784` capabilities)**: [Browse No-Login Docs](https://everyinfra.com/en/docs?ref=c1-cli-hn-b1&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-cli-hn-b1)
3. **Star or install the MIT CLI + `SKILL.md`**: [`github.com/everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli) · [`pypi.org/project/everyinfra-cli`](https://pypi.org/project/everyinfra-cli/)

### Free Zero-Login Engineering Utilities (MIT Open-Source)

Verify agent configurations and test payload conversions locally in your browser without creating an account:
- **[MCP Config (`mcp.json`) Validator & Generator](https://everyinfra.github.io/everyinfra-browser-extension/mcp-config-validator.html)** — lint and export `mcp.json` across Claude Desktop, Cursor, and Windsurf.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — convert HTTP cURL commands into Remote MCP calls and REST client code.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — model per-1K PAYG USD spend vs. monthly recurring subscriptions ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).
