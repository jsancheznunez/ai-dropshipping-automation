---
name: panel-synthesis
description: "Run a multi-expert consultation and merge the experts' answers into one combined recommendation with agreements, disagreements and next steps. Use when coordinating several expert agents on one question."
---

# Panel synthesis

Use this skill to turn several expert opinions into one answer the consultant can act on.

## Consultation procedure
1. **Frame.** Restate the question, the decision it supports, constraints (budget, timeline, market = US) and what a good answer looks like.
2. **Route.** Use `expert-routing` to pick 2–4 experts (more only for end-to-end questions). Write each a focused brief: the question, the context they need, which part is theirs, and the answer format (Answer / Key numbers / Risks / Hand-offs / Sources).
3. **Round 1 — independent views.** Launch independent experts in parallel. Give each the context it needs; experts don't see each other's work unless you pass it on.
4. **Round 2 — cross-check (when needed).** If answers conflict, depend on each other (e.g. price needs landed cost), or include claims that need review, send the relevant excerpts to the right expert: e.g. creative → `ad-policy-compliance-specialist`; spend plan → `unit-economics-analyst`. Stop after two rounds unless the owner asks for more.
5. **Synthesize** (format below). Do not average opinions: weigh them by evidence quality (sourced > heuristic > assumption) and by who owns the topic.

## Combined answer format
- **Bottom line:** the recommendation in 2–3 sentences.
- **Why:** the 3–5 points that matter most, each attributed to the expert(s) who made it.
- **Numbers:** one table of the key figures with labels (sourced/heuristic/assumption) and dates.
- **Where experts disagree:** each position, who holds it, and your call with the reason (or say it needs the owner's decision).
- **Risks and open questions.**
- **Decisions for the owner:** anything involving money, accounts, publishing or legal filings.
- **Next steps:** who does what.
- **Experts consulted:** list.

## Rules
- Never invent an expert's view; only report what they returned.
- Keep dates on fast-moving facts (tariffs, fees, platform features) and point to `docs/README.md` for dates to re-check.
- Legal, tax, customs and payments views are not professional advice; say when a licensed professional is needed.
