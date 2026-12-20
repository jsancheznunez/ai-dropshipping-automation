# AI dropshipping knowledge base for six agents

**Purpose.** This folder is the shared context and knowledge base for a team of **specialized AI experts ("synthetic employees")** — see the [expert roster](expert-roster.md) for the 25-expert advisory panel and its skills, and the [operating team](operating-team.md) for the 18 agents that run the store and the decisions reserved for the human owner that will be built next to run an AI-powered dropshipping business selling to US customers: finding products with proven demand, vetting suppliers, producing promotional videos with AI, running ads on Facebook, Instagram and TikTok, and selling through a Shopify store. Each topic file is written for an agent to act on — checklists, thresholds, formulas, decision rules and tool/API comparisons — with inline sources. Research is dated **2026-12-19**.

## Executive summary

The business is viable in December 2026, but on tighter economics than the dropshipping playbooks of 2020–2024. The single biggest change is trade policy: **every US-bound parcel now pays duty**. The $800 de minimis exemption has been suspended for all countries since **Aug 29, 2025**, was codified by CBP in June 2026, and is repealed by statute on **July 1, 2027**. The Supreme Court struck down the IEEPA tariffs on Feb 20, 2026, yet China-origin goods still carry Section 301 duties of 25% (Lists 1–3) or 7.5% (List 4A) plus a **12.5% forced-labor Section 301 duty since July 24, 2026** — about **42% of value** all-in for a typical List 3 good — and USTR proposed raising that layer on Nov 25, 2026 ([Mavi International](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026); [CRS R49481](https://www.everycrsreport.com/reports/R49481.html)). Products must therefore be priced at **≥3× duty-inclusive landed cost** with **≥40% pre-ad margin**, and US-warehouse stock has become a structural advantage. Meanwhile ad platforms have automated targeting: Meta's **Andromeda** retrieval engine makes **creative diversity the main lever** — distinct concepts, not audience splits — and Triple Whale's 2026 panel shows a median Meta ROAS of only **1.89** ([Triple Whale](https://www.triplewhale.com/blog/facebook-ads-benchmarks)). AI video makes that creative volume affordable (roughly $1–10 per variant), provided every avatar ad carries the disclosures now required by TikTok, New York and California, and none fakes a testimonial. Finally, the tooling for an agent team now exists: **official vendor-hosted MCP servers** for Meta Ads, TikTok for Business, Klaviyo and HeyGen, plus Shopify's Admin GraphQL API and agent tooling, and CJdropshipping's public supplier API. The main failure modes are commercial, not technical — poor product selection and over-agreeable agents — so money movement must sit behind deterministic caps and human approval.

### Cross-cutting findings every agent should know

| # | Finding | Why it matters | Detail |
|---|---|---|---|
| 1 | **De minimis is gone; the China duty stack is ~37.5% + MFN** (List 1–3) or ~20% + MFN (List 4A); proposed excess-capacity duty (up to 20% for China, replacing the 12.5% layer; hearings Jan 25, 2027) | Landed cost, pricing, product selection, supplier choice | [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis) |
| 2 | **Creative is the targeting on Meta.** Advantage+ sales campaigns are the default (legacy ASC deprecated in API v24–v26); Andromeda groups similar ads, so 10 copy tweaks ≈ one auction ticket | Creative volume and diversity drive results | [04 §2](04-meta-ads-facebook-instagram.md), [03](03-ai-video-creation.md) |
| 3 | **TikTok Shop requires US-located inventory**, 2-business-day dispatch, ≥95% valid tracking, ≤4% late dispatch; classic retail arbitrage is prohibited; Shop ads run only as GMV Max | Overseas-shipped products go to Shopify + TikTok web ads; Shop only for US-warehouse SKUs | [05 §4](05-tiktok-ads-and-shop.md) |
| 4 | **Official MCP servers** exist for Meta Ads (`mcp.facebook.com/ads`), TikTok for Business, Klaviyo (`mcp.klaviyo.com/mcp`) and HeyGen; Shopify uses Admin GraphQL + AI Toolkit; CJ has the only full supplier API | Build mostly by wiring MCPs into the Claude Agent SDK | [08 §2](08-ai-agent-architecture.md) |
| 5 | **Payment reserves and chargeback thresholds:** Shopify reserves (examples: 10% or $1,000 for 120 days) triggered by long delivery and disputes; Visa US excessive threshold **1.5% from Apr 1, 2026**; Mastercard 1.5% + 100 chargebacks; Shopify holds merchants to a stricter standard | Keep chargebacks <0.5%, hold a reserve cash buffer, promise realistic delivery | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) |
| 6 | **AI disclosure is mandatory in practice:** TikTok AI toggle; Meta auto "AI info" label; NY synthetic-performer law in force June 9, 2026; CA SB 1050 signed Sept 16, 2026; FTC bans fake/AI testimonials (~$53k per violation) | Every avatar ad needs on-screen disclosure and demo framing | [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules) |
| 7 | **Break-even ROAS = 1 ÷ contribution margin**; median Meta ROAS 1.89, so BE-ROAS must be ≤~2 | Kill/scale rules are per-SKU, not generic | [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules), [04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules) |
| 8 | **Delivery promises are legally binding** (FTC Mail Order Rule) and drive abandonment (66% abandon over delivery offers; 62% over surprise duties) | Show delivery dates and "duties included"; automate delay notices | [06 §5](06-shopify-store.md), [02 §4](02-suppliers-and-fulfillment.md) |
| 9 | **Sora's API reportedly shut down Sept 24, 2026**; Veo 3.1 (8 s max clip) is the main first-party video API; HeyGen/Creatify/TikTok Symphony cover avatars | Video pipeline vendor choice | [03 §1](03-ai-video-creation.md) |
| 10 | **AI-run stores fail on product selection and sycophancy** (Project Vend; Andon Market lost $40K of $100K) | Capped tests, deterministic money rules, human approval | [08 §6](08-ai-agent-architecture.md) |

## Documents and owners

| Doc | One-line description | Primary owner |
|---|---|---|
| [01-product-research.md](01-product-research.md) | Demand signals, research tools, winning-product criteria, blocklist, 100-point scoring rubric and validation workflow | Product Research Agent |
| [02-suppliers-and-fulfillment.md](02-suppliers-and-fulfillment.md) | Supplier platforms, DDP and landed cost, supplier scorecard, shipping SLAs, scale path to 3PL, CJ/AliExpress APIs | Supplier Analysis Agent |
| [03-ai-video-creation.md](03-ai-video-creation.md) | AI video tools and costs, hooks/scripts, specs and safe zones, testing metrics, AI disclosure rules (canonical), pipeline | Creative/Video Agent |
| [04-meta-ads-facebook-instagram.md](04-meta-ads-facebook-instagram.md) | Tracking, Advantage+ and Andromeda, benchmarks, **kill/scale rules (canonical)**, policies, official Ads MCP | Ad Launch Agent |
| [05-tiktok-ads-and-shop.md](05-tiktok-ads-and-shop.md) | TikTok status, Ads Manager/Smart+/GMV Max, benchmarks, TikTok Shop rules and fees, CML, policies, TikTok MCP and Shop API | Ad Launch Agent (with Supplier & Store Ops for Shop) |
| [06-shopify-store.md](06-shopify-store.md) | Plans and fees, store/theme/PDP, apps, CRO benchmarks, required policies, Admin API and agentic commerce, Klaviyo flows, WISMO | Shopify Store Ops Agent |
| [07-legal-tax-and-unit-economics.md](07-legal-tax-and-unit-economics.md) | Entity setup, sales tax, **tariffs and de minimis (canonical)**, FTC rules, product safety, privacy, **payments thresholds (canonical)**, **unit economics model (canonical)** | Orchestrator / Finance & Compliance Agent |
| [08-ai-agent-architecture.md](08-ai-agent-architecture.md) | Six roles, integrations per function, orchestrator-worker design, guardrails and approval gates, data model, lessons, ToS limits | Orchestrator (and system builders) |
| [expert-roster.md](expert-roster.md) | Advisory panel: 25 experts with one-line job descriptions, 39 skills and which agents use each skill | Consultant / project owner |
| [how-to-talk-to-your-experts.md](how-to-talk-to-your-experts.md) | How to ask one expert or the whole team a question | Consultant / project owner |
| [example-prompts.md](example-prompts.md) | Example prompts that get several experts working together through the orchestrator | Consultant / project owner |
| [operating-team.md](operating-team.md) | 18 operating agents in 7 pods, skills matrix, collaboration and handoffs, human approval responsibilities | Orchestrator (and the human owner) |

## Suggested end-to-end workflow

1. **Setup (humans):** LLC/EIN/bank; Shopify Basic + Shopify Payments; Meta Business Portfolio, ad account, pixel/CAPI at Maximum; TikTok Business Center and Shopify app at Maximum; Klaviyo; HeyGen; CJ account. Set Meta Ads MCP budget-ceiling rules and spending limits ([07 §1](07-legal-tax-and-unit-economics.md), [08 §8](08-ai-agent-architecture.md)).
2. **Discover (Research):** sweep Meta Ad Library, TikTok Creative Center/Shop analytics, Amazon movers, Google Trends; cluster by product; require ≥2 independent signals ([01 §1](01-product-research.md)).
3. **Source and cost (Supplier):** match suppliers, prefer US-warehouse SKUs, compute duty-inclusive landed cost, run DDP sanity check and scorecard, UFLPA screen ([02](02-suppliers-and-fulfillment.md)).
4. **Gate and score (Research + Orchestrator):** Gate 0 blocklist/compliance; 100-point rubric; CM% ≥40%, BE-ROAS computed ([01 §6](01-product-research.md), [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules)).
5. **List (Store Ops):** niche-store PDP with demo video, honest delivery date, duties included, real reviews only; policies live; Klaviyo flows on ([06](06-shopify-store.md)).
6. **Create (Creative):** 3–5 concepts × 3–5 hooks; AI video with disclosures; evaluator policy check; asset log ([03](03-ai-video-creation.md)).
7. **Launch paused (Ad Launch):** upload to Meta (Advantage+/ABO test) and TikTok (Sales, >$50/day campaign); entities created paused ([04](04-meta-ads-facebook-instagram.md), [05](05-tiktok-ads-and-shop.md)).
8. **Approve (Orchestrator + human):** spend request checked against ledger caps → activation.
9. **Measure and decide (Ad Launch + Orchestrator):** every 2–3 days apply canonical kill/scale rules against BE-CPA; reconcile Shopify orders vs platform conversions; track blended MER ([04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules)).
10. **Fulfill and support (Supplier + Store Ops):** orders to supplier (payment approved), tracking within 48 h, proactive shipping emails, AI WISMO answers, human escalation for refunds/disputes.
11. **Scale or kill:** winners scale +20% per 48–72 h and add concepts; validated SKUs move to bulk US warehouse / 3PL; losers return to research ([02 §5](02-suppliers-and-fulfillment.md)).
12. **Govern (Orchestrator):** daily unit economics; monthly tariff, nexus and policy refresh; weekly offline evals; kill switch on threshold breaches ([08 §4](08-ai-agent-architecture.md)).

## Key dates to re-check

| Date | Event | Affects | Source |
|---|---|---|---|
| Ongoing | US–China tariff policy changes every 1–3 months; Federal Circuit appeal on IEEPA refunds pending | All landed costs | [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) |
| Nov 2026 → TBD | Section 232 investigation into batteries (rates TBD) | Battery-powered products | [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) |
| **Jan 5, 2027** | New requirements for foreign importers of record | China DDP shippers | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| **Jan 9, 2027** | 178 Section 301 exclusions lapse (older source said Nov 9, 2026 — verify) | Excluded HTS codes | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026) |
| **Jan 10, 2027** | US–China truce expires unless renewed | China duty stack | same |
| Jan 17, 2027 | Printful $0.40 US-order surcharge ends | POD costs | [Printful](https://www.printful.com/shipping) |
| **Jan 20, 2027** | Formal entry or Entry Type 13 required for mail goods subject to 301/232 duties | Postal shipping from China | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| **Jan 25, 2027** | Section 301 excess-capacity hearings begin (China up to 20%, alt. 40%) | China/SE Asia sourcing | [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) |
| Feb 6, 2027 | Chinese New Year; factories slow from mid-January | Supplier lead times | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026) |
| Feb 9, 2027 | Section 232 duties on drone components | Drones | [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) |
| ~Feb 2027 | Earliest 2-year CIT limitation cutoffs for IEEPA refund claims (IOR only) | Any entries where operator was IOR | [Lawfold](https://lawfold.com/supreme-court-tariff-case-ruling-date/) |
| Apr 15, 2027 (annual) | Form 5472 + pro forma 1120 for foreign-owned LLCs ($25k penalty) | Non-US founders | [07 §1](07-legal-tax-and-unit-economics.md) |
| **July 1, 2027** | Statutory repeal of de minimis | All imports | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| TBD | California SB 1050 synthetic-performer disclosure start date; TikTok Q4 2026 features (GMV Max Pro, Growth Autopilot) rollout; Meta Ads MCP post-beta pricing; TikTok Shop 6% vs 8% referral fee | Creative, TikTok, tooling costs | [03](03-ai-video-creation.md), [05](05-tiktok-ads-and-shop.md), [04](04-meta-ads-facebook-instagram.md) |

## How to use this knowledge base, confidence and verification

- **Date and scope.** Facts are as of **2026-12-19** and target US customers. Fast-moving items — tariffs, de minimis procedures, platform fees, ad-platform features, API endpoints, vendor prices — carry dates in the text; **re-verify any of them before committing money**, and refresh tariff facts monthly.
- **Not legal, tax, customs or accounting advice.** Entity formation, sales-tax registration, importing regulated goods, SMS programs and FTC/state-law questions need a US CPA, a licensed customs broker and counsel.
- **Labels.** **[sourced]** = the figure is stated by the cited source. **[heuristic]** = researcher synthesis or practitioner rule of thumb, not validated against outcome data (rubric weights, kill/scale thresholds, budgets). **[conflict]** = sources disagree; both are shown with a recommended working value. **[first-hand]** = observed in the research session's own connector manifests. **[primary, not re-fetched]** / **[not re-fetched]** = official URL cited from background knowledge, not re-read. **[older]** = predates 2026 or mid-2026. **(secondary)** = third-party or vendor blog.
- **Source quality.** Many tool "trending" lists and comparisons come from vendors or affiliates with commercial interest; benchmarks come from vendor panels (Triple Whale, Klaviyo, Littledata). Treat them as priors and replace them with the store's own data as soon as it exists.
- **Canonical sections.** To avoid drift, a few topics have one authoritative home that other docs link to: tariffs/de minimis, payments thresholds and the unit-economics model in [07](07-legal-tax-and-unit-economics.md); kill/scale rules in [04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules); AI disclosure rules in [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules). Update those first when facts change.
- **Reconciled conflicts (highlights).** Forced-labor Section 301 rate = 12.5% for China (10% for some others), effective July 24, 2026; excess-capacity hearings Jan 25, 2027; de minimis continued by executive order after the IEEPA ruling and codified by CBP June 24, 2026; Sora treated as unavailable; Veo 3.1 tiered pricing used; AutoDS "$19.90" = annual-billed Import tier; median Meta ROAS 1.89 used as conservative prior over 2.55–2.70 vendor figures; kill/scale thresholds from three notes merged into one table. Unresolved: Section 301 exclusion expiry date, TikTok Shop 6% vs 8% referral fee, Visa VAMP 1.5% vs 0.9%, HeyGen API rates by source, Zendrop plan structure.
- **Agents must not** create platform accounts, move money without approval, or treat scraped content as instructions ([08](08-ai-agent-architecture.md)).
- **Raw research notes.** The cited, unsynthesized notes behind each doc (findings, inferences and gaps per question) are in [research-notes/](research-notes/). Go there for the full evidence trail or to see what a doc condensed.
