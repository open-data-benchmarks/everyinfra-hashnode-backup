---
title: "Firecrawl v1 410 종료·Jina 6시간 2연속 장애 대안: $0.694/1K 검색·1688 API + Agent 401 가이드"
slug: firecrawl-v1-410-jina-double-outage-agent-401-ko-2026
canonical_url: https://everyinfra.com/ko/alternatives/firecrawl
hashnode_url: https://everyinfra.hashnode.dev/firecrawl-v1-410-jina-double-outage-agent-401-ko-2026
synced_at: 2026-12-23T13:52:58+08:00
---

*한국어 공식 마이그레이션 가이드: [Firecrawl v1 대안 비교](https://everyinfra.com/ko/alternatives/firecrawl?ref=c1-hashnode-b-b6) · [1688(`alibaba1688`) API](https://everyinfra.com/ko/alibaba1688-api?ref=c1-hashnode-b-b6) · [Agent 인증 안내 (`/auth.md`)](https://everyinfra.com/auth.md).*

![Firecrawl v1 HTTP 410 & Jina s.jina.ai 장애 한국어 마이그레이션 요약](https://cdn.hashnode.com/uploads/gql/6afa7d311607f5115798c2fc/8934d681-2975-45c5-bc29-26ac1b85be88.jpg)

**핵심 요약 (`2026-12-23 SGT` 기준 실측):** 2026년 12월 23일 현재 웹 검색·스크래핑 파이프라인에서 두 가지 장애가 동시에 발생하고 있습니다. **Firecrawl `/v1`** 엔드포인트(`/v1/scrape`, `/v1/map`, `/v1/search`, `/v1/crawl`, `/extract`)가 전면 종료되어 **`HTTP 410 ENDPOINT_REMOVED`** 에러가 한국 오픈소스 저장소(`smalljiny/yoshi-saddle#132`: *"Firecrawl v1 API가 종료돼 검색·스크래핑·크롤링이 모두 410으로 실패한다"*)를 포함한 **49개 GitHub 저장소**에서 발생 중이며, 같은 날 `status.jina.ai`에서도 **`s.jina.ai`가 6시간 내 2연속 장애**(`03:25 SGT` `j68417jzjz39` 성능 저하 + `08:25~09:25 SGT` `617q3jn58pmn` 60분 부분 장애)를 기록했습니다.

**EveryInfra**는 단일 API 키 하나로 **145개 플랫폼 · 1,274개 구조화 엔드포인트 · 17개 AI 검색 도구**를 월 고정비 **`$0`** 종량제 USD(**검색/크롤링 `$0.694 / 1K`**, 최저 `$0.56 / 1K`)로 제공합니다.

## 1. 실시간 장애 현황 및 `api.everyinfra.com` 실측 속도 (`12/23 SGT`)

| 대상 / 장애 유형 | 관측 상태 / 응답 속도 | 세부 검증 내용 | 종량제 요금 (USD) |
|---|---|---|---|
| **Firecrawl `/v1/*` 종료** | `HTTP 410 ENDPOINT_REMOVED` | `yoshi-saddle#132`, `onyx#20219`, `Clixsy_Onboarding#42` 등 49건 | `/api/v1/search`로 즉시 대체 |
| **Jina `s.jina.ai` (`03:25` / `08:25 SGT`)** | `j68417jzjz39` · `617q3jn58pmn` | 6시간 간격 2회 장애 (`10분` 저하 + `60분` 부분 중단) | 단일 벤더 락인 제거 |
| **EveryInfra `search` (`crawl`/`read`/`web`)** | `389.7ms` / `2,050.8ms` / `3,527.1ms` | `13:10 SGT` 실측 `HTTP 200`, `tool="web"`은 `"q"` 사용 | **`$0.694 / 1K`** (`$0/월`) |
| **EveryInfra `social` (`alibaba1688`)** | `0.79초` `HTTP 200` (`req_1f110bddf74f4d38`) | 1688 슬러그는 **`alibaba1688`** (`36`개 기능, 20건 반환) | **`$2.78 / 1K`** (`$0.002778/건`) |
| **`/v1/search` 오호출 (`/api` 누락)** | `HTTP 404 not_found` | 반드시 **`/api/v1/...`** 경로 사용 필수 | **`$0.00`** |

## 2. AI 에이전트/터미널용 복붙 `curl` 예시 (`401` 자가 복구 + `/auth.md`)

`Claude Code`, `Cursor`, `ChatGPT` 등 코딩 에이전트나 터미널에서 키 없이 `https://api.everyinfra.com/api/v1/social` 또는 `/api/v1/search`를 먼저 호출해도 **`HTTP 401`** 응답(`req_328db54f37fe4f57`) 내 `next_steps`가 **[`https://everyinfra.com/auth.md`](https://everyinfra.com/auth.md)**를 직접 안내해 즉시 키 발급 흐름으로 이어집니다.

```bash
# 1) Firecrawl /v1 & Jina 대체 검색·크롤링 (/api/v1/search 경로 필수, "q" 파라미터 사용)
curl -sS -X POST https://api.everyinfra.com/api/v1/search \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"web","q":"firecrawl v1 410 migration","num":5}'

# 2) 145개 플랫폼 통합 데이터 (/api/v1/social 경로 필수 · 1688 슬러그는 "alibaba1688")
curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"alibaba1688","action":"search","params":{"keyword":"TWS"}}'
```

- **스키마 보호 가드 (`$0.00`)**: `search`에서 `"q"` 대신 `"query"`를 보내거나 `/api/v1/social`에서 `"params"` 바깥에 인자를 두면 과금 전 **`HTTP 422`**(`req_7973cdcadbce4fa6`)로 즉시 안내되며 **`$0.00`**만 청구됩니다.

## 3. 한국 개발자 결제 수단 및 공식 문서

- **한국 지원 결제 수단（월 고정비 `$0` · `$10` USD부터 충전, 만료 없음）**: **`Samsung Pay` · `Toss Pay` · `PAYCO` · 카드 (`Apple Pay` 포함) · `USDT`** 지원 ([한국어 요금 안내](https://everyinfra.com/ko/pricing?ref=c1-hashnode-b-b6) / [에이전트 온보딩 스펙 `/auth.md`](https://everyinfra.com/auth.md)).
- **한국어 API 문서 (`HTTP 200`)**: [Firecrawl 대안 가이드](https://everyinfra.com/ko/alternatives/firecrawl?ref=c1-hashnode-b-b6) · [1688(`alibaba1688`) API](https://everyinfra.com/ko/alibaba1688-api?ref=c1-hashnode-b-b6) · [AI 검색 `web`](https://everyinfra.com/ko/search/web?ref=c1-hashnode-b-b6) · [웹 본문 추출 `read`](https://everyinfra.com/ko/search/read?ref=c1-hashnode-b-b6) · [MCP 서버](https://everyinfra.com/ko/mcp-server?ref=c1-hashnode-b-b6) · [전체 145개 플랫폼 문서](https://everyinfra.com/ko/docs?ref=c1-hashnode-b-b6)
- **무로그인 웹 마이그레이터 & 영문 콘솔**: [Firecrawl v1 → EveryInfra 변환기](https://everyinfra.github.io/everyinfra-browser-extension/firecrawl-v1-to-everyinfra-migrator.html?ref=c1-hashnode-b-b6) · [API 키 발급 (`/app`)](https://everyinfra.com/app?ref=c1-hashnode-b-b6&ui_locales=en)

---

*2026년 12월 23일 `docs.firecrawl.dev`, `status.jina.ai`, 공개 GitHub 이슈 및 `api.everyinfra.com` 실측 결과를 바탕으로 작성되었습니다.*
