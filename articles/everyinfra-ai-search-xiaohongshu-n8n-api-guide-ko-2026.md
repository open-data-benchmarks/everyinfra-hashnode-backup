---
title: "s.jina.ai 장애·Exa $4/1K·DataXAPI $20/1K 대안: EveryInfra AI 검색($0.694/1K) & 샤오홍슈($5.56/1K) API"
slug: everyinfra-ai-search-xiaohongshu-n8n-api-guide-ko-2026
canonical_url: https://everyinfra.com/ko/xiaohongshu-api
hashnode_url: https://everyinfra.hashnode.dev/everyinfra-ai-search-xiaohongshu-n8n-api-guide-ko-2026
synced_at: 2026-12-23T10:45:06+08:00
---

*한국어 공식 문서 (`HTTP 200`): [EveryInfra API 문서](https://everyinfra.com/ko/docs?ref=c1-hashnode-c-b5) · [샤오홍슈 API](https://everyinfra.com/ko/xiaohongshu-api?ref=c1-hashnode-c-b5) · [AI 검색 도구](https://everyinfra.com/ko/search/web?ref=c1-hashnode-c-b5) · [요금제(USD)](https://everyinfra.com/ko/pricing?ref=c1-hashnode-c-b5)*

**핵심 요약 (`2026-12-23` 검증):** 최근 `status.jina.ai`에서 `s.jina.ai` 장애가 12월 18일~23일 사이 4차례 발생했으며, 12월 23일 `08:25~09:25 SGT` 60분 부분 장애(`617q3jn58pmn`)로 싱글 벤더 의존 파이프라인의 리스크가 부각되었습니다. 또한 **Exa.ai**(`exa.ai/pricing`)는 Developer 플랜에서 검색 **`$4/1K`**(`Auto $7`, `Deep $12`), ZDR 기능은 Growth **`$1,000/월`**이 필요하며, **DataXAPI**(`dataxapi.com/pricing/`)는 **샤오홍슈(RedNote)** 댓글/검색을 **`$20.00/1K`**(`PGY $40/1K`)로 과금합니다. **EveryInfra**는 단일 Bearer API 키 하나로 **145개 플랫폼 · 1,274개 엔드포인트 · 17개 AI 검색 도구**를 월 고정비 **`$0`** 종량제 USD(최저 `$0.56/1K`, 검색/읽기 **`$0.694/1K`**, 샤오홍슈 21개 핵심 메서드 **`$5.56/1K`**)로 제공합니다.

## 1. 주요 API 요금 및 안정성 비교 (`2026-12-23` 기준)

| 항목 | 경쟁 서비스 공개 요금 | EveryInfra (`$0/월` 종량제 USD) | 비고 |
|---|---|---|---|
| **AI 웹 검색 / 본문 추출** | Exa Lite `$4.00/1K` (Deep `$12/1K`, ZDR `$1,000/월`) | **`$0.6944 / 1K`** (`web`·`read`·`crawl` 동일) | 최대 `5.76배` 이상 절감 |
| **샤오홍슈 검색 / 댓글 API** | DataXAPI `$20.00 / 1K` (`$0.0200/page`) | **`$5.556 / 1K`** (`21`개 sync 메서드) | **`3.6배` 저렴 (`-72%`)** |
| **영상 자막 / SNS 최저가** | 별도 프록시·서명 관리 필요 | **`$0.56 / 1K`**부터 (YouTube/TikTok 등) | 145개 플랫폼 통합 |
| **노코드 / AI 에이전트 연동** | 개별 HTTP 래핑 필요 | **공식 검증 `n8n` 노드 `0.2.3`** & HTTPS MCP | 키별 USD 지출 상한 설정 |

## 2. 실서버 검증 파이썬 예제 (`HTTP 200` / `422` `$0.00` 가드)

2026년 12월 23일 실측 결과: `xiaohongshu/search`는 **`0.62초`**(`req_6aa115d64bf84c1a`, `17`건, `$0.005556`), `search tool="web"`은 `q` 파라미터 누락 시 **`HTTP 422 ($0.00)`**(`req_5371c3f88a6c4c9a`), 정상 호출은 `HTTP 200` (`$0.000694`)으로 처리되었습니다.

```python
import os
import requests

H = {
    "Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}",
    "Content-Type": "application/json",
}

# 1) AI 검색 API ($0.6944 / 1K USD)
web = requests.post(
    "https://api.everyinfra.com/api/v1/search",
    headers=H,
    json={"tool": "web", "q": "korean cosmetics trend 2026", "num": 10},
    timeout=30,
).json()

# 2) 샤오홍슈(RedNote) 키워드 노트 검색 ($5.556 / 1K USD)
xhs = requests.post(
    "https://api.everyinfra.com/api/v1/social/xiaohongshu/search",
    headers=H,
    json={"keyword": "올리브영 추천", "sort": "most_commented"},
    timeout=45,
).json()
print("search rows:", len(web.get("results") or []), "xhs rows:", len(xhs.get("results") or []))
```

## 3. 한국어 공식 문서 및 n8n 공식 노드 링크

- **한국어 API 가이드**: [전체 145개 플랫폼 문서](https://everyinfra.com/ko/docs?ref=c1-hashnode-c-b5) · [샤오홍슈 API](https://everyinfra.com/ko/xiaohongshu-api?ref=c1-hashnode-c-b5) · [AI 검색 (`web`)](https://everyinfra.com/ko/search/web?ref=c1-hashnode-c-b5) · [페이지 읽기 (`read`)](https://everyinfra.com/ko/search/read?ref=c1-hashnode-c-b5)
- **MCP & 노코드**: [Hosted HTTPS MCP](https://everyinfra.com/ko/mcp-server?ref=c1-hashnode-c-b5) · [n8n 공식 통합 페이지 (`0.2.3`)](https://n8n.io/integrations/everyinfra/) · [YouTube 튜토리얼](https://www.youtube.com/watch?v=cTf6dlsvXG0)
- **요금 및 콘솔**: [USD 종량제 안내](https://everyinfra.com/ko/pricing?ref=c1-hashnode-c-b5) · [영문 셀프서브 콘솔 (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-c-b5&ui_locales=en)

---

*2026년 12월 23일 기준 `exa.ai/pricing`, `dataxapi.com/pricing/`, `status.jina.ai`, `api.everyinfra.com` 실측 데이터를 바탕으로 작성되었습니다.*
