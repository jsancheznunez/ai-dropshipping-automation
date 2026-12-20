---
name: unit-economics
description: "Calculate contribution margin, break-even ROAS and CPA, target ROAS and MER for a dropshipping SKU. Use whenever a product, price, ad budget or channel decision depends on whether an order makes money."
---

# Unit economics modelling

Use this skill to decide whether a SKU can make money after ads. It is the canonical economics model for the whole team (source: `docs/07-legal-tax-and-unit-economics.md` §8).

## Formula
```
P   = retail price (incl. shipping charged)
C   = supplier product cost
S   = supplier DDP shipping to the US customer (should already contain duty)
D   = duties = declared value × tariff stack (only if NOT already in S)
F   = payment fee = P × 2.9% + $0.30 (Shopify Payments, Basic plan)
T   = Shopify Tax fee = P × 0.35% (only after $100k US sales/yr)
A   = apps/tools per order = monthly SaaS ÷ monthly orders
R   = refund/chargeback allowance = P × refund_rate + $15 × chargeback_rate
X   = marketplace fees (TikTok Shop: referral 6–8% + affiliate 10–20%); 0 for Shopify web orders
CM  = P − (C + S + D + F + T + A + R + X)
CM% = CM / P
Break-even ROAS = 1 / CM%        Break-even CPA = CM
Target ROAS for net margin m = 1 / (CM% − m)
Min daily Meta budget to exit learning ≈ target CPA × 50 / 7
Blended MER = Shopify revenue / total ad spend
Net profit/month = orders × (CM − actual CPA) − fixed costs
```

## Procedure
1. Collect inputs with their source and date. Get duty from the customs skill (`customs-and-landed-cost`) if the DDP quote doesn't include it.
2. Model refunds at 3–10% (default 5%) **[heuristic]**. For TikTok Shop, model the referral fee at **8%** (6% vs 8% is unresolved).
3. Compute CM, CM%, break-even ROAS and CPA, and target ROAS for a 15% net margin.
4. Compare to the pricing gates below and to the median Meta ROAS of **1.89** (Triple Whale, Dec 2025–Nov 2026; use as a conservative prior).
5. Run a sensitivity check: price −10%, CPA +25%, duty layer raised to the proposed 20% for China goods.

## Gates (duty-inclusive landed cost = C+S+D)
| Metric | Reject | Watch | Target |
|---|---|---|---|
| Retail ÷ landed | <2.5× | 2.5–3× | ≥3× (≥4× ideal) |
| CM% before ads | <40% | 40–50% | ≥50% |
| Break-even ROAS | >2.5 | 2.0–2.5 | ≤2.0 |

Worked example from the research: $39.99 price, $8 product, $6 DDP shipping, $3 duty, $1.46 fees, $1 apps, $2 refunds → CM $18.53 (46.3%), break-even ROAS 2.16×, ROAS ≈3.2× for a 15% net margin.

## Output
A table of inputs (with source/date), CM, CM%, break-even ROAS/CPA, target ROAS, the gate verdict and the sensitivity results. Label assumptions.

---
Skill B1 in `docs/expert-roster.md`. Lead: `unit-economics-analyst`. Used by: `unit-economics-analyst`, `ecommerce-strategy-advisor`, `product-research-analyst`, `sourcing-specialist`, `trade-customs-advisor`, `meta-ads-specialist`, `tiktok-specialist`, `analytics-attribution-specialist`, `payments-risk-advisor`.
