---
title: "One CLI Setup for 10 Coding Agents: Stateless Bearer MCP & USD Caps"
slug: everyinfra-cli-10-coding-agent-hosts-stateless-mcp
canonical_url: standalone
hashnode_url: https://everyinfra.hashnode.dev/everyinfra-cli-10-coding-agent-hosts-stateless-mcp
synced_at: 2026-12-24T04:04:46+08:00
---

*AI-Assisted Disclosure: Written with AI assistance; CLI flags, supported agent hosts, and Dec 24, 2026 platform stats were verified against the live repository and catalog prior to publication.*

Browser-coupled scraping CLIs work fine on a developer laptop until you move to headless Linux, Docker, GitHub Actions, or an autonomous coding agent — where personal cookies expire and local browser profiles risk account locks.

[`@everyinfra/cli`](https://github.com/everyinfra/everyinfra-cli) (Node.js `>=18` or Python `everyinfra-cli`) takes one setup command to configure **10 coding agent hosts** against **156 platforms (`1,595` structured APIs across `11` categories + `17` AI search tools)** using stateless Bearer authentication, per-key USD spend caps, and zero local browser dependencies.

- **Instant No-Signup Key (`$10 USD` min)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-cli10-hn-b1)
- **Live Playable Builds (`3` free runs/day)**: [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-cli10-hn-b1)
- **Autonomous Onboarding Protocol**: [everyinfra.com/auth.md](https://everyinfra.com/auth.md)
- **Remote MCP Server Guide**: [everyinfra.com/en/mcp-server](https://everyinfra.com/en/mcp-server?ref=c1-cli10-hn-b1)

## 1. The 10 Supported Coding Agent Hosts

One invocation ships **8 bundled workflow skills** (`everyinfra-cli`, `agent-onboarding`, `xiaohongshu-data`, `youtube-transcript`, `douyin-tiktok-data`, `ecommerce-data-cli`, `reddit-x-research`, `web-markdown-crawler`) across:

1. **Claude Code** (`claude`)
2. **Cursor** (`cursor`)
3. **Codex** (`codex`)
4. **Windsurf** (`windsurf`)
5. **Gemini CLI** (`gemini`)
6. **Antigravity** (`antigravity`)
7. **Amp** (`amp`)
8. **Zed** (`zed`)
9. **Hermes Agent** (`hermes`)
10. **OpenClaw** (`openclaw`)

```bash
# Preview changes safely across all 10 agent hosts
npx @everyinfra/cli setup --agent all --dry-run

# Or configure a single host + install skills.sh bundle
npx @everyinfra/cli setup --agent claude
npx skills add everyinfra/everyinfra-cli
```

## 2. Token-Minimal CLI Flags & Resilience Built In

Every command uses deterministic gateway schemas rather than asking an LLM to parse raw HTML:

- **`--fields` + `--jsonl`**: project only the keys your context window needs (`everyinfra xhs search "AI Agent" --fields title,likes,url --jsonl`)
- **`Idempotency-Key` + Backoff**: retries `429`, `502`, `503`, and `504` safely without duplicate charges
- **Automatic `202` async polling**: waits cleanly on long-running jobs or passes `--async` to return `job_id` immediately
- **Pay-as-you-go USD from `$0.56 / 1K`**: transparent pricing with per-key USD spend limits and RPM caps (`$0/mo` base)

```bash
# Zero-install compact catalog across 156 platforms / 1,595 APIs
npx @everyinfra/cli catalog

# Instant key onboarding via prepaid USD balance (no signup)
everyinfra login ei_live_your_api_key

# Smoke-test 17 web search & Markdown tools ($0.694/1K)
everyinfra read "https://everyinfra.com/en/docs"
everyinfra search "AI agent frameworks 2026" --tool web --num 5 --jsonl
```

Try live API runs without logging in on [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-cli10-hn-b1), grab a `$10 USD` Bearer key in seconds at [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-cli10-hn-b1), or inspect the open-source CLI repository on [GitHub (`everyinfra/everyinfra-cli`)](https://github.com/everyinfra/everyinfra-cli).
