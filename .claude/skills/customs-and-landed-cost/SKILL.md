---
name: customs-and-landed-cost
description: "Build the US duty stack for a product by tariff code and origin, check supplier DDP quotes for under-declaration, and track 2026–2027 tariff deadlines. Use for any landed-cost, tariff or de minimis question."
---

# Customs, tariffs and landed cost

Use this skill for duties and landed cost (canonical source: `docs/07-legal-tax-and-unit-economics.md` §3; operations in `docs/02-suppliers-and-fulfillment.md` §2). Tariff policy changes every 1–3 months, so always state the as-of date and re-verify before money is committed.

## State of play (as of Dec 2026)
- **De minimis gone:** suspended for China/HK since May 2, 2025 and all countries since Aug 29, 2025; codified by CBP June 24, 2026; statutory repeal **July 1, 2027**.
- **IEEPA tariffs struck down** Feb 20, 2026 (*Learning Resources v. Trump*). Refunds go only to the importer of record (IOR) via CBP's CAPE process; in DDP dropshipping the supplier is usually the IOR.
- **China stack in force:** MFN + Section 301 (25% Lists 1–3, 7.5% List 4A, 25–100% strategic goods) + **12.5% forced-labor Section 301** (since July 24, 2026; not stacked where Section 232 applies) + Section 232 on metals and some furniture.
- **Proposed, not in force:** excess-capacity Section 301 of up to 20% for China (alt. 40%), replacing the 12.5% layer; hearings from **Jan 25, 2027**. Vietnam, Thailand and others are named too, so shifting there is no clean escape.
- Worked stack: a List 3 good with 4% MFN pays about **42% of value** in duty and fees.

## Procedure
1. Find the HTS code (USITC HTS) and origin.
2. Add MFN + Section 301 list rate + 12.5% (unless 232 applies) + any 232 rate.
3. Add a tariff buffer: the larger of 10–20% of COGS or ~7.5 points for the pending duty **[heuristic]**.
4. DDP sanity check (China): duty portion ≥ (MFN + 12.5% + 301 list rate) × declared value. List 1–3 → ≥(MFN + 37.5%); List 4A → ≥(MFN + 20%). A quote that fails = under-declaration risk (customs fraud, 19 USC 1592) — do not list.
5. Record the as-of date and source; re-run monthly and on every policy event.

## Dates to re-check
Jan 5, 2027 (foreign IOR rule) · Jan 9 (178 Section 301 exclusions lapse; older source said Nov 9, 2026) · Jan 10 (US–China truce expires) · Jan 20 (formal entry/Type 13 for mail goods under 301/232) · Jan 25 (excess-capacity hearings) · Feb 9 (232 on drone components) · July 1, 2027 (de minimis repeal).

## Output
Duty-stack table (layer, rate, status, source, as-of), landed cost, DDP check verdict, and the dates that could change it. Not customs advice — name when a licensed customs broker is needed.

---
Skill B6 in `docs/expert-roster.md`. Lead: `trade-customs-advisor`. Used by: `trade-customs-advisor`, `sourcing-specialist`, `logistics-fulfillment-advisor`, `unit-economics-analyst`, `tax-accounting-advisor`, `product-research-analyst`.
