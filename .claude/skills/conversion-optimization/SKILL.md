---
name: conversion-optimization
description: "Diagnose and improve Shopify conversion with funnel benchmarks, product-page layout and cart-abandonment fixes. Use when traffic converts poorly or before launching a product page."
---

# Conversion rate optimization

Use this skill to raise conversion (source: `docs/06-shopify-store.md` §2, §4).

## Benchmarks (Littledata via Shopify, Nov 2026)
| Metric | Average/median | Top 20% |
|---|---|---|
| Conversion rate | 1.3% | ≥2.8% |
| Add-to-cart | 6.9% | ≥13% |
| Checkout completion | 47% | ≥64% |
| AOV | $111 | ≥$305 |
Cart abandonment averages 70.22% (Baymard). Mobile is ~66% of sessions.

## Abandonment fixes (Baymard reasons)
Extra costs 40% → price in shipping, "duties included" · Slow delivery 20% → honest date near ATC, US stock · Trust 19% → wallets, badges, real contact page · Forced account 18% → guest checkout · Returns 13% → ≥30-day returns · Hidden total 12% → show total early · Payment methods 9% → Shop Pay, Apple/Google Pay, PayPal.

## PDP layout [heuristic]
1. Above the fold: title, price + genuine compare-at, stars, gallery opening on a demo video, variants, bundle tiles, ATC, express wallets.
2. Beside ATC: "Ships in X days, arrives by DATE", duties included, trust/returns badges.
3. Below: benefits, UGC video, reviews, FAQ, comparison block.
4. Avoid hidden costs, forced accounts, fake urgency, app bloat.

## Diagnostic
Healthy ad CTR with low conversion = post-click problem; walk the ATC → checkout funnel against the benchmarks. Use heatmaps/session recordings (e.g. Microsoft Clarity).

## Output
Funnel diagnosis vs benchmarks, prioritized test list (hypothesis, change, metric, expected lift).

---
Skill M9 in `docs/expert-roster.md`. Lead: `conversion-optimization-specialist`. Used by: `conversion-optimization-specialist`, `shopify-store-architect`, `brand-copywriter`, `analytics-attribution-specialist`.
