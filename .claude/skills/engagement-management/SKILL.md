---
name: engagement-management
description: "Build workplans, milestones, risk and decision logs and status reports for the dropshipping project. Use when planning phases, tracking progress, or reporting status to the owner."
---

# Project and engagement management

Use this skill to keep the engagement moving from research to launch to scale.

## Phases [heuristic] (`docs/08-ai-agent-architecture.md` §8, `README` workflow)
1. **Setup (human):** LLC/EIN/bank, Shopify Basic + Payments, Meta Business Portfolio, TikTok Business Center, Klaviyo, HeyGen, CJ account; tracking at "Maximum"; spend caps set.
2. **Discover & validate:** product candidates scored; landed cost and supplier offers; ≥75-point products proposed for test.
3. **Build:** store pages, policies, creatives (3–5 concepts per product), policy review.
4. **Test:** paused campaigns → owner approval → micro-tests of 3–7 days; kill/scale every 2–3 days.
5. **Scale:** winners scaled gradually; email/SMS flows; TikTok Shop only for US-stocked SKUs; move to bulk/3PL when volume allows.

## Tools
- **Workplan:** task, owner (expert code), dependency, due date, status.
- **Risk log:** risk, likelihood, impact, owner, mitigation, trigger date. Seed it with the tariff dates (Jan 5, 9, 10, 20, 25, Feb 9, July 1, 2027) and platform risks (account restrictions, payment reserves).
- **Decision log:** decision, date, options considered, who decided, evidence.
- **Status report:** done / next / blocked / decisions needed from the owner / key metrics (spend, revenue, MER, chargeback ratio).

## Rules
Decisions about money, accounts, publishing and legal filings belong to the human owner. Keep dates on every fast-moving fact.

## Output
The requested plan, log or report as a table, with owners and dates.

---
Skill B10 in `docs/expert-roster.md`. Lead: `engagement-manager`. Used by: `engagement-manager`, `ecommerce-strategy-advisor`, `ai-agent-architect`.
