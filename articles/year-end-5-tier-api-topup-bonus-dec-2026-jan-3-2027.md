---
title: "Year-End 5-Tier API Capacity Bonus: Up to +$1,750 (Jan 3)"
slug: year-end-5-tier-api-topup-bonus-dec-2026-jan-3-2027
canonical_url: https://everyinfra.hashnode.dev/year-end-5-tier-api-topup-bonus-dec-2026-jan-3-2027
hashnode_url: https://everyinfra.hashnode.dev/year-end-5-tier-api-topup-bonus-dec-2026-jan-3-2027
synced_at: 2026-12-25T14:29:52+08:00
---

**EveryInfra's year-end top-up bonus window is live from now through January 3, 2027 at 23:59 (UTC+8 / Beijing Time): single deposits from `$100` to `$5,000` receive an instant, non-expiring `+$15` to `+$1,750` bonus on top of flat catalog USD list pricing (`176` platforms, `1,784` data capabilities, and `17` AI search tools verified via live [`GET /api/v1/stats.json`](https://everyinfra.com/api/v1/stats.json) on December 25, 2026 at `14:24 SGT`).** Review all five tiers on the **[EveryInfra USD Pricing page](https://everyinfra.com/en/pricing?ref=c1-bonus5-dec25&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-bonus5-dec25)** or top up directly in the **[Billing & Redeem Console](https://everyinfra.com/app?ref=c1-bonus5-dec25&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-bonus5-dec25#redeem)**.

- **Holiday window (now through Jan 3, 2027 at `23:59 UTC+8`):** Single top-ups earn **`$100 -> +$15` (`$115` credited)**, **`$500 -> +$100` (`$600` credited)**, **`$1,000 -> +$250` (`$1,250` credited)**, **`$3,000 -> +$900` (`$3,900` credited)**, and **`$5,000 -> +$1,750` (`$6,750` credited)** on the spot.
- **Regular schedule (from Jan 4, 2027 `00:00 UTC+8` onward):** Single top-ups always carry permanent, non-expiring bonuses at standard rates: **`$100 -> +$10` (`10%`)**, **`$500 -> +$75` (`15%`)**, **`$1,000 -> +$200` (`20%`)**, **`$3,000 -> +$750` (`25%`)**, and **`$5,000 -> +$1,500` (`30%`)**.
- **Predictable list metering, zero balance expiry:** API calls always charge at catalog list rates (starting from **`$0.56 / 1K`** data calls and **`$0.6944 / 1K`** search tools), both paid funds and bonus funds never expire, and invalid `401` / `422` parameter mistakes return before billing.

![EveryInfra 5-Tier API Capacity Bonus Matrix: Now through Jan 3, 2027 UTC+8](https://social.everyinfra.com/uploads/2026/12/25/bfc5f2ca2ce5dab10af51a9b7f1f588f4.webp)

---

## 1. Exact 5-Tier Schedule & Effective Request Capacity

Every tier adds extra usable USD wallet balance immediately upon settlement (`credited` status). Amounts between two tiers earn the percentage of the bracket they fall into (for example, an **`$800`** single top-up during the holiday window falls in the `$500` bracket at **`20%`** and receives **`+$160`**, for **`$960`** total credited balance).

| Single Top-Up (USD) | Holiday Bonus (Now – Jan 3 `23:59 UTC+8`) | Total Credited (Holiday) | Regular Bonus (Jan 4+ Everyday) | Est. Floor Calls (`$0.56 / 1K` data) | Est. Search Calls (`$0.6944 / 1K`) |
|---|---|---|---|---|---|
| **`$100.00`** | **`+$15.00`** (`15%`) | **`$115.00`** | `+$10.00` (`10%`) | `est. ~205K` calls | `est. ~165K` calls |
| **`$500.00`** | **`+$100.00`** (`20%`) | **`$600.00`** | `+$75.00` (`15%`) | `est. ~1.07M` calls | `est. ~864K` calls |
| **`$1,000.00`** | **`+$250.00`** (`25%`) | **`$1,250.00`** | `+$200.00` (`20%`) | `est. ~2.23M` calls | `est. ~1.80M` calls |
| **`$3,000.00`** | **`+$900.00`** (`30%`) | **`$3,900.00`** | `+$750.00` (`25%`) | `est. ~6.96M` calls | `est. ~5.61M` calls |
| **`$5,000.00`** | **`+$1,750.00`** (`35%`) | **`$6,750.00`** | `+$1,500.00` (`30%`) | `est. ~12.05M` calls | `est. ~9.72M` calls |

*Notes on capacity math above: estimates mark `total_credited / rate_per_call` using live [`stats.json`](https://everyinfra.com/api/v1/stats.json) floors (`$0.000556` per minimum social/data call = `$0.56 / 1K`, `$0.0006944` per standard `POST /api/v1/search` call = `$0.6944 / 1K`).*

---

## 2. Billing Rules Verified Live (`stats.json`, `Dec 25, 2026 14:24 SGT`)

Before topping up production agent or data pipelines, engineering and finance teams check five operational invariants confirmed in production:

1. **Per-payment evaluation, zero calendar reset:** Multiple smaller deposits do not accumulate into a higher bonus tier. Only the face value of each single deposit (`min $10` standard entry; bonus tiers start at `$100`) counts, and once credited, both paid and bonus balances stay permanently until spent (`$0/mo` seat minimum).
2. **Legacy discounted balances are honored first:** Existing accounts holding pre-cutover discounted balances keep spending those prior balances at their legacy rate until exhausted before newly credited funds are drawn at list rates.
3. **Instant usability, non-withdrawable wallet funds:** Bonus USD lands together with your deposit in `balance.bonus_usd`, works identically across all `176` platforms (`1,784` social, e-commerce, SERP, video, finance, and local endpoints) and `17` web search/read tools, and cannot be withdrawn as cash or transferred between accounts.
4. **Referral & commission boundaries:** When a customer signs up through a referral link and tops up, the buyer still receives the top-up bonus, while affiliate commission calculates solely on net cash paid (`bonus_usd` excluded). Self-referrals and linked accounts forfeit both bonus and commission.
5. **Agent-native bootstrap without seat approvals:** You can inspect live machine-readable contract specs anytime at [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md) and [`GET /api/v1/stats.json`](https://everyinfra.com/api/v1/stats.json), or check exact API paths in the **[API Documentation](https://everyinfra.com/en/docs?ref=c1-bonus5-dec25&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-bonus5-dec25)**.

---

## 3. Code: Live Tier Lookup & Capacity Estimator (Python + TypeScript)

Instead of hardcoding campaign cutoffs inside deployment scripts, query `https://everyinfra.com/api/v1/stats.json` at startup to inspect active bonus brackets, campaign end timestamps (`2027-01-03T16:00:00+00:00` = `Jan 4 00:00 UTC+8`), and live catalog counts before sizing a top-up.

```python
import json
import urllib.request

STATS_URL = "https://everyinfra.com/api/v1/stats.json"


def estimate_topup_capacity(deposit_usd: float, call_rate_per_1k: float = 0.56) -> dict:
    with urllib.request.urlopen(urllib.request.Request(STATS_URL, headers={"User-Agent": "EveryInfra-BudgetCheck/1.0"}), timeout=15) as resp:
        stats = json.loads(resp.read().decode("utf-8"))

    bonus_cfg = stats["pricing"]["topup_bonus"]
    tiers = sorted(bonus_cfg["tiers"], key=lambda t: t["min_usd"], reverse=True)
    matched = next((t for t in tiers if deposit_usd >= t["min_usd"]), None)

    pct = matched["percent"] if matched else 0
    bonus_usd = round(deposit_usd * (pct / 100.0), 2)
    total_usd = round(deposit_usd + bonus_usd, 2)
    est_calls = int((total_usd / call_rate_per_1k) * 1000)

    return {
        "platforms": stats["counts"]["platforms"],
        "capabilities": stats["counts"]["data_capabilities"],
        "campaign_ends_at_utc": bonus_cfg["campaign"]["ends_at"],
        "deposit_usd": deposit_usd,
        "tier_percent": pct,
        "bonus_usd": bonus_usd,
        "total_credited_usd": total_usd,
        "estimated_calls": est_calls,
    }


if __name__ == "__main__":
    print(json.dumps(estimate_topup_capacity(1000.0), indent=2))
```

In Node 22+ TypeScript microservices, poll the same public stats endpoint plus authenticated `GET /api/v1/account` so scheduled jobs alert Slack cleanly whenever combined `paid_usd + bonus_usd` drops below a sprint threshold:

```typescript
interface TopupTier {
  min_usd: number;
  percent: number;
  bonus_usd: number;
  credited_usd: number;
}

interface StatsResponse {
  counts: { platforms: number; data_capabilities: number; search_tools: number };
  pricing: {
    topup_bonus: {
      active: boolean;
      campaign: { starts_at: string; ends_at: string };
      tiers: TopupTier[];
    };
  };
}

export async function inspectHolidayTiers(): Promise<StatsResponse> {
  const res = await fetch("https://everyinfra.com/api/v1/stats.json", {
    headers: { Accept: "application/json" },
  });
  if (!res.ok) {
    throw new Error(`Stats fetch failed: HTTP ${res.status}`);
  }
  return (await res.json()) as StatsResponse;
}
```

---

## 4. Next Steps to Lock Holiday Capacity (Now – Jan 3 `23:59 UTC+8`)

1. **[Check Full 5-Tier Rates & FAQs](https://everyinfra.com/en/pricing?ref=c1-bonus5-dec25&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-bonus5-dec25):** Verify every tier (`$100 -> +$15` up to `$5,000 -> +$1,750`), non-expiring rules, and catalog per-1K USD rates across `176` platforms.
2. **[Open Billing & Redeem Console](https://everyinfra.com/app?ref=c1-bonus5-dec25&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-bonus5-dec25#redeem):** Select your single deposit bracket before **January 3, 2027 at `23:59 UTC+8`** to receive instant bonus USD upon settlement.
3. **[Read Live API Docs](https://everyinfra.com/en/docs?ref=c1-bonus5-dec25&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-bonus5-dec25):** Connect Python, TypeScript, or stateless Remote MCP with one Bearer token and zero monthly subscription floor.
