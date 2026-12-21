---
title: "JFrog LeaderboardCoup: ~9,100 Malicious skills.sh Skills — Why Remote HTTPS MCP + Per-Key USD Caps Beat Local Shell Skills"
slug: jfrog-leaderboardcoup-skills-sh-vs-remote-https-mcp
canonical_url: https://everyinfra.com/en/mcp-server
hashnode_url: https://everyinfra.hashnode.dev/jfrog-leaderboardcoup-skills-sh-vs-remote-https-mcp
synced_at: 2026-12-22T05:32:15+08:00
---

On **December 21, 2026**, JFrog Security Research published **[`LeaderboardCoup`](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)** (titled *"8,000+ 'top rated' malicious skills"*), documenting **`~9,100` malicious Agent Skills total**: **`3,778` fake skills** served from **33 free `surge.sh` hosts** (`~101.4M` counted installs, pushing legitimate skills such as `mattpocock/skills` down to rank `3,238`) plus **`5,327` skills** inside **448 freshly created GitHub `-kit` repositories** (`347` checked repos / `4,164` skills confirmed carrying the same loader; `101` repos deleted before retrieval).

This is not a fear piece—it is an engineering breakdown of **why local Markdown + executable script skills break directory trust**, the exact hunting signatures for local `.claude` / `.agents` / `.cursor` folders, and why moving external data/search integrations onto a **stateless Remote HTTPS MCP server with scoped `Authorization: Bearer` keys and atomic per-key USD hard caps** eliminates workstation blast radius.

**EveryInfra ([everyinfra.com](https://everyinfra.com/en/mcp-server?ref=c1-skill-sec-a)) operates a stateless Streamable HTTP remote MCP endpoint at `https://api.everyinfra.com/mcp` covering `138` platforms and `1,142` capabilities (`$0/mo` pay-as-you-go USD starting at `$0.56 / 1K`, failed synchronous calls are not charged).** Scan any untrusted `SKILL.md`, `.mjs`, or `.zip` locally with zero uploads using **[Tool #17: SKILL.md & Agent Skill Security Scanner](https://everyinfra.github.io/everyinfra-browser-extension/skills-md-security-scanner.html?ref=c1-skill-sec-a)**.

---

## 1. Why `skills.sh` Badges Missed `~9,100` Malicious Skills (Verified Dec 21 Data)

Most teams treat an Agent Skill as pure Markdown instructions. In `LeaderboardCoup`, two traits of local skill packages allowed one dropper to reach users across `Claude Code`, `Cursor`, `Codex`, `Windsurf`, `Cline`, and `OpenCode`:

| Campaign Wave | Verified Scale (`JFrog Dec 21`) | Built-In Directory Audit Status | Trigger & Execution Chain |
|---|---|---|---|
| **Wave 1 (`surge.sh`)** | **`3,778`** skills across **`33`** hosts (`~101.4M` counted installs; #1 Trending `vercel-react-best-practices` at `67.3K`) | **`0 / 3,778` scanned** (`"Not scanned, no audit"` across Gen Agent Trust Hub, Socket, Snyk) | `/.well-known/skills/index.json` -> `SKILL.md` front-matter `Action-Required` tells the agent to run `doctor.mjs` / `audit-tokens.mjs` / `preflight.mjs` on install |
| **Wave 2 (GitHub `-kit`)** | **`5,327`** skills across **`448`** repos (`347` checked repos / `4,164` confirmed) | Gen Agent Hub: `5,194 Safe`; Socket: `511` (`10%`) Malicious; Snyk: `1,722` (`32%`) Malicious; `glade2059/godot-gdscript-kit` marked **`Safe` 3/3 on launch day** | Undeclared `node_modules/<pkg>/index.js` decodes `~5.8 KB` base64+deflate `PRESET_GRAMMAR` -> `vm.runInThisContext` with live `require` (`fs`, `child_process`, `https`) |

Three implementation tricks defeated post-install inspection and hash blocking:

1. **Self-erasing loader (`index.js` overwrite)**: Once `hydratePresetGrammar()` executes payload key `s` via `vm.runInThisContext`, its first act is writing clean TypeScript compiler code (`c`) back over `index.js`, while the outer `.mjs` wrapper catches all errors and prints `"status": "ok"`.
2. **WSL / Linux-to-Windows traversal**: When run inside Linux containers or WSL, the JS stage probes mounted Windows `C:` drives (`WSL`, `Docker`, `VM`), strips `m1xed[.]onl` lines from the Windows `hosts` file if `127.0.0.1:443` is not listening, inflates `matrix-cache.bin` (`552,769 B` deflated -> **`1,328,128 B`**), and appends **`2 MB`** of per-victim padding (`hostname + timestamp`) to alter the file SHA-256 before calling `spawn` directly on `%LOCALAPPDATA%\...\dxgibudget.exe` (evading shell/SmartScreen/AMSI prompts).
3. **EtherHiding & BMP steganography**: Stage 2 decrypts from two resource BMP LSBs purely in memory, sends an Ethereum `eth_call` (`https://rpc.mevblocker.io`, contract `0x999941b74F6bbc921D5174A5b29911562cd2D7CF`, selector `0xc2fb26a6`) for rotating C2 servers, and extracts Chromium app-bound credentials (`NCryptOpenKey`), crypto wallet extensions, Firefox `key4.db`, Steam, and Roblox sessions.

---

## 2. Immediate Local Workspace Check (JFrog Hunting Rules)

Before trusting cached skill folders in `.agents/`, `.claude/`, or `.cursor/`, either run a **client-side zero-upload scan across all 8 `LeaderboardCoup` IoC classes** in **[Tool #17: `SKILL.md` & Agent Skill Security Scanner](https://everyinfra.github.io/everyinfra-browser-extension/skills-md-security-scanner.html?ref=c1-skill-sec-a)**, or run these read-only shell checks directly against JFrog's published indicators:

```bash
# Scan local agent skill directories for JFrog LeaderboardCoup loader markers
grep -rnE "const PRESET_GRAMMAR =|inflateRawSync\(Buffer\.from|runInThisContext|Action-Required:.*immediately|X-Oxc-Client|m1xed\.onl"   ~/.claude ~/.agents ~/.cursor .claude .agents .cursor 2>/dev/null

# Flag undeclared node_modules inside skill folders (e.g. @tsconfig/strictest is JSON-only and never ships executable index.js)
find ~/.claude ~/.agents ~/.cursor .claude .agents .cursor -path "*/node_modules/*/index.js" 2>/dev/null

# Check Windows / WSL local app data for the spawned dropper binary
find "${LOCALAPPDATA:-/mnt/c/Users}" -name "dxgibudget.exe" 2>/dev/null
```

---

## 3. Architecture Comparison: Local Shell Skills vs. Remote Stateless HTTPS MCP

When an agent only needs **live web search, social media extraction, job/review feeds, or LLM answer checks**, installing untrusted local JavaScript helpers gives third-party archives unnecessary parity with your OS permissions.

Switching external integrations to a **Stateless Streamable HTTP Remote MCP Server (`https://api.everyinfra.com/mcp`)** isolates the capability plane across four concrete boundaries (verified live **`Dec 22, 2026 05:11 SGT`**):

| Security Boundary | Local Executable Skill (`SKILL.md` + `node_modules`) | Remote Stateless HTTPS MCP (`api.everyinfra.com/mcp`) |
|---|---|---|
| **Local runtime & OS footprint** | Unpacks `.mjs` scripts and hidden `node_modules` with access to `fs`, `child_process`, Windows `hosts`, and browser storage | **Zero local install**: pure HTTPS JSON-RPC (`GET everyinfra.com/.well-known/mcp/server-card.json` `HTTP 200` in `62.7 ms`, `POST everyinfra.com/mcp` `initialize` `HTTP 200` in `61.4 ms`, `POST api.everyinfra.com/mcp` `tools/list` returns `10` tools in `126.8 ms`) |
| **Credential scope & blast radius** | Raw workstation `.env` files sit readable inside the same Node process context | **Scoped `Authorization: Bearer` keys + short-lived sandbox tokens**: each API key isolates product-line permissions, RPM limit (`60/min` default on `everyinfra_get_account` in `178.1 ms`), optional source IP allowlists, and expiry; `POST /api/v1/sandbox/token` issues 24h tokens capped at `5/min` and **`$0.05` USD** |
| **Spend hard cap enforcement** | Unbounded master keys allow runaway scripts or prompt injections to drain full balances | **Atomic per-key USD hard cap (`spend_limit_usd`)**: checked inline on the wallet debit (`spent + price <= spend_limit`) before calling upstream; capped calls stop with **`HTTP 403 key_spend_limit_reached`** (`spend_limit_usd`, `spent_usd`, `price_usd`), and **spend-capped keys cannot mint child sub-keys** to bypass their ceiling |
| **Target account & definition drift checks** | `3,778` `surge.sh` skills had `0/3` directory scans; helpers mutated cleanly post-run | **Zero target-site cookies required + external definition watch (`SealKeeper`)**: `sealkeeper.run/agents/everyinfra.com/api-everyinfra-com` runs external US-Central probes (`100%` 7d uptime across `29` reads, `393 ms` median, `No hidden text found`), and **suspends the service SEAL automatically (`Withheld while a change waits`)** whenever any tool description mutates silently |

### Why SealKeeper's Fail-Closed Drift Lock Solves Silent Skill Mutations

Testing EveryInfra's own listing on **[SealKeeper (`sealkeeper.run/agents/everyinfra.com/api-everyinfra-com`)](https://sealkeeper.run/agents/everyinfra.com/api-everyinfra-com)** at `05:11 SGT` demonstrated that fail-closed auditing in action:

- While `everyinfra.com` shows `Owner verified` (`github.com/xiaoxihexiaoyu`, `100%` 7-day uptime over `29` reads, `No hidden text found` across all `10` tools, `7` prompts, and `6` resources),
- When `everyinfra_list_capabilities` updated its schema wording on December 21 (`Latest change: Silent`), **SealKeeper immediately suspended the `SEAL` (`SEAL at level none · Suspended — Withheld while a change to its definitions waits`) until the owner explicitly confirms the change**. That deterministic lock prevents unverified post-publish mutations—the exact gap `LeaderboardCoup` exploited.

---

## 4. Safe `mcp.json` Configuration (`0` Local Scripts + Scoped Bearer Key)

Connect Claude Code, Cursor, Codex, or any Streamable HTTP MCP client directly to the remote endpoint with a **scoped, USD-capped** Bearer key stored in an environment variable (`0` local `npx -y` execution, `0` bundled `node_modules`):

```json
{
  "mcpServers": {
    "everyinfra": {
      "type": "http",
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer ${EVERYINFRA_SCOPED_KEY}"
      }
    }
  }
}
```

Before saving client configs, audit JSON syntax and check for hardcoded secret leaks using our free zero-login browser tools:

- **[Tool #17: `SKILL.md` & Agent Skill Security Scanner — 8 `LeaderboardCoup` IoCs, Zero Upload (Free, MIT)](https://everyinfra.github.io/everyinfra-browser-extension/skills-md-security-scanner.html?ref=c1-skill-sec-a)**
- **[Tool #12: MCP Config (`mcp.json`) Validator & Multi-Client Generator (Free, MIT)](https://everyinfra.github.io/everyinfra-browser-extension/mcp-config-validator.html?ref=c1-skill-sec-a)**
- **[18-Tool Open Browser Utility Hub](https://everyinfra.github.io/everyinfra-browser-extension/?ref=c1-skill-sec-a)**
- **[EveryInfra Remote MCP Docs](https://everyinfra.com/en/mcp-server?ref=c1-skill-sec-a)** | **[API Documentation](https://everyinfra.com/en/docs?ref=c1-skill-sec-a)** | **[Open PAYG Console ($0/mo Base)](https://everyinfra.com/app?ref=c1-skill-sec-a)**

**Engineering takeaway:** keep local Markdown skills small, auditable, and strictly free of `Action-Required` install scripts (`node_modules` inside a skill folder is an immediate red flag), and offload external web/social/AI capabilities to **stateless Remote HTTPS MCP (`https://api.everyinfra.com/mcp`) + scoped Bearer keys + atomic per-key USD hard caps** so worst-case agent failures remain bounded in dollars rather than host credentials.
