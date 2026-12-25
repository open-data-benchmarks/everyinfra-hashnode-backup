---
title: "B2B VoC Intelligence in One Schema: Social 635, E-comm 264 & Video 210"
slug: b2b-voc-radar-social-reviews-video-unified-schema
canonical_url: standalone
hashnode_url: https://everyinfra.hashnode.dev/b2b-voc-radar-social-reviews-video-unified-schema
synced_at: 2026-12-24T04:05:07+08:00
---

*AI-Assisted Disclosure: Written with AI assistance; live category counts, Showcase run pricing, and Dec 24, 2026 endpoints were verified prior to publication.*

Voice-of-Customer (VoC) teams rarely suffer from lack of signal — the bottleneck is stitching three incompatible data silos (short-form social posts, marketplace product reviews, and creator video transcripts) without paying per-seat enterprise dashboards.

Behind one stateless REST interface, EveryInfra exposes **`176` platforms (`1,784` capabilities across `11` categories) + `17` AI search tools** on pure pay-as-you-go USD billing starting from **`$0.56 / 1K`**, with **zero seat fees** and a **`$0/mo` base**.

- **Play With Live VoC Demo (`3` free runs/day, no sign-up)**: [everyinfra.com/en/built/reviews](https://everyinfra.com/en/built/reviews?ref=c1-voc11-hn-b1)
- **Full Showcase Directory**: [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-voc11-hn-b1)
- **Instant Bearer Key (`$10 USD` min)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-voc11-hn-b1)
- **Agent Key Discovery**: [everyinfra.com/auth.md](https://everyinfra.com/auth.md)

## 1. Live Category Breakdown (`Social` · `E-Commerce` · `Video`)

Verified from `GET https://api.everyinfra.com/api/v1/social/catalog?compact=1`:

| Category | Platforms | Structured APIs | Starting Rate (USD / 1K) | Marketplace Link |
|---|---:|---:|---:|---|
| **Social media** | `47` | `635` | `$0.556` | [Social Marketplace](https://everyinfra.com/en/market/social?ref=c1-voc11-hn-b1) |
| **E-commerce** | `22` | `264` | `$0.556` | [E-commerce Marketplace](https://everyinfra.com/en/market/ecommerce?ref=c1-voc11-hn-b1) |
| **Video & music** | `13` | `210` | `$0.556` | [Video Marketplace](https://everyinfra.com/en/market/video?ref=c1-voc11-hn-b1) |
| **All 11 Categories** | **`156`** | **`1,784`** | **`$0.556`** | [Full Marketplace](https://everyinfra.com/en/market?ref=c1-voc11-hn-b1) |

## 2. Real Per-Run Transparency (`EP 06 Bad Reviews` on `/en/built/reviews`)

Every Showcase demo on [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-voc11-hn-b1) prints exact catalog API calls and USD cost per run (`3` free runs/day, no sign-up required):

- **`trustpilot / profile` × 1**: `$0.001389`
- **`trustpilot / reviews` × 2**: `$0.002778`
- **Data-only total (× 3 calls)**: **`$0.004167`** per complete domain review audit (Google Maps links run `google_maps_reviews/profile` + `reviews` × 2 for the exact same `$0.004167` total; AI pain-point sorting is included free for topped-up accounts).

## 3. Combine Cross-Channel VoC in 20 Lines of Python

```python
import json
import os
import urllib.request

API_KEY = os.environ["EVERYINFRA_API_KEY"]

def fetch_signal(platform: str, action: str, params: dict) -> dict:
    req = urllib.request.Request(
        "https://api.everyinfra.com/api/v1/social",
        data=json.dumps({"platform": platform, "action": action, "params": params}).encode(),
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.load(r)

company = fetch_signal("company_data", "brand_search", {"keyword": "Stripe"})
print("Company matches:", len(company.get("data") or []))
```

Run `3` free audits daily without creating an account on [everyinfra.com/en/built/reviews](https://everyinfra.com/en/built/reviews?ref=c1-voc11-hn-b1), inspect all `11` data categories on [everyinfra.com/en/market](https://everyinfra.com/en/market?ref=c1-voc11-hn-b1), or issue a non-expiring Bearer key from `$10 USD` at [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-voc11-hn-b1).
