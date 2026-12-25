---
title: "capability_denied 403 Fix: $0 Charged, 3 Root Causes"
slug: capability-denied-trial-key-error
canonical_url: https://everyinfra.com/en/blog/capability-denied-trial-key-error
hashnode_url: https://everyinfra.hashnode.dev/capability-denied-trial-key-error
synced_at: 2026-12-22T00:14:11+08:00
---

> **Key benchmarks (measured):**
> - HTTP 403 `capability_denied` flags a scope mismatch on a valid key at `$0` charge (`fault: "account"`, `retryable: false`).
> - Three caller-side mistakes trigger this error: a single-platform trial key, an unchecked console platform, or a shell variable shadowing
> - `python-dotenv`, Node `dotenv`, and Docker Compose prioritize shell variables over `.env`, so editing `.env` alone often keeps the old key

> **Skip boilerplate:** Test live endpoints, inspect JSON schemas, and run this workflow in the [Taobao API Explorer](https://everyinfra.com/en/taobao-api/search?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2&utm_content=top) (pay-per-call, no monthly subscription).

HTTP 403 `capability_denied` on `POST /api/v1/social` means your API key passed authentication, but its scope excludes that platform, and EveryInfra bills `$0`. EveryInfra builds and runs this data API. Fix the error by replacing a single-platform trial key, enabling the missing platform in the console, or clearing a stale environment variable. Between 02:12 and 02:21 SGT on 2026-12-16, we audited our docs and OpenAPI v2.0.0 schema. We also ran 17 live production calls: 10 zero-charge error checks, 6 Taobao and Xiaohongshu searches, and 1 alias check. These runs back every fix and the 30-day budget.

1. Audited [API documentation](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) and [OpenAPI v2.0.0](https://api.everyinfra.com/openapi.json) for both 403 scope codes. Both `scope_denied` and `capability_denied` bill `$0`.
1. Verified read-only `GET /api/v1/account` at 2026-12-16 02:12 SGT. It returns `key.name`, `key.prefix`, `expires_at`, and `balance.total_usd` at `$0` and 0 RPM.
1. Ran 10 intentional 401, 422, and 400 calls across three timestamps (`02:14`, `02:17`, and `02:21` SGT). Missing headers and query keys returned HTTP 401 `missing_key` in 0.11–0.28 seconds at `$0`.
1. Ran 3 rounds each of `taobao/search` (`$0.0135`) and `xiaohongshu/search` (`$0.005556`) with a standard key. Using [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication) rules, 500 daily calls on each platform total `$285.83` for 30 days.

> **Key Takeaways**
>
> - HTTP 403 `capability_denied` flags a scope mismatch on a valid key at `$0` charge (`fault: "account"`, `retryable: false`).
> - Three caller-side mistakes trigger this error: a single-platform trial key, an unchecked console platform, or a shell variable shadowing `.env`.
> - `python-dotenv`, Node `dotenv`, and Docker Compose prioritize shell variables over `.env`, so editing `.env` alone often keeps the old key active.
> - All 10 boundary calls failed in 0.11–0.28 seconds at `$0`, while standard-key `taobao/search` (`$0.0135`) and `xiaohongshu/search` (`$0.005556`) returned 19–20 rows.
> - Running 500 Taobao plus 500 Xiaohongshu searches daily for 30 days totals `$285.83` (`$1` covers 74 Taobao or 180 Xiaohongshu calls).

## What does HTTP 403 capability_denied mean?

HTTP 403 `capability_denied` means the gateway verified your Bearer key and matched an active account. It then blocked the call at `$0` because your key excludes that platform or capability. Under [RFC 9110 Section 15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), `403 Forbidden` means the server understood the request but refuses authorization. Unlike 401, re-authenticating with the same credential changes nothing. The [MDN 403 reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403) states that "authenticating or re-authenticating makes no difference". In Bearer token specs, [RFC 6750 Section 3.1](https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1) maps this valid-token scope failure to `insufficient_scope` with HTTP 403.

EveryInfra's [English API documentation](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) (read 2026-12-16 02:12 SGT) uses a distribution board to explain key scopes. The docs state: "One API key works like the key switch on a distribution board: turn it on and all four products are live, sharing one wallet". They add: "In the console (API Keys → Restrict access) you can switch a product off for a key; calls to a product that is off return 403 capability_denied". They conclude: "Disable the key and everything goes dark: calls return 401".

![Isometric diagram of a four-circuit distribution switchboard seated on a shared USD wallet base. A single key enters the main slot on the left; three circuits glow open while the fourth breaker lever is flipped off with a block indicator, illustrating how a valid key hitting a disabled product returns 403 capability_denied rather than 401.](https://everyinfra.com/articles/capability-denied-trial-key-error/fig-01-iso-key-switch.light.svg)

Comparing the [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) and [OpenAPI v2.0.0](https://api.everyinfra.com/openapi.json) shows how EveryInfra documents 403 key-scope blocks. The `/en/docs` auth section states that calls to a switched-off product or disallowed capability return 403 `capability_denied`. Meanwhile, `openapi.json` `Social403` lists `scope_denied` when a key's own limits exclude the request, without fixing a verbatim `error.message` template. Single-platform trial keys used across platforms trigger `capability_denied`.

EveryInfra's `openapi.json` uses OpenAPI `3.0.3` (API `v2.0.0`, older than [OpenAPI v3.1.1](https://spec.openapis.org/oas/v3.1.1.html)). Unlike [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) top-level problem fields, each response wraps `code`, `message`, `request_id`, `fault`, `retryable`, and `next_steps` in `error`. Both codes return HTTP 403, `fault: "account"`, `retryable: false`, and `$0` billed. Client code can route both codes to one non-retryable permission branch. During triage, check `error.message` and console `Restrict access` toggles for both product lines and platforms.

| HTTP 403 `error.code` | Primary Source (`2026-12-16`) | Trigger Condition | `fault` / `retryable` | Billed | Caller Action |
| --- | --- | --- | --- | --- | --- |
| `capability_denied` | `/en/docs` Auth & Restrict Access | A product circuit is switched off in console, or the platform/capability is outside the key's allowlist | `account` / `false` | `$0` | Switch to a standard key or check the platform in console |
| `scope_denied` | `openapi.json` `Social403` | The key's own scope limits exclude this request (Social403 schema description) | `account` / `false` | `$0` | Check product toggles and platform allowlists under console `Restrict access` |
| `ip_denied` | `openapi.json` `Social403` | Client egress IP is outside the key's IP allowlist | `account` / `false` | `$0` | Add egress IP in console or route through allowed NAT |
| `key_spend_limit_reached` | `openapi.json` `Social403` | Cumulative spend on this key hit its configured USD cap | `account` / `false` | `$0` | Raise the key spend cap in console or issue a new key |
| `account_disabled` | `openapi.json` `Social403` | Parent account has been disabled | `account` / `false` | `$0` | Check account status in console or open a support ticket |

![Screenshot of EveryInfra API documentation authentication section with a teal callout highlighting the API Keys Restrict access rule stating that calls to a switched-off product return 403 capability_denied while disabling the key returns 401.](https://everyinfra.com/articles/capability-denied-trial-key-error/img-docs-403-screenshot.webp)

*Official EveryInfra documentation verified on 2026-12-16 SGT: turning off one product circuit triggers 403 capability_denied, whereas disabling the key returns 401.* [EveryInfra API documentation](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth)

The [AgentMail 403 guide](https://docs.agentmail.to/knowledge-base/api-403-error) states that many of its own 403 responses keep `"Forbidden"` for backward compatibility. It therefore returns a machine-readable `code` and `fix` so clients branch on `code`. EveryInfra assigns each account-level block a distinct `error.code` alongside `fault: "account"` and `retryable: false`. Automated scripts can therefore halt retries immediately and inspect the exact restriction. Our 2026-12-16 production test run did not capture a live 403 payload. Every 403 field comes from `/en/docs` and `openapi.json` `Social403` read on 2026-12-16 SGT, while 401, 422, and 400 are verified live.

## Which three caller-side causes trigger capability_denied most often?

Three caller-side mistakes cause `capability_denied`, and you can fix each one in minutes. First, a single-platform playground trial key is sent to a second platform. Second, a custom console key is missing a checked product or platform. Third, a stale shell or container environment variable overrides `.env`. A common scenario looks like this: a developer tests Taobao search in the playground and receives a Taobao-only trial key. When that developer copies the key into a Xiaohongshu (RedNote) script, the gateway returns 403 `capability_denied`.

| Check Order | Caller-Side Root Cause | Typical Symptom | Zero-Cost Diagnostic | Direct Fix |
| --- | --- | --- | --- | --- |
| 1 | Single-platform trial key used cross-platform | `taobao/search` returns 200; `xiaohongshu/search` returns 403 `capability_denied` | Call `GET /api/v1/account` and inspect `key.name` and `key.prefix` | Create a standard key in the console and replace the key in your script |
| 2 | Console custom key missing target platform | Custom restricted key runs Platform A fine but blocks Platform B | Open Console → `API Keys → Restrict access` for that key prefix | Check the missing platform or create a dedicated scoped key per pipeline |
| 3 | Stale environment variable shadows `.env` | `.env` already holds the new full-scope key, yet script still gets 403 | Compare `key.prefix` from `/api/v1/account` against the new key prefix | Run `unset EVERYINFRA_API_KEY`, pass `override=True`, or recreate container |

![Animated decision workflow starting at a 4xx response from POST /api/v1/social: HTTP 401 branches to Bearer header and key validity checks; HTTP 422 or 400 branches to catalog_url parameter and action fixes; HTTP 403 with capability_denied or scope_denied routes first to a zero-charge GET /api/v1/account lookup of key.prefix and key.name, then branches across trial-key scope, console key restrictions, and environment variable overrides before retrying for HTTP 200.](https://everyinfra.com/articles/capability-denied-trial-key-error/fig-02-403-triage-flow.en.light.svg)

Before editing code, call `GET https://api.everyinfra.com/api/v1/account` with your script's active key. Per the [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth), this endpoint is read-only and bills `$0`. It also uses zero per-minute rate-limit quota. At 2026-12-16 02:12:43 SGT (`as_of` UTC `2026-12-15T18:12:43+00:00`), our live call returned HTTP 200 with eight top-level keys. Those fields are `object`, `currency`, `balance`, `discount`, `rate_limit`, `key`, `usage_24h`, and `as_of`. The `key` object exposes `id`, `name`, `prefix`, `created_at`, and `expires_at`, proving which key your process sends without printing the secret.

```bash
# Zero-charge, zero-RPM preflight: verify which key your current shell actually sends
curl -s https://api.everyinfra.com/api/v1/account \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" | jq '{
    key_name: .key.name,
    key_prefix: .key.prefix,
    expires_at: .key.expires_at,
    balance_usd: .balance.total_usd,
    account_rpm: .rate_limit.requests_per_minute,
    key_rpm: .rate_limit.key_requests_per_minute
  }'
```

The `account` payload reveals three extra diagnostic clues. First, `balance` splits `total_usd` into `paid_usd` and `bonus_usd`, showing whether you run on welcome bonus balance or paid USD balance. Second, `rate_limit.requests_per_minute` reports your account-wide cap. Accounts start at 60 RPM and rise automatically to 180 / 600 / 1,800 RPM at `$50` / `$150` / `$750` cumulative top-ups (or via 30-day speed packs). Meanwhile, `key_requests_per_minute` shows any per-key throttle (10 RPM on our shared test key). Third, `usage_24h.this_key` isolates 24-hour volume for that single key, helping teams spot wrong credentials in seconds.

![Screenshot of the EveryInfra OpenAPI v2.0.0 Social403 response schema paired with a redacted GET /api/v1/account JSON response, highlighting fault, retryable, next_steps, key.name, and key.prefix fields.](https://everyinfra.com/articles/capability-denied-trial-key-error/img-openapi-403-screenshot.webp)

*OpenAPI v2.0.0 Social403 reuses the unified error schema while GET /api/v1/account verifies key.prefix and key.name at $0 before any paid call runs.* [EveryInfra OpenAPI v2.0.0](https://api.everyinfra.com/openapi.json)

## Cause 1: Why does a single-platform trial key work on Taobao but fail on Xiaohongshu?

A playground trial key generated on one platform page is locked to that platform's capability allowlist. Changing `"platform": "taobao"` to `"platform": "xiaohongshu"` passes Bearer authentication yet triggers HTTP 403 `capability_denied`. For example, a sourcing analyst opens the [Taobao Search API](https://everyinfra.com/en/taobao-api/search?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) playground and copies the auto-created Taobao trial key. After confirming live product rows, the analyst points that same key at the [Xiaohongshu Search API](https://everyinfra.com/en/xiaohongshu-api/search?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2). The gateway rejects the second call because Xiaohongshu is outside the trial key's scope.

Scoping trial and integration keys to one API product is standard gateway design. [Azure API Management Subscriptions](https://learn.microsoft.com/en-us/azure/api-management/api-management-subscriptions) divide keys into three scopes: a single API, a specific product, or all APIs. Out-of-scope calls fail at the gateway edge. [Google Cloud API key management](https://cloud.google.com/docs/authentication/api-keys) recommends "API restrictions" so each key invokes only assigned APIs. Likewise, the [101domain 403 knowledge base](https://help.101domain.com/kb/what-does-a-403-forbidden-insufficient_permissions-error-mean) notes that least-privilege scoping stops a leaked demo key from draining every paid endpoint.

EveryInfra's live catalog shows why isolating platform domains protects your wallet. Pulling the [full social catalog](https://api.everyinfra.com/api/v1/social/catalog) at 2026-12-16 02:12 SGT returned 138 platforms and 1,142 capabilities. The [Taobao catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=taobao) lists 5 capabilities (`search`, `product_detail`, `shop`, `reviews`, `questions`), with `taobao/search` at `$0.0135` per call (`$13.50` per 1,000). The [Xiaohongshu catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu) lists 21 capabilities (`search`, `note`, `comments`, `video`, `profile`, and more), with `xiaohongshu/search` at `$0.005556` per call (`$5.5556` per 1,000). Locking a playground key to one platform prevents an exposed prototype key from hitting all 871 capabilities.

| Key Category | Where Created | Default Access Scope | Taobao + Xiaohongshu Cross-Platform Behavior | Funding & Expiry Rules | Intended Workload |
| --- | --- | --- | --- | --- | --- |
| Single-platform trial key | Platform playground auto-issue | Restricted to the originating platform/capability | Target platform 200; other platforms 403 `capability_denied` | Bound to trial scope or platform restriction | Quick single-endpoint schema inspection |
| Console restricted key | Console → `API Keys → Restrict access` | Only manually checked products, platforms, and caps | 200 if both checked; 403 if either platform omitted | Shared wallet plus optional per-key USD spend limit | Production isolation by pipeline or AI agent |
| Standard full-scope key | Console → Create Key (unrestricted) | All enabled products and 138 data platforms | Both `taobao/search` and `xiaohongshu/search` return 200 | Shared wallet (`$10` min top-up, balance never expires) | Multi-platform analytics and sourcing pipelines |

Clearing a single-platform trial-key 403 takes two steps. First, open `API Keys` in the EveryInfra console and create an unrestricted standard key or a key checking both Taobao and Xiaohongshu. Copy the full key immediately because the console displays it only once. Second, confirm your balance on the [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication). Evaluators can star `everyinfra/everyinfra-agent-plugins` and `everyinfra/seo-skills` on GitHub for `$1` trial credit (valid 24 hours across 138 platforms). For recurring workloads, complete a `$10` minimum non-expiring top-up, swap the new key into your environment, and rerun.

## Cause 2: How do you inspect and fix missing console key permissions?

If your script uses a console key yet gets 403 `capability_denied`, inspect `API Keys → Restrict access`. Either the Data API toggle or target platform is unchecked, or your code calls an account-read endpoint on a restricted key. Per the [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) (read 2026-12-16 02:12 SGT), each key supports four controls: product scopes, IP allowlists, RPM caps, and USD limits. Unrestricted keys can read usage, logs, and billing by default. Product-restricted keys must enable usage, billing, and ticket reads explicitly in `Restrict access`.

Write scopes (managing keys, changing settings, and replying to tickets) default to off. Only an authenticated account owner can enable them in the console. Viewing or rotating full keys, editing permissions or IP allowlists, re-enabling keys, and paying remain console-only actions. An API key can never escalate its own permissions.

One exception applies to support tickets. Any valid API key can open a human support ticket via `POST /api/v1/support/tickets` or MCP `everyinfra_create_ticket`. That call bills `$0` and needs no extra permission flag. Even a tightly scoped key can file a diagnostic ticket with the failing `request_id`.

After a 403 error, avoid turning every service account into an unrestricted master key. [OWASP API5:2023 Broken Function Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/) warns that function-level over-privilege is widely exploited and requires per-capability checks at the gateway. The [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) also mandates least-privilege access control over HTTPS. EveryInfra, Stripe, Cloudflare, GitHub, Claude, and Twilio all reject out-of-scope keys with HTTP 403, while EveryInfra and Claude add distinct error codes:

| Provider | Scoped Key Mechanism | HTTP Status & Error on Missing Permission | Official Primary Documentation (`2026-12-16`) |
| --- | --- | --- | --- |
| EveryInfra | Console `API Keys → Restrict access` (products, platforms, IPs, USD cap) | `403 capability_denied` / `scope_denied` (`$0` charged) | `/en/docs`, `api.everyinfra.com/openapi.json` |
| Stripe | Restricted API Keys with granular resource scopes (`data_queries_read`) | `403 Forbidden` ("The API key doesn't have permissions to perform the request.") | [Stripe API Errors](https://docs.stripe.com/api/errors) (`2026-11-18`), [Stripe Keys](https://docs.stripe.com/keys) |
| Cloudflare | Account API Tokens (`cfat_`) and User API Tokens (`cfut_`) scoped by account, zone, and product | `403 Forbidden` (missing `Zone Settings Write`, `Pages Read`, etc.) | [Cloudflare Create Token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/), [Token Permissions](https://developers.cloudflare.com/fundamentals/api/reference/permissions/), [Token Formats](https://developers.cloudflare.com/fundamentals/api/get-started/token-formats/) |
| GitHub | Fine-grained PATs bounded by repository list and checked permissions | `403 Forbidden` (insufficient scope or unselected repo) | [GitHub Managing PATs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), [Fine-Grained Permissions](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens) |
| Claude Platform | Developer Keys tied to workspace/role; Admin Keys require `org:admin` | `403 permission_error` (separate from `401 authentication_error`) | [Claude API Errors](https://platform.claude.com/docs/en/api/errors), [Claude API Keys](https://platform.claude.com/docs/en/manage-claude/api-keys) |
| Twilio | Restricted API Keys scoped to individual sub-services and endpoints | `403 Forbidden` | [Twilio Restricted API Keys](https://www.twilio.com/docs/iam/api-keys/restricted-api-keys) |

![Schematic illustration showing three distinct keys entering separate panel slots: the first unlocks only an e-commerce product box with its own spend meter, the second unlocks only a social feed channel with its own spend meter, and the third unlocks a read-only dashboard gauge, illustrating least-privilege key isolation.](https://everyinfra.com/articles/capability-denied-trial-key-error/img-key-isolation-diagram.webp)

*Splitting workloads into separate scoped keys with individual USD caps limits each pipeline or AI agent to its own budget and permissions.* [EveryInfra least-privilege key isolation schematic](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth)

Run a four-step console audit to fix Cause 2 cleanly. First, match `key.prefix` from `GET /api/v1/account` to the exact row under Console → `API Keys`. Second, open `Restrict access` and confirm both the Data API toggle and required platforms (such as Taobao and Xiaohongshu) are checked. Third, review the IP allowlist and per-key USD cap on that page to rule out `ip_denied` or `key_spend_limit_reached`. Fourth, create separate restricted keys with tailored USD caps when two pipelines serve different teams. Both [Claude Admin API Keys](https://platform.claude.com/docs/en/manage-claude/admin-api-keys) and [Cloudflare Account API Tokens](https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/) recommend revoking exposed restricted keys instead of widening them in place.

## Cause 3: Why does your script still return 403 after updating .env?

Saving a new key into `.env` often leaves 403 `capability_denied` unchanged. An older `EVERYINFRA_API_KEY` already exists in your shell, CI runner, or Docker container. Standard dotenv loaders refuse to overwrite pre-existing environment variables by default. The official docs for `python-dotenv`, Node `dotenv`, and Docker Compose specify this precedence:

- **Python `python-dotenv`**: The [GitHub README](https://github.com/theskumar/python-dotenv) states: "Not override existing environment variables (override=False)" and "Pass override=True to override existing variables". If you ran `export EVERYINFRA_API_KEY="old_trial_key"` earlier in that shell, bare `load_dotenv()` keeps the old key even after editing `.env`.
- **Node.js `dotenv`**: The [motdotla/dotenv docs](https://github.com/motdotla/dotenv) enforce the same rule. `dotenv.config()` skips keys already present in `process.env` unless you pass `{ override: true }`. Even with Node's native [`--env-file` flag](https://nodejs.org/api/cli.html#--env-filefile), verify any variable exported by the parent shell.
- **Docker Compose**: The [Variable Interpolation docs](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) set a strict ladder: shell environment beats `--env-file`, which beats project `.env`. Also, `docker compose restart` keeps the container's old environment snapshot. Run `docker compose up -d --force-recreate` so Compose rebuilds the container with the new key.
- **Python `os.environ` and Pydantic Settings**: [Python `os.environ` docs](https://docs.python.org/3/library/os.html#os.environ) note that a process captures its environment at startup. [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) always ranks system environment variables above `.env` files. VS Code terminals, Jupyter kernels, and Celery or BullMQ workers retain the old key until restarted.

| Runtime / Tool | Default Precedence (Highest → Lowest) | Why `.env` Edits Fail Silently | Immediate Fix | Primary Source |
| --- | --- | --- | --- | --- |
| Python `python-dotenv` | Shell `os.environ` > `.env` | Earlier `export` stays in shell; `load_dotenv()` defaults to `override=False` | Run `unset EVERYINFRA_API_KEY`, or use `load_dotenv(override=True)` in local dev | [theskumar/python-dotenv](https://github.com/theskumar/python-dotenv) |
| Node.js `dotenv` | Shell `process.env` > `.env` | Parent shell or PM2 caches old key; `dotenv.config()` skips existing keys | Clear shell var, restart PM2 with `--update-env`, or pass `{ override: true }` | [motdotla/dotenv](https://github.com/motdotla/dotenv) |
| Docker Compose | Shell > `--env-file` > `.env` | Host shell exports old key, or `docker compose restart` reused old env | Clear host export and run `docker compose up -d --force-recreate` | [Docker Compose Docs](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) |
| Pydantic Settings | Init kwargs > System env > `.env` | Profile file (`.zshrc`) or CI secret injects stale trial key | Clear shell export / CI environment secret, then verify `key.prefix` | [Pydantic Settings Docs](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) |
| MCP Clients (Claude / Cursor) | Active client MCP session config | Editing config file without fully quitting and reconnecting client | Update `Authorization` header in MCP config and fully restart client | [Corcava MCP 403 Guide](https://corcava.com/mcp/troubleshooting/forbidden-403) |

![Schematic illustration of three stacked translucent glass layers: an old notched key card sits on the top layer representing the shell environment, the middle layer is empty, and a new key card sits on the bottom layer representing .env; a probe beam from above hits and reflects off the top old key card, never reaching the new card below.](https://everyinfra.com/articles/capability-denied-trial-key-error/img-env-precedence-diagram.webp)

*Environment variable precedence in action: as long as a stale trial key remains in the top shell or container layer, the updated .env key underneath never loads.* [Environment precedence schematic based on python-dotenv and Docker Compose docs](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/)

Never diagnose a stale key by echoing the secret into terminal history or CI logs. Run this 20-line script instead. It checks whether `EVERYINFRA_API_KEY` existed before `load_dotenv()`, prints only key length, and queries `$0` `GET /api/v1/account` for `key.name` and `key.prefix`:

```text
import os
import requests
from dotenv import load_dotenv

pre_existing = "EVERYINFRA_API_KEY" in os.environ
load_dotenv(override=False)  # Mirror default behavior to detect shadowing

api_key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
if not api_key:
    raise SystemExit("EVERYINFRA_API_KEY is empty")

print(f"pre_existing_in_shell={pre_existing}, key_len={len(api_key)}")
resp = requests.get(
    "https://api.everyinfra.com/api/v1/account",
    headers={"Authorization": f"Bearer {api_key}"},
    timeout=15,
)
print("account_status=", resp.status_code)
if resp.status_code == 200:
    info = resp.json()
    k = info.get("key", {})
    print("server_key_name=", k.get("name"), "server_key_prefix=", k.get("prefix"))
    print("balance_total_usd=", info.get("balance", {}).get("total_usd"))
else:
    print("error_body=", resp.json())
```

If `pre_existing_in_shell=True` or `server_key_prefix` matches your old key, clear that exact layer. On macOS or Linux, run `unset EVERYINFRA_API_KEY`, inspect `~/.zshrc`, `~/.bashrc`, `~/.bash_profile`, and `.envrc`, and open a fresh terminal. In Docker Compose, remove hardcoded `environment:` entries in `docker-compose.yml` and run `docker compose up -d --force-recreate`. In GitHub Actions, GitLab CI, or serverless apps, inspect both repository secrets and environment overrides (`staging`, `production`). Environment-level secrets silently override repository secrets of the same name. In production containers, keep `override=False` so platform secrets win, and rely on startup `/api/v1/account` checks.

## How can you tell 403, 401, 422, and 400 apart at a glance?

EveryInfra authenticates your key first (401). Before running any fetch or billing, it also checks scope (403), balance (402), and parameters (400 / 422), billing `$0` on every rejection. Under [RFC 9110 Section 15.5.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2) and [MDN 401](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/401), 401 signals missing or invalid credentials. [RFC 9110 Section 15.5.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.3) reserves 402 for exhausted balance or quota. [RFC 9110 Section 15.5.21](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21) and [MDN 422](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422) define 422 as valid JSON failing parameter rules. By contrast, [AWS API Gateway Response Types](https://docs.aws.amazon.com/apigateway/latest/developerguide/supported-gateway-response-types.html) and [AWS API key source docs](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-key-source.html) return `403 Forbidden` even for missing or invalid keys.

To verify EveryInfra's boundaries, we sent 10 intentional error requests to `POST https://api.everyinfra.com/api/v1/social`. We ran them across three timestamps (`02:14`, `02:17`, `02:21` SGT on 2026-12-16) plus one alias test (`xiaohongshu/search_notes`). Result: missing headers, URL query keys (`?api_key=` or `?key=`), and `Authorization: Token` all returned **HTTP 401 `missing_key`**, never 403. Unknown or revoked keys returned **HTTP 401 `invalid_key`**. This matches [RFC 9110 Section 11.6.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-11.6.2), [MDN Authorization](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization), [MDN HTTP Authentication](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication), the [IETF OAuth 2.1 draft](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-12), and [OWASP API2:2023](https://owasp.org/API-Security/editions/2023/en/0xa2-broken-authentication/).

| Round / SGT Time | Intentional Boundary Case | HTTP | Latency | Billed | Live `error.code` / `fault` / `retryable` | Self-Healing Hint Returned |
| --- | --- | --- | --- | --- | --- | --- |
| R1 · 02:14:15 | No `Authorization` header (`xiaohongshu/search`) | 401 | 0.13s | `$0` | `missing_key` · `account` · `false` | `"Send the API key in the Authorization: Bearer header. Nothing was charged."` |
| R1 · 02:14:15 | Invalid key `ei_invalid_demo_0000` | 401 | 0.13s | `$0` | `invalid_key` · `account` · `false` | `"This API key is not accepted; ask the user for a working key... Nothing was charged."` |
| R1 · 02:14:15 | Key in URL `?api_key=...` (no header) | 401 | 0.18s | `$0` | `missing_key` · `account` · `false` | `"Send the API key in the Authorization: Bearer header. Nothing was charged."` |
| R1 · 02:14:15 | `taobao/search` wrong param name `query` | 422 | 0.28s | `$0` | `missing_param` · `request` · `false` | Names `` `query` is not a parameter here `` + working `example` |
| R1 · 02:14:18 | `xiaohongshu/search` extra `platform_filter` | 422 | 0.13s | `$0` | `unknown_param` · `request` · `false` | Lists 6 `allowed` params + `catalog_url` + `example` |
| R2 · 02:17:10 | Non-existent `xiaohongshu/nonexistent_action_xyz` | 400 | 0.15s | `$0` | `unknown_capability` · `request` · `false` | Returns `did_you_mean` + all 21 valid Xiaohongshu actions |
| R2 · 02:17:12 | Key in URL `?key=...` (no header) | 401 | 0.21s | `$0` | `missing_key` · `account` · `false` | `"Send the API key in the Authorization: Bearer header. Nothing was charged."` |
| R2 · 02:17:13 | `taobao/search` invalid enum `sort: "invalid_sort_xyz"` | 422 | 0.20s | `$0` | `invalid_value` · `request` · `false` | Lists allowed values: `popular, price_desc, relevance` |
| R3 · 02:21:07 | Wrong auth scheme `Authorization: Token ...` | 401 | 0.11s | `$0` | `missing_key` · `account` · `false` | `"Send the API key in the Authorization: Bearer header. Nothing was charged."` |
| R3 · 02:21:07 | `xiaohongshu/search` empty `params: {}` | 422 | 0.14s | `$0` | `missing_param` · `request` · `false` | `"Add the required keyword; example is a working request. Nothing was charged."` |

![Horizontal bar chart comparing 10 zero-charge 4xx boundary latencies measured on 2026-12-16 SGT (0.11 to 0.28 seconds, median 0.145 seconds, all $0 billed) against 6 paid HTTP 200 data queries (Xiaohongshu search at 0.82, 10.51, and 23.49 seconds; Taobao search at 2.53, 16.86, and 3.10 seconds), demonstrating fast gateway-edge rejection before billing.](https://everyinfra.com/articles/capability-denied-trial-key-error/fig-03-4xx-boundary-latency-bar.en.light.svg)

These boundary calls confirm three gateway behaviors. First, all 10 boundary calls rejected in 0.11–0.28 seconds (median 0.145 seconds) and ended `next_steps` with `"Nothing was charged"`. Second, at 02:14:20 SGT the legacy alias `xiaohongshu/search_notes` routed compatibly to search, returning 20 notes in 11.33 seconds for `$0.005556` (`req_cc34a2b3e3704f2c`). By contrast, `nonexistent_action_xyz` at 02:17:10 SGT returned HTTP 400 `unknown_capability` in 0.15 seconds with all 21 valid actions. Third, `openapi.json` marks `error.candidates` deprecated until `2026-11-30` alongside `error.did_you_mean`. Our R2 400 response still included both, so new parsers should read `did_you_mean` directly.

For deeper parameter checks, read our 2026-12-03 [missing_param 422 guide](https://everyinfra.com/en/blog/missing-param-422-error?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2). Two zero-charge boundary requests and responses from 2026-12-16 SGT (using placeholder credentials):

```bash
# Boundary test 1: Wrong scheme "Token" (2026-12-16 02:21:07 SGT, HTTP 401, 0.11s, $0)
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Token ei_invalid_demo_0000" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xiaohongshu","action":"search","params":{"keyword":"camping gear"}}'

# Live response (HTTP 401)
{"error":{"code":"missing_key","message":"API key required",
 "request_id":"req_985df17b348342e5","fault":"account","retryable":false,
 "next_steps":["Send the API key in the Authorization: Bearer header. Nothing was charged."]}}

# Boundary test 2: Wrong param name "query" on taobao/search (2026-12-16 02:14:15 SGT, HTTP 422, 0.28s, $0)
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"taobao","action":"search","params":{"query":"mechanical keyboard"}}'

# Live response (HTTP 422)
{"error":{"code":"missing_param","message":"missing required param: keyword",
 "request_id":"req_d8b1f17a8bad4896","param":"keyword",
 "catalog_url":"/api/v1/social/catalog?platform=taobao",
 "fault":"request","retryable":false,
 "next_steps":["Add the required `keyword` (`query` is not a parameter here); `example` is a working request. Nothing was charged."],
 "example":{"platform":"taobao","action":"search","params":{"keyword":"iphone 15"}}}}
```

Other major REST APIs enforce the same split. [Shopify API Response Codes](https://shopify.dev/docs/api/usage/response-codes) assign 401 to invalid credentials and 403 to missing permissions. [GitHub REST API Troubleshooting](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api) separates 401 authentication errors, 403 permission or rate-limit blocks, and 422 validation failures. On EveryInfra, **401** points to `Authorization: Bearer` syntax and key status. **403** points to product-line scope, platform permissions, IP allowlists, or USD caps. **422 / 400** points to `error.param`, `allowed`, `did_you_mean`, and `catalog_url`.

## What do live Taobao and Xiaohongshu searches return after switching to a standard key?

After switching to a standard key (or a restricted key with both platforms checked), identical request structures return HTTP 200 JSON on both platforms. Only `"platform"` and `"params"` change. Across three timestamps (`02:14`, `02:17`, and `02:21` SGT on 2026-12-16), we ran 3 rounds each of `taobao/search` and `xiaohongshu/search`. We tested three product themes (mechanical keyboards, noise-cancelling headphones, and camping gear, queried in Chinese). All 6 calls returned HTTP 200 and billed the catalog unit rate.

| Round / SGT Time | Capability | Query Topic (Submitted in Chinese) | HTTP | Latency | Items | Populated Fields | Observed Data Summary | `charged_usd` | `request_id` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 · 02:14:42 | `taobao/search` | Mechanical keyboard | 200 | 2.53s | 20 | 15 / 43 | Tmall 17/20; price CNY 7.70–599.00 | `$0.0135` | `req_39684d12a3964d85` |
| R1 · 02:14:47 | `xiaohongshu/search` | Mechanical keyboard picks | 200 | 0.82s | 20 | 25 / 31 | Video notes 13/20; likes 63–3,193 | `$0.005556` | `req_949ac71e43c343f5` |
| R2 · 02:17:15 | `taobao/search` | Noise-cancelling headphones | 200 | 16.86s | 19 | 15 / 43 | Tmall 15/19; price CNY 5.14–2,180.25 | `$0.0135` | `req_8ae0507d8e924a96` |
| R2 · 02:17:35 | `xiaohongshu/search` | Noise-cancelling headphone reviews | 200 | 10.51s | 20 | 22 / 31 | Video notes 0/20; likes 0–11,000 | `$0.005556` | `req_3d35d4d674cb43ba` |
| R3 · 02:21:10 | `taobao/search` | Camping tent | 200 | 3.10s | 19 | 15 / 43 | Tmall 12/19; price CNY 9.40–896.00 | `$0.0135` | `req_79499fb822f446ab` |
| R3 · 02:21:15 | `xiaohongshu/search` | Outdoor camping gear | 200 | 23.49s | 20 | 25 / 31 | Video notes 1/20; likes 6–453 | `$0.005556` | `req_458228f2e5b54336` |

![Grouped bar chart comparing three independent SGT test rounds (02:14, 02:17, 02:21 SGT on 2026-12-16) after switching to a full-scope key: taobao/search returned 20, 19, and 19 listings (15 populated fields per round at $0.0135/call), while xiaohongshu/search returned 20, 20, and 20 notes (25, 22, and 25 populated fields at $0.005556/call).](https://everyinfra.com/articles/capability-denied-trial-key-error/fig-04-taobao-xhs-results-chart.en.light.svg)

Comparing the 6 live payloads against catalog `response_fields` prevents null-handling bugs after clearing 403. The [Taobao catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=taobao) defines 43 fields on `taobao/search`, and our three keyword queries populated 15 fields per row. Per the catalog `field_note`, plain keyword queries paginate with `page` (`1`–`50`, 20 rows/page) and omit `sold_count` on most rows. Pages 1 and 2 may also return only 10 base fields (without `shop_name`, `is_tmall`, or `images`). Each row tags `price` via `price_basis` (`page`, `list`, or `promotion`). All three top rows in R1, R2, and R3 returned `price_basis: "promotion"` and `is_tmall: true` (CNY 179.35, 169.15, and 107.00). Deduplicate merged pages by `id` and bucket prices by `price_basis` to keep pricing analytics clean.

On `xiaohongshu/search`, the [Xiaohongshu catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu) defines 31 fields, and our three rounds populated 25, 22, and 25 fields. Round 2 returned 20 image-text review notes with zero videos, leaving `video_url`, `duration_sec`, and `duration_seconds` empty. Every response included `next_page_token` and `pagination.has_more: true` for cursor pagination via `page_token`. Pairing both platforms under one key lets teams collect Xiaohongshu sentiment (up to 11,000 likes in Round 2). The same job can then verify Taobao flagship price bands (CNY 5.14–2,180.25 in Round 2).

| Capability | Catalog Fields / Populated | Consistently Populated Fields Matching Catalog `response_fields` | Pagination Mechanism | Follow-Up Capability for Missing Fields |
| --- | --- | --- | --- | --- |
| `taobao/search` ([capability page](https://everyinfra.com/en/taobao-api/search?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2)) | 43 / 15 | `id`, `url`, `title`, `price`, `original_price`, `currency`, `price_basis`, `location`, `shop_name`, `image_url`, `images`, `is_tmall`, `free_shipping`, `search_rank`, `platform` in our 3 runs (pages 1–2 may return only 10 base fields without `shop_name`, `images`, `is_tmall`, `free_shipping`, `search_rank`) | `page` (`1`–`50`) on plain keyword queries, up to 20 items/page | Full SKU matrix and specs via [Taobao Product Detail](https://everyinfra.com/en/taobao-api/product_detail?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) (`taobao/product_detail`) |
| `xiaohongshu/search` ([capability page](https://everyinfra.com/en/xiaohongshu-api/search?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2)) | 31 / 22–25 | `id`, `url`, `text`, `like_count`, `collect_count`, `comment_count`, `share_count`, `posted_at`, `image_url`, `images`, `author_name`, `author_id`, `avatar_url`, `author_url`, `is_video`, `next_page_token`, `platform`, `video_width`, `video_height`, `is_truncated`; `title` and `updated_at` appear on part of the rows (read safely as optional keys; video notes also populate `video_url`, `duration_sec`, `duration_seconds`) | Pass previous `next_page_token` into `page_token`, ~20 notes/page | Full image gallery, untruncated text, or missing `share_count` via [Xiaohongshu Note Detail](https://everyinfra.com/en/xiaohongshu-api/note?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) (`xiaohongshu/note`) |

Wrapping both platforms and explicit 403/401/422 handling in one thin client keeps pipelines resilient. Use these Python ([Requests](https://requests.readthedocs.io/en/latest/user/quickstart/)) and Node.js ([Axios error handling](https://axios-http.com/docs/handling_errors)) wrappers to separate 403, 401, and 422 branches:

```text
import os
import requests

API_URL = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]

def call_social(platform: str, action: str, params: dict) -> dict:
    resp = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {KEY}",
            "Content-Type": "application/json",
        },
        json={"platform": platform, "action": action, "params": params},
        timeout=45,
    )
    body = resp.json()
    if resp.status_code == 200:
        return body

    err = body.get("error", {})
    code = err.get("code", "unknown")
    req_id = err.get("request_id", "-")
    if resp.status_code == 403 and code in ("capability_denied", "scope_denied"):
        raise PermissionError(
            f"[{req_id}] Key lacks scope for {platform}/{action} ({code}); $0 billed. "
            "Check GET /api/v1/account key.prefix, then enable the platform or swap keys."
        )
    if resp.status_code == 401:
        raise RuntimeError(f"[{req_id}] Auth failed ({code}): verify Authorization: Bearer header.")
    if resp.status_code in (400, 422):
        raise ValueError(f"[{req_id}] Invalid request ({code}): {err.get('next_steps')}")
    raise RuntimeError(f"[{req_id}] HTTP {resp.status_code}: {err.get('message')}")

tb = call_social("taobao", "search", {"keyword": "wireless keyboard"})
xhs = call_social("xiaohongshu", "search", {"keyword": "keyboard setup"})
print("taobao:", tb["count"], "charged_usd:", tb["billing"]["charged_usd"])
print("xiaohongshu:", xhs["count"], "charged_usd:", xhs["billing"]["charged_usd"])
```

```text
import axios from "axios";

const client = axios.create({
  baseURL: "https://api.everyinfra.com",
  timeout: 45000,
  headers: {
    Authorization: `Bearer ${process.env.EVERYINFRA_API_KEY}`,
    "Content-Type": "application/json",
  },
});

export async function searchPlatform(platform, keyword) {
  try {
    const { data } = await client.post("/api/v1/social", {
      platform,
      action: "search",
      params: { keyword },
    });
    return data;
  } catch (err) {
    if (!err.response) throw err;
    const { status, data } = err.response;
    const e = data?.error ?? {};
    if (status === 403 && ["capability_denied", "scope_denied"].includes(e.code)) {
      throw new Error(
        `403 ${e.code} (${e.request_id}): key lacks access to ${platform}/search; $0 billed, do not retry.`
      );
    }
    throw new Error(`HTTP ${status} ${e.code} (${e.request_id}): ${e.message}`);
  }
}
```

## How do you troubleshoot 403 capability_denied inside MCP clients?

EveryInfra's remote MCP server (`/mcp`) shares the same Bearer key, console restrictions, and wallet as REST `POST /api/v1/social`. Pasting a single-platform trial key into Claude Desktop, Claude Code, or Cursor triggers HTTP 403 `capability_denied` on other platforms. The [MCP 2026-07-28 Authorization spec](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) and [MCP Security Considerations](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) formalize HTTP authorization around OAuth 2.1 and RFC 8707 resource binding. Clients pass scoped credentials rather than global secrets.

Two rules on our [Remote MCP Server page](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) and [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) govern MCP troubleshooting. First, legacy query-string authentication (`?key=`) was retired on 2026-11-04 and now returns HTTP 401 `missing_key`. Use `Authorization: Bearer` headers instead (URL-only clients can connect to `/mcp/all` for interactive login). Second, follow the debugging steps in the [Corcava MCP 403 guide](https://corcava.com/mcp/troubleshooting/forbidden-403) after updating your MCP configuration. Restart the client so the new key and permissions take effect.

| MCP Client Symptom | Endpoint / Auth Pattern | Root Cause | Fix |
| --- | --- | --- | --- |
| `401 missing_key` on connect | Legacy URL with `?key=...` | Query-string auth retired on `2026-11-04` | Move key into `Authorization: Bearer` header or use `/mcp/all` login |
| `403 capability_denied` on second platform | `https://api.everyinfra.com/mcp` with trial key | Key allowlist covers only the original trial platform | Swap in a standard key or enable the platform in console |
| `403` persists right after editing `mcp.json` | Cached client session in Claude or Cursor | Client kept previous header in memory | Save config, fully quit the desktop app, and reconnect MCP |
| `403` on `everyinfra_list_keys` or billing tools | Product-restricted key calling account reads | Account-read scopes default off on product-restricted keys | Enable account read access in `API Keys → Restrict access` |
| Support escalation needed during 403 | `everyinfra_create_ticket` on any valid key | Free support tool requires no extra scope | Open ticket with failing `request_id` at `$0` |

```text
{
  "mcpServers": {
    "everyinfra": {
      "type": "http",
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer ${EVERYINFRA_API_KEY}"
      }
    }
  }
}
```

This snippet uses Claude Code `.mcp.json` syntax. In Cursor `mcp.json`, write `"Bearer ${env:EVERYINFRA_API_KEY}"` instead. Referencing environment variables keeps raw secrets out of git repositories and shared team configs. When creating an agent key, check only the needed platforms (such as Taobao and Xiaohongshu) and set a USD cap. That prevents unexpected 403 failures while capping spend if a prompt loops. Pair scoped keys with idempotency keys using our [API idempotency key guide](https://everyinfra.com/en/blog/api-idempotency-key-ai-agent-retry?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2).

## How much does cross-platform querying cost for 500 Taobao plus 500 Xiaohongshu calls a day?

Running 500 `taobao/search` calls plus 500 `xiaohongshu/search` calls daily for 30 days (30,000 calls total) costs **`$285.83`** at exact pricing. Using the 6-decimal display rate (`$0.005556`) gives **`$285.84`** (exact `$285.833333`). All HTTP 403 `capability_denied`, 401, 422, 400, and empty-result calls bill **`$0`**.

Our 2026-12-16 live calls and catalog confirm both unit rates. `taobao/search` bills `$0.0135` per call (`$13.50` per 1,000 calls), totaling `$6.75`/day and `$202.50` for 15,000 monthly calls (70.8%). `xiaohongshu/search` bills `$0.00555556` exact per call (displayed as `$0.005556`, or `$5.5556` per 1,000). Its 500 daily calls cost `$2.7778`/day (`$2.7780` rounded) and `$83.33` monthly (`$83.34` rounded, 29.2%). Combined daily spend is `$9.5278`. At 19–20 rows per page, 30 days return up to 285,000–300,000 Taobao rows (fewer unique listings after `id` deduplication) and about 300,000 Xiaohongshu rows.

![Stacked and grouped bar chart breaking down the 30-day cost of 500 daily Taobao searches plus 500 daily Xiaohongshu searches: 15,000 Taobao calls account for $202.50 (70.8%), 15,000 Xiaohongshu calls account for $83.33 (29.2%), totaling $285.83 ($9.53/day), with HTTP 403, 401, and 422 error calls shown at $0.](https://everyinfra.com/articles/capability-denied-trial-key-error/fig-05-30d-cost-breakdown-bar.en.light.svg)

Under [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication) rules verified on 2026-12-16 SGT and `GET /api/v1/account`, paid balances never expire and cumulative top-ups raise account RPM limits:

| Tier / Top-Up | Terms & Validity (`2026-12-16` Pricing Page) | `taobao/search` Only (`$0.0135`/call) | `xiaohongshu/search` Only (`$0.00555556` exact) | 1:1 Mixed Pairs (`$0.019056`/pair) | Runway at 500 + 500 / Day | Rate-Limit & Discount Perks |
| --- | --- | --- | --- | --- | --- | --- |
| `$1` Free Trial | Star 2 specified GitHub repos, claim in console; valid 24h | 74 calls | 180 calls | 52 pairs (104 calls) | 0.10 days (debugging) | Default 60 RPM account-wide |
| `$10` Starter Min | Single minimum top-up; paid balance never expires | 740 calls | 1,800 calls | 524 pairs (1,048 calls) | 1.05 days | Default 60 RPM account-wide |
| `$50` Growth | Paid balance never expires | 3,703 calls | 9,000 calls | 2,623 pairs (5,246 calls) | 5.25 days | Cumulative `$50` raises account to 180 RPM |
| `$285.83` (30-Day Bill) | Exact total for 15,000 Taobao + 15,000 Xiaohongshu calls | 15,000 calls (`$202.50`) | 15,000 calls (`$83.33`) | 15,000 pairs (30,000 calls) | 30.00 days | Cumulative `$150` raises account to 600 RPM; calls bill at list price |
| `$500` Pro | Single `$500` top-up adds `+$75` non-expiring bonus (`$575` balance) | 42,592 calls (list w/ `$575`) | 103,500 calls (list w/ `$575`) | 30,174 pairs (list w/ `$575`) | ~60.3 days (`$575` balance at list price) | Single top-up bonuses: `$100->+$10`, `$500->+$75`, `$1K->+$200`, `$3K->+$750`, `$5K->+$1,500` |

![Horizontal bar chart comparing call capacity across $1 free trial, $10 minimum top-up, and $50 (180 RPM tier) levels: Taobao-only runs reach 74, 740, and 3,703 calls; Xiaohongshu-only runs reach 180, 1,800, and 9,000 calls; 1:1 mixed workloads reach 52, 524, and 2,623 paired queries.](https://everyinfra.com/articles/capability-denied-trial-key-error/fig-06-topup-runway-chart.en.light.svg)

Four data and billing boundaries apply to `taobao/search`, `xiaohongshu/search`, and the `$1` welcome bonus:

- **Taobao search omits full SKU tables and most sales counts**: Per the [Taobao catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=taobao), plain keyword queries paginate (`page` 1–50) but usually omit `sold_count`. Filtered queries do not paginate past page 1. Queries with `sort=popular`, `price_desc`, or `tmall_only=true` return at most 10 rows. Price-range queries (`min_price`, `max_price`) return up to 20 rows and may include prices outside the range. Pull full SKU variants via [Taobao Product Detail](https://everyinfra.com/en/taobao-api/product_detail?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) (`taobao/product_detail`). Full-page search results cache for 15 minutes, and identical repeats during that window still bill normally.
- **Xiaohongshu search leaves some fields for detail calls**: Per the [Xiaohongshu catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu), `share_count: null` means omitted rather than zero. Some rows return summary text or cover images only. Call [Xiaohongshu Note Detail](https://everyinfra.com/en/xiaohongshu-api/note?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) (`xiaohongshu/note`) for full galleries and untruncated text. Signed `video_url` links expire, so download media promptly when archiving video.
- **Welcome bonus boundaries**: The `$1` GitHub-star trial expires after 24 hours and does not count toward cumulative top-up thresholds (`$50` for 180 RPM). Production schedules should start with a `$10` or `$50` paid balance.
- **Public data only and per-page billing**: EveryInfra returns publicly visible listings and notes, never private seller orders, buyer phone numbers, or internal ad dashboards. Merchants needing private order data should use official APIs, compared in our 2026-11-22 [Taobao API options guide](https://everyinfra.com/en/blog/taobao-data-api-recommendation?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) and 2026-11-24 [Xiaohongshu API options guide](https://everyinfra.com/en/blog/xiaohongshu-api-official-vs-third-party?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2). Since 2026-11-30, list endpoints bill per page fetched, so multiply keywords by pages rather than row counts.

## What recent industry changes are tightening API key permissions and token lifetimes?

Over the past 60 days (`2026-10-17` to `2026-12-16`), cloud, payment, and code-hosting providers moved away from broad static keys. They added action-level scopes, scannable token prefixes, and mandatory token expiration.

| Date | Provider & Change | Primary Source | What It Means for API Callers |
| --- | --- | --- | --- |
| 2026-12-11 | Cloudflare launched Search for Agents API requiring separate `Zone Settings Write` and `AI Search Write` scopes | [Cloudflare Changelog](https://developers.cloudflare.com/changelog/post/2026-12-11-search-for-agents-api/) | New endpoints no longer inherit broad legacy scopes; always inspect required scopes before calling new capabilities |
| 2026-12-04 | GitHub announced GA enforcement of expiring user tokens for new GitHub Apps and OAuth Apps starting 2027-01-05 | [GitHub Changelog](https://github.blog/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/) | Non-expiring static tokens are phasing out; clients need automated key rotation and 401/403 alerting |
| 2026-11-20 | GitHub made four fine-grained security advisory permissions GA for custom repository roles | [GitHub Changelog](https://github.blog/changelog/2026-11-20-security-advisory-permissions-are-now-generally-available) | Teams grant repository-level security access without assigning repository admin or organization-wide security manager roles |
| 2026-11-18 | Stripe released API version `2026-11-18.endive` (Payments and Connect and Accounts v2 updates); its error reference retains the standard 401 vs 403 status split | [Stripe Changelog](https://docs.stripe.com/changelog), [Stripe API Errors](https://docs.stripe.com/api/errors) | API version upgrades keep 401 and 403 semantics unchanged; route auth failures and scope denials separately |
| 2026-11-04 | EveryInfra retired URL query-string authentication (`?key=`), standardizing on `Authorization: Bearer` headers | EveryInfra [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) (`2026-12-16`) | Legacy scripts and MCP URLs passing `?key=` now return 401 `missing_key` and must migrate to headers |
| 2026-10-28 | Stripe Data API (`2026-10-28.preview`) mandated Restricted API Keys with granular scopes (`data_queries_read`, `data_reports_read`) | [Stripe Data API](https://docs.stripe.com/data/api) | Data query APIs increasingly default to narrow restricted keys, making preflight scope checks essential |

Similarly, [Cloudflare Pages REST API docs](https://developers.cloudflare.com/pages/configuration/api/) require explicit `Pages Read` or `Pages Write` token permissions. [Cloudflare One Service Tokens docs](https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/service-tokens/) also issue expiring machine credentials managed via `Access: Service Tokens Write`. On EveryInfra, adopt one repeatable preflight routine. Check `GET /api/v1/account` at startup, issue per-workload restricted keys in the console, and halt retries immediately on 403.

## How should client code and logs prevent repeat 403 incidents?

Three lightweight habits prevent recurring `capability_denied` outages: startup preflight checks, strict non-retryable routing, and secret-safe logs. First, invoke `GET /api/v1/account` during job startup or CI smoke tests. It costs `$0` and uses zero RPM quota. Logging `key.name`, `key.prefix`, `expires_at`, and `balance.total_usd` catches shadowed trial keys before your scheduler fires requests. Dynamic clients can also read the unauthenticated [compact catalog](https://api.everyinfra.com/api/v1/social/catalog?compact=1) or [llms.txt index](https://api.everyinfra.com/llms.txt) at startup.

Second, enforce strict retry exclusion using HTTP status and `error.retryable`. [RFC 9110 Section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) notes that `POST` is non-idempotent and should not retry blindly. The [MDN 403 page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403) confirms that resending identical credentials changes nothing. EveryInfra marks 403, 401, 422, and 400 responses with `retryable: false`. Treating any `retryable: false` error as terminal protects your account's per-minute rate-limit budget and prevents log floods.

Third, log five safe diagnostic fields per failure: `request_id`, `http_status`, `error.code`, `error.fault`, and `key.prefix` from `/api/v1/account`. Strip `Authorization` headers and raw environment dumps from logs and telemetry. Map `capability_denied` and `scope_denied` to one non-retryable `PermissionScopeError` class and include `error.message` in alerts. On-call engineers can then inspect `error.code`, `error.message`, and console `Restrict access` for product and platform scopes.

| Response Pattern | `fault` / `retryable` | Retry Policy | Fields to Log (No Secret) | Immediate Action |
| --- | --- | --- | --- | --- |
| `403 capability_denied` / `scope_denied` | `account` / `false` | Stop immediately | `request_id`, `code`, `message`, `key.prefix` | Verify product toggles and platform allowlists in `Restrict access` |
| `403 ip_denied` / `key_spend_limit_reached` | `account` / `false` | Stop immediately | `request_id`, `code`, `key.prefix`, egress IP | Update IP allowlist or raise per-key USD cap |
| `401 missing_key` / `invalid_key` | `account` / `false` | Stop immediately | `request_id`, `code`, header presence boolean | Fix `Authorization: Bearer` header or rotate revoked key |
| `422 missing_param` / `unknown_param` / `invalid_value` | `request` / `false` | Stop and patch payload | `request_id`, `code`, `param`, `catalog_url` | Align request body with `allowed` and `example` |
| `400 unknown_capability` | `request` / `false` | Stop and patch action | `request_id`, `code`, `did_you_mean` | Pick valid action from `allowed` or catalog |

## Frequently Asked Questions

### Why does my API key work on Taobao but return 403 `capability_denied` on Xiaohongshu?

Source: Common customer question (single-platform Taobao trial key reused for Xiaohongshu). Playground trial keys created on one platform page authorize only that platform. Calling another platform passes authentication (not 401) and hits HTTP 403 `capability_denied` at `$0`. Create a standard key in the console, or check Xiaohongshu under `API Keys → Restrict access`, then update your environment variable.

### What is the difference between HTTP 403 and HTTP 401 on an API call?

Source: Search suggestions `"401 vs 403 api error"` and `"api 403 vs 401"`. Under [RFC 9110 §15.5.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2) and [§15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), 401 means authentication failed (missing header, URL key, wrong scheme, revoked, or expired key). HTTP 403 means authentication succeeded but authorization failed (missing scope, disallowed IP, or USD spend cap reached). On EveryInfra, both return `$0` billed.

### Why do I still get 403 after saving a new API key into `.env`?

Source: Search suggestion `".env changes not taking effect"` and official `python-dotenv` and Docker Compose docs. [`python-dotenv`](https://github.com/theskumar/python-dotenv) defaults to `override=False`, and [Node `dotenv`](https://github.com/motdotla/dotenv) preserves existing `process.env` keys. [Docker Compose](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) ranks shell variables above `--env-file` and `.env`. Clear the shell export with `unset EVERYINFRA_API_KEY` or recreate the container, then verify `key.prefix` via `GET /api/v1/account`.

### Does EveryInfra charge for a 403 `capability_denied` error, and will retrying fix it?

Source: [MDN 403 Forbidden](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403) and EveryInfra [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication). No charge (`$0`) and no recovery from retrying. EveryInfra bills `$0` for all 403, 401, 422, and 400 rejections and marks `retryable: false` with `fault: "account"`. Retrying unchanged requests only consumes RPM quota until you update the key or its permissions.

### How can I check which key my script is actually sending without paying for a call?

Source: EveryInfra [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) and live test at 2026-12-16 02:12 SGT. Call `GET https://api.everyinfra.com/api/v1/account` with your script's Bearer token. It is read-only, bills `$0`, and uses zero RPM quota. Its response returns `key.name`, `key.prefix`, `expires_at`, and `balance.total_usd` for quick console verification.

### Does putting my API key in the URL or wrong header trigger 403 on EveryInfra?

Source: Search suggestion `"403 error check your api key is correct"` and 2026-12-16 live boundary tests. No. Missing headers, URL parameters (`?api_key=` and `?key=`), and wrong schemes (`Authorization: Token ...`) all returned **HTTP 401 `missing_key`**. Every call failed in 0.11–0.21 seconds across our `02:14`, `02:17`, and `02:21` SGT runs.

### What is the difference between `capability_denied` and `scope_denied`?

Source: Comparison of [API docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#auth) and [OpenAPI v2.0.0](https://api.everyinfra.com/openapi.json) `Social403` on 2026-12-16 SGT. The `/en/docs` auth guide documents 403 `capability_denied` when a product is switched off or a platform is outside a key's scope. Meanwhile, `openapi.json` `Social403` lists `scope_denied` when a key's own limits exclude the request. Both return HTTP 403, `fault: "account"`, `retryable: false`, and `$0` billed. Route both to one non-retryable branch and verify product and platform toggles in the console.

### Are `key_spend_limit_reached`, `ip_denied`, and `account_disabled` also HTTP 403 errors?

Source: [EveryInfra OpenAPI v2.0.0](https://api.everyinfra.com/openapi.json) `Social403`. Yes. All three return HTTP 403 and bill `$0`. Raise the USD cap or rotate keys for `key_spend_limit_reached`, update the IP allowlist for `ip_denied`, and contact support for `account_disabled`.

### How many Taobao and Xiaohongshu searches fit in the `$1` trial vs the `$10` minimum top-up?

Source: EveryInfra [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication) (`2026-12-16`) and live unit rates. The `$1` GitHub-star trial (valid 24 hours) covers 74 `taobao/search` calls (`$0.0135`/call) or 180 `xiaohongshu/search` calls (`$0.00555556` exact, `$0.005556` displayed). The `$10` minimum top-up (balance never expires) covers 740 Taobao searches, 1,800 Xiaohongshu searches, or 524 paired 1:1 queries.

### How do you fix 403 permission errors inside Claude or Cursor MCP clients?

Source: [Corcava MCP 403 guide](https://corcava.com/mcp/troubleshooting/forbidden-403) and [MCP 2026-07-28 Authorization spec](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). EveryInfra `/mcp` enforces the same Bearer header and console key restrictions as REST. Confirm your client sends `Authorization: Bearer` (not `?key=`, retired on 2026-11-04). Verify the key allows the requested platforms, then fully restart the MCP client after saving changes.

## Next Steps

1. Use the [Quickstart guide](https://everyinfra.com/en/docs?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2#quickstart) to sign in to the console. Create a key for your target platforms. Export it as `EVERYINFRA_API_KEY`.
1. Review the `$1` GitHub-star trial and `$10` minimum top-up on our [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication). Cumulative top-ups of `$50` / `$150` / `$750` raise accounts to 180 / 600 / 1,800 RPM (30-day speed packs also available).
1. Run the zero-charge `GET /api/v1/account` check. Confirm `key.prefix` matches your new key and rule out `.env` shadowing.
1. Run one smoke query each on the [Taobao API](https://everyinfra.com/en/taobao-api?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) (`taobao/search`) and [Xiaohongshu API](https://everyinfra.com/en/xiaohongshu-api?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) (`xiaohongshu/search`). Browse all 138 platforms in the [Infra Marketplace](https://everyinfra.com/en/market?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) and [Remote MCP Server](https://everyinfra.com/en/mcp-server?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2).
1. Combine your 403 handler with our [missing_param 422 guide](https://everyinfra.com/en/blog/missing-param-422-error?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2) and [API idempotency key guide](https://everyinfra.com/en/blog/api-idempotency-key-ai-agent-retry?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b-b2).

Verification note: Checked against RFC 9110, RFC 6750, RFC 9457, IETF OAuth 2.1, MDN HTTP docs, MCP 2026-07-28, OWASP, and OpenAPI v3.1.1. Also verified official docs for Stripe, Cloudflare, GitHub, Claude, AWS, Azure, Google Cloud, Twilio, Shopify, `python-dotenv`, Node `dotenv`, Docker Compose, Python, Pydantic Settings, Requests, Axios, and EveryInfra (read 2026-12-16 SGT). All 17 live calls cited here and 7 free reads ran between 02:12 and 02:21 SGT on 2026-12-16. Drafted with AI assistance.

## References

1. [RFC 9110 HTTP Semantics §15.5.4: 403 Forbidden](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), IETF, June 2022, accessed 2026-12-16
1. [RFC 9110 HTTP Semantics §15.5.2: 401 Unauthorized](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2), IETF, June 2022, accessed 2026-12-16
1. [RFC 9110 HTTP Semantics §15.5.3: 402 Payment Required](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.3), IETF, June 2022, accessed 2026-12-16
1. [RFC 9110 HTTP Semantics §15.5.21: 422 Unprocessable Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21), IETF, June 2022, accessed 2026-12-16
1. [RFC 9110 HTTP Semantics §11.6.2: Authorization](https://www.rfc-editor.org/rfc/rfc9110.html#section-11.6.2), IETF, June 2022, accessed 2026-12-16
1. [RFC 9110 HTTP Semantics §9.2.2: Idempotent Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), IETF, June 2022, accessed 2026-12-16
1. [RFC 6750 §3.1: OAuth 2.0 Bearer Token Usage — Error Codes](https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1), IETF, October 2012, accessed 2026-12-16
1. [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html), IETF, July 2023, accessed 2026-12-16
1. [OAuth 2.1 Authorization Framework Draft (draft-ietf-oauth-v2-1-12)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-12), IETF, accessed 2026-12-16
1. [403 Forbidden — HTTP Reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403), MDN Web Docs, accessed 2026-12-16
1. [401 Unauthorized — HTTP Reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/401), MDN Web Docs, accessed 2026-12-16
1. [422 Unprocessable Content — HTTP Reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422), MDN Web Docs, accessed 2026-12-16
1. [Authorization Header — HTTP Reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization), MDN Web Docs, accessed 2026-12-16
1. [HTTP Authentication Guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication), MDN Web Docs, accessed 2026-12-16
1. [MCP Specification (2026-07-28): Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), Model Context Protocol, 2026-07-28, accessed 2026-12-16
1. [MCP Specification (2026-07-28): Authorization Security Considerations](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations), Model Context Protocol, 2026-07-28, accessed 2026-12-16
1. [OWASP API5:2023 Broken Function Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/), OWASP, 2023, accessed 2026-12-16
1. [OWASP API2:2023 Broken Authentication](https://owasp.org/API-Security/editions/2023/en/0xa2-broken-authentication/), OWASP, 2023, accessed 2026-12-16
1. [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), OWASP, accessed 2026-12-16
1. [OpenAPI Specification v3.1.1](https://spec.openapis.org/oas/v3.1.1.html), OpenAPI Initiative, accessed 2026-12-16
1. [Turn on Search for Agents with the API](https://developers.cloudflare.com/changelog/post/2026-12-11-search-for-agents-api/), Cloudflare Changelog, 2026-12-11, accessed 2026-12-16
1. [Create API token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/), Cloudflare Docs, accessed 2026-12-16
1. [Account API tokens](https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/), Cloudflare Docs, accessed 2026-12-16
1. [Token formats](https://developers.cloudflare.com/fundamentals/api/get-started/token-formats/), Cloudflare Docs, accessed 2026-12-16
1. [API token permissions](https://developers.cloudflare.com/fundamentals/api/reference/permissions/), Cloudflare Docs, accessed 2026-12-16
1. [Cloudflare Pages REST API](https://developers.cloudflare.com/pages/configuration/api/), Cloudflare Docs, accessed 2026-12-16
1. [Cloudflare One Service tokens](https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/service-tokens/), Cloudflare Docs, accessed 2026-12-16
1. [Require expiring user tokens for new GitHub Apps and OAuth Apps (GA)](https://github.blog/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/), GitHub Changelog, 2026-12-04, accessed 2026-12-16
1. [Security advisory permissions are now generally available](https://github.blog/changelog/2026-11-20-security-advisory-permissions-are-now-generally-available), GitHub Changelog, 2026-11-20, accessed 2026-12-16
1. [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), GitHub Docs, accessed 2026-12-16
1. [Permissions required for fine-grained personal access tokens](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens), GitHub Docs, accessed 2026-12-16
1. [Troubleshooting the REST API](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api), GitHub Docs, accessed 2026-12-16
1. [Stripe API Errors (2026-11-18.endive)](https://docs.stripe.com/api/errors), Stripe Docs, 2026-11-18, accessed 2026-12-16
1. [Stripe API Changelog](https://docs.stripe.com/changelog), Stripe Docs, 2026-11-18, accessed 2026-12-16
1. [Stripe Data API](https://docs.stripe.com/data/api), Stripe Docs, 2026-10-28, accessed 2026-12-16
1. [Stripe API keys](https://docs.stripe.com/keys), Stripe Docs, accessed 2026-12-16
1. [Claude Platform API Errors](https://platform.claude.com/docs/en/api/errors), Anthropic, accessed 2026-12-16
1. [Claude Developer API keys](https://platform.claude.com/docs/en/manage-claude/api-keys), Anthropic, accessed 2026-12-16
1. [Claude Admin API keys](https://platform.claude.com/docs/en/manage-claude/admin-api-keys), Anthropic, accessed 2026-12-16
1. [Supported Gateway Response Types](https://docs.aws.amazon.com/apigateway/latest/developerguide/supported-gateway-response-types.html), AWS API Gateway Docs, accessed 2026-12-16
1. [Choose an API key source](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-key-source.html), AWS API Gateway Docs, accessed 2026-12-16
1. [Subscriptions in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/api-management-subscriptions), Microsoft Learn, accessed 2026-12-16
1. [python-dotenv README](https://github.com/theskumar/python-dotenv), GitHub, accessed 2026-12-16
1. [dotenv for Node.js README](https://github.com/motdotla/dotenv), GitHub, accessed 2026-12-16
1. [Variable interpolation in Docker Compose](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/), Docker Docs, accessed 2026-12-16
1. [os.environ — Python 3 Standard Library](https://docs.python.org/3/library/os.html#os.environ), Python Docs, accessed 2026-12-16
1. [Pydantic Settings Documentation](https://docs.pydantic.dev/latest/concepts/pydantic_settings/), Pydantic, accessed 2026-12-16
1. [Requests Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/), Requests Docs, accessed 2026-12-16
1. [Axios Handling Errors](https://axios-http.com/docs/handling_errors), Axios Docs, accessed 2026-12-16
1. [EveryInfra Social Data Catalog](https://api.everyinfra.com/api/v1/social/catalog), EveryInfra, accessed 2026-12-16 02:12 SGT
1. [EveryInfra Taobao Catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=taobao), EveryInfra, accessed 2026-12-16 02:12 SGT
1. [EveryInfra Xiaohongshu Catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu), EveryInfra, accessed 2026-12-16 02:12 SGT
1. [EveryInfra OpenAPI Specification v2.0.0](https://api.everyinfra.com/openapi.json), EveryInfra, accessed 2026-12-16 02:12 SGT
1. [EveryInfra Compact Catalog](https://api.everyinfra.com/api/v1/social/catalog?compact=1), EveryInfra, accessed 2026-12-16 02:12 SGT
1. [EveryInfra llms.txt](https://api.everyinfra.com/llms.txt), EveryInfra, accessed 2026-12-16 02:20 SGT
1. [What does a 403 Forbidden INSUFFICIENT_PERMISSIONS error mean?](https://help.101domain.com/kb/what-does-a-403-forbidden-insufficient_permissions-error-mean), 101domain Help Center, accessed 2026-12-16
1. [API 403 Error Troubleshooting](https://docs.agentmail.to/knowledge-base/api-403-error), AgentMail Docs, accessed 2026-12-16
1. [Manage API keys](https://cloud.google.com/docs/authentication/api-keys), Google Cloud Docs, accessed 2026-12-16
1. [Restricted API Keys](https://www.twilio.com/docs/iam/api-keys/restricted-api-keys), Twilio Docs, accessed 2026-12-16
1. [Node.js Command-line API: --env-file](https://nodejs.org/api/cli.html#--env-filefile), Node.js Docs, accessed 2026-12-16
1. [Shopify API Response Codes](https://shopify.dev/docs/api/usage/response-codes), Shopify Dev, accessed 2026-12-16
1. [403 Forbidden — Fix MCP Permission Errors](https://corcava.com/mcp/troubleshooting/forbidden-403), Corcava Docs, accessed 2026-12-16

### Free Zero-Login Migration & TCO Utilities (MIT Open-Source)

Benchmark migration savings and test endpoint payloads locally in-browser with zero account setup:
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — calculate true USD TCO vs. fixed monthly seat plans.
- **[AI Crawler `robots.txt` & `llms.txt` Checker](https://everyinfra.github.io/everyinfra-browser-extension/robots-and-llms-txt-checker.html)** — audit AI crawler access rules and `/llms.txt` readiness.
- **[cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html)** — translate brittle cURL commands into normalized JSON / MCP workflows ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [capability_denied 403 Fix: $0 Charged, 3 Root Causes](https://everyinfra.com/en/blog/capability-denied-trial-key-error). This article was written with AI assistance; the numbers come from the API calls and sources linked above, and were checked before publishing.*

EveryInfra is a pay-per-call data API for AI agents and developers: [everyinfra.com](https://everyinfra.com/app?ref=c1-hashnode-b-b2&utm_source=hashnode&utm_medium=syndication).
