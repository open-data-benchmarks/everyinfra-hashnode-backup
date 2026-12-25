---
title: "Trendyol API Guide: Seller Partner Limits vs. Pricing & Review REST Endpoints"
slug: trendyol-api-turkey-ecommerce-pricing-reviews-guide
canonical_url: https://everyinfra.com/en/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide
hashnode_url: https://everyinfra.hashnode.dev/trendyol-api-turkey-ecommerce-pricing-reviews-guide
synced_at: 2026-12-23T03:10:44+08:00
---

> **Verified Production Telemetry & Multi-Language Editions (`2026-12-23` · `145` Platforms / `1,274` Capabilities / `17` AI Search Tools · `/market/search-seo`: `94` Search & SEO Capabilities):**
> - **English Original (Canonical):** [Trendyol API Guide: Seller Partner Limits vs. Pricing & Review REST Endpoints](https://everyinfra.com/en/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **中文完整版:** [everyinfra.com/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide](https://everyinfra.com/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **Edición en Español:** [everyinfra.com/es/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide](https://everyinfra.com/es/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **日本語完全版:** [everyinfra.com/ja/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide](https://everyinfra.com/ja/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
> - **Free Zero-Login Utility:** [cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html?ref=c1-hashnode-d-b4) · [Generate PAYG API Key (English Console `/app`)](https://everyinfra.com/app?ref=c1-hashnode-d-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)

1. **Seller Partner Program lock-in**: According to Trendyol's official [Getting Started guide](https://developers.trendyol.com/v3.0/docs/getting-started-1) and [Product V2 endpoint reference](https://developers.trendyol.com/v3.0/docs/product-v2-api-endpoint), seller API access requires Partner Program store credentials (`supplierId`, `API KEY`, `API SECRET KEY`) and mandates Product V2 migration following the October 15, 2026 Product V1 sunset—leaving external competitor BuyBox seller comparisons and public review streams out of scope.
1. **Third-party scraper pricing variance**: Public Apify Store Trendyol scrapers list rates from `$0.80` to `$1.50` per `1,000` search results (with detail-page pay-per-event tiers reaching `$9.99 / 1K` plus optional `RESIDENTIAL` proxy bandwidth), asynchronous Actor job polling, and monthly prepaid subscriptions that expire unused funds at cycle end.
1. **Synchronous REST extraction economics**: Live OVH gateway calls executed on `2026-12-22` at `13:41 SGT` across EveryInfra's [`/trendyol-api`](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) catalog returned `36` Turkish lira (`TRY`) search items for `$0.010111` (`$0.281 / 1K` items), `30` buyer reviews for `$0.008431` (`$0.281 / 1K` reviews), `5` BuyBox seller offers for `$0.000597` (`$0.597 / 1K` calls), and `HTTP 422 missing_param` rejection in `155.6 ms` at `$0.00`.

Engineering teams building Turkish marketplace price trackers, automated BuyBox repricing engines, brand share dashboards, or review-sentiment pipelines quickly run into an access mismatch when evaluating a **`Trendyol API`**. **EveryInfra** bridges that public market-intelligence gap through [`/trendyol-api`](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), exposing `9` synchronous REST actions behind one Bearer key (`POST https://api.everyinfra.com/api/v1/social`) and a `$10` non-expiring minimum top-up. By contrast, Trendyol's official developer portal (`developers.trendyol.com`) is architected for verified Marketplace Partner merchants to upload SKUs, update stock and pricing on their own barcodes, and fulfill shipment packages—not to query rival storefronts, inspect all competing sellers on a shared listing, or paginate verified-buyer Turkish reviews.

Turkish buyer search demand measured via [DataForSEO](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) (`2026-12-10` SERP index and `2026-12-14` keyword index refresh, pulled `2026-12-22`) confirms heavy commercial competition for programmatic integration: `trendyol api` generates **`1,300` monthly searches in Turkey at `$9.89 CPC`**, while `trendyol entegrasyon` drives **`480` monthly searches at `$3.06 CPC`** (`trendyol veri çekme` adds `10/mo` locally, alongside `10/mo` at `KD=47` for `trendyol api` in the United States). Teams expanding beyond Turkey into Southeast Asia or multi-platform sourcing can pair these Turkish endpoints directly with EveryInfra's [`/tokopedia-api`](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) Indonesian marketplace endpoints or benchmark against our [Alibaba.com, Shopee, and eBay cross-border pricing API comparison](https://everyinfra.com/en/blog/alibaba-com-shopee-ebay-cross-border-pricing-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4).

Live telemetry read from [`/api/v1/stats.json`](https://api.everyinfra.com/api/v1/stats.json) on `2026-12-22` at `13:48 SGT` shows EveryInfra running **`145` platforms, `1,274` data capabilities, and `17` search tools** under a unified USD balance structure published on [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) and documented in the [API quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4#quickstart). On the Trendyol platform specifically, all `9` endpoints operate synchronously without job-queue polling: `trendyol/search`, `trendyol/shop_products`, and `trendyol/category_products` cost `$0.010111` per `36`-item page (`$0.281 / 1K` items), `trendyol/reviews` costs `$0.008431` per `30`-review page (`$0.281 / 1K` reviews), `trendyol/product_detail` and `trendyol/product_offers` cost `$0.000597` per call (`$0.597 / 1K` calls), `trendyol/shop_info` costs `$0.004389`, and `trendyol/search_facets` and `trendyol/trending_keywords` cost `$0.003`.

Before choosing between official seller endpoints, Apify Store Actors, or synchronous REST extraction, separate first-party merchant operations from open market intelligence. If your application acts on behalf of an authorized merchant to push new products, adjust inventory counts, answer customer questions, or print shipping labels, Trendyol's Seller Partner Program V2 API remains mandatory. Public REST endpoints and managed scrapers serve external catalog discovery, multi-merchant BuyBox benchmarking, brand facet sizing, and historical review monitoring where seller app-scoped token auth keys do not exist or cannot see competitor offers.

![Production OVH API response screenshot captured on 2026-12-22 13:41 SGT across EveryInfra Trendyol endpoints: trendyol/search HTTP 200 in 1,499.1 ms returning 36 TRY items for $0.010111, trendyol/product_offers HTTP 200 in 789.3 ms returning BuyBox seller 968 at TRY 1,799.0 for $0.000597, trendyol/reviews HTTP 200 in 924.6 ms returning 30 reviews and 200 brand facets, and missing keyword HTTP 422 guard in 155.6 ms for $0.00.](https://everyinfra.com/articles/trendyol-api-turkey-ecommerce-pricing-reviews-guide/img-01-trendyol-9-endpoints-receipts.webp)

*Verified 2026-12-22 13:41 SGT OVH production gateway receipts across EveryInfra's synchronous Trendyol search, BuyBox offers, reviews, facets, and HTTP 422 validation guard.* [EveryInfra Dec 22, 2026 OVH live receipts](https://everyinfra.com/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)

## Official Trendyol Partner API vs. Apify Actors vs. Synchronous REST Endpoints

Inspecting Trendyol's official developer specifications alongside Apify Store Actor manifests reveals two distinct engineering bottlenecks: strict merchant-scoped authorization in the first-party API and fragmented per-Actor pricing plus asynchronous execution on Apify Store. Per Trendyol's [Getting Started documentation](https://developers.trendyol.com/v3.0/docs/getting-started-1) and [Product Integration V1 API Endpoints](https://developers.trendyol.com/v3.0/docs/1product-integration-api-endpoints), every request to `https://apigw.trendyol.com` targets a Partner Program seller's own `supplierId` using HTTP Basic Authentication (`supplierId`, `API KEY`, and `API SECRET KEY` accessible only to the Seller Panel master account) paired with a mandatory `"SellerId - CompanyName"` or `"SellerId - SelfIntegration"` `User-Agent` header. Omitting `User-Agent` returns `HTTP 403`, wrong credentials trigger `HTTP 401 ClientApiAuthenticationException`, and stage environment access requires explicit server IP allowlisting plus Turkish TCKN or VKN corporate identification through Seller Center.

Product schema transitions add further maintenance overhead for official integrations. Both [Product Create V1](https://developers.trendyol.com/v2.0/docs/product-create-createproducts) and [Product Filter V1](https://developers.trendyol.com/v2.0/docs/product-filter-filterproducts) explicitly state that Product V1 services became invalid starting **`2026-10-15`**, requiring merchants to migrate onto the [Product V2 API endpoints](https://developers.trendyol.com/v3.0/docs/product-v2-api-endpoint) (`POST /integration/product/sellers/{sellerId}/v2/products`, `GET .../products/approved`, and `POST .../price-and-inventory`) with mandatory `storeFrontCode` and optional `Accept-Language` (`ro`, `el`, `ar`, `en`) headers. Rate limits detailed in [Service Limitations](https://developers.trendyol.com/v3.0/docs/6-service-limitations) (effective `2026-09-14`) pool quotas across entire service groups (`1,000–2,000 req/min` for Product Integration Read, `200–600 req/min` for Product Integration Write, and `350–2,000 req/min` for Inventory & Price Write depending on seller listing tier) while enforcing a strict **`30 req/min` per-barcode ceiling** on price updates verified asynchronously via [Check Batchrequest Result](https://developers.trendyol.com/v3.0/docs/check-batchrequest-result).

Most critically for market intelligence teams, Trendyol's official [Product Buybox Check service](https://developers.trendyol.com/v3.0/docs/12-product-buybox-check) (`POST .../buybox-information`) accepts at most **`10` of your own seller barcodes per call** (`1,000 req/min`) and returns only `buyboxOrder`, `buyboxPrice`, `secondBuyboxPrice`, `thirdBuyboxPrice`, and a boolean `hasMultipleSeller` flag—omitting rival merchant IDs, shop names, official legal entities, shipping promises, and seller rating scores. Similarly, [Filter Customer Questions](https://developers.trendyol.com/v2.0/reference/getquestionfilter) exposes only pre-sale Q&A submitted to your own store, leaving public search rankings, brand facets, and verified-buyer reviews unavailable via first-party REST.

![Horizontal bar chart comparing Dec 22, 2026 verified Trendyol extraction costs per 1,000 records across third-party Apify Store scrapers ($1.50/1K items for Trendyol Price Monitor Actor and $1.00/1K items for Entry Trendyol Product Scraper Actor) versus EveryInfra synchronous endpoints ($0.597/1K calls for trendyol/product_offers and $0.281/1K rows for trendyol/reviews and trendyol/search).](https://everyinfra.com/articles/trendyol-api-turkey-ecommerce-pricing-reviews-guide/fig-01-trendyol-api-pricing-per-1k.light.svg)

*Dec 22, 2026 verified horizontal bar chart of Trendyol extraction rates per 1,000 records: EveryInfra search and review pagination reaches $0.281/1K rows compared with $0.80-$1.50/1K Store Actor baselines.*

Turning to third-party automation on **Apify**, buyers can choose among several community-maintained Actors in Apify Store, though cost predictability varies substantially by Actor billing model and adoption maturity. Under [Apify's platform pricing](https://apify.com/pricing), plans include `Free` (`$5/mo` prepaid usage, `5` concurrent runs, `$8/GB` residential proxies), `Starter` (`$19/mo` + PAYG, `32` concurrent runs, `$8/GB` residential proxies), `Scale` (`$199/mo` + PAYG, `$7.5/GB`), and `Business` (`$999/mo` + PAYG, `$7/GB`), with unused monthly prepaid usage expiring at each billing cycle end. Per [Apify Store documentation](https://docs.apify.com/actors/store) and the [Pay-per-event pricing guide](https://docs.apify.com/actors/monetize/pay-per-event), some Actors bundle platform compute while others pass compute or residential proxy charges separately.

Examining individual Trendyol listings on `2026-12-22` illustrates that spread: [marketplace scraper module](https://apify.com/pricing/api) advertises `From $0.80/1K` in Store search results (`Pay per usage`, `138` total users, `1` MAU, `0` rating) and recommends `RESIDENTIAL` proxy groups in its [detail-page sibling](https://apify.com/pricing); [marketplace scraper module](https://apify.com/pricing) (updated around `2026-12-20`) charges pay-per-event (`$0.05` Actor start + `$0.00149` per list item = **`$1.49 / 1K`** results, or `$0.00999` per detail page = **`$9.99 / 1K`** full product records, totaling `$1.54` or `$10.04` per `1K` run); [marketplace scraper module](https://apify.com/pricing) (`773` total users, `101` MAU, updated `2026-12-21`) starts at `$0.70 / 1K` on Business and `$0.99 / 1K` on Free (`55`-day issues response); and [marketplace scraper module](https://apify.com/pricing/api/javascript) (updated `2026-12-20`, `1` total user, `0` MAU) lists `$0.41 / 1K` HTTP-only extraction alongside `$0.45–$1.50 / 1K` listings indexed on `2026-12-11` and `2026-12-15` in Store comparisons.

| Provider / Route (`2026-12-22` Verified) | Access & Minimum Spend | Trendyol Scope Covered | Published Rate & Effective `/ 1K` Rows | Execution Mode & Error Handling |
| --- | --- | --- | --- | --- |
| **Trendyol Seller API** ([Docs](https://developers.trendyol.com/v3.0/docs/getting-started-1)) | Seller Panel Basic Auth + `User-Agent`; stage IP & TCKN/VKN | Own store catalog (`V2`), stock/price write, orders, own BuyBox (`10` barcodes max) | Free for verified Marketplace sellers | REST + async `batchRequestId`; `30 req/min` per-barcode price limit |
| **Apify `ecomscrape` Trendyol Search** ([Listing](https://apify.com/pricing/api)) | Apify account (`$5/mo` Free or `$19/mo` Starter+); non-rollover | Public search & category URLs across multi-country storefronts | Snippet `From $0.80/1K`; `Pay per usage` + `RESIDENTIAL` proxy (`$7–$8/GB`) | Async Actor run + dataset fetch; `138` total users / `1` MAU |
| **Apify `123webdata` Trendyol Scraper** ([Listing](https://apify.com/pricing)) | Apify account (`$5/mo` Free covers `~3,322` list or `495` details) | List-level (`14` fields) or full detail-page (`25` fields) JSON/CSV | **`$1.49 / 1K`** list results or **`$9.99 / 1K`** detail records (`+$0.05` start) | Async pay-per-event Actor job; separate list vs detail events |
| **Apify `fatihtahta` Trendyol All-In-One** ([Listing](https://apify.com/pricing)) | Apify account (`Free` to `Business $999/mo`) | Search, categories, merchant stores, product enrichment, reviews, Q&A | `$0.99 / 1K` on Free (`$0.70 / 1K` on Business `101` MAU listing) | Async Actor dataset; `55`-day historical issue response time |
| **EveryInfra `/trendyol-api`** ([Platform Hub](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)) | Instant Bearer token; **`$10` non-expiring min**, `$0/mo` fixed | All `9` read endpoints: search, facets, offers/BuyBox, details, reviews, shop, trending | **`$0.281 / 1K`** (`search` `36`/pg, `reviews` `30`/pg); **`$0.597 / 1K`** (`offers`/`detail`) | Synchronous HTTPS (`789–1,499 ms`); **`HTTP 422` blocked at `$0.00`** |

### Zero-Auth Catalog Check and Live BuyBox Request Verification

EveryInfra's [Trendyol API catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=trendyol) and [OpenAPI 3.1 schema](https://api.everyinfra.com/openapi.json) are publicly readable without authentication so engineers can verify exact parameter requirements and per-call USD prices before issuing a single paid request, while live BuyBox lookups return ranked merchant offers in one synchronous `POST` call:

```bash
# 1. Inspect live USD prices & required params across all 9 Trendyol endpoints (no auth)
curl -fsS "https://api.everyinfra.com/api/v1/social/catalog?platform=trendyol" | head -c 500

# 2. Fetch live BuyBox winner & multi-seller TRY offers for product 469609098 ($0.000597/call)
curl -fsS https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"trendyol","action":"product_offers","params":{"url":"469609098","limit":5}}'

# 3. Verify pre-billing HTTP 422 missing_param guard ($0.00 charged; returns fixable example)
curl -i -sS https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"trendyol","action":"search","params":{}}'
```

## Live OVH Gateway Receipts and Production Python 3 Collector

To verify latency, field completeness, currency consistency, and pre-billing error protection under production network conditions, EveryInfra ran `7` live probes against `POST https://api.everyinfra.com/api/v1/social` from OVH on **`2026-12-22` at `13:41 SGT`**. Every successful probe returned structured JSON over synchronous HTTPS without browser rendering setup or residential proxy rotation on the caller side.

Starting at discovery, [`trendyol/trending_keywords`](https://everyinfra.com/en/trendyol-api/trending_keywords?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`req_b79927bf0a6f42b7`) completed in **`976.3 ms`** for **`$0.003`**, returning `10` ranked Turkish search queries led by `rank: 1`, `keyword: "tül perde"`, `is_highlighted: true`, and `url: "https://www.trendyol.com/sr?q=t%C3%BCl%20perde"`. Passing `"kahve makinesi"` with `sort: "best_seller"` into [`trendyol/search`](https://everyinfra.com/en/trendyol-api/search?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`req_a9562c11e01d49f7`) executed in **`1,499.1 ms`** for **`$0.010111`** and returned **`36` products** (`$0.281 / 1K` items at full page) alongside `next_page_token` and `total_count: 15871`. Row `1` (`id: "469609098"`) returned `"Hatır Közde Türk Kahvesi ve Türk Kahve Makinesi Shiny Black 5 Fincan Kapasiteli Bol Köpüklü"`, `brand_name: "Karaca"` (`brand_id: "852"`), `category_name: "Türk Kahvesi Makinesi"` (`category_id: "3113"`), `price: 1799.0`, `original_price: 1799.0`, `currency: "TRY"`, `shop_id: "968"`, `rating_score: 4.5`, `review_count: 28829`, `is_in_stock: true`, and `is_official_seller: true`.

In parallel, [`trendyol/search_facets`](https://everyinfra.com/en/trendyol-api/search_facets?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`req_af875ba41d0449b6`) queried `keyword: "kahve makinesi"` with `facet_type: "brand"`, returning **`200` brand facet rows** in **`837.1 ms`** for **`$0.003`**—identifying `Philips` (`value_id: "577"`, `product_count: 885`, `is_popular: true`, `raw_type: "WebBrand"`) as rank `1`. Those numeric `value_id` values plug directly into [`trendyol/category_products`](https://everyinfra.com/en/trendyol-api/category_products?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`$0.010111` per `36`-item page) to crawl brand-filtered assortment without keyword drift.

Chaining item `469609098` into [`trendyol/product_offers`](https://everyinfra.com/en/trendyol-api/product_offers?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`req_566a8af644be45ca`, `limit: 5`) returned `5` merchant offers in **`789.3 ms`** for **`$0.000597`**, exposing full competitive spread across `total_sellers: 31` (`min_price: 1799.0` to `max_price: 4999.0` TRY). Offer `1` showed `shop_id: "968"`, `shop_name: "Trendyol"`, `official_name: "DSM GRUP DANIŞMANLIK İLETİŞİM VE SATIŞ TİCARET ANONİM ŞİRKETİ"`, `location: "İstanbul, Türkiye"`, `price: 1799.0`, `is_buybox: true`, `rating_score: 9.3` (out of `10`), `barcode: "8683650126492"`, and `listing_id: "09e4a2e5533886771b3613b018bfbbc3"`. Calling [`trendyol/reviews`](https://everyinfra.com/en/trendyol-api/reviews?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`req_9676663cfb52437f`) on the same product returned **`30` Turkish buyer reviews** in **`924.6 ms`** for **`$0.008431`** (`$0.281 / 1K` reviews), including `average_rating: 4.5`, `total_rating_count: 28802`, `total_comment_count: 14981`, `image_review_count: 4688`, full star counts (`5: 22328`, `4: 2932`, `3: 1180`, `2: 458`, `1: 1904`), and `12` structured `review_tags` (`tümü: 14981`, `fotoğraflı: 4688`, `Hediye: 1428`, `Paketleme: 1189`, `Kalite: 991`, `Teslimat Süresi: 939`, `Fiyat: 832`).

Two additional live observations matter for production parsers. First, [`trendyol/shop_info`](https://everyinfra.com/en/trendyol-api/shop_info?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`req_54fd83ba0b3e4789`, `5,013.5 ms`, `$0.004389`) for `shop: "968"` returns a **single JSON object** in `results` (not a list), reporting `rating_score: 9.7`, `product_count: 27721`, `international_product_count: 100000`, `is_verified: true`, and `storefront_code: "SA"` (`profile_url` on `trendyol.sa`), whereas `search` and `product_offers` report Turkish `TRY` store figures (`shop_url` on `trendyol.com`). Always store `storefront_code` alongside `product_count` and `rating_score` when indexing merchant profiles. Second, sending an empty payload `{}` to `trendyol/search` (`req_c3ed48133e714dd5`) triggered an [IETF RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)-compliant **`HTTP 422 missing_param`** response in **`155.6 ms`** with `fault: "request"`, `retryable: false`, a ready-to-run `example` JSON block, and **`$0.00` charged** (`"Add the required keyword; example is a working request. Nothing was charged."`).

| Capability / Probe (`2026-12-22 13:41 SGT`) | Verified Params / Request ID | Status & Latency | Unit Price & `/ 1K` Effective Cost | Key Fields & Engineering Notes |
| --- | --- | --- | --- | --- |
| [`trendyol/trending_keywords`](https://everyinfra.com/en/trendyol-api/trending_keywords?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `limit: 10` (`req_b79927bf0a6f42b7`) | `HTTP 200` · `976.3 ms` | `$0.003` / call | `10` ranked TR queries (`tül perde`, `is_highlighted`, `url`) |
| [`trendyol/search`](https://everyinfra.com/en/trendyol-api/search?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `keyword: "kahve makinesi"`, `sort: "best_seller"` (`req_a9562c11e01d49f7`) | `HTTP 200` · `1,499.1 ms` | `$0.010111` / pg (**`$0.281 / 1K`**) | `36` items/pg (`TRY`), `next_page_token` (`24h` TTL), `limit` ignored |
| [`trendyol/search_facets`](https://everyinfra.com/en/trendyol-api/search_facets?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `keyword: "kahve makinesi"`, `facet_type: "brand"` (`req_af875ba41d0449b6`) | `HTTP 200` · `837.1 ms` | `$0.003` / call | Up to `200` facets (`value_id`, `product_count`, `WebBrand`), no paging |
| [`trendyol/product_offers`](https://everyinfra.com/en/trendyol-api/product_offers?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `url` for `469609098`, `limit: 5` (`req_566a8af644be45ca`) | `HTTP 200` · `789.3 ms` | `$0.000597` / call (**`$0.597 / 1K`**) | Cheapest-first offers, `is_buybox`, `total_sellers`, `min/max_price` |
| [`trendyol/reviews`](https://everyinfra.com/en/trendyol-api/reviews?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `url` for `469609098` (`req_9676663cfb52437f`) | `HTTP 200` · `924.6 ms` | `$0.008431` / pg (**`$0.281 / 1K`**) | `30` reviews/pg (`5`-pt), `rating_distribution`, `review_tags`, `next_page_token` |
| [`trendyol/shop_info`](https://everyinfra.com/en/trendyol-api/shop_info?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `shop: "968"` (`req_54fd83ba0b3e4789`) | `HTTP 200` · `5,013.5 ms` | `$0.004389` / call | Single `dict` `results` (`10`-pt `rating_score`, `official_name`, `storefront_code`) |
| `trendyol/search` 422 guard | `params: {}` (`req_c3ed48133e714dd5`) | `HTTP 422` · `155.6 ms` | **`$0.00`** (`missing_param`) | Pre-billing validation error (`retryable: false`, `fault: "request"`) |
| [`trendyol/product_detail`](https://everyinfra.com/en/trendyol-api/product_detail?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `url` (link or product ID) | Sync catalog rate | `$0.000597` / call (`$0.597 / 1K`) | `43` fields (`available_quantity`, `barcode`, `attributes`, `promotions`, `other_seller_count`) |
| [`trendyol/shop_products`](https://everyinfra.com/en/trendyol-api/shop_products?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) & [`category_products`](https://everyinfra.com/en/trendyol-api/category_products?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | `shop` or `brand_id`/`category_id` | Sync catalog rate | `$0.010111` / pg (`$0.281 / 1K`) | `36` `TRY` items/pg; `next_page_token` (`24h` TTL); `limit` ignored |

The Python 3 script below uses only standard library modules—[`urllib.request`](https://docs.python.org/3/library/urllib.request.html), [`urllib.error`](https://docs.python.org/3/library/urllib.error.html), [`json`](https://docs.python.org/3/library/json.html), and [`csv`](https://docs.python.org/3/library/csv.html)—and enforces [IETF RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) retry separation (`400/401/402/422` fail fast without retries; `429/503` honor `Retry-After`). It fetches brand facets for `"kahve makinesi"`, paginates `trendyol/search` via `next_page_token`, extracts all competing `TRY` offers and BuyBox flags for top hits via `trendyol/product_offers`, pulls structured `reviews` + `rating_distribution`, safely parses `shop_info` as a dictionary, and exports two CSV files (`trendyol_offers.csv` and `trendyol_reviews.csv`):

```text
#!/usr/bin/env python3
"""Production Python 3 stdlib collector for Trendyol facets, search pagination, BuyBox offers & reviews."""
import csv
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

API_URL = "https://api.everyinfra.com/api/v1/social"
API_KEY = os.environ["EVERYINFRA_API_KEY"]


def call_trendyol(action: str, params: dict, max_retries: int = 3) -> dict:
    """Invoke a sync Trendyol action; abort on 400/401/402/422 and backoff on 429/503."""
    payload = json.dumps({"platform": "trendyol", "action": action, "params": params}).encode("utf-8")
    for attempt in range(max_retries):
        req = urllib.request.Request(
            API_URL,
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "everyinfra-trendyol-collector/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            if exc.code in (400, 401, 402, 422):
                raise RuntimeError(f"Non-retryable HTTP {exc.code} on {action}: {body}") from exc
            if attempt == max_retries - 1:
                raise RuntimeError(f"Retries exhausted HTTP {exc.code} on {action}: {body}") from exc
            retry_after = exc.headers.get("Retry-After")
            delay = float(retry_after) if retry_after and retry_after.isdigit() else 2.0 * (2**attempt)
            time.sleep(delay)
    raise RuntimeError("Unreachable retry state")


def paginate_list(action: str, base_params: dict, max_pages: int = 2) -> list[dict]:
    """Paginate search (36/pg) or reviews (30/pg) while preserving base_params within 24h TTL."""
    rows: list[dict] = []
    params = dict(base_params)
    for _ in range(max_pages):
        res = call_trendyol(action, params)
        batch = res.get("results") or []
        if not isinstance(batch, list):
            break
        rows.extend(batch)
        token = res.get("next_page_token")
        if not token:
            break
        params["page_token"] = token
    return rows


def collect_market_snapshot(keyword: str, max_search_pages: int = 2, offer_skus: int = 5) -> None:
    """Pull brand facets, paginated TRY search, BuyBox offers, reviews, and shop metadata."""
    facet_res = call_trendyol("search_facets", {"keyword": keyword, "facet_type": "brand"})
    brand_facets = [f for f in (facet_res.get("results") or []) if f.get("facet_type") == "brand"]
    top_brand = brand_facets[0] if brand_facets else {}

    products = paginate_list("search", {"keyword": keyword, "sort": "best_seller"}, max_pages=max_search_pages)
    offer_rows: list[dict] = []
    review_rows: list[dict] = []
    seen_shops: dict[str, dict] = {}

    for item in products[:offer_skus]:
        target_ref = item.get("url") or str(item.get("id") or "")
        if not target_ref:
            continue

        offers_res = call_trendyol("product_offers", {"url": target_ref})
        for offer in offers_res.get("results") or []:
            shop_id = str(offer.get("shop_id") or "")
            if shop_id and shop_id not in seen_shops:
                shop_res = call_trendyol("shop_info", {"shop": shop_id})
                shop_obj = shop_res.get("results")
                seen_shops[shop_id] = shop_obj if isinstance(shop_obj, dict) else {}
            shop_meta = seen_shops.get(shop_id, {})
            offer_rows.append({
                "product_id": offer.get("product_id") or item.get("id"),
                "product_title": offer.get("product_title") or item.get("title"),
                "brand_name": item.get("brand_name"),
                "top_facet_brand": top_brand.get("value_name"),
                "shop_id": shop_id,
                "shop_name": offer.get("shop_name"),
                "official_name": offer.get("official_name"),
                "price_try": offer.get("price"),
                "original_price_try": offer.get("original_price"),
                "currency": offer.get("currency", "TRY"),
                "is_buybox": offer.get("is_buybox"),
                "offer_rating_10pt": offer.get("rating_score"),
                "shop_storefront_code": shop_meta.get("storefront_code"),
                "total_sellers": offer.get("total_sellers"),
                "min_price_try": offer.get("min_price"),
                "max_price_try": offer.get("max_price"),
            })

        revs = paginate_list("reviews", {"url": target_ref}, max_pages=1)
        for rev in revs:
            dist = rev.get("rating_distribution") or {}
            review_rows.append({
                "product_id": rev.get("product_id"),
                "review_id": rev.get("id"),
                "rating_5pt": rev.get("rating_score"),
                "average_rating": rev.get("average_rating"),
                "total_rating_count": rev.get("total_rating_count"),
                "share_5star": dist.get("5"),
                "share_1star": dist.get("1"),
                "is_verified_purchase": rev.get("is_verified_purchase"),
                "posted_at": rev.get("posted_at"),
                "text": (rev.get("text") or "").replace("\n", " "),
            })

    out_dir = Path("trendyol_out")
    out_dir.mkdir(exist_ok=True)
    if offer_rows:
        with (out_dir / "trendyol_offers.csv").open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(offer_rows[0].keys()))
            writer.writeheader()
            writer.writerows(offer_rows)
    if review_rows:
        with (out_dir / "trendyol_reviews.csv").open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(review_rows[0].keys()))
            writer.writeheader()
            writer.writerows(review_rows)


if __name__ == "__main__":
    collect_market_snapshot("kahve makinesi", max_search_pages=2, offer_skus=3)
```

Five implementation rules prevent subtle pipeline defects across Trendyol runs:

1. **Preserve original parameters when looping `next_page_token`**: `search`, `shop_products`, `category_products`, and `reviews` ignore any `limit` field (`36` products or `30` reviews per page) and bind `next_page_token` for `24` hours to the exact query parameters sent on page `1`. Changing `sort`, `min_price`, or `max_price` mid-loop invalidates pagination.
1. **Distinguish 5-point product ratings from 10-point seller scores**: `search` and `reviews` return `rating_score` on a `5.0` scale (`4.5` on `469609098`), whereas `product_offers` (`9.3`) and `shop_info` (`9.7`) return merchant `rating_score` on Trendyol's `10.0` scale—keep distinct database columns (`rating_5pt` vs `seller_score_10pt`) so BI averages never mix scales.
1. **Treat `total_count == 100000` as a capped floor**: In `search`, `shop_products`, and `category_products`, Trendyol caps `total_count` at `100000` whenever matches reach or exceed `100,000` items; narrow deep crawls with `search_facets` `value_id` + `category_products` and `min_price`/`max_price` TRY bands.
1. **Accept numeric IDs or canonical URLs uniformly**: `product_detail`, `product_offers`, and `reviews` accept either a full `trendyol.com/...-p-<id>` URL or the bare product ID string (`"469609098"`), while `shop_info` and `shop_products` accept either a numeric `shop_id` (`"968"`) or a `-m-<id>` or `mid=<id>` storefront URL.
1. **Filter null `product_count` rows in price-band facets**: On `search_facets`, brand and category rows reliably return exact `product_count` values (`885` for Philips), while price-band rows omit `product_count` when Trendyol suppresses totals on the storefront.

## Monthly Cost Modeling and Honest Architecture Boundaries

Evaluating unit rates against a realistic monthly Turkish monitoring workload shows how per-page REST pricing scales relative to per-result Actors and monthly subscriptions. Consider a mid-sized brand-protection and BuyBox monitoring pipeline running daily checks across **`30` categories** (`2` pages/day = `1,800` search calls -> **`64,800` product rows**), refreshing **`200` hero SKUs daily** via `product_offers` (`6,000` calls/month), and pulling **`30,000` new buyer reviews** (`1,000` `reviews` calls/month) plus `100` `shop_info` refreshes (`$0.44`):

- **EveryInfra PAYG & Deposit Tiers**: `1,800 × $0.010111` (`$18.20`) + `6,000 × $0.000597` (`$3.58`) + `1,000 × $0.008431` (`$8.43`) + `100 × $0.004389` (`$0.44`) totals **`$30.65 / month`** for `94,800` search/review rows plus `6,000` full BuyBox offer snapshots—with zero monthly seat commitments and non-expiring USD funds. API calls bill at flat catalog list rates (`$0.281/1K` `search`/`reviews` rows, `$0.597/1K` `product_offers` calls), while single top-ups receive non-expiring bonus credit (`$100 -> +$10`, `$500 -> +$75`, `$1,000 -> +$200`, `$3,000 -> +$750`, `$5,000 -> +$1,500`) with zero monthly resets.
- **Apify Store Actor Pricing Benchmarks**: Across `64,800` search rows + `30,000` review rows (`94,800` records) plus `6,000` BuyBox/detail enrichments (`100,800` total records), entry Store tiers listed at `$0.80–$1.00 / 1K` total **`$80.64–$100.80 / month`** before any separate `RESIDENTIAL` proxy traffic (`$7–$8/GB`), while pay-per-event pricing like marketplace scraper module (`$1.49 / 1K` list rows, `$9.99 / 1K` detail pages) runs `$141.25` for the `94.8K` rows plus `$59.94` if detail-enriched (`$201.19+ / month`), alongside `Starter` (`$19/mo`) or `Scale` (`$199/mo`) plan floors whose unused monthly prepaid balance does not roll over. All third-party rates, Store discounts, and usage rules remain subject to each vendor's official pricing pages.

| Monthly Workload Component | Volume / Calls | EveryInfra List PAYG (`$0/mo` base) | EveryInfra Top-Up Bonus Coverage | Apify Entry (`$0.80–$1.00/1K`) | Apify Pay-Per-Event (`123webdata`) |
| --- | --- | --- | --- | --- | --- |
| **Category & Brand Search** (`30` cats × `2` pg/day) | `64,800` items (`1,800` calls) | `$18.20` (`$0.281/1K`) | Billed at list rate; funded by non-expiring wallet | `$51.84–$64.80` (+ proxy) | `$96.55` (`$1.49/1K` + `$0.05` runs) |
| **Daily Hero SKU BuyBox Offers** (`200`/day) | `6,000` offer snapshots | `$3.58` (`$0.597/1K` calls) | No monthly reset or minimum commitment | `$4.80–$6.00` (if list) | `$59.94` (detail mode `$9.99/1K`) |
| **Verified Customer Reviews** (`30K`/mo) | `30,000` rows (`1,000` calls) | `$8.43` (`$0.281/1K`) | Single top-ups `$100` (`+$10`) to `$5K` (`+$1,500`) | `$24.00–$30.00` (+ proxy) | `$44.70` (if `$1.49/1K` events) |
| **Merchant Store Refreshes** (`100`/mo) | `100` `shop_info` calls | `$0.44` (`$0.004389`/call) | Bonus credit also never expires | Bundled / varies by Actor | Bundled in detail events |
| **Estimated Monthly Total** | **`100,800` records** | **`$30.65 / mo`** (no expiry) | **`$100` deposit yields `$110` balance (~3.5 mos)** | **`$80.64–$100.80 / mo`** (+ plan/proxy) | **`$201.19+ / mo`** (+ `$0.05` starts) |

Honest architectural selection requires keeping each system on the workload it was built to serve:

| Evaluation Criterion | Trendyol Seller Partner API (V2) | Apify Store Trendyol Actors | EveryInfra `/trendyol-api` |
| --- | --- | --- | --- |
| **Catalog Uploads & Price/Stock Writes** | Native (`v2/products`, `price-and-inventory`, `1,000` items/batch) | Not supported (read-only) | Not supported (public read-only JSON) |
| **Order Fulfillment & Seller Q&A** | Native (`getShipmentPackages`, `getquestionfilter`, Webhooks) | Q&A read-only supported on select Actors | Does not pull customer Q&A threads or private orders |
| **Competitor BuyBox & Multi-Seller Offers** | Own barcodes only (`10` max, hides rival shop IDs & ratings) | Supported via detail-page enrichment (`$1.49–$9.99/1K` events) | Native `product_offers` (`$0.000597` / SKU, all sellers + `is_buybox`) |
| **Public Reviews & Brand Facets** | Not exposed via Seller Partner API | Supported on all-in-one Actors (`$0.70–$1.50/1K`+) | Native `reviews` (`$0.281/1K`) + `search_facets` (`$0.003` / `200` facets) |
| **Auth, Proxies & Rollover** | Seller Panel Basic Auth + `User-Agent` + stage IP allowlist | API token + monthly non-rollover plan + proxy settings | Single Bearer key, `$10` non-expiring balance, `$0` on `HTTP 422` |

Keep **Trendyol's Seller Partner API** whenever your software manages an authorized merchant's own listings, order packages, shipping labels, webhooks, or pre-sale Q&A inbox—making sure all Product V1 calls have migrated to V2 after the `2026-10-15` V1 cutoff. Keep **Apify Store Actors** when your workflow already runs inside Apify datasets, needs answered buyer Q&A or red/orange/yellow campaign hub crawls, or prefers UI task scheduling without writing retry code. Choose **EveryInfra [`/trendyol-api`](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)** when engineering pipelines need sub-`1.5s` synchronous REST responses across Turkish search, brand facets, multi-seller BuyBox offers, and buyer reviews at `$0.281–$0.597 / 1K` with unified multi-region coverage across [`/tokopedia-api`](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) and [cross-border marketplace endpoints](https://everyinfra.com/en/blog/alibaba-com-shopee-ebay-cross-border-pricing-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4).

1. Inspect live JSON definitions and USD rates at [`/api/v1/social/catalog?platform=trendyol`](https://api.everyinfra.com/api/v1/social/catalog?platform=trendyol) and [EveryInfra pricing](https://everyinfra.com/en/pricing?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), then generate `EVERYINFRA_API_KEY` via the [API quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4#quickstart).
1. Seed Turkish category discovery using [`trendyol/trending_keywords`](https://everyinfra.com/en/trendyol-api/trending_keywords?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) and [`trendyol/search_facets`](https://everyinfra.com/en/trendyol-api/search_facets?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4), extracting numeric `value_id` tokens for high-volume brands.
1. Schedule paginated [`trendyol/search`](https://everyinfra.com/en/trendyol-api/search?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) and [`trendyol/product_offers`](https://everyinfra.com/en/trendyol-api/product_offers?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) passes (maintaining `5`-point vs `10`-point rating separation) while persisting `next_page_token` runs inside the `24`-hour validity window.
1. Pair Turkish BuyBox monitoring with Indonesian catalog feeds on [`/tokopedia-api`](https://everyinfra.com/en/tokopedia-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) or review our [Alibaba.com, Shopee, and eBay pricing benchmark](https://everyinfra.com/en/blog/alibaba-com-shopee-ebay-cross-border-pricing-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) when expanding regional e-commerce pipelines.

## FAQ

### Does Trendyol's official Seller API expose competitor prices or customer reviews?

No. Per [Trendyol's Getting Started docs](https://developers.trendyol.com/v3.0/docs/getting-started-1) and [Product Buybox Check specification](https://developers.trendyol.com/v3.0/docs/12-product-buybox-check), official Seller Panel Basic Auth keys only inspect your own merchant catalog and check up to `10` of your own barcodes for `buyboxOrder`, `buyboxPrice`, and `hasMultipleSeller` without exposing rival shop IDs, merchant ratings, or public customer reviews. Public multi-seller offers and review streams require [`/trendyol-api`](https://everyinfra.com/en/trendyol-api?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) (`product_offers` and `reviews`) or third-party scrapers.

### What happened to Trendyol Product V1 API endpoints in late 2026?

Trendyol's [Product Create V1](https://developers.trendyol.com/v2.0/docs/product-create-createproducts) and [Product Filter V1](https://developers.trendyol.com/v2.0/docs/product-filter-filterproducts) docs state that Product V1 endpoints became invalid starting **`2026-10-15`**. Authorized sellers writing catalogs or updating inventory must use the [Product V2 endpoints](https://developers.trendyol.com/v3.0/docs/product-v2-api-endpoint) with a `storeFrontCode` header and observe the `2026-09-14` pooled service limits (including `30 req/min` per barcode on price updates).

### How much do EveryInfra's 9 Trendyol endpoints cost compared with Apify Actors?

At verified `2026-12-22 13:41 SGT` OVH rates, `trendyol/search` (`$0.010111` for `36` items) and `trendyol/reviews` (`$0.008431` for `30` reviews) both average **`$0.281 / 1K` rows**, while `trendyol/product_offers` and `trendyol/product_detail` cost `$0.000597` (`$0.597 / 1K` calls) with a `$10` non-expiring minimum top-up. Public Apify Store Trendyol Actors generally list `$0.80–$1.50 / 1K` search results (`$9.99 / 1K` on detail events, plus optional residential proxies and non-rollover monthly plans), subject to each vendor's official pricing pages.

### Why does `trendyol/shop_info` sometimes return `storefront_code: "SA"` while `search` returns `TRY`?

In our `2026-12-22` OVH probe for `shop: "968"` (`req_54fd83ba0b3e4789`), `shop_info` returned a single dictionary inside `results` with `storefront_code: "SA"` and `international_product_count: 100000` alongside `product_count: 27721`, whereas `search` and `product_offers` read the domestic Turkish storefront in `TRY`. Always persist `storefront_code` alongside merchant `rating_score` (`10`-point scale) and handle `results` as a dictionary rather than a list on `shop_info`.

Verification note: Drafted with AI assistance and verified by engineering staff on `2026-12-22` SGT. EveryInfra catalog totals (`145` platforms, `1,274` capabilities, `17` search tools as of `13:48 SGT`), live OVH responses (`trending_keywords` `976.3 ms`, `search` `1,499.1 ms` `36` items `$0.010111`, `search_facets` `837.1 ms` `200` brands, `product_offers` `789.3 ms` `5` offers `$0.000597`, `reviews` `924.6 ms` `30` rows `$0.008431`, `shop_info` `5,013.5 ms` `$0.004389`), and `HTTP 422 missing_param` (`req_c3ed48133e714dd5`, `155.6 ms`, `$0.00`) were captured directly on `2026-12-22 13:41–13:48 SGT`. Official Trendyol Partner docs, DataForSEO Turkey/US search volumes, and Apify Store pricing pages were reviewed directly on `2026-12-22`; all third-party fees, quotas, and terms remain subject to each vendor's official pricing pages.

## References

1. Trendyol Developers, "Getting Started (Partner Program Basic Auth, Stage IP & User-Agent)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/getting-started-1
1. Trendyol Developers, "Product V2 API Endpoints", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/product-v2-api-endpoint
1. Trendyol Developers, "Service Limitations (Effective September 14, 2026 & 30 req/min Barcode Price Cap)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/6-service-limitations
1. Trendyol Developers, "Service Responses (HTTP Status Codes 200–504)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/7-service-responses
1. Trendyol Developers, "Product Integration V1 API Endpoints", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/1product-integration-api-endpoints
1. Trendyol Developers, "Order Integration API Endpoints", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/2-order-integration-api-endpoints
1. Trendyol Developers, "Product Create v2 (`storeFrontCode` & `Accept-Language`)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/product-create-v2
1. Trendyol Developers, "Product Filter — Approved Products v2 (`nextPageToken` & 10,000 Window)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/product-filter-approved-product-v2
1. Trendyol Developers, "Stock and Price Update (`updatePriceAndInventory`)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/9-stock-and-price-update-1
1. Trendyol Developers, "Product Buybox Check (`getBuyboxInformation`, max 10 barcodes)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/12-product-buybox-check
1. Trendyol Developers, "Check Batchrequest Result (`getBatchRequestResult`)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/docs/check-batchrequest-result
1. Trendyol Developers, "Product Create V1 (Product V1 Invalid From October 15, 2026)", accessed December 22, 2026, https://developers.trendyol.com/v2.0/docs/product-create-createproducts
1. Trendyol Developers, "Product Filter V1 (`filterProducts`, October 15, 2026 Sunset Notice)", accessed December 22, 2026, https://developers.trendyol.com/v2.0/docs/product-filter-filterproducts
1. Trendyol Developers, "Filter Customer Questions (`getquestionfilter`)", accessed December 22, 2026, https://developers.trendyol.com/v2.0/reference/getquestionfilter
1. Trendyol Developers, "List Webhooks (`getwebhooks`)", accessed December 22, 2026, https://developers.trendyol.com/v3.0/reference/getwebhooks
1. EveryInfra, "Trendyol API Catalog (9 Sync Capabilities & USD Pricing)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=trendyol
1. EveryInfra, "Tokopedia API Catalog (9 Sync Capabilities & USD Pricing)", verified December 22, 2026, https://api.everyinfra.com/api/v1/social/catalog?platform=tokopedia
1. EveryInfra, "Live Platform Stats JSON (`145` platforms, `1,274` capabilities, `17` search tools)", verified December 22, 2026, https://api.everyinfra.com/api/v1/stats.json
1. EveryInfra, "OpenAPI 3.1 Specification", verified December 22, 2026, https://api.everyinfra.com/openapi.json
1. Apify Docs, "Apify Store Pricing Models (Pay-Per-Event vs Pay-Per-Usage)", accessed December 22, 2026, https://docs.apify.com/actors/store
1. Apify Docs, "Pay-Per-Event Pricing Model & Platform Usage", accessed December 22, 2026, https://docs.apify.com/actors/monetize/pay-per-event
1. Apify, "Plans and Pricing (`Free $5`, `Starter $19`, `Scale $199`, `Business $999` & Residential Proxies)", accessed December 22, 2026, https://apify.com/pricing
1. Apify Store (`ecomscrape`), "Trendyol Product Search Scraper API (`$0.80/1K` snippet)", accessed December 22, 2026, https://apify.com/pricing/api
1. Apify Store (`ecomscrape`), "Trendyol Product Details Scraper (`RESIDENTIAL` proxy config)", accessed December 22, 2026, https://apify.com/pricing
1. Apify Store (`123webdata`), "Trendyol Scraper (`$1.49/1K` results, `$9.99/1K` details + `$0.05` start)", accessed December 22, 2026, https://apify.com/pricing
1. Apify Store (`fatihtahta`), "Trendyol Scraper | All-In-One (`$0.70` Business / `$0.99` Free per 1K)", accessed December 22, 2026, https://apify.com/pricing
1. Apify Store (`dodoflix`), "Trendyol Scraper: Price Drop Monitor (`from $0.41/1K`)", accessed December 22, 2026, https://apify.com/pricing/api/javascript
1. DataForSEO Docs, "Google Ads Search Volume Live API", verified December 22, 2026, https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
1. IETF, "RFC 9457: Problem Details for HTTP APIs", https://www.rfc-editor.org/rfc/rfc9457.html
1. IETF, "RFC 9110: HTTP Semantics", https://www.rfc-editor.org/rfc/rfc9110.html
1. Python 3 Standard Library, "`urllib.request` — Extensible library for opening URLs", https://docs.python.org/3/library/urllib.request.html
1. Python 3 Standard Library, "`urllib.error` — Exception classes raised by urllib.request", https://docs.python.org/3/library/urllib.error.html
1. Python 3 Standard Library, "`json` — JSON encoder and decoder", https://docs.python.org/3/library/json.html
1. Python 3 Standard Library, "`csv` — CSV file reading and writing", https://docs.python.org/3/library/csv.html

---

### Multi-Language Links & Live Tooling (`EveryInfra · $0/mo Pay-As-You-Go USD`)

Explore full schema notes and interactive pricing across **`145` platforms (`1,274` capabilities, including `94` Search & SEO capabilities, plus `17` standalone AI search tools)**:
- [English Edition](https://everyinfra.com/en/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [中文版](https://everyinfra.com/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [Español](https://everyinfra.com/es/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [日本語](https://everyinfra.com/ja/blog/trendyol-api-turkey-ecommerce-pricing-reviews-guide?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
- [Free Companion Tool: cURL to API & Remote MCP Converter](https://everyinfra.github.io/everyinfra-browser-extension/curl-to-api-mcp.html?ref=c1-hashnode-d-b4)
- [Hosted Remote MCP (`/mcp/all`) & Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-d-b4&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4) | [Get PAYG API Key (`/app`, EN UI)](https://everyinfra.com/app?ref=c1-hashnode-d-b4&ui_locales=en&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-hashnode-d-b4)
