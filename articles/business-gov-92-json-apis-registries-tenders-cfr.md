---
title: "Business & Gov JSON APIs: 92 Endpoints Across 6 Registries ($0.56/1K)"
slug: business-gov-92-json-apis-registries-tenders-cfr
canonical_url: standalone
hashnode_url: https://everyinfra.hashnode.dev/business-gov-92-json-apis-registries-tenders-cfr
synced_at: 2026-12-24T04:04:40+08:00
---

*AI-Assisted Disclosure: Written with AI assistance; catalog counts, endpoint signatures, and live Dec 24, 2026 probes were checked prior to publication.*

Integrating government filings, corporate registries, procurement awards, and regulatory dockets usually means maintaining half a dozen bespoke HTML parsers, XML feeds, and pagination quirks across US, UK, and EU portals.

EveryInfra's **Business & government** category bundles **`92` structured JSON endpoints across `6` platforms** (`company_data`, `company_registry`, `economic_data`, `gov_contracts`, `us_regulations`, and `vehicle_data`) inside a **`176` platforms / `1,784`-capability catalog across `11` categories + `17` AI search tools** — all behind one Bearer key starting at **`$0.56 / 1K` (`$0.000556` per call)** with a **`$0/mo` base**.

- **Instant No-Signup Key (`$10 USD` min)**: [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-bizgov-hn-b1)
- **Live Interactive Demos (3 free runs/day)**: [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-bizgov-hn-b1)
- **Autonomous Agent Onboarding**: [everyinfra.com/auth.md](https://everyinfra.com/auth.md)
- **Browse Business & Gov Marketplace**: [everyinfra.com/en/market/business-data](https://everyinfra.com/en/market/business-data?ref=c1-bizgov-hn-b1)

## 1. Platform Breakdown (`6` Platforms · `92` Capabilities)

| Platform Slug | Capabilities | What It Covers | Direct Landing Page |
|---|---:|---|---|
| `company_registry` | `19` | Search, company detail, officers, charges, filings, registration authorities | [Company Registry API](https://everyinfra.com/en/company-registry-api?ref=c1-bizgov-hn-b1) |
| `us_regulations` | `20` | Federal Register search, document detail, public inspection, open comments, presidential docs | [US Regulations API](https://everyinfra.com/en/us-regulations-api?ref=c1-bizgov-hn-b1) |
| `vehicle_data` | `19` | VIN decode, batch VIN decode, NHTSA safety & recall summary, WMI decode, makes | [Vehicle Data API](https://everyinfra.com/en/vehicle-data-api?ref=c1-bizgov-hn-b1) |
| `gov_contracts` | `15` | US federal awards, EU tenders/awards, UK tenders, grants, spending by agency/state | [Gov Contracts API](https://everyinfra.com/en/gov-contracts-api?ref=c1-bizgov-hn-b1) |
| `economic_data` | `15` | World Bank indicators/countries/topics, EU inflation feeds | [Economic Data API](https://everyinfra.com/en/economic-data-api?ref=c1-bizgov-hn-b1) |
| `company_data` | `4` | Firmographic domain enrich (`$0.010403`), peers (`$0.02`), keyword search, brand search (`$0.000556`) | [Company Data API](https://everyinfra.com/en/company-data-api?ref=c1-bizgov-hn-b1) |

## 2. Live Dec 24, 2026 Verified Gateway Probes

Every probe below ran directly against `POST https://api.everyinfra.com/api/v1/social` on December 24, 2026:

- **`company_registry` · `detail` (missing `company_id`)**: `HTTP 422 missing_param` in **`161.3 ms`** (`$0.00` billed — pre-execution schema guard before routing)
- **`vehicle_data` · `vin_decode` (`1HGCM82633A004352`)**: `HTTP 200` in **`986.2 ms`**, `1,874 B`, **`$0.000556`** (`$0.556 / 1K`)
- **`company_data` · `brand_search` (`Stripe`)**: `HTTP 200` in **`1,224.9 ms`**, `1,247 B`, **`$0.000556`** (`$0.556 / 1K`, `rows_per_unit: 10`)
- **`economic_data` · `world_bank_countries`**: `HTTP 200` in **`1,262.1 ms`**, `25,105 B`, **`$0.002`** (`$2.00 / 1K`)
- **`us_regulations` · `document_detail` (`2024-28121`)**: `HTTP 200` in **`1,376.1 ms`**, `2,530 B`, **`$0.001111`** (`$1.111 / 1K`)

## 3. Minimal Python Pipeline (`urllib.request`, Zero Dependencies)

```python
import json
import os
import urllib.request

API_KEY = os.environ["EVERYINFRA_API_KEY"]

def call_business_api(platform: str, action: str, params: dict) -> dict:
    req = urllib.request.Request(
        "https://api.everyinfra.com/api/v1/social",
        data=json.dumps({"platform": platform, "action": action, "params": params}).encode(),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "everyinfra-bizgov/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

brand = call_business_api("company_data", "brand_search", {"keyword": "Stripe"})
vin = call_business_api("vehicle_data", "vin_decode", {"vin": "1HGCM82633A004352"})
reg = call_business_api("us_regulations", "document_detail", {"document_number": "2024-28121"})
print(len(json.dumps(brand)), len(json.dumps(vin)), len(json.dumps(reg)))
```

Before wiring production cron jobs, test live API chains interactively on [everyinfra.com/en/built](https://everyinfra.com/en/built?ref=c1-bizgov-hn-b1) (`3` free runs/day, no sign-up) or issue a non-expiring Bearer key starting at `$10 USD` via [everyinfra.com/en/prepaid](https://everyinfra.com/en/prepaid?ref=c1-bizgov-hn-b1) or [everyinfra.com/auth.md](https://everyinfra.com/auth.md).
