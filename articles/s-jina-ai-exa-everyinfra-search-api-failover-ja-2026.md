---
title: "s.jina.ai障害（12/23 60分停止）・Exa $4/1Kの代替：EveryInfra 17種AI検索API（$0.694/1K）"
slug: s-jina-ai-exa-everyinfra-search-api-failover-ja-2026
canonical_url: https://everyinfra.com/ja/blog/jina-reader-ai-api-pricing-alternatives
hashnode_url: https://everyinfra.hashnode.dev/s-jina-ai-exa-everyinfra-search-api-failover-ja-2026
synced_at: 2026-12-23T10:44:57+08:00
---

*日本語公式詳細：[Jina Reader API料金比較・代替ガイド](https://everyinfra.com/ja/blog/jina-reader-ai-api-pricing-alternatives?ref=c1-hashnode-b-b5) · [Xiaohongshu 3分ガイド](https://everyinfra.com/ja/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-b-b5)*

**結論（2026年12月23日検証）：** `status.jina.ai` の公開障害履歴では、`2026年12月18日〜23日` の間に `s.jina.ai` で4件の障害が発生し、特に12月23日 `08:25〜09:25 SGT`（`617q3jn58pmn`）では60分間の部分停止（`0.00%` 復旧前はエラー率 `17.85%`・P99 `6,173ms`）が記録されました。また、**Exa**（`exa.ai/pricing`）は Developer で **`$4.00〜$12.00 / 1K`**、Zero Data Retention（ZDR）には Growth **`$1,000/月`** が必要です。**EveryInfra**（**176 プラットフォーム / 1,784機能 / 17種のAI検索ツール**）は、月額固定費 **`$0`**・従量制USD決済で `POST /api/v1/search`（`web`/`read`/`crawl`）を **`$0.6944 / 1K`** で提供しています。

## 1. 価格と可用性の比較（12月23日実測）

| APIサービス | 検索・読取単価 | 月額最低固定費 | 障害耐性・パラメータ保護 |
|---|---|---|---|
| **`s.jina.ai`** | トークン課金 | 従量制 | 12/18〜12/23 に4件の稼働低下記録 |
| **Exa.ai** (`exa.ai/pricing`) | Lite **`$4/1K`**・Auto `$7/1K`・Deep `$12/1K` | Growth **`$1,000/月`** でZDR対応 | 上限管理はダッシュボード単位 |
| **EveryInfra `search`** | **`$0.6944 / 1K`**（`web`/`read`/`crawl`一律） | **`$0 / 月`**（`$10` USD〜、有効期限なし） | パラメータ誤り `HTTP 422` は **`$0.00`** |

## 2. 本番検証済みリクエスト例（`POST /api/v1/search`）

実環境で非キャッシュ実測（`2026-12-23 10:40 SGT`）：`"query"` を渡した場合は `HTTP 422`（`req_5371c3f88a6c4c9a`, `$0.00`, `did_you_mean: ["q"]`）で即座に保護され、正しい `"q"` 指定で `HTTP 200`（`req_5ba038e8f4564844`, `10`件, `$0.000694`）が返却されました。

```python
import os
import requests

headers = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}

# AI検索 ($0.6944 / 1K)
res_web = requests.post(
    "https://api.everyinfra.com/api/v1/search",
    headers=headers,
    json={"tool": "web", "q": "AI 検索 API 比較 2026", "num": 10},
    timeout=25,
).json()

# Webページ Markdown抽出 ($0.6944 / 1K)
res_read = requests.post(
    "https://api.everyinfra.com/api/v1/search",
    headers=headers,
    json={"tool": "read", "url": "https://everyinfra.com/ja/docs"},
    timeout=25,
).json()
```

## 3. n8n公式認定ノード & 日本語ドキュメント

- **検索API仕様**：[search/web（日本語）](https://everyinfra.com/ja/search/web?ref=c1-hashnode-b-b5) · [search/read（日本語）](https://everyinfra.com/ja/search/read?ref=c1-hashnode-b-b5) · [MCPサーバー](https://everyinfra.com/ja/mcp-server?ref=c1-hashnode-b-b5)
- **SNS・ECデータ（最安 `$0.56/1K`〜）**：[Xiaohongshu API 3分ガイド](https://everyinfra.com/ja/guides/xiaohongshu-api-3-minute-quickstart?ref=c1-hashnode-b-b5) · [n8n公式連携（`0.2.3`）](https://n8n.io/integrations/everyinfra/) · [解説動画](https://www.youtube.com/watch?v=cTf6dlsvXG0)
- **ドキュメント・コンソール**：[API仕様書 (`145`サイト)](https://everyinfra.com/ja/docs?ref=c1-hashnode-b-b5) · [料金表（USD）](https://everyinfra.com/ja/pricing?ref=c1-hashnode-b-b5) · [APIキー発行（英語UIコンソール）](https://everyinfra.com/app?ref=c1-hashnode-b-b5&ui_locales=en)

---

*2026年12月23日時点の `status.jina.ai`・`exa.ai/pricing`・`api.everyinfra.com` 実測値に基づき作成しました。*
