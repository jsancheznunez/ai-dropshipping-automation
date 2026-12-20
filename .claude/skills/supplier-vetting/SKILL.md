---
name: supplier-vetting
description: "Vet and compare dropshipping suppliers with the weighted scorecard, sample orders and ongoing monitoring thresholds. Use when choosing, comparing or re-scoring a supplier."
---

# Supplier vetting and negotiation

Use this skill to pick reliable suppliers (source: `docs/02-suppliers-and-fulfillment.md` §1, §3). No authoritative standard exists; thresholds are **[heuristic]** except the TikTok-derived ones.

## Scorecard
| Criterion | Weight | Pass / strong | Auto-reject |
|---|---|---|---|
| Store feedback / rating | 15 | ≥95% / ≥97%; product ≥4.6 | <92% or product <4.3 |
| Orders / photo reviews | 10 | ≥500 orders & ≥50 reviews / ≥2,000 orders | <100 orders |
| Store age | 10 | ≥2 yrs / ≥4 yrs | <1 yr |
| Response time | 10 | <24h / <6h, coherent English | No reply in 48h |
| Processing (order → carrier scan) | 15 | ≤2 business days / same day | >3 days |
| Delivery to US (quoted and tested) | 15 | ≤10 days China DDP / ≤5 days US warehouse | >15 days |
| Tracking quality | 10 | Carrier updates within 48h; ≥95% valid | Untrackable |
| Sample order | 10 | Matches listing; packaging survives; no supplier branding | Defect or mismatch |
| Written policies | 5 | Free reship/refund on loss/damage | None |
| Compliance gate | — | UFLPA screen pass; CPC/GCC/FCC ID/MSDS as needed; true declared value | Any fail |

## Monitoring
Defect refunds ≤2% (warn 3%, delist 5%) **[heuristic]**; late shipment ≤4% and valid tracking ≥95% (TikTok targets). Re-score monthly.

## Platforms (Nov–Dec 2026 prices)
CJdropshipping ($0 platform fee, full public API, US warehouses); DSers (free / $19.90 / $49.90); AutoDS ($26.90 / $39.90 / $66.90 monthly + $9.90 auto-order); Zendrop (Free / $49 / $79, plan structure conflicts); Spocket ($39.99–299.99). Verify before recommending.

## Negotiation
Ask for: bulk price into their US warehouse once validated, custom packaging/inserts, written reship/refund terms, and a per-SKU DDP quote that passes the duty sanity check (`customs-and-landed-cost`).

## Output
Scored comparison of ≥2 suppliers with evidence links, the pick, sample plan, and risks.

---
Skill B5 in `docs/expert-roster.md`. Lead: `sourcing-specialist`. Used by: `sourcing-specialist`, `logistics-fulfillment-advisor`, `trade-customs-advisor`, `unit-economics-analyst`.
