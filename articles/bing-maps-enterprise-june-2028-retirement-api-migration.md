---
title: "Bing Maps Retires June 30, 2028: Live virtualearth.net REST Replacement & POI Schema Diff"
slug: bing-maps-enterprise-june-2028-retirement-api-migration
canonical_url: https://everyinfra.com/en/bing-maps-api
hashnode_url: https://everyinfra.hashnode.dev/bing-maps-enterprise-june-2028-retirement-api-migration
synced_at: 2026-12-25T02:24:53+08:00
---

![Maps & Local Matrix: 8 Platforms, 36 APIs](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/2cbe97f2-8bb5-4d0b-91d1-efe71bc5ba60.jpg)

Microsoft's [official Bing Maps for Enterprise migration documentation](https://learn.microsoft.com/en-us/azure/azure-maps/migrate-bing-maps-overview) confirms a permanent shutdown date of **June 30, 2028**. Free Basic Bing Maps keys have already been retired from self-serve creation, and existing Enterprise callers relying on `dev.virtualearth.net/REST/v1/Locations` or Local Search endpoints must migrate off `virtualearth.net` before endpoints stop resolving.

Moving directly to Azure Maps Gen2 works for vector tile rendering inside an existing Azure tenant, yet teams using Bing Maps purely for **POI search, store verification, holiday opening hours, and third-party ratings** often hit friction around Azure billing hierarchies, Location Insights Search pricing, and extra cross-provider reconciliation.

On **December 25, 2026 (`01:44–01:46 SGT`)**, we ran live HTTP probes across EveryInfra's `176`-platform REST gateway ([`everyinfra.com/en/bing-maps-api`](https://everyinfra.com/en/bing-maps-api?ref=c1-bing2028-v31-b1)) covering `bing_maps / search`, `bing_maps / place_detail`, and `duckduckgo_maps / search`, verifying real latency, returned item yields, holiday hour payloads, and exact USD billing.

![Maps Search Cost per 1,000 Requests Benchmark](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/74a7d382-529b-4e63-8f4f-dfad2a034569.jpg)

---

## Live Probe Comparison (`2026-12-25 01:44–01:46 SGT`)

Every measurement below comes from calling `POST https://api.everyinfra.com/api/v1/social` against the live gateway (`176` platforms / `1,784` endpoints / `11` categories + `17` search tools, `$0/mo` base subscription, `$10` non-expiring starter balance):

| Route | Request ID | Latency | Yield | Billed Cost | Unit Cost / 1K Places | Key Fields Observed |
|---|---|---|---|---|---|---|
| `bing_maps / search` (`"coffee shop London"`) | `req_28c9700177a54488` | **`2,031.7 ms`** | **`25` POIs** (`13,286 B`) | **`$0.000556`** (`$0.56 / 1K req`) | **`$0.022 / 1K places`** | `place_id`, `lat`, `lng`, `rating`, `review_count`, `open_state`, `website` |
| `bing_maps / place_detail` (`YNA89E19B4F0489CEB`) | `req_0507e21cb6654a0f` | **`1,596.0 ms`** | Single rich object (`3,450 B`) | **`$0.000556`** (`$0.56 / 1K req`) | N/A (detail call) | `provider_ratings`, `rating_distribution`, `hours_text`, `12` `image_urls` |
| `duckduckgo_maps / search` (SF coords) | `req_4253f503047d4dce` | **`5,275.8 ms`** | **`18` POIs** (`38,485 B`) | **`$0.000556`** (`$0.56 / 1K req`) | **`$0.031 / 1K places`** | **`apple_maps_id` + `yelp_id` cross-links**, `top_reviews`, `attributes` |
| `apple_maps / search` (SF broad, `limit=20`) | `req_79d86146307b452e` | `37,007.7 ms` | `20` POIs (`47,059 B`) | `$0.000556` (`$0.56 / 1K req`) | `$0.028 / 1K places` | `apple_place_id`, `positive_rate`, 7-day `opening_hours_detail` |
| `google_maps_reviews / search` | `req_d771e2ecb0b84bcb` | `3,608.8 ms` | `15` POIs (`31,951 B`) | `$0.001389` (`$1.39 / 1K req`) | `$0.093 / 1K places` | `place_id`, `rating`, `review_count`, `next_page_token` |

For comparison, official **Google Maps Places API (New)** ([`developers.google.com/maps/billing-and-pricing/pricing`](https://developers.google.com/maps/billing-and-pricing/pricing)) bills **`$32.00 / 1K`** requests on `Places API Text Search Pro` and **`$17.00 / 1K`** requests on `Places API Place Details Pro` once traffic passes the `5,000`/mo tier.

---

## Mapping `virtualearth.net` Calls to `bing_maps` REST

Legacy Bing Maps Local Search & Location REST calls return nested `resourceSets[0].resources[]` wrappers that require Bing-specific keys and coordinate unwrapping. Replacing them with a single JSON `POST` to `/api/v1/social` returns typed fields ready for relational or vector storage:

```json
{
  "id": "req_28c9700177a54488",
  "platform": "bing_maps",
  "action": "search",
  "results": [
    {
      "rank": 1,
      "place_id": "YNA89E19B4F0489CEB",
      "name": "Twinings",
      "category": "Coffee & tea",
      "address": "216 Strand, London WC2R 1AP",
      "lat": 51.513275146484375,
      "lng": -0.11284390091896057,
      "phone": "020 7353 3511",
      "website": "https://www.twinings.co.uk/about-twinings/flagship-store-london-216-strand",
      "rating": 4.4,
      "review_count": 788,
      "rating_scale": 5
    }
  ],
  "billing": { "charged_usd": 0.000556 }
}
```

Passing `"place_id": "YNA89E19B4F0489CEB"` to **`bing_maps / place_detail`** (`req_0507e21cb6654a0f`, `1,596.0 ms`) unlocks four high-value fields missing from basic geocoders:

1. **`provider_ratings` & `rating_star_counts`**: Third-party attribution such as Tripadvisor `4.4/5` plus exact 1–5 star histograms.
2. **Holiday schedule exceptions**: Explicit strings (`Dec 24`, `Closed Dec 25`) inside `hours_text` and `opening_hours`.
3. **Envelope distinction**: Note that `bing_maps / search` sets `"results"` to a `list` (`25` items), while `bing_maps / place_detail` sets `"results"` directly to a single `dict` (27 keys).
4. **Zero-cost validation (`HTTP 422`)**: Missing required keys are rejected before execution at `$0.00` billed with an explicit JSON fix example (`192.3 ms` measured on our `422` probe `req_0df1006899c44e8c`).

---

## Python Migration Drop-In With Cross-Provider Fallback

```python
import os
import requests

GATEWAY = "https://api.everyinfra.com/api/v1/social"


class MapsMigrator:
    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or os.environ["EVERYINFRA_API_KEY"]

    def _call(self, platform: str, action: str, params: dict) -> tuple[list[dict], float]:
        res = requests.post(
            GATEWAY,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={"platform": platform, "action": action, "params": params},
            timeout=45,
        )
        if res.status_code == 422:
            raise ValueError(f"Validation error ($0 billed): {res.json().get('message')}")
        res.raise_for_status()
        body = res.json()
        raw = body.get("results")
        rows = raw if isinstance(raw, list) else ([raw] if isinstance(raw, dict) else [])
        charged = float((body.get("billing") or {}).get("charged_usd") or 0.0)
        return rows, charged

    def search_with_cross_ids(self, keyword: str, lat: float | None = None, lng: float | None = None) -> dict:
        rows, cost = self._call("bing_maps", "search", {"keyword": keyword})
        if rows:
            return {"provider": "bing_maps", "rows": rows, "charged_usd": cost}
        if lat is not None and lng is not None:
            ddg_rows, ddg_cost = self._call(
                "duckduckgo_maps",
                "search",
                {"keyword": keyword, "latitude": lat, "longitude": lng},
            )
            return {"provider": "duckduckgo_maps", "rows": ddg_rows, "charged_usd": ddg_cost}
        return {"provider": "bing_maps", "rows": [], "charged_usd": cost}

    def fetch_detail(self, place_id: str) -> dict:
        rows, cost = self._call("bing_maps", "place_detail", {"place_id": place_id})
        detail = rows[0] if rows else {}
        return {
            "name": detail.get("name"),
            "provider_ratings": detail.get("provider_ratings"),
            "hours_text": detail.get("hours_text"),
            "photo_count": detail.get("photo_count"),
            "charged_usd": cost,
        }


if __name__ == "__main__":
    client = MapsMigrator()
    london = client.search_with_cross_ids("coffee shop London")
    print(london["provider"], len(london["rows"]), f"${london['charged_usd']:.6f}")
    if london["rows"]:
        print(client.fetch_detail(london["rows"][0]["place_id"]))
```

Need mainland China (`GCJ-02` + `BD-09`) or Apple Maps coverage under the same bearer key? Browse all `8` Maps platforms (`36` endpoints) on the [Maps API Category Hub](https://everyinfra.com/en/market/maps?ref=c1-bing2028-v31-b1), verify bearer setup in [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md), inspect [DuckDuckGo Maps API](https://everyinfra.com/en/duckduckgo-maps-api?ref=c1-bing2028-v31-b1) / [Bing Maps API](https://everyinfra.com/en/bing-maps-api?ref=c1-bing2028-v31-b1), or view transparent rates on [Pricing](https://everyinfra.com/en/pricing?ref=c1-bing2028-v31-b1).
