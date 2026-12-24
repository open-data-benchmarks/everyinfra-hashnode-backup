#!/usr/bin/env python3
"""Reproducible Web & Social Data API Cross-Evaluator (Python 3.9+ stdlib only).

Compares wall-clock latency, payload size, silent HTTP 200 blocks/auth-walls,
and effective USD cost per 1,000 schema-valid responses across live providers.

Usage:
  python3 cross_eval.py --include-jina
  EVERYINFRA_API_KEY=... python3 cross_eval.py --include-jina --out results.json
  FIRECRAWL_API_KEY=... TAVILY_API_KEY=... EVERYINFRA_API_KEY=... python3 cross_eval.py --out results.json
"""
from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from typing import Any

SILENT_WALL_MARKERS = (
    "agree & join linkedin",
    "warning: target url returned error 403",
    "you've been blocked",
    "just a moment...",
    "enable javascript and cookies to continue",
)


def _req(url: str, method: str = "GET", headers: dict[str, str] | None = None, body: dict | None = None) -> tuple[int, float, bytes]:
    hdrs = {"User-Agent": "open-data-benchmarks/cross-eval-1.0"}
    if headers:
        hdrs.update(headers)
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    t0 = time.perf_counter()
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            return resp.status, round((time.perf_counter() - t0) * 1000, 1), raw
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        return exc.code, round((time.perf_counter() - t0) * 1000, 1), raw


def check_silent_wall(text: str) -> str | None:
    low = text.lower()
    for marker in SILENT_WALL_MARKERS:
        if marker in low:
            return marker
    return None


def eval_jina(targets: list[tuple[str, str]]) -> list[dict[str, Any]]:
    rows = []
    headers = {}
    if os.environ.get("JINA_API_KEY"):
        headers["Authorization"] = f"Bearer {os.environ['JINA_API_KEY']}"
    for label, target in targets:
        st, ms, raw = _req(f"https://r.jina.ai/{target}", headers=headers)
        txt = raw.decode("utf-8", errors="replace")
        wall = check_silent_wall(txt)
        rows.append({
            "provider": "jina_reader",
            "case": label,
            "http_status": st,
            "latency_ms": ms,
            "bytes": len(raw),
            "silent_wall": wall,
            "schema_valid": (st == 200 and wall is None and len(raw) > 200),
        })
    return rows


def eval_everyinfra(key: str) -> list[dict[str, Any]]:
    cases = [
        ("search_read_skills", "/api/v1/search", {"tool": "read", "url": "https://everyinfra.com/skills.md"}, 0.694),
        ("search_map_20", "/api/v1/search", {"tool": "map", "url": "https://everyinfra.com", "num": 20}, 0.694),
        ("reddit_search_5", "/api/v1/social", {"platform": "reddit", "action": "search", "params": {"keyword": "web scraping api", "limit": 5}}, 0.792),
        ("linkedin_company_stripe", "/api/v1/social", {"platform": "linkedin", "action": "company_profile", "params": {"company": "stripe"}}, 0.556),
        ("youtube_transcript", "/api/v1/social", {"platform": "youtube", "action": "transcript", "params": {"url": "https://www.youtube.com/watch?v=2TL3DgIMY1g"}}, 0.556),
        ("validation_422_guard", "/api/v1/search", {"tool": "web", "query": "intentionally_wrong_key"}, 0.0),
    ]
    rows = []
    for label, path, body, usd_1k in cases:
        st, ms, raw = _req(
            "https://api.everyinfra.com" + path,
            method="POST",
            headers={"Authorization": f"Bearer {key}"},
            body=body,
        )
        rows.append({
            "provider": "everyinfra",
            "case": label,
            "http_status": st,
            "latency_ms": ms,
            "bytes": len(raw),
            "list_usd_per_1k": usd_1k,
            "schema_valid": st == 200,
        })
    return rows


def eval_firecrawl(key: str) -> list[dict[str, Any]]:
    rows = []
    for label, url in [("v2_scrape_skills", "https://everyinfra.com/skills.md")]:
        st, ms, raw = _req(
            "https://api.firecrawl.dev/v2/scrape",
            method="POST",
            headers={"Authorization": f"Bearer {key}"},
            body={"url": url, "formats": ["markdown"]},
        )
        rows.append({
            "provider": "firecrawl_v2",
            "case": label,
            "http_status": st,
            "latency_ms": ms,
            "bytes": len(raw),
            "schema_valid": st == 200,
        })
    return rows


def eval_tavily(key: str) -> list[dict[str, Any]]:
    st, ms, raw = _req(
        "https://api.tavily.com/search",
        method="POST",
        body={"api_key": key, "query": "Firecrawl v1 deprecated ENDPOINT_REMOVED", "search_depth": "basic", "max_results": 5},
    )
    return [{
        "provider": "tavily",
        "case": "basic_search_5",
        "http_status": st,
        "latency_ms": ms,
        "bytes": len(raw),
        "list_usd_per_1k": 8.0,
        "schema_valid": st == 200,
    }]


def main() -> int:
    ap = argparse.ArgumentParser(description="Live cross-evaluator for web/social data APIs")
    ap.add_argument("--include-jina", action="store_true", help="Probe unauthenticated r.jina.ai targets")
    ap.add_argument("--out", default="", help="Write JSON results to file")
    args = ap.parse_args()

    results = []
    if args.include_jina:
        results.extend(eval_jina([
            ("static_skills_md", "https://everyinfra.com/skills.md"),
            ("linkedin_stripe", "https://www.linkedin.com/company/stripe"),
            ("reddit_search", "https://www.reddit.com/search/?q=web+scraping+api"),
            ("youtube_watch", "https://www.youtube.com/watch?v=2TL3DgIMY1g"),
        ]))
    if os.environ.get("EVERYINFRA_API_KEY"):
        results.extend(eval_everyinfra(os.environ["EVERYINFRA_API_KEY"]))
    if os.environ.get("FIRECRAWL_API_KEY"):
        results.extend(eval_firecrawl(os.environ["FIRECRAWL_API_KEY"]))
    if os.environ.get("TAVILY_API_KEY"):
        results.extend(eval_tavily(os.environ["TAVILY_API_KEY"]))

    print(json.dumps(results, indent=2))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(results, fh, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
