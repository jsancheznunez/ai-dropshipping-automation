---
name: pricing-and-offers
description: "Set retail price, compare-at price, bundles and quantity breaks for a dropshipped product. Use when choosing a price point, building an offer, or raising average order value."
---

# Pricing and offer design

Use this skill to turn landed cost into a price and an offer customers accept, without breaking pricing law.

## Rules
- Price at **≥3× duty-inclusive landed cost**; CM% ≥50% target, reject below 40% (`docs/07-legal-tax-and-unit-economics.md` §8).
- Sweet spot **$25–80**; avoid products under $20 unless bundled **[heuristic]** (`docs/01-product-research.md` §3).
- Push AOV to ≥$50–60 with bundles and quantity breaks **[heuristic]**. Shopify average AOV is $111 (Littledata, Nov 2026) (`docs/06-shopify-store.md` §4).
- Build free shipping into the price or use a clear threshold; extra costs cause 40% of cart abandonment (Baymard) (`docs/06-shopify-store.md` §2).
- Show "duties included". 62% of US shoppers abandon over surprise customs charges (`docs/02-suppliers-and-fulfillment.md` §2).
- A compare-at ("was") price needs a genuine prior price offered for a substantial period. No fake timers or false scarcity (FTC Deceptive Pricing Guides, `docs/07-legal-tax-and-unit-economics.md` §4).
- AI-channel checkout on Google, Copilot and Meta excludes bundles, so keep single-unit SKUs too (`docs/06-shopify-store.md` §6).
- For tariff-exposed China goods, keep ~7.5 points of headroom for the proposed excess-capacity duty (`docs/02-suppliers-and-fulfillment.md` §5).

## Procedure
1. Get landed cost and CM from the `unit-economics` skill.
2. Propose 2–3 price points and an offer structure (single, 2-pack, 3-pack) with the CM% of each.
3. Check each against the gates and the Amazon/Walmart price: reject if the same item sells at ≤ landed cost × 1.5.
4. Recommend one offer and the evidence for it.

## Output
Price table with CM% per offer, the recommended offer, and any FTC pricing risks.

---
Skill B2 in `docs/expert-roster.md`. Lead: `unit-economics-analyst`. Used by: `unit-economics-analyst`, `ecommerce-strategy-advisor`, `product-research-analyst`, `conversion-optimization-specialist`, `brand-copywriter`, `retention-marketing-specialist`.
