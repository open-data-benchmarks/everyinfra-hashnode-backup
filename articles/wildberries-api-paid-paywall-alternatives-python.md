---
title: "Wildberries API Paid Access & EDO Wall (2026): Live REST Schema for SKUs ($0.83/1K), Sellers, Reviews, and Buyer Q&A"
slug: wildberries-api-paid-paywall-alternatives-python
canonical_url: https://everyinfra.com/en/wildberries-api
hashnode_url: https://everyinfra.hashnode.dev/wildberries-api-paid-paywall-alternatives-python
synced_at: 2026-12-25T03:17:27+08:00
---

![Now at 176 platforms and 1,784 APIs including Wildberries and Coupang](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/3bca5c84-cb5b-417c-a72c-723e2984c8ed.jpg)

Collecting catalog metadata, legal merchant records, buyer sentiment, and pre-purchase questions from **Wildberries** used to look trivial compared to Western marketplaces. Two policy changes in **2026** closed the unofficial free-for-all:

1. **Split token-type request limits (`2026-03-30`)**: Wildberries published [WB API request limit updates (`news/281`)](https://dev.wildberries.ru/en/news/281/wb-api-request-limits-update) on **March 19, 2026**, separating rate buckets by token scope and tying official endpoints tightly to authenticated seller accounts.
2. **Paid SaaS partner access & Russian EDO contracts (`2026-11-26`–`11-29`)**: Official documentation ([`Платный доступ к WB API`](https://dev.wildberries.ru/knowledge-base/articles/019d49a1-403a-792b-ac13-443aa8a8fe14/platnyi-dostup-k-wb-api)) introduced **pay-as-you-go paid access for SaaS providers**, paired with mandatory Russian **ЭДО (EDO electronic document interchange)** contract execution for commercial API partners.

If you are building cross-border catalog monitoring, seller due diligence, or review analytics from outside Russia without an EDO-registered legal entity or per-merchant OAuth token, direct partner onboarding stalls before testing a single SKU.

On **December 25, 2026 (`03:15 SGT`)**, EveryInfra expanded its catalog to **`176` platforms / `1,784` structured JSON APIs across `11` categories** (`E-commerce: 29` platforms, `293` APIs, plus `17` separate AI Search tools; [`everyinfra.com/en/wildberries-api`](https://everyinfra.com/en/wildberries-api?ref=c1-wb171-v31-b1)). We probed all four `wildberries` endpoints directly against SKU `243251091` to inspect exact response times, fields, pagination behavior, and honest schema boundaries.

![176 platforms Across 11 Categories Category Breakdown](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/18676e47-a7c3-4797-998b-21edf572ece8.jpg)

---

## Live Probe Measurements (`2026-12-25 03:15 SGT`, SKU `243251091`)

All calls ran against `POST https://api.everyinfra.com/api/v1/social` using a standard Bearer key (`$0/mo` base subscription, `$10` non-expiring minimum wallet):

| Action | Request ID | HTTP | Latency | Output Shape | Unit Price (`/ 1K req`) | Equivalent / 1K Records |
|---|---|---|---|---|---|---|
| `wildberries / product_detail` (`"243251091"`) | `req_eac7c55c65734917` | `200` | **`1,360.7 ms`** | `17`-key dict (`brand`, `seller_id`, `specs`, `size_table`, `image_urls`) | **`$0.83 / 1K`** (`$0.000833`) | Single SKU profile |
| `wildberries / seller_info` (`"1234171"`) | `req_70257c11490d41be` | `200` | **`1,227.6 ms`** | `5`-key dict (`name`, `trademark`, `url`) | **`$1.83 / 1K`** (`$0.001833`) | Legal entity lookup |
| `wildberries / reviews` (`"243251091"`) | `req_0834a8f00f724e4b` | `200` | **`1,937.1 ms`** | **`20` reviews/page** (`total_count=3984`, cursor present) | **`$4.83 / 1K`** (`$0.004833`) | **`$0.242 / 1K reviews`** |
| `wildberries / questions` (`"243251091"`) | `req_6a164c3533c44e89` | `200` | **`1,093.2 ms`** | **`20` Q&As/page** (buyer question + `answer_text`) | **`$4.83 / 1K`** (`$0.004833`) | **`$0.242 / 1K Q&As`** |
| `wildberries / product_detail` (missing ID) | `req_807cc01fea1447dd` | `422` | `249.3 ms` | `missing_param` JSON + catalog URL hint | Validation gate (`billing: null`) | Pre-execution schema guard |

---

## Real JSON Fields Returned Live (and One Honest Limitation)

Calling `wildberries / product_detail` (`req_eac7c55c65734917`, `$0.000833`, `7,546 B`) resolves SKU specs, group linkage (`group_id`), media, size charts, and `seller_id`:

```json
{
  "id": "req_eac7c55c65734917",
  "platform": "wildberries",
  "action": "product_detail",
  "results": {
    "product_id": "243251091",
    "group_id": "218574001",
    "url": "https://www.wildberries.ru/catalog/243251091/detail.aspx",
    "title": "Брюки палаццо классические в полоску",
    "brand": "Apparelle",
    "category": "Брюки",
    "root_category": "Одежда",
    "seller_id": "1234171",
    "currency": "RUB",
    "has_video": true,
    "color_variant_count": 13
  },
  "billing": { "charged_usd": 0.000833 }
}
```

Two important schema facts from the live responses and catalog specification:

1. **No live price or stock count in `product_detail`**: While `product_detail` captures `specs`, `size_table`, `image_urls`, `brand`, `vendor_code`, and `seller_id`, **live retail price and warehouse inventory are not included** in this endpoint (`currency` only indicates `"RUB"`). Check the catalog field notes on [`Wildberries API`](https://everyinfra.com/en/wildberries-api?ref=c1-wb171-v31-b1) before wiring dynamic repricing pipelines.
2. **Enrich legal entities & buyer objections in two follow-up calls**:
   - Passing `"seller_id": "1234171"` into **`wildberries / seller_info`** (`req_70257c11490d41be`, `1,227.6 ms`, `$0.001833`) returns `"name": "ИП Чиликина О. С."`, `"trademark": "APPARELLE"`, and `"url": "https://www.wildberries.ru/seller/1234171"`.
   - Passing `"product_id": "243251091"` into **`wildberries / reviews`** and **`wildberries / questions`** returns `20` records per page with `next_page_token` cursor pagination (`questions` supports up to `500` Q&As, including full `answer_text` from sellers on sizing, defects, and return rules).

---

## Runnable Python Pipeline: SKU -> Legal Seller -> 20 Reviews & Q&As

```python
import os
import requests

GATEWAY = "https://api.everyinfra.com/api/v1/social"
HEADERS = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}


def wb_call(action: str, params: dict) -> dict:
    res = requests.post(
        GATEWAY,
        headers=HEADERS,
        json={"platform": "wildberries", "action": action, "params": params},
        timeout=45,
    )
    if res.status_code == 422:
        raise ValueError(f"Schema check failed: {res.json()}")
    res.raise_for_status()
    return res.json()


def inspect_sku(product_id: str) -> dict:
    detail_resp = wb_call("product_detail", {"product_id": product_id})
    product = detail_resp["results"]
    seller_id = str(product.get("seller_id") or "")

    seller_resp = wb_call("seller_info", {"seller_id": seller_id}) if seller_id else {}
    seller = seller_resp.get("results") or {}
    reviews_resp = wb_call("reviews", {"product_id": product_id})
    questions_resp = wb_call("questions", {"product_id": product_id})

    total_usd = sum(
        float((r.get("billing") or {}).get("charged_usd") or 0.0)
        for r in (detail_resp, seller_resp, reviews_resp, questions_resp)
        if r
    )
    return {
        "title": product.get("title"),
        "brand": product.get("brand"),
        "seller_name": seller.get("name"),
        "trademark": seller.get("trademark"),
        "reviews_page_count": len(reviews_resp.get("results") or []),
        "total_reviews_available": (reviews_resp.get("results") or [{}])[0].get("total_count"),
        "questions_page_count": len(questions_resp.get("results") or []),
        "reviews_next_token": reviews_resp.get("next_page_token"),
        "pipeline_usd": round(total_usd, 6),
    }


if __name__ == "__main__":
    summary = inspect_sku("243251091")
    print(summary)
```

For multi-marketplace VoC and product pipelines covering `176` platforms (`29` e-commerce sources including `wildberries`, `coupang`, `amazon`, `shopee`, `tokopedia`, and `weidian`), browse the [E-commerce API Category Hub](https://everyinfra.com/en/market/ecommerce?ref=c1-wb171-v31-b1), check bearer auth instructions in [`everyinfra.com/auth.md`](https://everyinfra.com/auth.md), inspect [API Docs](https://everyinfra.com/en/docs?ref=c1-wb171-v31-b1), or view transparent per-1K USD rates on [Pricing](https://everyinfra.com/en/pricing?ref=c1-wb171-v31-b1).
