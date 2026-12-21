---
title: "Douyin Mall Product Detail API: Live Schema & Pricing"
slug: douyin-mall-product-detail-api
canonical_url: https://everyinfra.com/en/blog/douyin-mall-product-detail-api
hashnode_url: https://everyinfra.hashnode.dev/douyin-mall-product-detail-api
synced_at: 2026-12-22T00:14:08+08:00
---

**Payload Anatomy & SKU Pricing Benchmark:** Pulling Douyin Mall SKU variants, prices, sales counters, and shop ratings takes one synchronous REST call rather than maintaining headless mobile emulators. EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription. Full schema specs and rates are published in the [EveryInfra Douyin API docs](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

One API call returns the public detail page of a Douyin Mall product. This guide uses EveryInfra, the API we build and run, and every request, response and charge below comes from our own account. On 2026-12-13 at 00:12:43 Singapore time (SGT), one `douyin/product_detail` call returned a ¥16.8 (about $2.51) insulated cup. The response had the price, 10 variant options, 9 product specs, 15 main images, 17 detail images, shipping text and shop name. The call cost $0.008. The parameters are on the [Douyin product detail API page](https://everyinfra.com/en/douyin-api/product_detail?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

1. We searched two keywords ("insulated cup" and "cat food") with `douyin/product_search`. Each call returned 5 products with `product_id`, `shop_id`, shop name, price, monthly sales and a 30-day daily sales series. Each call cost $0.008.
1. We pulled 3 product pages with `douyin/product_detail`. They had 10, 3 and 12 variant options and 9, 11 and 11 product specs. One product showed a list price of ¥15.99 and a discount price of ¥13.99.
1. We sent the parameter as `productId` on purpose. The API returned HTTP 422 with a working example request, and it did not charge.
1. At $0.008 per call, a daily monitor of 200 competitor products plus 20 keyword searches costs $52.80 for 30 days.

> **Key takeaways**
>
> - Two kinds of "Douyin Shop API" exist. The Douyin Shop open platform reads products of shops that authorize your app; its `access_token` lasts 7 days by default. Public product data APIs read any public product page with one API key.
> - Two calls get you the data. `douyin/product_search` finds `product_id` and `shop_id` by keyword. `douyin/product_detail` returns price, variant groups, specs, images, shipping, assurances and on-sale status. Each call is $0.008.
> - `variant_groups` returns group names, option names and option IDs. It does not return a price or stock count per option. Our three test products had 10, 3 and 12 options.
> - For one cup, the 00:12 search said "final price ¥14.99" and the 00:35 detail call said list ¥15.99 and discount ¥13.99. Monitor one field from one capability every day.
> - 200 product pages plus 20 searches per day is 6,600 calls in 30 days, or $52.80.

![Isometric illustration: on the left, a locked door in front of a tidy warehouse that only the shop owner with a key can enter; on the right, a row of street-facing shop windows with priced goods, and a magnifying glass looking in from the street; a low wall separates the two sides.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-01-iso-two-doors.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## Is the "Douyin Shop API" the same thing as a Douyin product detail API?

No. They are two different interfaces. The Douyin Shop open platform ([op.jinritemai.com](https://op.jinritemai.com/)) is for merchants who manage their own shop: list products, change prices and stock, and read orders. It works only after a shop authorizes a developer app. A public product data API reads what any shopper sees on a Douyin Mall product page: price, variants, specs, images, shipping and the shop name. It does not need shop authorization. To watch competitor prices and variants, you need the second kind.

The Douyin Shop open platform states the rule in its [shop authorization guide](https://op.jinritemai.com/docs/guide-docs/133?docLabel=1). In our translation: "To protect merchant shop data, a developer who needs merchant private data (for example products and orders) must go through the authorization flow, which means the shop agrees to the authorization request of the developer app." The flow uses [OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749.html#section-4.1). The page shows an update date of 2024-02-25, and we read it on 2026-12-13. So the products you can read through the shop platform are the products of shops that authorized your app. We did not find a page in the shop platform docs about reading products of shops that did not authorize you.

The table compares the two kinds. The shop platform column comes from its docs, read on 2026-12-13. The public data column comes from our [API catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin) and our live calls on the same day.

| Item | Douyin Shop open platform product API | Public product data (`douyin/product_detail`) |
| --- | --- | --- |
| Whose products | Shops that authorized your app | Any public product on Douyin Mall |
| Before the first call | Developer sign-up, app creation, category review, merchant turns on authorization | One API key |
| Credential | `access_token`, 7 days by default | `Authorization: Bearer` header |
| Request shape | Common parameters method, app_key, access_token, param_json, timestamp, v, sign | `POST` one JSON body: platform, action, params |
| Signature | HMAC-SHA256 recommended | No signature |
| Typical use | Merchant ERP, service providers that sync products, order management | Competitor price, variant, spec, shipping and sales tracking |
| Price | We did not find a fee note for product.detail | $0.008 per call |

If you need data about your own shop (orders, refunds, cost price), use the shop platform. If you need what other shops show on their product pages, use public product data.

## Who can call the Douyin Shop product detail API?

A developer app that passed sign-up and category review, and that holds an authorization from the shop, can call it. It reads the products of that shop only. The [self-use app authorization flow](https://op.jinritemai.com/docs/guide-docs/140/583) (updated 2026-09-01) gives the steps.

The merchant signs in to the shop back office and goes to Shop, then Shop Management, then Service Authorization. The merchant finds the app and turns on the authorization switch. The page says the category review for merchant back-office apps takes "1 to 3 working days". The review needs a system function description and a software copyright certificate, and "the software copyright owner, the developer account owner and the authorizing shop owner must be the same entity".

![Screenshot of the Douyin Shop open platform docs, self-use app authorization flow page; a teal box marks the sentence that the developer company and the shop must be strongly related and the sentence that access_token is valid for 7 days by default](https://everyinfra.com/articles/douyin-mall-product-detail-api/img-jinritemai-auth-doc.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Douyin Shop open platform, self-use app authorization flow page, updated 2026-09-01, read on 2026-12-13* [Douyin Shop open platform docs](https://op.jinritemai.com/docs/guide-docs/140/583)

The same page adds two more limits for self-use (merchant back-office) apps. "The developer company and the shop must have a strong relationship, such as the same legal representative, a parent and subsidiary, or a controlling stake." And "merchant back-office apps are only for the merchant's own use". These two sentences close the door for a team that wants to watch a competitor. The competitor is not your subsidiary, and it will not turn on a switch for your app.

After authorization, the credential is an `access_token`. The page says the token is valid for 7 days by default, and that one app ID maps to many shop IDs. Each shop still has to authorize on its own. A self-built system must store a token for each shop and renew it before the 7 days run out.

The call itself is a signed HTTP request. The shop platform [product API page](https://op.jinritemai.com/docs/api-docs/14/1382) (updated 2023-01-03) lists seven required common parameters: method, app_key, access_token, param_json, timestamp, v and sign. The timestamp format is `yyyy-MM-dd HH:mm:ss` in UTC+8, v is currently 2, and the page recommends hmac-sha256 for the signature. The string-building rules are in the platform docs.

The product detail method is `/product/detail`. Its docs page shows its content only after the browser renders it, and we did not get the full parameter table. We read only the [search-engine snippet](https://op.jinritemai.com/daojia/doc/api-docs/14/56) of the page (the URL is under the Douyin Shop home-delivery docs path).

The snippet says the method needs shop authorization and supports lookup by shop product ID or by a developer-defined external code. The [product integration guide](https://op.jinritemai.com/docs/guide-docs/201) (updated 2023-08-15) says the product ID field is `product_id`. It lists two use cases: merchant in-house systems, and software service providers that sync products to the shop. We did not get the business parameters of `/product/detail`.

In total, a developer who wants a product page through the shop platform passes five gates. Create a developer account and an app. Prepare a software copyright and a function description. Wait 1 to 3 working days for category review. Get the merchant to turn on authorization. Renew the token every 7 days. Two of the gates need the other shop to act. For a merchant's own product sync and order work, this flow fits well.

## Which route gives you another shop's price and variants?

Public product data gives you another shop's public price and variants in two calls. First, search by keyword and get the `product_id`. Second, call product detail with that ID. Both capabilities are on the [Douyin data API page](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), and both cost $0.008 per call.

![Flow chart: a keyword goes into douyin/product_search, which returns product_id, shop_id, shop name and final price for each product; the product_id goes into douyin/product_detail, which returns price, variant groups, specs, main images, detail images, shipping, assurances and on-sale status; the result is stored by date and product_id, and the next day the same steps run again.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-02-call-flow.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Only one value passes between the two calls: `product_id`. The catalog describes it as the numeric Douyin Mall product ID, taken from `product_search` or `live_product_search` results. It is not a SKU ID, a promotion ID or a product title.

Search results include two long numbers, `product_id` and `promotion_id`. The second one is the affiliate promotion ID, and if you send it to product detail you will not get the page. If you already have a product link, the `id` query parameter in `haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=…` is the `product_id`. Python's [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html) reads it from the [query component of the URI](https://www.rfc-editor.org/rfc/rfc3986.html#section-3.4), so you can skip the search.

Public product data has limits. Orders, refunds, cost price and stock counts per variant are the shop's own business data. They do not appear on the public page, and the API does not return them.

## How do you get a product_id and shop_id from a keyword?

Call `douyin/product_search` with one required parameter, `keyword`. One request returns one page of products, and each row carries the product ID, shop ID and shop name. The request is an [HTTP POST](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.3). The key goes in the `Authorization` header in the [Bearer format of RFC 6750](https://www.rfc-editor.org/rfc/rfc6750.html#section-2.1), and the body is JSON. This is the request we sent on 2026-12-13 at 00:12:11 SGT, with the key moved into an environment variable. The keyword is the Chinese word for "insulated cup", because Douyin Mall search runs on Chinese product titles.

```bash
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"douyin","action":"product_search","params":{"keyword":"保温杯"}}'
```

The call returned 5 products (`count` was 5) and cost $0.008. This is part of the first row, with image links and the 30-day series cut short:

```text
{
  "product_id": "3826520231778582978",
  "promotion_id": "3826826877453074666",
  "price_cny": 16.8,
  "price_cny_minor": 1680,
  "monthly_sales": 78181,
  "good_review_ratio": 89.8961937716263,
  "sales_trend": [{"date": "20261113", "units": 1048}, "... 30 days ..."],
  "category_ids": ["1000009092", "1000009144", "1000010117"],
  "shop_id": 118427670,
  "shop_score": 88,
  "commission_rate_percent": 15,
  "commission_cny": 2.52,
  "cooperating_creator_count": 6329,
  "search_rank": 1
}
```

The row gives the price in two forms. `price_cny` is a decimal number in yuan (16.8). `price_cny_minor` is an integer in fen, the hundredth of a yuan (1680).

[Section 6 of the JSON specification](https://www.rfc-editor.org/rfc/rfc8259.html#section-6) defines the text format of numbers but not their precision. Most languages parse decimals into binary floating point. For sums and comparisons, use the integer in fen, or read `price_cny` with Python's [`Decimal`](https://docs.python.org/3/library/decimal.html). Then you will not see values such as 16.799999.

The table shows all 10 products from both searches: "insulated cup" at 00:12:11 SGT and "cat food" at 00:34:11 SGT on 2026-12-13. Prices are the search result prices with the label "final price". The USD column uses 6.692 yuan per dollar, the rate in the billing block of our own responses that night. Review rates are rounded to one decimal place.

| Keyword | Rank | Price (yuan) | About USD | Monthly sales | Positive reviews | Leaf category | Shop score | Commission | Creators |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Insulated cup | 1 | 16.80 | 2.51 | 78,181 | 89.9% | Insulated cups | 88 | 15% / ¥2.52 | 6,329 |
| Insulated cup | 2 | 27.90 | 4.17 | 23 | 100.0% | Tank tops | 82 | 5% / ¥1.40 | 2 |
| Insulated cup | 3 | 26.80 | 4.00 | 1,467 | 92.6% | Insulated cups | 86 | 8% / ¥2.14 | 251 |
| Insulated cup | 4 | 59.90 | 8.95 | 8,131 | 95.8% | Insulated cups | 83 | 5% / ¥3.00 | 777 |
| Insulated cup | 5 | 14.99 | 2.24 | 18,077 | 85.2% | Insulated cups | 81 | 15% / ¥2.25 | 824 |
| Cat food | 1 | 59.90 | 8.95 | 7,111 | 98.0% | Dry cat food | 85 | 10% / ¥5.99 | 714 |
| Cat food | 2 | 88.00 | 13.15 | 1,813 | 97.7% | Dry cat food | 90 | 5% / ¥4.40 | 181 |
| Cat food | 3 | 7.90 | 1.18 | 21,803 | 93.6% | Freeze-dried cat treats | 90 | 40% / ¥3.16 | 2,390 |
| Cat food | 4 | 72.90 | 10.89 | 1,230 | 99.0% | Dry cat food | 97 | 6% / ¥4.37 | 183 |
| Cat food | 5 | 12.90 | 1.93 | 29,345 | 98.0% | Dry cat food | 98 | 10% / ¥1.29 | 1,559 |

![Horizontal bar chart: the 10 products from two keyword searches sorted by monthly sales; insulated cup rank 1 is longest at 78,181, cat food rank 5 is next at 29,345; insulated cup rank 2 (leaf category tank tops, 23 sales) and cat food rank 3 (leaf category freeze-dried cat treats) are grey, the other 8 are teal.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-04-search-results-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Two of the 10 products are outside the category of the keyword. Rank 2 for "insulated cup" is a tank top: its title contains the words "insulated cup series", and it sold 23 units in 30 days. Rank 3 for "cat food" is a freeze-dried cat treat, not dry food. If you use keyword results directly as a competitor list, about 1 in 5 rows can be from another category.

In these two responses, every row had `category_path` (names from the top level down to the leaf) and `category_ids` (IDs in the same order). For insulated cup rank 1, the path is tableware, then drinkware, then insulated cups. `category_depth` is the number of levels, 3 for all 10 rows. Filter on the leaf category before you add a product to your watch list. This is more reliable than a filter on title words: the tank top has "insulated cup" in its title.

The search rows also help product scouting and creator work. `commission_rate_percent` is the public affiliate commission rate, and `commission_cny` is the commission amount at the current display price (16.8 × 15% = 2.52, which matches the response). `cooperating_creator_count` is the number of creators in the product's affiliate plan. The catalog notes that this count does not show that any named creator sold the product. Do not use it as one creator's sales record.

## Which search columns help with product scouting and creator deals?

Five columns help most: monthly sales, positive review rate, commission rate, commission amount and creator count. One search ranks 5 products on all five. The numbers are in the 10-row table in the previous section.

Read the commission rate and the commission amount together. Cat food rank 3 has the highest rate of the 10, 40%, but it sells for ¥7.9, so the commission per unit is ¥3.16. Cat food rank 1 has a 10% rate and the highest commission per unit, ¥5.99. If a creator is paid per unit sold, `commission_cny` is closer to real income than `commission_rate_percent`.

Read the review rate together with sales. Insulated cup rank 2 shows 100% positive reviews with 23 sales, which is a very small sample. Insulated cup rank 1 shows 89.9% with 78,181 sales. Rank 1 also has the most creators, 6,329. The data puts these two numbers in one row, but it cannot tell you which one drives the other.

The two keywords have different price bands. The 5 cups range from ¥14.99 to ¥59.90, and the two top sellers are both under ¥20 (about $3). The 4 dry cat foods range from ¥12.90 to ¥88.00, and the top seller is a ¥12.90 trial pack. To build the same table for your category, replace the keyword. Each search costs $0.008, and you can then move a few products into the daily detail monitor.

Each row also has short text fields that work as filter labels. `tags` holds the labels on the product card. The table counts each label across the 10 rows (labels translated):

| Tag | Rows with the tag (of 10) |
| --- | --- |
| Shipping insurance | 7 |
| Traffic support | 7 |
| High settlement rate | 4 |
| Free shipping | 3 |
| In stock | 2 |
| Auto-promoted ads | 2 |
| Merchant-promoted ads | 2 |
| Coupon | 1 (insulated cup rank 5) |

`recommend_reason` is the recommendation line on the search result. For insulated cup rank 1, it says "insulated cup trend list, No. 3". For cat food rank 3, it says "on the pet video sales trend list". Six of the 10 rows had this field, so read it with `row.get("recommend_reason")`.

`source_keyword` records which keyword found the row. When you search many keywords in one run, it sends each row back to its keyword. `url` is the product page link. Its `id` parameter is the `product_id`. The link for insulated cup rank 1 also has an `origin_type` parameter, which you can drop when you store the link.

## What does the 30-day sales_trend show?

`sales_trend` is the daily unit sales of a product for the last 30 days: 30 points, each with a date and a unit count. You can plot it directly. For insulated cup rank 1, the series ran from 2026-11-13 to 2026-12-12. The last row, 2026-12-12, was 0, so our chart and averages use the first 29 days (2026-11-13 to 2026-12-11).

![Line chart: daily unit sales of insulated cup rank 1 from 2026-11-13 to 2026-12-11, 29 days; the first 5 days are between 1,048 and 1,326 units, 2026-11-18 jumps to 3,091, later days mostly stay between 2,200 and 3,600, and the peak is 3,619 on 2026-11-25; a dashed line marks the 29-day mean of 2,649.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-03-sales-trend-line.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The line has a clear step. From 2026-11-13 to 2026-11-17, daily sales were 1,048 to 1,326 units. On 2026-11-18 they jumped to 3,091, which is 2.33 times the previous day (1,326). In the 24 days after the step, only 2026-11-20 fell below 2,200. In 7-day blocks from 2026-11-13, 2026-11-13 to 2026-11-19 sold 11,933 units, the block to 2026-11-26 sold 21,500, the block to 2026-12-03 sold 21,330, and 2026-12-04 to 2026-12-10 sold 19,333. The 29 days sum to 76,829 units, a mean of 2,649 per day, with a peak of 3,619 on 2026-11-25. These numbers describe the shape of sales for one month. They do not tell you why the step happened (a ranking list, a livestream, a price change). You need your own context for that.

The other 4 products in the same search have different shapes. Rank 2 (the tank top) sold on only 3 of 30 days, with a maximum of 17 units on 2026-12-07. Rank 3 sold on 29 days, with a peak of 121 on 2026-11-23. Rank 4 sold on 25 days, with a peak of 1,010 on 2026-11-29. Rank 5 peaked at 1,021 on 2026-11-28. Over 29 days, rank 1 sold 76,829 units. That is 4.4 times rank 5 (17,618) and 9.5 times rank 4 (8,128). If you search the keyword every day, you get a new 30-day series every day. Two series from two days overlap on 29 days, so you can compare the values for the same date. We did not test this.

The same row has `monthly_sales`, which the catalog describes as sales in the last 30 days. We summed the 30 daily values for all 10 products and compared the sum with `monthly_sales`. For none of the 10 did the daily sum go above `monthly_sales`. The ratio was between 95.1% and 100% (insulated cup rank 1: 76,829 against 78,181, or 98.3%; cat food rank 2: 1,725 against 1,813, or 95.1%). The two numbers are close but not equal. Store them in two columns. Use `sales_trend` for curves and `monthly_sales` for ranking, and do not use one to check the other.

![Dot chart: the x axis lists 10 products and the y axis shows the daily sum as a percentage of monthly_sales; all 10 dots are between 95% and 100% and none is above 100%; insulated cup ranks 2 and 4 are near 100% and cat food rank 2 is lowest at about 95.1%.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-05-monthly-vs-trend-chart.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## What fields does the Douyin product detail API return?

`douyin/product_detail` returns one object. The catalog lists 19 fields. The first group is title, list price, discount price, sales text, sold count, shop ID, shop name and shop avatar. The second group is main image, main image list, detail image list, assurances, shipping fee text and shipping time text. The last group is variant groups, attributes (specs), on-sale status and platform. This is the request we sent on 2026-12-13 at 00:12:43 SGT with the `product_id` of insulated cup rank 1:

```bash
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"douyin","action":"product_detail","params":{"product_id":"3826520231778582978"}}'
```

Part of the response (image links cut, only 3 options kept). Values stay in Chinese because the API returns page text as it appears:

```text
{
  "product_id": "3826520231778582978",
  "price_cny": 16.8,
  "discount_price_cny": 16.8,
  "sales_text": "已售 10.7万",
  "sold_count": 107000,
  "shop_id": "118427670",
  "assurances": ["运费险", "7天无理由退货"],
  "shipping_fee_text": "免运费",
  "variant_groups": [{"name": "颜色分类", "options": [
    {"id": "1868421924310032", "name": "媚拉红-800ML"},
    {"id": "1868421924308112", "name": "媚拉红-600ML"},
    {"id": "1877761588126768", "name": "薄荷绿-800ML"}]}],
  "attributes": [{"name": "材质", "value": "316不锈钢"},
                 {"name": "容量", "value": "600ML-800ML"}],
  "on_sale": true
}
```

![Screenshot of an EveryInfra API response for douyin/product_detail; a teal box marks price_cny 16.8, discount_price_cny 16.8, the 10 options of the color group in variant_groups and the 9 items in attributes](https://everyinfra.com/articles/douyin-mall-product-detail-api/img-detail-response.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Live douyin/product_detail response at 00:12:43 SGT on 2026-12-13, image links shortened* [EveryInfra API catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin)

The table maps common requests to fields. The three values in each cell are insulated cup rank 1 (00:12:43 SGT), cat food rank 1 (00:34:53 SGT) and insulated cup rank 5 (00:35:25 SGT). Text values are translated.

| What you ask for | Field | Three live results |
| --- | --- | --- |
| Price | `price_cny` | ¥16.8 / ¥59.9 / ¥15.99 |
| Discount or coupon price | `discount_price_cny` | ¥16.8 / ¥59.9 / ¥13.99 |
| Variants, SKUs | `variant_groups[].options[]` | 10 / 3 / 12 options |
| Specs, attributes | `attributes[]` (name, value) | 9 / 11 / 11 items |
| Main images | `main_image_urls` | 15 / 8 / 17 |
| Detail images | `detail_image_urls` | 17 / 17 / 18 |
| Shipping fee | `shipping_fee_text` | "Free shipping" for all three |
| Dispatch time | `shipping_estimate_text` | "ships this morning" / "ships this afternoon" / "ships this morning, arrives in two days" |
| Assurances | `assurances` | shipping insurance and 7-day no-reason return / same / 7-day return only |
| Sales | `sales_text`, `sold_count` | 107,000 / 16,000 / 32,000 sold |
| Shop | `shop_id`, `shop_name` | three different shops |
| On sale | `on_sale` | true for all three |

In all three detail calls, all 19 catalog fields had values. Image links point to the platform image host. If you need to keep the images, download them to your own storage, because links can carry expiry parameters (the catalog notes this for `shop_logo_url` in search results).

For all three products, `image_url` is the first item of `main_image_urls`, the first image on the page. No link appears in both `main_image_urls` and `detail_image_urls`. Main images are the square carousel images, and detail images are the long images lower on the page, so store them as two groups.

Each image link ends with resize parameters (this time, 1080 × 1080 WebP). When you compare images across days, compare the path without these parameters. `title` is the page title as written. The title of cat food rank 1 starts with a year-end sale tag. A merchant can change the title for a promotion, so de-duplicate by `product_id`, not by title.

## Can you get the price of each variant (SKU)?

No. `variant_groups` gives each group name, each option name and a public option ID, but not a price or stock count per option. The catalog says the field keeps only group names, option names and public option IDs. Some options have no ID, only a name. The field does not include the price and stock of each option.

![Grouped bar chart: three products, four bars each for variant options, spec items, main images and detail images; insulated cup rank 1 has 10, 9, 15 and 17; cat food rank 1 has 3, 11, 8 and 17; insulated cup rank 5 has 12, 11, 17 and 18.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-06-variant-options-chart.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The three products write their variants in different ways. Insulated cup rank 1 has one group, "color", with 10 options: 5 colors times 2 sizes (800 ml and 600 ml). The size sits inside the option name, for example "rose red, 800 ml".

Cat food rank 1 has one group, "specification", with 3 bundle options. They are buy one get one (two 1.5 kg bags), buy two get two (four bags) and buy four get four (eight bags). Weight and bag count also sit inside the name. Insulated cup rank 5 has one "color" group with 12 options: 6 colors times two models, standard and smart display. All three use a single group, and each merchant packs color, size, model or bundle into one option name.

For competitor comparison, you must split the option names yourself. One method is to parse names with Python [`re`](https://docs.python.org/3/library/re.html) regular expressions and a word list when you store them. From "1.5 kg × 8 bags", you get 1.5 kg and 8 bags. Keep names you cannot parse as they are. Use option IDs to track daily changes. When an option appears or disappears, compare by ID. A merchant can rename "rose red" to "pink" and keep the same ID.

`price_cny` and `discount_price_cny` are product-level prices. China's [price-marking and price-fraud rules](https://www.moj.gov.cn/pub/sfbgw/flfggz/flfggzbmgz/202305/t20230511_478601.html) (SAMR Order No. 56) cover this in Article 7. Sellers must mark different prices separately when products differ by color, shape, specification, origin or grade. That is a rule about price marking. The `douyin/product_detail` response stops at product-level prices.

If you need every variant's price, this capability does not cover it, and you should write that into your requirements. Our Taobao and JD.com guide ([Taobao SKU price API](https://everyinfra.com/en/blog/taobao-jd-sku-price-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)) covers a different case. [Taobao product detail](https://everyinfra.com/en/taobao-api/product_detail?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) can return price and stock per variant.

[JD.com SKUs](https://everyinfra.com/en/jd-api/skus?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) returns a full SKU group in one call. The [Taobao data API](https://everyinfra.com/en/taobao-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) has a different field structure. If one brand sells on all three platforms, compare Douyin at product level, and Taobao and JD.com at variant level. Plan your table for that difference.

## Where are the specs, shipping and assurance fields?

Specs are in `attributes`, which is the "product parameters" panel of the page, one `{name, value}` pair per item. Shipping fee is in `shipping_fee_text`, dispatch time in `shipping_estimate_text`, and service assurances in `assurances`. All four fields return page text as it appears.

`attributes` changes a lot by category. Insulated cup rank 1 has 9 items. They are material (316 stainless steel), heat retention (12 to 24 hours), straw (no straw), capacity (600 to 800 ml), function (anti-slip base), style (tea filter), design style, product name and use.

Cat food rank 1 has 11 items. They start with life stage (adult), weight (1.5 kg), manufacturer name, manufacturer address and product name. Then come type (extruded), process, brand, shelf life (18 months), origin (mainland China) and a full ingredient list. The ingredient list alone is several hundred characters, from "fresh chicken 42%" and "chicken meal 31%" down to the deposit numbers of the probiotic strains. The 11 items of insulated cup rank 5 include heat retention (6 hours), capacity (300 ml), manufacturer name and item number.

So a fixed-column table is a poor fit for `attributes`. Cups have heat retention and cat food has shelf life, so the columns do not line up. A better layout is one row per spec (product ID, date, spec name, spec value).

Pivot it into a wide table when you compare. Within one category, spec names are mostly the same. Both cups have material, heat retention, capacity and straw, so you can compare "12 to 24 hours" with "6 hours" directly. Names and values are strings, so parse the units before any numeric comparison.

| Spec (translated) | Insulated cup rank 1 | Insulated cup rank 5 |
| --- | --- | --- |
| Material | 316 stainless steel | 316 stainless steel |
| Heat retention | 12 to 24 hours | 6 hours |
| Capacity | 600 to 800 ml | 300 ml |
| Straw | No straw | No straw |

Store shipping and assurances every day as well. All three products showed free shipping. Insulated cup rank 1 and cat food rank 1 had shipping insurance and a 7-day no-reason return.

Insulated cup rank 5 had only the 7-day return. These two fields show the day a competitor drops free shipping or adds shipping insurance. China's [online trading supervision rules](https://www.moj.gov.cn/pub/sfbgw/flfggz/flfggzbmgz/202104/t20210423_357848.html), Article 19, require online sellers to disclose product information completely, truly, accurately and on time. Merchants fill in these fields on the page, and the API reads back what they disclosed.

## Why does the search price differ from the detail price?

The two capabilities read prices from two places on two pages, and the fields mean different things, so the numbers can differ. In search results, `price_cny` comes with a `price_label` (all 10 rows said "final price"). In product detail, `price_cny` is the list price and `discount_price_cny` is the current public discount price. Article 6 of China's price-marking rules says that when different trading conditions carry different prices, the seller must mark each condition and its price. A page can thus show a final price, a list price and a discount price. Pick one of them for your price monitor, and compare only that field every day.

![Dot chart: one row per product, x axis in yuan; for insulated cup rank 1, search final price, detail list price and detail discount price all overlap at 16.8; for cat food rank 1 all three overlap at 59.9; for insulated cup rank 5, search final price 14.99 (00:12) and detail list price 15.99 and discount price 13.99 (00:35) are three separate dots.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-07-price-fields-chart.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

For insulated cup rank 1, the search price, list price and discount price were all ¥16.8. For cat food rank 1, all three were ¥59.9. The third product is from an insulated-cup shop (rank 5 in the "insulated cup" search).

The search at 00:12:11 SGT said "final price ¥14.99", and the detail call at 00:35:25 SGT said list ¥15.99 and discount ¥13.99. The three numbers all differ. This product had a "coupon" tag in search, and the two reads were 23 minutes apart, so the price itself may have changed in between. The result shows only that one product can show different prices through different capabilities at different times.

Our method is to call `douyin/product_detail` for the same product every day. Store both the list price and the discount price, and compare today's discount price with yesterday's. Use the search price only to find new products and to sort price bands. Do not mix it into the same curve as the detail price. The API reads displayed prices, not transaction prices. Your daily snapshots give you a history of list and discount prices only.

## Is "107,000 sold" the same as monthly sales of 78,181?

No. In product detail, `sales_text` is the "sold" text on the page, and `sold_count` is that text converted to an integer. In search results, `monthly_sales` is sales in the last 30 days. For the same cup, detail said "107K sold" (`sold_count` 107,000), and search said monthly sales of 78,181.

![Grouped bar chart: three products, two bars each; the left teal bar is sold_count from product detail and the right gray bar is monthly_sales from search; insulated cup rank 1 is 107,000 against 78,181, cat food rank 1 is 16,000 against 7,111, insulated cup rank 5 is 32,000 against 18,077.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-08-sold-vs-monthly-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Insulated cup rank 1 shows 107,000 against 78,181. Cat food rank 1 shows 16,000 against 7,111. Insulated cup rank 5 shows 32,000 against 18,077. In all three, `sold_count` is larger than `monthly_sales`.

`sold_count` comes from short texts that count in units of ten thousand, such as "10.7 ten-thousands" for 107,000, so it is precise only to 1,000 units. It shows scale. For daily changes, use `sales_trend` from search. The catalog calls `sold_count` a snapshot at collection time, not the sales of a named creator. Neither field tells you how much one creator sold.

## Where does the shop information come from?

Both capabilities return shop data. Every row has `shop_id` and `shop_name`. Search rows also have the shop score `shop_score` and the shop logo, and detail adds the shop avatar. The 5 cups came from 5 shops, and the 5 cat foods came from 5 other shops. They include flagship stores, authorized resellers and small traders.

When you join the two capabilities by shop, handle one type difference. In search results, `shop_id` is a JSON number (`118427670`). In product detail, `shop_id` is a string (`"118427670"`). In Python, `118427670 == "118427670"` is False. In SQL, the match can fail because of type affinity rules. The [SQLite datatype page](https://www.sqlite.org/datatype3.html) explains these rules for integer and text columns.

| Field | In `douyin/product_search` | In `douyin/product_detail` |
| --- | --- | --- |
| `shop_id` | JSON number, `118427670` | JSON string, `"118427670"` |
| `product_id` | JSON string | JSON string |
| `shop_score` | Present (81 to 98 here) | Not returned |

Shop score appears only in search; the 10 shops scored 81 to 98, and the catalog says "if present", so let that column be empty. Convert IDs to strings before you store them. `product_id` is already a string. It has 19 digits, which is more than JavaScript can hold exactly as a number. [`Number.MAX_SAFE_INTEGER`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER) has only 16 digits, and [JSON strings](https://www.rfc-editor.org/rfc/rfc8259.html#section-7) keep every digit. A string also stops a front end from showing the last digits as 000.

## What happens if you send a wrong parameter, and does it cost money?

A wrong parameter returns HTTP 422 with the cause and a correct example. It costs nothing. On 2026-12-13 at 00:12:53 SGT, we sent `productId` (camel case) instead of `product_id`:

```text
{
  "error": {
    "code": "missing_param",
    "message": "missing required param: product_id, product_id(pure digits from douyin.product_search)",
    "param": "product_id",
    "fault": "request",
    "retryable": false,
    "next_steps": ["Change the request as the message explains for `product_id` (`productId` is not a parameter here); `example` is a working request. Nothing was charged."],
    "example": {"platform": "douyin", "action": "product_detail",
                "params": {"product_id": "3836720422792070096"}}
  }
}
```

![Screenshot of an EveryInfra API response: HTTP 422 after sending productId instead of product_id; a teal box marks code missing_param, the next_steps text saying productId is not a parameter here and nothing was charged, and the correct request body in example](https://everyinfra.com/articles/douyin-mall-product-detail-api/img-422-response.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Live 422 response at 00:12:53 SGT on 2026-12-13, no charge* [EveryInfra API catalog](https://api.everyinfra.com/api/v1/social/catalog?platform=douyin)

[RFC 9110 section 15.5.21](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21) defines 422 as a request that the server understands but cannot process. In the body, `retryable` is false, so the same request will not succeed again. `fault` is request, and `example` is a request you can copy. `next_steps` says `productId` is not a parameter and nothing was charged. If an AI tool writes your code, give it the whole error body. It can fix the request from `example`.

| Case | Response | Charge |
| --- | --- | --- |
| No `Authorization` header | HTTP [401](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2) | None |
| Wrong parameter name (`productId`) | HTTP 422, `missing_param` | None (tested here) |
| Correct request, product returned | HTTP 200 | $0.008 per call (tested 3 times) |

You can read the charge from the response itself. A successful response has a `billing` block at the top level. `charged` is true, `charged_usd` is the charge in dollars (0.008), `amount.per_1k.USD` is 8.0 per 1,000 calls, and `balance_after_usd` is the account balance after the charge. Add up `charged_usd` in your script to get the real cost of one run. Check it against the estimate in the next section. A search response also has `count` at the top level, the number of products on the page. It was 5 for both searches.

## How much does it cost to monitor 200 competitor products for 30 days?

Product detail for 200 products per day plus 20 keyword searches per day is 6,600 calls in 30 days. At $0.008 per call, that is $52.80. The unit price comes from the [compact API catalog](https://api.everyinfra.com/api/v1/social/catalog?compact=1), read on 2026-12-13 at 00:39:04 SGT. It matches the `charged_usd` of 0.008 on each of our 5 successful calls that night. It also matches the `billing.amount.per_1k.USD` value of 8.0, or $8 per 1,000 calls.

| Scenario | Calls per day | Calls in 30 days | Cost for 30 days |
| --- | --- | --- | --- |
| 200 product pages (`douyin/product_detail`) | 200 | 6,000 | $48.00 |
| 20 keyword searches (`douyin/product_search`) | 20 | 600 | $4.80 |
| Total | 220 | 6,600 | $52.80 |
| Product pages twice a day | 420 | 12,600 | $100.80 |
| 1,000 products, same searches | 1,020 | 30,600 | $244.80 |

![Horizontal bar chart of 30-day cost: 20 keyword searches $4.80, 200 product pages $48.00, both together $52.80, product pages twice a day $100.80, 1,000 products plus 20 keywords $244.80.](https://everyinfra.com/articles/douyin-mall-product-detail-api/fig-09-monthly-cost-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Cost = calls per day × 30 × $0.008. Search is a small part, $4.80 a month for 20 keywords, and it finds new competitors. Product detail grows in line with the number of products. One read per product per day shows daily changes in price, variants, specs and shipping. If you care about hourly price moves on a big sale day, read more often on those days only. Keep one read per day on other days. That costs much less than reading more often all month.

These two capabilities do not return the following:

- Price and stock count per variant option: `variant_groups` has names and IDs only.
- Daily sales: only in the `sales_trend` of `douyin/product_search`; `douyin/product_detail` has none. For a product's daily curve, it must appear in the results of a keyword you search.
- Product reviews: not in these two capabilities, and we did not test a review capability for this guide.
- Orders, refunds and cost price: shop business data that only the shop can read through the Douyin Shop open platform.

For the shop platform route, the pages we read on 2026-12-13 had no public statement of fees or rate limits for `/product/detail`. So we do not compare prices. The main cost of that route is the setup: software copyright, category review and the other shop's authorization.

## How do you put the two calls into a daily monitor script?

Write one script that runs once a day. It searches, filters by category, reads product detail, stores a dated snapshot and compares with the day before. The Python below uses [requests](https://github.com/psf/requests) with a [timeout](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts) (see the [requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) for the basics).

It reads the key from an [environment variable](https://docs.python.org/3/library/os.html#os.environ). It parses prices as `Decimal` with the `parse_float` option of [`json`](https://docs.python.org/3/library/json.html). It stores snapshots in [`sqlite3`](https://docs.python.org/3/library/sqlite3.html) and computes the date in the Shanghai time zone with [`zoneinfo`](https://docs.python.org/3/library/zoneinfo.html). It writes with SQLite [UPSERT](https://www.sqlite.org/lang_upsert.html), so a second run on the same day does not add duplicate rows. It replaces every column of that day's row with the latest values.

```text
import json, os, sqlite3, time
from datetime import datetime
from decimal import Decimal
from zoneinfo import ZoneInfo
import requests

API = "https://api.everyinfra.com/api/v1/social"
KEY = os.environ["EVERYINFRA_API_KEY"]
DAY = datetime.now(ZoneInfo("Asia/Shanghai")).date().isoformat()
KEEP_IDS = {"1000010117"}             # leaf category ID "insulated cups"; change to yours
KEEP_NAMES = {"保温杯"}                # name of the same leaf category

def call(action, params, tries=3):
    for i in range(tries):
        r = requests.post(API, timeout=95,
                          headers={"Authorization": f"Bearer {KEY}"},
                          json={"platform": "douyin", "action": action, "params": params})
        if r.status_code == 429 and i < tries - 1:   # too many requests: wait, try 3 times at most
            time.sleep(30 * (i + 1))
            continue
        r.raise_for_status()          # 401 or 422: fix the request
        return json.loads(r.text, parse_float=Decimal)

def keep(row):                        # category ID, then name, then title
    ids = row.get("category_ids") or []
    if ids:
        return str(ids[-1]) in KEEP_IDS
    path = row.get("category_path") or []
    if path:
        return path[-1] in KEEP_NAMES
    return any(n in (row.get("title") or "") for n in KEEP_NAMES)

def text(v):
    return None if v is None else str(v)

db = sqlite3.connect("douyin_products.db")
db.execute("""create table if not exists snap (
  day text, product_id text, shop_id text, shop_name text,
  price text, discount_price text, sold_count integer, on_sale integer,
  variants text, attributes text, shipping text,
  primary key (day, product_id))""")

ids = set()
for kw in ["保温杯"]:
    for row in call("product_search", {"keyword": kw}).get("results") or []:
        if row.get("product_id") and keep(row):
            ids.add(str(row["product_id"]))

for pid in sorted(ids):
    d = call("product_detail", {"product_id": pid}).get("results") or {}
    opts = [o.get("name") for g in (d.get("variant_groups") or [])
            for o in (g.get("options") or [])]
    db.execute("""insert into snap values (?,?,?,?,?,?,?,?,?,?,?)
                  on conflict(day, product_id) do update set
                  shop_id=excluded.shop_id, shop_name=excluded.shop_name,
                  price=excluded.price, discount_price=excluded.discount_price,
                  sold_count=excluded.sold_count, on_sale=excluded.on_sale,
                  variants=excluded.variants, attributes=excluded.attributes,
                  shipping=excluded.shipping""",
               (DAY, pid, text(d.get("shop_id")), d.get("shop_name"),
                text(d.get("price_cny")), text(d.get("discount_price_cny")),
                d.get("sold_count"), int(bool(d.get("on_sale"))),
                json.dumps(opts, ensure_ascii=False),
                json.dumps(d.get("attributes") or [], ensure_ascii=False),
                d.get("shipping_fee_text")))
db.commit()
```

Some lines in the script come from what our live calls returned. `product_id` and `shop_id` become strings, so search rows (numbers) and detail rows (strings) match. The category filter is in `keep()`. It checks the last item of `category_ids` (the leaf category ID), then the last item of `category_path` (the leaf category name), then the title. It uses the first one that has a value. In our two searches, every row had category IDs, so the first check dropped the tank top (leaf category ID 1000003357).

List fields are read as `d.get("variant_groups") or []`. A missing key and a null value both become an empty list, so the script runs to the end on any response. On HTTP 429 ([RFC 6585 section 4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4), too many requests), `call()` waits 30 seconds, then 60 seconds, and sends again.

If the third try is still 429, it stops with an error. Variant options and specs are stored as JSON text, so a daily comparison is a string comparison, and you expand only rows that changed. Prices are stored as `Decimal` text, so sums have no floating-point error. Dates come from [`datetime`](https://docs.python.org/3/library/datetime.html) with a time zone, in the date part of [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html#section-5.6). The `sales_trend` dates use the 8-digit form `20261113`, so convert them to `2026-11-13` before you join them with your own date column.

One SQL query lists the products that changed price: join today's and yesterday's rows on `product_id` and keep rows where `discount_price` differs. For a 29-day mean or median, Python's [`statistics`](https://docs.python.org/3/library/statistics.html) module is enough. To share a daily change list with a team, write it with [`csv`](https://docs.python.org/3/library/csv.html). To look at one response in a terminal, send it with curl and use the `.results[]` filter of [jq](https://github.com/jqlang/jq). jq can also flatten `variant_groups` into one option per line. In the script, [`time.sleep`](https://docs.python.org/3/library/time.html#time.sleep) handles the waits between 429 retries.

The number of calls per day equals the number of keywords plus the number of products after the filter. Check it against the cost formula before you run. When your product list is stable, you can search keywords once a week and read product detail every day. That cuts the search cost to one seventh.

## Can you call it from Claude or another AI tool?

Yes. EveryInfra runs a remote MCP server at `https://api.everyinfra.com/mcp`. Add it to an AI tool that supports remote MCP servers.

The model can then use `everyinfra_list_capabilities` to look up capabilities. It can use `everyinfra_call_api` to call `douyin/product_search` and `douyin/product_detail`. Setup steps are on the [Douyin MCP page](https://everyinfra.com/en/mcp-server/douyin?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), and the protocol is defined in the [Model Context Protocol specification](https://modelcontextprotocol.io/specification/2025-06-18). We sent all test calls in this guide with curl, not through MCP. Calls through MCP cost the same, $0.008 each.

In an AI tool, give the keyword and the fields you want to compare. For example: "Search insulated cups, keep products whose leaf category is insulated cups, read their detail pages, and list discount price, number of variant options and heat retention for each." If the model sends a wrong parameter, it gets the 422 body shown above, fixes the request from `example`, and is not charged.

## What do these tests show, and what do they not show?

They show what happened on 2026-12-13 between 00:12 and 00:35 SGT. Two `douyin/product_search` calls returned 5 products each. Three `douyin/product_detail` calls returned all 19 catalog fields with values. Each successful call cost $0.008, and a wrong parameter name returned 422 with no charge. The variant groups, specs, image counts and price fields of the three products are recorded as the API returned them.

They do not show general rules. Two keywords, 10 search rows and 3 product pages are a small sample. They cannot tell you how many variants a Douyin Mall product usually has, or how often search and detail prices differ.

For insulated cup rank 5, we read the three prices 23 minutes apart. We cannot separate field meaning from a price change in those 23 minutes. The 95.1% to 100% ratio of `sales_trend` to `monthly_sales` holds for these 10 products only. We did not get the parameter table of the shop platform's `/product/detail`. The shop platform column in our table holds only what the docs say.

To turn these observations into judgments for your own category, make the sample bigger. Search 20 category keywords once each for $0.16. Filter 50 products by leaf category and read their detail pages for 7 days for $2.80. After one week you have 350 detail snapshots and 20 series of 30-day sales. From your own data you can then measure how often search and detail prices differ, how variant counts spread, and how often discount prices change.

## When should you use the Douyin Shop open platform instead?

Use the shop platform when you need your own shop's data. Orders, refunds, stock counts, product edits, listing and delisting, and syncing products from an ERP are shop operations. Only the authorized shop platform API does them, and public product data does not. The [product integration guide](https://op.jinritemai.com/docs/guide-docs/201) describes exactly these use cases, and the [shop back office](https://fxg.jinritemai.com/) is where a merchant turns on authorization.

| Task | Route | What to use |
| --- | --- | --- |
| Watch competitor price, discount and shipping | Public product data | `douyin/product_detail` once a day |
| Find top sellers in a category and their 30-day sales shape | Public product data | `monthly_sales` and `sales_trend` from `douyin/product_search` |
| Pick high-commission products for creators | Public product data | Commission and creator count from `douyin/product_search` |
| Compare material, capacity or shelf life across similar products | Public product data | `attributes` from `douyin/product_detail` |
| Manage your own shop's products, prices and listings | Douyin Shop open platform | Product API after shop authorization |
| Pull your own orders, refunds and stock counts | Douyin Shop open platform | Order and stock APIs after shop authorization |

The first four rows need one API key. The last two need sign-up, category review and shop authorization. If you build software for many shops, you also use the shop platform and apply under its app types.

A brand can use both. The shop admin connects the brand's own shop through the open platform. The marketing team watches competitors with public product data. The two data sets join on `product_id`.

For Douyin videos, comments and creators, other capabilities apply. Our [Douyin data API comparison](https://everyinfra.com/en/blog/douyin-data-api-recommendation?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) compares the options. The [Douyin API Python guide](https://everyinfra.com/en/blog/douyin-api-python?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) fetches videos and comments. The [Douyin profile and video API test](https://everyinfra.com/en/blog/douyin-user-profile-video-detail-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) covers creator post lists. For the international version of the store, see our [TikTok Shop guide](https://everyinfra.com/en/blog/tiktok-shop-scraper-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3); it is a separate product system from Douyin Mall.

## FAQ

**Is there a Douyin product detail API?**

There are two kinds. The Douyin Shop open platform has `/product/detail`, which needs shop authorization and reads that shop's own products. EveryInfra's `douyin/product_detail` reads public products on Douyin Mall by `product_id` for $0.008 per call. It returns price, variant groups, specs, images, shipping, assurances and shop name. Parameters are on the [product detail API page](https://everyinfra.com/en/douyin-api/product_detail?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

**Can the Douyin Shop API read another shop's prices and variants?**

The shop platform docs say a developer must go through the authorization flow, with the shop's consent, to read products and orders. For self-use (merchant back-office) apps, the developer company and the shop must also be strongly related. We did not find a page about reading shops that did not authorize you. For another shop's public products, use public product data.

**Where does product_id come from?**

From `douyin/product_search` results, or from the number after `?id=` in a product link. The catalog says it is not a SKU ID, a promotion ID or a product title, so do not send `promotion_id` from search results.

**Is there a Douyin product detail API example in Python?**

Yes. The monitor script above calls both capabilities with requests, filters by leaf category and stores daily snapshots in SQLite. A single curl example for each capability is in the search and detail sections.

**What happens if I send productId?**

You get HTTP 422 with `code` set to `missing_param`. The body says `productId` is not a parameter and includes a correct request. You are not charged.

**How much does it cost to watch 200 products a day?**

Detail only is 200 × 30 × $0.008 = $48.00. With 20 keyword searches per day, 30 days cost $52.80.

**Can I get daily sales for a product?**

Yes, in `sales_trend` on each `douyin/product_search` row: daily units for the last 30 days. `douyin/product_detail` has only the "sold" snapshot (`sold_count`).

## Getting started

1. Create an API key in the [EveryInfra console](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart) and put it in the `EVERYINFRA_API_KEY` environment variable.
1. Read the free catalog at `https://api.everyinfra.com/api/v1/social/catalog?platform=douyin` to check the parameters and fields of `douyin/product_search` and `douyin/product_detail`.
1. Run the curl search above with a keyword you care about and pick `product_id` values whose leaf category matches.
1. Read product detail with `douyin/product_detail`. Parameters are on the [Douyin product detail API page](https://everyinfra.com/en/douyin-api/product_detail?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). You can try search on the [Douyin product search API page](https://everyinfra.com/en/douyin-api/product_search?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).
1. Put the monitor script in a daily scheduled job and estimate the monthly cost with the formula above. Prices are on [/pricing](https://everyinfra.com/app?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication).

Verification note: We checked this guide against four Douyin Shop open platform pages. They are the shop authorization guide, the self-use app authorization flow, the product API common parameter page and the product integration guide. We also checked it against the full text of China's price-marking rules and online trading supervision rules, all read on 2026-12-13. The 5 EveryInfra live calls and 1 deliberate 422 ran on 2026-12-13 between 00:12 and 00:35 SGT. We checked the unit price against the catalog again at 00:39 SGT. This article was written with AI assistance, and we checked each number and quote against the raw responses and source texts.

## References

1. Shop authorization guide (OAuth 2.0 flow), Douyin Shop open platform, updated 2024-02-25, read 2026-12-13: https://op.jinritemai.com/docs/guide-docs/133?docLabel=1
1. Self-use app shop authorization flow, Douyin Shop open platform, updated 2026-09-01, read 2026-12-13: https://op.jinritemai.com/docs/guide-docs/140/583
1. Product API page (common parameters), Douyin Shop open platform, updated 2023-01-03, read 2026-12-13: https://op.jinritemai.com/docs/api-docs/14/1382
1. Product integration guide, Douyin Shop open platform, updated 2023-08-15, read 2026-12-13: https://op.jinritemai.com/docs/guide-docs/201
1. /product/detail (search-engine snippet; the URL is under the Douyin Shop home-delivery docs path; parameter table not retrieved), Douyin Shop open platform, read 2026-12-13: https://op.jinritemai.com/daojia/doc/api-docs/14/56
1. Douyin Shop open platform home, read 2026-12-13: https://op.jinritemai.com/
1. Douyin Shop merchant back office, read 2026-12-13: https://fxg.jinritemai.com/
1. EveryInfra API catalog (full), read 2026-12-13: https://api.everyinfra.com/api/v1/social/catalog
1. EveryInfra API catalog (compact), read 2026-12-13 00:39 SGT: https://api.everyinfra.com/api/v1/social/catalog?compact=1
1. EveryInfra API catalog, Douyin, read 2026-12-13: https://api.everyinfra.com/api/v1/social/catalog?platform=douyin
1. Provisions on Clearly Marked Prices and Prohibition of Price Fraud (SAMR Order No. 56), Ministry of Justice of China website, in force 2022-07-01, read 2026-12-13: https://www.moj.gov.cn/pub/sfbgw/flfggz/flfggzbmgz/202305/t20230511_478601.html
1. Measures for the Supervision and Administration of Online Trading, Ministry of Justice of China website, in force 2021-05-01, read 2026-12-13: https://www.moj.gov.cn/pub/sfbgw/flfggz/flfggzbmgz/202104/t20210423_357848.html
1. RFC 9110 section 15.5.21, 422 Unprocessable Content, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21
1. RFC 9110 section 15.5.2, 401 Unauthorized, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2
1. RFC 9110 section 9.3.3, POST, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.3
1. RFC 6585 section 4, 429 Too Many Requests, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc6585.html#section-4
1. RFC 6750 section 2.1, Bearer tokens, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc6750.html#section-2.1
1. RFC 8259 section 6, Numbers, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc8259.html#section-6
1. RFC 8259 section 7, Strings, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc8259.html#section-7
1. RFC 3339 section 5.6, date and time format, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc3339.html#section-5.6
1. RFC 6749 section 4.1, authorization code grant, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc6749.html#section-4.1
1. RFC 3986 section 3.4, URI query, IETF, read 2026-12-13: https://www.rfc-editor.org/rfc/rfc3986.html#section-3.4
1. Python decimal module, Python docs, read 2026-12-13: https://docs.python.org/3/library/decimal.html
1. Python json module, Python docs, read 2026-12-13: https://docs.python.org/3/library/json.html
1. Python sqlite3 module, Python docs, read 2026-12-13: https://docs.python.org/3/library/sqlite3.html
1. Python zoneinfo module, Python docs, read 2026-12-13: https://docs.python.org/3/library/zoneinfo.html
1. Python csv module, Python docs, read 2026-12-13: https://docs.python.org/3/library/csv.html
1. Python statistics module, Python docs, read 2026-12-13: https://docs.python.org/3/library/statistics.html
1. Python time.sleep, Python docs, read 2026-12-13: https://docs.python.org/3/library/time.html#time.sleep
1. Python urllib.parse module, Python docs, read 2026-12-13: https://docs.python.org/3/library/urllib.parse.html
1. Python os.environ, Python docs, read 2026-12-13: https://docs.python.org/3/library/os.html#os.environ
1. requests, timeouts, Requests project, read 2026-12-13: https://requests.readthedocs.io/en/latest/user/advanced/#timeouts
1. requests, quickstart, Requests project, read 2026-12-13: https://requests.readthedocs.io/en/latest/user/quickstart/
1. requests repository, GitHub, read 2026-12-13: https://github.com/psf/requests
1. jq repository, GitHub, read 2026-12-13: https://github.com/jqlang/jq
1. Model Context Protocol specification 2025-06-18, read 2026-12-13: https://modelcontextprotocol.io/specification/2025-06-18
1. SQLite UPSERT, SQLite docs, read 2026-12-13: https://www.sqlite.org/lang_upsert.html
1. SQLite datatypes and type affinity, SQLite docs, read 2026-12-13: https://www.sqlite.org/datatype3.html
1. Number.MAX_SAFE_INTEGER, MDN, read 2026-12-13: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER
1. Python re module docs, Python, read 2026-12-13: https://docs.python.org/3/library/re.html
1. Python datetime module docs, Python, read 2026-12-13: https://docs.python.org/3/library/datetime.html

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Douyin Product Detail API: Price, Variants, Specs and Shop Data from Douyin Mall (2026)](https://everyinfra.com/en/blog/douyin-mall-product-detail-api). This article was written with AI assistance; numbers come from direct API runs and cited vendor references.*

Next step: Explore live payloads and USD rates on [Douyin API Capabilities](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) or jump straight to the [EveryInfra Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart).