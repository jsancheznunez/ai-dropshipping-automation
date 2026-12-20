---
name: product-evaluation-scoring
description: "Score a product candidate with Gate 0 hard filters and the 100-point rubric, then decide test, watch or reject. Use when judging whether a product is a winner worth testing."
---

# Product evaluation and scoring

Use this skill to judge product candidates consistently (source: `docs/01-product-research.md` §3, §6). The weights and thresholds are **[heuristic]** and should be tuned with outcome data.

## Gate 0 — any fail means reject
Restricted category (blocklist) · battery/RF without FCC/UL docs · weight >2 kg or fragile · CPSC recall hit · Meta/TikTok ad-policy conflict · CM% <40% on duty-inclusive landed cost · supplier delivery to the US >12 days, or no US-warehouse option for products under $25 · supplier on the UFLPA Entity List.

## Rubric (100 points)
| Dimension | Pts | Guide |
|---|---|---|
| Demand signals | 25 | Meta ≥3 ads across ≥2 advertisers, oldest ≥30 days (10); TikTok Shop GMV rising 7d & 30d, ≥5 creators (8); Google Trends 12-month slope ≥0, not a spike (4); Amazon BSR/Movers presence (3) |
| Unit economics | 25 | Retail ÷ landed ≥4× (25), 3–4× (18), 2.5–3× (8), <2.5× (0); break-even ROAS ≤2.0 for full points |
| Competition | 15 | <~20 Meta advertisers for the exact product; not on Amazon/Walmart below 1.5× landed; room for a new angle or bundle |
| Creative potential | 15 | Visual problem→solution in <3 s; before/after; works with AI UGC; ≥3 distinct angles |
| Logistics & risk | 10 | Light, small, low return risk, US warehouse available, stable supplier score |
| Trend durability | 10 | Evergreen 10; seasonal with ≥8 weeks runway 6; fad spike 2 |

**Decision:** ≥75 test now · 60–74 watch list, re-score in 2 weeks · <60 reject.

## Winning-product traits [heuristic]
$25–80 price; ≤1 kg, small, non-fragile; clear 3-second visual hook; low return risk (avoid sizing-heavy apparel, fragile glass, complex electronics); no brands, logos or patented designs.

## Output
Gate 0 result, a score table with the evidence URL for each line, the total, the decision, and what would raise or lower the score.

---
Skill B4 in `docs/expert-roster.md`. Lead: `product-research-analyst`. Used by: `product-research-analyst`, `ecommerce-strategy-advisor`, `unit-economics-analyst`, `sourcing-specialist`, `creative-strategist`.
