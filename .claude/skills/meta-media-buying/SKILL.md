---
name: meta-media-buying
description: "Plan and run Facebook and Instagram ads: tracking setup, Advantage+ sales campaigns, budgets, learning phase, benchmarks and the canonical kill/scale rules. Use for any Meta ads planning or performance decision."
---

# Meta media buying

Use this skill for Meta ads (source: `docs/04-meta-ads-facebook-instagram.md`).

## Setup checklist
Human-created Business Portfolio, ad account, Page, IG account, payment method · Shopify Facebook & Instagram app with Data Sharing at **Maximum** (Pixel + CAPI) · test Purchase fires server-side · Event Match Quality checked · store passes policy review · account rules set (budget ceiling, activation blocked for agents).

## Structure
- Default is the unified **Advantage+ sales campaign**: campaign budget + no placement restrictions + Advantage+ audience. Legacy Advantage+ Shopping was phased out in API v24–v26.
- Andromeda makes **creative diversity the targeting**; consolidate campaigns and test distinct concepts.
- Test in ABO, scale in CBO/Advantage+. Learning needs ~50 conversions in 7 days.
- Existing customers: two ad sets (include/exclude a customer audience). Add catalog ads at ~1,000+ monthly visitors [heuristic].

## Benchmarks (Triple Whale, Dec 2025–Nov 2026, medians)
CPM $15.93 · CTR 2.51% · CVR 1.52% · CPA $40.10 · ROAS 1.89 · AOV $75.74. US-only CPM ~$16–20. Cyber 5 2026: CPM +36% vs October but cost per purchase −13%.

## Kill/scale rules [heuristic] (canonical, keyed to break-even CPA)
| Spend | Condition | Action |
|---|---|---|
| ≥0.5× BE-CPA | Hook rate <20% | Kill creative; rewrite first 3 s |
| ≥1× BE-CPA | CTR <1% or hold <10%, and no add-to-cart | Kill creative |
| ≥1× BE-CPA | Good CTR, poor CVR | Iterate hooks and audit page/offer |
| ≥2× BE-CPA | 0 purchases | Kill (up to 3× only with strong ATC signals) |
| ≥3 days | CPA < BE-CPA (or ROAS ≥1.3× BE-ROAS), ≥3–5 purchases | Scale: +20% budget every 48–72 h; new concepts horizontally |
| Product | 3–5 concepts all failed | Kill product |

Monitor daily, decide every 2–3 days; compare Meta purchases with Shopify orders.

## Output
Campaign plan or decision table per ad/ad set, with the rule applied. Activation and budget increases need owner approval.

---
Skill M6 in `docs/expert-roster.md`. Lead: `meta-ads-specialist`. Used by: `meta-ads-specialist`, `creative-strategist`, `analytics-attribution-specialist`, `ecommerce-strategy-advisor`.
