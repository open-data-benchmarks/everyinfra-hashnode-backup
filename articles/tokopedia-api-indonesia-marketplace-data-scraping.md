---
title: "Tokopedia API Alternatives for Indonesia Marketplace Data: 9 Sync REST Endpoints & Partner API Boundaries"
slug: tokopedia-api-indonesia-marketplace-data-scraping
canonical_url: https://everyinfra.com/en/blog/tokopedia-api-indonesia-marketplace-data-scraping
hashnode_url: https://everyinfra.hashnode.dev/tokopedia-api-indonesia-marketplace-data-scraping
synced_at: 2026-12-23T03:10:52+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Tokopedia API Alternatives for Indonesia Marketplace Data: 9 Sync REST Endpoints & Partner API Boundaries](https://everyinfra.com/en/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **中文完整版:** [everyinfra.com/blog/tokopedia-api-indonesia-marketplace-data-scraping](https://everyinfra.com/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/tokopedia-api-indonesia-marketplace-data-scraping](https://everyinfra.com/es/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/tokopedia-api-indonesia-marketplace-data-scraping](https://everyinfra.com/ja/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
> - **Free Zero-Login Utility:** [cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html?ref=c1-hashnode-a-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-a-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)

```text
import json, os, urllib.request

def call_tk(action, params):
    req = urllib.request.Request(
        "https://api.everyinfra.com/api/v1/social",
        data=json.dumps({"platform": "tokopedia", "action": action, "params": params}).encode(),
        headers={"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())

items = call_tk("search", {"keyword": "kopi arabika", "sort": "best_seller"})["results"]
top = items[0]
hist = call_tk("product_rating_summary", {"product_id": top["id"]})["results"]["rating_distribution"]
print(top["id"], top["currency"], top["price"], top.get("original_price"), [(r["rate"], r["review_count"]) for r in hist])
```

Engineering teams building Indonesia e-commerce price monitors, brand MAP compliance trackers, or category assortment models usually start by evaluating the [`Tokopedia API`](https://partner.tokopedia.com/doc/en/home) portal, only to discover that the Tokopedia and TikTok Shop Partner Center Seller API is restricted to first-party merchant integration rather than cross-market product intelligence. When direct merchant app-scoped token auth cannot return competitor catalogs, **EveryInfra** exposes `9` synchronous endpoints on [`/en/tokopedia-api`](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) under one `POST /api/v1/social` contract—contrasting both [Apify Store](https://docs.apify.com/actors/store) scrapers (`$1.00 / 1K` products, `$1.05–$1.50 / 1K` reviews) and steady local demand measured via [DataForSEO](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) on `2026-12-22` (`tokopedia api` at `320` monthly searches / `$4.20 CPC` and `tokopedia scraper` at `40/mo` in Indonesia, plus `10/mo` each in the US).

Following EveryInfra's `2026-11-30` pagination billing alignment and `2026-12-12` multi-market endpoint expansion, live production verification on `2026-12-22 13:41 SGT` against [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) confirmed `145` active platforms, `1,274` data capabilities, and `17` search tools accessible via a single Bearer key. In that same OVH gateway run, [`tokopedia/search`](https://everyinfra.com/en/tokopedia-api/search?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) returned `20` Indonesian rupiah (`IDR`) listings in `1,302.3 ms` for `$0.008792` (**`$0.440 / 1K` items**), [`tokopedia/reviews`](https://everyinfra.com/en/tokopedia-api/reviews?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) returned `20` buyer reviews in `1,281.6 ms` for `$0.005194` (**`$0.260 / 1K` reviews**), [`tokopedia/product_rating_summary`](https://everyinfra.com/en/tokopedia-api/product_rating_summary?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) returned a full 5-star histogram in `975.8 ms` for `$0.002694`, and [`tokopedia/product_detail`](https://everyinfra.com/en/tokopedia-api/product_detail?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) sits in the live catalog at `$0.000639` per SKU lookup. Developers can inspect credential setup in [`/docs#quickstart`](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4#quickstart), review `$10` non-expiring balance rules and single top-up bonus tiers (`$100 -> +$10` up to `$5,000 -> +$1,500`; list-price billing) on [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4), or pair Indonesia tracking with Turkey coverage on [`/trendyol-api`](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) and our [Alibaba.com, Shopee, and eBay cross-border pricing guide (`2026-12-21`)](https://everyinfra.com/en/blog/alibaba-com-shopee-ebay-cross-border-pricing-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4).

![Horizontal bar chart comparing Dec 22, 2026 verified Tokopedia extraction rates per 1,000 rows or calls: Apify Reviews Scraper at $1.50 per 1K reviews, Apify Products Scraper at $1.00 per 1K items, EveryInfra tokopedia/product_detail at $0.639 per 1K calls, EveryInfra tokopedia/search at $0.440 per 1K items (20 per page at $0.008792), and EveryInfra tokopedia/reviews at $0.260 per 1K reviews (20 per page at $0.005194).](https://everyinfra.com/articles/tokopedia-api-indonesia-marketplace-data-scraping/fig-01-tokopedia-api-pricing-per-1k.light.svg)

*Dec 22, 2026 verified Tokopedia extraction pricing per 1,000 rows or calls across public Apify Store listings and EveryInfra OVH live receipts.*

## Live OVH Gateway Receipts vs Tokopedia Partner Center Seller API and Apify Store Pricing

Production budgeting for Indonesian marketplace extraction hinges on comparing three distinct access paths side by side: first-party merchant app-scoped token auth through Tokopedia Partner Center, third-party Store scrapers billed via Apify compute and pay-per-event fees, and stateless synchronous REST calls routed through EveryInfra's [Tokopedia API](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4). Every architecture carries explicit scope boundaries around authentication, pagination yield, and hidden overhead, so teams should always check each vendor's official pricing page before locking recurring workloads.

![Screenshot of four live OVH production receipts captured Dec 22, 2026 at 13:41 SGT for EveryInfra Tokopedia endpoints: tokopedia/search returning HTTP 200 in 1,302.3 ms with 20 IDR items at $0.008792 (req_e4637bfc4003497c), tokopedia/product_rating_summary returning HTTP 200 in 975.8 ms with 5-star counts at $0.002694 (req_b9a50ac8014d466f), tokopedia/reviews and tokopedia/shop_info returning HTTP 200 at $0.005194 and $0.001431, and an empty keyword guard returning HTTP 422 in 133.3 ms at $0.00 (req_ea292d6d95fb4973).](https://everyinfra.com/articles/tokopedia-api-indonesia-marketplace-data-scraping/img-01-tokopedia-9-endpoints-receipts.webp)

*Dec 22, 2026 13:41 SGT OVH production gateway receipts verifying IDR pricing, 5-star rating distributions, review pages, and pre-billing HTTP 422 validation.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)

To measure real-world latency and exact USD deduction rather than relying on documentation estimates, we executed five live `HTTP 200` Tokopedia endpoints plus one `HTTP 422` validation guard against `POST /api/v1/social` on `2026-12-22 13:41 SGT`. Seeding [`tokopedia/search`](https://everyinfra.com/en/tokopedia-api/search?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) with `{"keyword": "kopi arabika", "sort": "best_seller"}` returned `20` active IDR listings in `1,302.3 ms` (`req_e4637bfc4003497c`, `$0.008792`), led by SKU `12429765122` at `IDR 49,900` against an original crossed-out price of `IDR 130,000` sold by `secondstepcoffee` in Bekasi with a `5.0` score and `"500+ terjual"` sales band. Chaining that exact product ID and shop domain into [`tokopedia/product_rating_summary`](https://everyinfra.com/en/tokopedia-api/product_rating_summary?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`req_b9a50ac8014d466f`, `975.8 ms`, `$0.002694`), [`tokopedia/reviews`](https://everyinfra.com/en/tokopedia-api/reviews?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`req_e8e21ed998b0459e`, `1,281.6 ms`, `20` reviews, `$0.005194`), and [`tokopedia/shop_info`](https://everyinfra.com/en/tokopedia-api/shop_info?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`req_5d1aaf7b930b4a4e`, `590.0 ms`, `$0.001431`) produced complete rating histograms (`rate_5: 99`, `rate_4: 1` out of `100` ratings), aspect scores, anonymous buyer text with variant labels, and store transaction history (`122,775` units sold, `21,355` successful transactions). Sending an empty `{}` payload to `tokopedia/search` (`req_ea292d6d95fb4973`) triggered an instant `HTTP 422` `missing_param` guard in `133.3 ms` with `$0.00` billed.

| Access Route (`2026-12-22` Verified) | Authentication & Onboarding | Effective Search / Product Rate | Effective Reviews / Store Rate | Scope & Technical Trade-Offs |
| --- | --- | --- | --- | --- |
| **Tokopedia Partner Center Seller API** ([Official Docs](https://partner.tokopedia.com/doc/en/home)) | App review, `client_id` / `client_secret`, app-scoped token auth seller consent | No per-call fee for authorized merchants | Scoped to merchant's own orders, products, webhooks | Cannot search public competitors, browse marketplace categories, or read cross-shop histograms |
| **Apify Store (marketplace scraper module)** ([Actor Listing](https://apify.com/pricing/api/python)) | Apify API token; async Actor run + dataset fetch | `$1.00 / 1K` products scraped | Search listing scope only | Requires polling [Apify API v2 (`v2-2026-12-18`)](https://docs.apify.com/api/v2) runs and datasets; monthly plan tiers on [Apify pricing](https://apify.com/pricing) expire unused usage units |
| **Apify Store (marketplace scraper module)** ([Actor Listing](https://apify.com/pricing)) | Apify API token + optional run cost caps | `$0.99 / 1K` rows; `+$6.99 / 1K` detail (`$7.98 / 1K` combined) | `$1.00 / 1K` reviews (10/SKU cap); `$2.00 / 1K` shops | Plus `$0.00005` Actor start; reviews capped at first `10` shown; watch mode webhooks included |
| **Apify Store (marketplace scraper module)** ([Actor Listing](https://apify.com/pricing)) | Apify API token; Pay-per-event model | `$1.50 / 1K` free plan (`$1.05 / 1K` higher Store tiers) | `$1.50 / 1K` reviews (`$1.05` higher tiers); `$2.00 / 1K` shops | Free plan `$5/mo` non-rollover allowance (~3,000 rows); higher discounts require `$19–$999/mo` plans |
| **EveryInfra Tokopedia REST API** ([Platform Catalog](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)) | Single Bearer key (`$10` non-expiring minimum) | **`$0.440 / 1K` items** (`$0.008792` / 20-item page); `$0.000639` detail | **`$0.260 / 1K` reviews** (`$0.005194` / 20-row page); `$0.001431` shop | Synchronous JSON in `0.59–1.30 s`; `100`-page (`2,000`-row) cursor cap per query; single top-up bonuses (`$100 -> +$10` to `$5,000 -> +$1,500`, list-price calls) |

For third-party Store offerings, note that [community Tokopedia scrapers on Apify](https://apify.com/pricing/api/python) can start as low as `$0.50 / 1K` products depending on maintenance status and usage configuration, whereas [Apify Store pay-per-event Actors](https://docs.apify.com/actors/monetize/pay-per-event) generally embed compute and proxy costs inside `$0.99–$1.50 / 1K` primary event rates while separating add-on events such as full product page fetches (`+$6.99 / 1K`) or shop records (`$2.00 / 1K`). On EveryInfra, every endpoint price is flat and transparent in USD—check [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) for single top-up bonus tiers and consult each provider's official pricing page for current published rates and terms.

## Official Tokopedia Partner Center Scope Boundaries vs Public Market Intelligence

Confusion between Tokopedia's merchant integration API and public marketplace data scraping wastes weeks of engineering cycles before the first production script runs. As documented across [TikTok Shop Partner Center (`partner.tokopedia.com/doc/en/home`)](https://partner.tokopedia.com/doc/en/home), the [Seller API Overview](https://partner.tokopedia.com/docv2/page/seller-api-overview), and the [Tokopedia & Shop ISV Developer Onboarding guide](https://partner.tiktokshop.com/docv2/page/tokopedia-shop-isv-seller-developer-onboarding), the official platform API is built for ERP vendors, omnichannel inventory tools, and authorized merchants syncing their own storefronts. Calling official endpoints requires registering an ISV or seller application, clearing partner review, passing app-scoped token auth shop authorization, and managing app keys alongside shop identifiers—patterns visibly reflected in open-source Seller API wrappers such as [`hexatester/tokopedia`](https://github.com/hexatester/tokopedia) (covering Product, Order, Logistic, Shop, Category, and Webhooks APIs) and [`Py-Tokopedia-API`](https://github.com/kelvinvalencio/Py-Tokopedia-API) (requiring `client_id`, `client_secret`, `fs_id`, and `shop_id`).

Because authorization scopes are bound strictly to shops that explicitly grant app-scoped token auth consent, the Tokopedia Partner Center Seller API intentionally omits unauthenticated marketplace discovery. You cannot query arbitrary keywords across thousands of Indonesian sellers to rank best-selling SKUs, monitor unauthorized distributors undercutting MSRP in Jakarta or Bekasi, pull cross-merchant `rating_distribution` breakdowns, or extract competitor showcase assortments. Even when an internal seller already holds Partner Center credentials for their own store's fulfillment webhooks, any competitor price indexing or market sizing pipeline must obtain public storefront data through a different layer.

Building a homegrown scraper directly against `tokopedia.com` introduces three immediate infrastructure barriers that raise effective engineering TCO well above metered REST endpoints:

- **TLS and HTTP/2 fingerprint enforcement**: Tokopedia storefronts sit behind enterprise bot mitigation that evaluates TLS cipher suites, HTTP/2 frame ordering, and browser telemetry before serving search JSON or HTML, causing standard Python `urllib.request` or headless browser probes from cloud datacenter IPs to fail or stall under verification challenges.
- **Banded storefront sales labels and missing discounts**: Search result cards expose Indonesian volume ranges such as `"500+ terjual"` (`500+` sold), `"10 rb+ terjual"` (`10,000+` sold), or `"1 jt+ terjual"` (`1,000,000+` sold), while omitting `original_price` and `discount_percent` entirely on non-discounted SKUs; naive scrapers frequently break on missing keys or misread `rb` (ribu = thousand) and `jt` (juta = million) multipliers.
- **Expiring signed CDN media links**: As independently noted in public [Tokopedia scraper output schemas](https://apify.com/pricing), Tokopedia product and review `image_url` assets on `tokopedia-static.net` carry cryptographic signature parameters (`x-expires`, `x-signature`) that expire after several weeks, requiring pipelines that archive visual assets to download binaries immediately after extraction rather than storing raw URLs long-term.

## Complete 9-Endpoint Parameter Guide, Response Schemas, and Cursor Pagination

EveryInfra consolidates all nine public Tokopedia extraction capabilities behind one JSON `POST /api/v1/social` contract (full schema published in [`openapi.json`](https://api.everyinfra.com/openapi.json) and the live [`tokopedia` platform catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=tokopedia)). Every endpoint operates in synchronous `sync` mode by default—completing within `590 ms` to `1,303 ms` in our `2026-12-22 13:41 SGT` OVH verification run—and supports switching to `"mode": "async"` to receive an immediate `job_id` polled via `GET /api/v1/jobs/{job_id}` (`HTTP 202` semantics per [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)) for large fan-out pipelines.

| Action (`platform="tokopedia"`) | Catalog Price / Call | Effective Rate / `1K` | Required Params | Optional Params | Key Output Fields & Pagination Rules |
| --- | --- | --- | --- | --- | --- |
| [`tokopedia/search`](https://everyinfra.com/en/tokopedia-api/search?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.008792` | **`$0.440 / 1K` items** (`20`/page) | `keyword` (≤100 chars) | `min_price`, `max_price`, `sort`, `page_token` | `id`, `url`, `title`, `price` (IDR), `original_price`, `discount_percent`, `shop_id`, `shop_domain`, `shop_tier`, `location`, `rating_score`, `sales_count_label`, `badges`, `total_count`; `limit_ignored: true`; cursor ≤100 pages (`24h` TTL) |
| [`tokopedia/product_detail`](https://everyinfra.com/en/tokopedia-api/product_detail?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.000639` | **`$0.639 / 1K` calls** | `url` (`tokopedia.com/{shop}/{slug}`) | — | Full `text`, `image_urls`, `category_ids`, `category_names`, exact `sales_count`, `stock_count`, `condition_label`, `weight_kg`, `listed_at`, `variant_labels`, `specs`, `min_order`, `max_order`, `is_official`, `is_power_merchant`, `is_cod`, `is_preorder` |
| [`tokopedia/reviews`](https://everyinfra.com/en/tokopedia-api/reviews?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.005194` | **`$0.260 / 1K` reviews** (`20`/page) | `product_id` | `sort`, `page_token` | `id`, `text`, `rating_score`, `posted_at`, `posted_at_label`, `author_name` (masked), `is_anonymous`, `like_count`, `image_urls`, `variant_label`, `seller_reply`, `seller_replied_at`, `total_reviews` (`10000` = `10K+`); cursor ≤100 pages |
| [`tokopedia/product_rating_summary`](https://everyinfra.com/en/tokopedia-api/product_rating_summary?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.002694` | `$2.694 / 1K` calls | `product_id` | — | `rating_score`, `total_rating_count`, `image_review_count`, `text_and_image_count`, `rating_distribution` (`5` to `1` star counts & `%`), `topics[]` (`Kualitas Barang`, `Kemasan Barang`, `Pengiriman`, `Pelayanan Penjual`), `parent_product_id` |
| [`tokopedia/shop_info`](https://everyinfra.com/en/tokopedia-api/shop_info?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.001431` | `$1.431 / 1K` calls | `shop` (domain, URL, or numeric ID) | — | `shop_id`, `shop_name`, `shop_domain`, `description`, `tagline`, `logo_url`, `banner_url`, `location`, `product_count`, `follower_count`, `is_official`, `is_gold`, `sales_count`, `total_tx_success`, `showcase_count`, `joined_at`, `status_code` |
| [`tokopedia/shop_products`](https://everyinfra.com/en/tokopedia-api/shop_products?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.008792` | **`$0.440 / 1K` items** (`20`/page) | `shop` (domain, URL, or numeric ID) | `keyword`, `showcase_id`, `sort`, `page_token` | Store-scoped SKU list matching `search` fields (`id`, `url`, `price`, `original_price`, `sales_count_label`, `rating_score`, `total_count`); `limit_ignored: true`; cursor ≤100 pages (`24h` TTL) |
| [`tokopedia/shop_rating_summary`](https://everyinfra.com/en/tokopedia-api/shop_rating_summary?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.001431` | `$1.431 / 1K` calls | `shop` (domain, URL, or numeric ID) | — | Store-wide `rating_score`, `total_rating_count`, `text_and_image_count`, `rating_distribution` (`5` to `1` star counts & percentages; omits `rating_score` when `total_rating_count == 0`) |
| [`tokopedia/shop_showcases`](https://everyinfra.com/en/tokopedia-api/shop_showcases?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.003000` | `$3.000 / 1K` calls | `shop` (domain, URL, or numeric ID) | `limit` (≥1) | All storefront etalase shelves in one call: `id` (pass to `shop_products.showcase_id`), `name`, `alias`, `url`, `use_ace`, `rank`, plus `product_count` on discount and sold shelves |
| [`tokopedia/categories`](https://everyinfra.com/en/tokopedia-api/categories?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | `$0.003000` | `$3.000 / 1K` calls | — (none required) | `keyword`, `parent_id`, `limit` | Complete top-level taxonomy with nested `children[]` (`id`, `name`, `url`) in one call; `parent_id` isolates level-2 children; `keyword` filters case-insensitively (`≤100` chars) |

### Category Discovery and Price-Bounded Keyword Search

Starting a market scan with [`tokopedia/categories`](https://everyinfra.com/en/tokopedia-api/categories?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.003 / call`; verified `1,054.1 ms` on `req_e0227c7ce6d74108`) establishes official Indonesian taxonomy IDs and URL slugs in a single request without pagination. Passing `parent_id` restricts output to second-level subcategories under a specific root node (such as `"65"`), while passing `keyword` filters category names case-insensitively. Note that `limit` on `categories` and `shop_showcases` truncates the returned slice locally and does not change the `$0.003` per-call charge.

For keyword-level SKU discovery, [`tokopedia/search`](https://everyinfra.com/en/tokopedia-api/search?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.008792 / call`; verified `1,302.3 ms` on `req_e4637bfc4003497c`) returns a fixed `20` items per page (`limit_ignored: true`) alongside `total_count` (`28,003` hits for `"kopi arabika"`). Valid `sort` options are `default`, `best_seller`, `price_asc`, `price_desc`, `most_reviewed`, and `newest`. When querying broad terms whose `total_count` exceeds the `100`-page cursor depth (`2,000` items), combine `min_price` and `max_price` (in IDR, `>= 0`) to partition price brackets—for example, `0–50000`, `50001–150000`, and `150001–500000` IDR—while avoiding placeholder `IDR 1` listings by setting `min_price` above realistic unit minimums.

### Single-SKU Enrichment and 5-Star Histogram Extraction

Search rows already carry current `price`, crossed-out `original_price`, `rating_score`, `shop_id`, `shop_domain`, and `sales_count_label`, making [`tokopedia/search`](https://everyinfra.com/en/tokopedia-api/search?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) sufficient for wide price sweeps at **`$0.440 / 1K` items**. Whenever a workflow requires exact `stock_count`, exact integer `sales_count`, `weight_kg`, `min_order`/`max_order`, `listed_at` UTC timestamps, `variant_labels`, full `specs`, or merchant badges (`is_official`, `is_power_merchant`, `is_cod`, `is_preorder`), pass the row's `url` into [`tokopedia/product_detail`](https://everyinfra.com/en/tokopedia-api/product_detail?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) at `$0.000639` per call (`$0.639 / 1K` calls).

Separately, evaluating buyer trust without paginating thousands of individual comments is dramatically cheaper via [`tokopedia/product_rating_summary`](https://everyinfra.com/en/tokopedia-api/product_rating_summary?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.002694`, verified `975.8 ms` on `req_b9a50ac8014d466f`). One request returns the full 5-to-1 star distribution (`rate`, `review_count`, `percentage`, `formatted_count`), media counts (`image_review_count`, `text_and_image_count`), and Indonesian buyer aspect sentiment (`topics[]` covering product quality, seller service, packaging, and shipping). Only products flagged for anomaly inspection need deeper comment pagination via [`tokopedia/reviews`](https://everyinfra.com/en/tokopedia-api/reviews?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.005194 / page` of `20` = **`$0.260 / 1K` reviews**, verified `1,281.6 ms` on `req_e8e21ed998b0459e`), which supports `sort` values `helpful`, `newest`, `rating_desc`, and `rating_asc` and exposes buyer `variant_label`, masked `author_name`, and `seller_reply`.

### Storefront Profiling, Showcase Filtering, and Cursor State

Store-level competitive intelligence chains `shop_domain` (such as `secondstepcoffee`) or numeric `shop_id` (`12892522`) across four dedicated endpoints. [`tokopedia/shop_info`](https://everyinfra.com/en/tokopedia-api/shop_info?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.001431`, verified `590.0 ms` on `req_5d1aaf7b930b4a4e`) confirms store age (`joined_at`, `open_since_label`), status (`status_code: "1"`), follower count (`7,001`), catalog size (`214` products), and cumulative order volume (`122,775` items sold across `21,355` successful transactions). Pairing that with [`tokopedia/shop_rating_summary`](https://everyinfra.com/en/tokopedia-api/shop_rating_summary?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.001431`) retrieves the seller's macro 5-star breakdown in a single call. To audit specific promotional shelves or discounted SKUs inside a competitor store, fetch shelf IDs with [`tokopedia/shop_showcases`](https://everyinfra.com/en/tokopedia-api/shop_showcases?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`$0.003`) and pass any numeric `id` into [`tokopedia/shop_products`](https://everyinfra.com/en/tokopedia-api/shop_products?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`showcase_id`, `$0.008792 / 20` items). Across `search`, `reviews`, and `shop_products`, pass `next_page_token` verbatim into `page_token` with identical filter/sort arguments within the `24`-hour token TTL, stopping as soon as `next_page_token` is absent.

## Production Python Collector, HTTP 422 Pre-Billing Validation, and Cost Modeling

Reliable marketplace collectors separate schema validation errors from transient network faults, normalize Tokopedia's Indonesian `terjual` sales bands and missing discount fields safely, and track exact per-call USD deductions from `billing.charged_usd`. The production script below uses Python's standard [`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`json`](https://docs.python.org/3/library/json.html), [`csv`](https://docs.python.org/3/library/csv.html), and [`time`](https://docs.python.org/3/library/time.html) modules (or swap in [`httpx`](https://pypi.org/project/httpx/) for async concurrency), adheres to [`Authorization` Bearer header practices](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization), handles [`HTTP 422` Unprocessable Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422) responses aligned with [IETF RFC 9457](https://www.ietf.org/rfc/rfc9457.html), and avoids re-sending invalid parameters where `retryable` is `false`.

```text
import csv, json, os, re, time, urllib.error, urllib.request

GATEWAY = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]

def post_social(action: str, params: dict, mode: str = "sync") -> dict:
    payload = {"platform": "tokopedia", "action": action, "params": params}
    if mode == "async":
        payload["mode"] = "async"
    req = urllib.request.Request(
        GATEWAY,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err = json.loads(exc.read().decode("utf-8", "replace")).get("error", {})
        if exc.code == 422 or not err.get("retryable", False):
            raise ValueError(f"Non-retryable {exc.code} [{err.get('code')}]: {err.get('message')}") from exc
        raise

def parse_sales_floor(label: str | None) -> int:
    if not label:
        return 0
    s = label.lower().replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)\s*(jt|rb)?", s)
    if not m:
        return 0
    val = float(m.group(1))
    mult = 1_000_000 if m.group(2) == "jt" else 1_000 if m.group(2) == "rb" else 1
    return int(val * mult)

def collect_price_band(keyword: str, min_idr: int, max_idr: int, max_pages: int = 5) -> tuple[list[dict], float]:
    rows, total_usd, token = [], 0.0, None
    for page in range(max_pages):
        params = {"keyword": keyword, "min_price": min_idr, "max_price": max_idr, "sort": "best_seller"}
        if token:
            params["page_token"] = token
        body = post_social("search", params)
        total_usd += float((body.get("billing") or {}).get("charged_usd") or 0.0)
        for item in body.get("results") or []:
            rows.append({
                "id": item["id"],
                "title": item["title"],
                "price_idr": item["price"],
                "original_idr": item.get("original_price") or item["price"],
                "discount_pct": item.get("discount_percent") or 0,
                "sales_floor": parse_sales_floor(item.get("sales_count_label")),
                "rating": item.get("rating_score"),
                "shop_domain": item.get("shop_domain"),
                "location": item.get("location"),
                "url": item["url"],
            })
        token = body.get("next_page_token")
        if not token or page + 1 >= 100:
            break
        time.sleep(0.2)
    return rows, round(total_usd, 6)

if __name__ == "__main__":
    items, spend = collect_price_band("kopi arabika", min_idr=25000, max_idr=150000, max_pages=2)
    with open("tokopedia_kopi.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(items[0].keys()))
        writer.writeheader()
        writer.writerows(items)
    print(f"Saved {len(items)} rows; exact OVH spend=${spend:.6f}")
```

For large batch sweeps spanning hundreds of keywords or shop storefronts, submitting `"mode": "async"` returns an asynchronous handle immediately without holding open long-running HTTP connections:

```bash
curl -sS -X POST "https://api.everyinfra.com/api/v1/social" \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"tokopedia","action":"shop_products","mode":"async","params":{"shop":"secondstepcoffee","sort":"best_seller"}}'
```

When comparing monthly total cost of ownership across realistic Indonesian market intelligence workloads—from lightweight weekly category watches up to 1M-record review and pricing ingestion—the unit gap between `$0.440 / 1K` items (or `$0.260 / 1K` reviews) and `$1.00–$1.50 / 1K` Store scrapers compounds quickly. EveryInfra bills calls at flat catalog list price on top of a `$10` non-expiring minimum top-up and grants non-expiring bonus credit on single top-ups (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`), whereas Apify subscription tiers (`$19/mo` Starter, `$199/mo` Scale, `$999/mo` Business) do not roll over unused monthly allowance.

| Monthly Extraction Volume | Workload Composition | EveryInfra List Spend (Single Top-Up Bonus Eligible) | Apify Store (`scrape_api` / `lergassy` Free-Plan Rate) | Apify Store (`first-penguin` Search + Detail / Higher Tiers) |
| --- | --- | --- | --- | --- |
| **`10K` items + `10K` reviews** (weekly category monitor) | `500` search pages + `500` review pages | `$4.40` + `$2.60` = **`$7.00`** (under `$10` min top-up) | `$10.00` + `$15.00` = **`$25.00`** (`$5` Free tier exceeded) | `$9.90` + `$10.00` = **`$19.90`** (search + 10-review cap/SKU) |
| **`100K` items + `100K` reviews** (multi-category tracker) | `5,000` search pages + `5,000` review pages | `$44.00` + `$26.00` = **`$70.00`** | `$100.00` + `$150.00` = **`$250.00`** (`$205.00` at `$1.05` tier + plan fee) | `$99.00` + `$100.00` = **`$199.00`** (or **`$798.00`** adding `100K` detail pages) |
| **`500K` items + `500K` reviews** (regional price index) | `25,000` search pages + `25,000` review pages | **`$350.00`** (list spend; `$500` single top-up includes `+$75` non-expiring bonus) | `$500.00` + `$750.00` = **`$1,250.00`** (`$1,025.00` at `$1.05` tier) | `$495.00` + `$500.00` = **`$995.00`** (reviews capped at 10/SKU) |
| **`1M` search items + `100K` SKU details** (deep catalog audit) | `50,000` search pages + `100,000` detail calls | `$439.60` + `$63.90` = **`$503.50`** (list spend; covered by one `$500` single top-up with `+$75` bonus) | `$1,000.00` (search only; no standalone detail field parity) | `$990.00` + `$699.00` = **`$1,689.00`** (excl. `$0.00005`/run starts) |

Always verify current top-up bonus tiers and platform allowances directly on each vendor's official pricing page before committing production budgets, and keep [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) and [`/terms`](https://everyinfra.com/en/terms?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) bookmarked for EveryInfra's live top-up rules.

## R1–R10 Architectural Decisions and Implementation Boundaries

1. **R1 — Separate Partner Center app-scoped token auth from competitive market monitoring**: Keep official [Tokopedia Partner Center Seller API](https://partner.tokopedia.com/doc/en/home) credentials strictly for first-party catalog sync, order fulfillment, and authorized merchant webhooks; route public Indonesian price indexing and multi-store sentiment analysis through stateless REST endpoints on [`/tokopedia-api`](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4).
1. **R2 — Partition search queries past the `100`-page (`2,000`-item) cursor ceiling**: Because `search` and `shop_products` stop at `100` pages per query, partition high-density keywords (`total_count > 2,000`, such as `kopi arabika` with `28,003` hits) using `min_price` / `max_price` IDR ranges and secondary `sort` orders (`best_seller`, `newest`, `most_reviewed`) before deduplicating on `id`.
1. **R3 — Filter on search rows (`$0.440 / 1K` items) before calling `product_detail` (`$0.639 / 1K` calls)**: Do not blindly hit `product_detail` for all `20` items on every search page; inspect `price`, `original_price`, `rating_score`, `shop_tier`, and `sales_count_label` on `search` first, then enrich only high-priority SKUs for exact `stock_count`, `weight_kg`, `variant_labels`, and `specs`.
1. **R4 — Use `product_rating_summary` (`$0.002694`) as a pre-filter before `reviews` pagination (`$0.260 / 1K` reviews)**: Pulling one `product_rating_summary` call reveals full 5-to-1 star distribution and `topics[]` aspect scores (`Kualitas Barang`, `Kemasan Barang`, `Pengiriman`) immediately, avoiding unnecessary multi-page `reviews` calls on low-defect SKUs.
1. **R5 — Chain `shop_showcases` (`$0.003`) into `shop_products` (`$0.008792`) for shelf audits**: When tracking a competitor's seasonal campaigns or clearance collections, call `shop_showcases` once to retrieve numeric shelf IDs, then pass `showcase_id` to `shop_products` instead of scanning the entire storefront catalog.
1. **R6 — Respect `limit_ignored: true` vs local `limit` truncation**: Passing `limit` to `search`, `reviews`, or `shop_products` is ignored (`20` rows/page fixed); passing `limit` to `categories` or `shop_showcases` truncates the returned list locally without lowering the `$0.003` per-call charge.
1. **R7 — Persist `next_page_token` checkpoints within the `24`-hour TTL**: Store `next_page_token` together with identical `keyword`, `min_price`, `max_price`, `showcase_id`, and `sort` arguments when resuming interrupted jobs, and clear expired tokens once `24` hours elapse.
1. **R8 — Guard against missing `original_price`, `text`, and Indonesian `rb`/`jt` multipliers**: Treat `original_price` and `discount_percent` as optional (`None` when unpromoted), treat review `text` as optional for star-only ratings, and convert `"rb"` (`×1,000`) and `"jt"` (`×1,000,000`) explicitly in numeric ETL stages.
1. **R9 — Cache expiring signed `image_url` media immediately and reject bad inputs via `HTTP 422`**: Download product or review images from `tokopedia-static.net` during ingest before CDN URL signatures expire, and log non-retryable `HTTP 422` (`missing_param` / `invalid_value`, `$0.00` pre-execution validation) failures instead of retrying malformed requests.
1. **R10 — Unify Southeast Asia and emerging-market e-commerce pipelines**: Keep your [Tokopedia API](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) client modular so the same Bearer token and [MCP-compatible](https://modelcontextprotocol.io/specification/2025-11-25) `POST /api/v1/social` adapter can query [`/trendyol-api`](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) (`TRY`) or cross-reference [Alibaba.com, Shopee, and eBay pricing benchmarks](https://everyinfra.com/en/blog/alibaba-com-shopee-ebay-cross-border-pricing-api?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4); review full setup steps in [`/docs#quickstart`](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4#quickstart) and billing policies on [`/pricing`](https://everyinfra.com/en/pricing?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) and [`/terms`](https://everyinfra.com/en/terms?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4).

Verification note: This Tokopedia API comparison was drafted with AI assistance and verified by engineering against primary vendor documentation, public store pricing pages, and live OVH gateway receipts captured on `2026-12-22 13:41 SGT` (`req_e0227c7ce6d74108`, `req_e4637bfc4003497c`, `req_b9a50ac8014d466f`, `req_e8e21ed998b0459e`, `req_5d1aaf7b930b4a4e`, `req_ea292d6d95fb4973`; `145` platforms / `1,274` capabilities / `17` search tools); refer to each provider's official pricing page for current published rates and terms.

## References

1. EveryInfra, "Tokopedia Catalog & 9-Endpoint Parameter Schema," checked Dec 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=tokopedia
1. EveryInfra, "Trendyol Catalog & Parameter Schema," checked Dec 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=trendyol
1. EveryInfra, "Live Platform Stats JSON (145 Platforms / 1,274 Capabilities / 17 Search Tools)," checked Dec 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification," checked Dec 22, 2026, https://api.everyinfra.com/openapi.json
1. Tokopedia & TikTok Shop Partner Center, "Developer Documentation Home," checked Dec 22, 2026, https://partner.tokopedia.com/doc/en/home
1. Tokopedia & TikTok Shop Partner Center, "Seller API Overview," checked Dec 22, 2026, https://partner.tokopedia.com/docv2/page/seller-api-overview
1. TikTok Shop Partner Center, "Tokopedia & Shop ISV & Seller Developer Onboarding," checked Dec 22, 2026, https://partner.tiktokshop.com/docv2/page/tokopedia-shop-isv-seller-developer-onboarding
1. GitHub `hexatester/tokopedia`, "Python SDK for Tokopedia Seller API," checked Dec 22, 2026, https://github.com/hexatester/tokopedia
1. GitHub `kelvinvalencio/Py-Tokopedia-API`, "Tokopedia OpenAPI Python Example," checked Dec 22, 2026, https://github.com/kelvinvalencio/Py-Tokopedia-API
1. Apify Store (marketplace scraper module), "Tokopedia API & Scraper: Products, Prices, Sellers ($1.00 / 1,000 products)," checked Dec 22, 2026, https://apify.com/pricing/api/python
1. Apify Store (marketplace scraper module), "Tokopedia Scraper: Products, Details, Reviews, Price Alerts," checked Dec 22, 2026, https://apify.com/pricing
1. Apify Store (marketplace scraper module), "Tokopedia Scraper ($1.50/1K free plan, $1.05 higher plans)," checked Dec 22, 2026, https://apify.com/pricing
1. Apify Store (marketplace scraper module), "Tokopedia Scraper: Products, Prices, Sold Counts API in Python," checked Dec 22, 2026, https://apify.com/pricing/api/python
1. Apify, "Pricing Plans (Free $5, Starter $19, Scale $199, Business $999)," checked Dec 22, 2026, https://apify.com/pricing
1. Apify Docs, "Pay-per-event Pricing Model," checked Dec 22, 2026, https://docs.apify.com/actors/monetize/pay-per-event
1. Apify Docs, "Apify Store Pricing Models and Maintenance," checked Dec 22, 2026, https://docs.apify.com/actors/store
1. Apify Docs, "Actor Usage and Resources," checked Dec 22, 2026, https://docs.apify.com/actors/running/usage-and-resources
1. Apify Docs, "Apify API v2 Reference," checked Dec 22, 2026, https://docs.apify.com/api/v2
1. Apify Docs, "Run Actor Endpoint (`POST /v2/actors/.../runs`)," checked Dec 22, 2026, https://docs.apify.com/api/v2/actors-runs-post
1. Apify Docs, "Get Dataset Items Endpoint," checked Dec 22, 2026, https://docs.apify.com/api/v2/dataset-items-get
1. Apify Docs, "API Client for Python Overview," checked Dec 22, 2026, https://docs.apify.com/api/client/python
1. DataForSEO Docs, "Google Ads Search Volume Live API," checked Dec 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. DataForSEO Docs, "List of Google Ads Locations," checked Dec 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/locations/
1. Model Context Protocol, "Specification 2025-11-25," https://modelcontextprotocol.io/specification/2025-11-25
1. IETF, "RFC 9457: Problem Details for HTTP APIs," https://www.ietf.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics," https://www.rfc-editor.org/rfc/rfc9110.html
1. MDN Web Docs, "422 Unprocessable Content," https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422
1. MDN Web Docs, "Authorization Header," https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs," https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`json` — JSON encoder and decoder," https://docs.python.org/3/library/json.html
1. Python 3 Standard Library, "`csv` — CSV file reading and writing," https://docs.python.org/3/library/csv.html
1. Python 3 Standard Library, "`time` — Time access and conversions," https://docs.python.org/3/library/time.html
1. PyPI, "`httpx` — A next generation HTTP client for Python," https://pypi.org/project/httpx/

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [中文版](https://everyinfra.com/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [Español](https://everyinfra.com/es/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [日本語](https://everyinfra.com/ja/blog/tokopedia-api-indonesia-marketplace-data-scraping?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
- [Free Companion Tool: cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html?ref=c1-hashnode-a-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-a-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-a-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-a-b4)
