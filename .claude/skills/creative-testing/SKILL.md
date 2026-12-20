---
name: creative-testing
description: "Plan and read creative tests using hook rate, hold rate and CTR benchmarks, detect fatigue, and decide which concepts to iterate. Use when designing a creative test or diagnosing ad performance."
---

# Creative testing and fatigue

Use this skill to test creatives efficiently (sources: `docs/03-ai-video-creation.md` §4, `docs/04-meta-ads-facebook-instagram.md` §2, §4).

## Benchmarks
| Metric | Formula | Benchmark |
|---|---|---|
| Hook rate | 3 s views ÷ impressions | Meta avg 25.44% (88k ads, 2026); <20% floor, 30%+ strong. TikTok 30–40% competitive, 40%+ elite |
| Hold rate | ThruPlays ÷ 3 s views | <10% weak |
| Outbound CTR | clicks ÷ impressions | Meta median ~1.6–2.2% (top 10% ≥3.1%); TikTok median ~0.84% |

## Rules
- Test distinct **concepts** (pain point, persona, trigger, format), not small tweaks — Andromeda groups similar ads.
- Cadence [heuristic]: 3–5 concepts × 3–5 hooks per product; refresh winners weekly or bi-weekly.
- Controlled hook test: change only the first line; hold every later frame, speaker, offer and audience constant.
- Diagnose: hook <20% (Meta) / <25% (TikTok) → rewrite the first 3 s; strong hook and hold but CTR <1% → fix offer/CTA; good CTR, poor conversion → landing page or offer.
- Fatigue = rising frequency + rising CPM + falling CTR → ship the next batch (vendor reports fatigue windows of 2–3 weeks, unverified).
- Spend-based kill/scale decisions follow `meta-media-buying` (canonical table in `docs/04-meta-ads-facebook-instagram.md` §4).

## Output
Test plan (concepts × hooks, budget, success metrics) or a diagnosis table per creative with the next action.

---
Skill M3 in `docs/expert-roster.md`. Lead: `creative-strategist`. Used by: `creative-strategist`, `meta-ads-specialist`, `tiktok-specialist`, `ai-video-producer`, `analytics-attribution-specialist`.
