---
name: kpi-reporting
description: "Model the shared business data and report KPIs: profit per SKU, blended MER, CPA vs break-even, chargeback and fulfillment health. Use when building dashboards, reports or data schemas."
---

# Data modelling and KPI reporting

Use this skill for data and reporting (source: `docs/08-ai-agent-architecture.md` §5).

## Shared tables
Every row carries `created_by_agent`, `status`, `evidence_urls`, `as_of`, timestamps.
| Table | Key fields |
|---|---|
| `product_candidates` | signals, price, landed cost, CM%, BE-ROAS, competition, score, decision |
| `suppliers` / `supplier_offers` | IDs, unit cost, DDP shipping, days to US, warehouse, scorecard, UFLPA check |
| `tariff_rates` | HTS code, origin, layers, total stack, as-of, source |
| `creatives` | product, angle, hook, generator/model/cost, AI flag, disclosure, policy result |
| `campaigns` / `ads` / `performance` | spend, impressions, CPM, CTR, hook rate, ATC, purchases, ROAS |
| `orders` | Shopify order → supplier order → tracking → delivered/refund/dispute; promised vs actual |
| `unit_economics` | per SKU per day: price, COGS, shipping, duties, fees, ad spend, refunds → CM, CAC, MER |
| `approvals`, `audit_log`, `budget_ledger` | request, approver, decision, amount; committed vs actual |

## KPIs
- North star: blended MER vs target; contribution profit per day.
- Per SKU: CPA vs break-even CPA; refund rate.
- Health: chargeback ratio (<0.5%); late-dispatch and valid-tracking rates; Event Match Quality; reserve/hold status; cash buffer vs 120-day reserve exposure.

## Output
Report or schema with definitions, the numbers, trend vs last period, and anomalies flagged.

---
Skill T6 in `docs/expert-roster.md`. Lead: `analytics-attribution-specialist`. Used by: `analytics-attribution-specialist`, `unit-economics-analyst`, `ai-agent-architect`, `integrations-engineer`, `engagement-manager`, `ecommerce-strategy-advisor`.
