# Expert advisory panel and skills

If you were consulting on this project, these are the experts you would want around you. Each role is drawn from the research in this folder and is written so it can become one AI agent. The project is an AI-run dropshipping business selling to US customers: products with proven demand, reliable suppliers, AI-made promotional videos, ads on Facebook, Instagram and TikTok, and sales through a Shopify store.

**25 experts** in 9 groups, and **39 skills** in 5 categories. Many skills are shared, so §3 shows which agents use each skill and §4 lists each agent's full skill set.

> Research dated Dec 2026. The legal, tax, customs and payments roles flag issues and prepare questions; they do not replace a licensed US attorney, CPA or customs broker. The day-to-day operating agents (who run the store, with spend caps and human approvals) are defined separately in [operating-team.md](operating-team.md).

## Contents

1. [Expert roster](#1-expert-roster)
2. [Skills by category](#2-skills-by-category)
3. [Which agents use each skill](#3-which-agents-use-each-skill)
4. [Skill set per agent](#4-skill-set-per-agent)
5. [How to use this panel](#5-how-to-use-this-panel)
6. [Implementation in this project](#6-implementation-in-this-project)

## 1. Expert roster


### Strategy & leadership

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **STR** | E-commerce Strategy Advisor | Judges whether the business model works in the 2026 US market and gives go/no-go calls on niches, channels and scale-up timing. | [README](README.md), [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |
| **PM** | Engagement Manager | Plans and tracks the engagement: workplan, milestones, risks, decision log and status reports, so the project moves from research to launch on schedule. | [08 §3, §8](08-ai-agent-architecture.md), [README](README.md) |

### Product & profit

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **PRD** | Product Research Analyst | Finds products with proven US demand from ad libraries, TikTok, Amazon and Google Trends, and scores them with the 100-point rubric. | [01](01-product-research.md) |
| **ECO** | Unit Economics & Pricing Analyst | Models landed cost, contribution margin, break-even ROAS/CPA and pricing, and says whether a product can make money after ads. | [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |

### Supply chain

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **SRC** | Sourcing & Supplier Specialist | Compares suppliers (CJ, AliExpress, Zendrop, US warehouses), vets them with the scorecard and advises on samples and negotiation. | [02](02-suppliers-and-fulfillment.md) |
| **TRD** | International Trade & Customs Advisor | Explains the duty stack, the end of de minimis, who the importer of record is and the 2027 tariff deadlines, and checks "duties included" quotes. | [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis) |
| **LOG** | Logistics & Fulfillment Advisor | Sets shipping-time standards, order-to-tracking flow and TikTok Shop dispatch rules, and advises when to move stock into a US warehouse (3PL). | [02 §4–5](02-suppliers-and-fulfillment.md), [05 §4](05-tiktok-ads-and-shop.md) |

### Store & conversion

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **SHP** | Shopify Store Architect | Designs the Shopify setup: plan, theme, product pages, apps, policies, payments and the AI-channel (agentic commerce) settings. | [06](06-shopify-store.md) |
| **CRO** | Conversion Optimization Specialist | Finds what stops visitors buying and designs page and offer tests against Shopify conversion benchmarks. | [06](06-shopify-store.md) |

### Creative

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **CPY** | Brand & Direct-Response Copywriter | Sets the brand voice and writes product pages, offers, ad copy and emails that sell without making claims the evidence can't support. | [06](06-shopify-store.md), [03 §2](03-ai-video-creation.md) |
| **CRS** | Creative Strategist | Turns customer insight into ad angles, hooks and scripts, and plans creative tests built on distinct concepts (what Meta's Andromeda rewards). | [03 §2, §4](03-ai-video-creation.md), [04 §2](04-meta-ads-facebook-instagram.md) |
| **VID** | AI Video Production Specialist | Advises on and produces AI video (avatars, Veo, HeyGen, ElevenLabs voice), editing, platform specs and cost per variant. | [03](03-ai-video-creation.md) |

### Advertising & growth

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **MET** | Meta Ads Specialist | Plans Facebook and Instagram campaigns (Advantage+ sales, tracking, budgets) and applies the kill/scale rules. | [04](04-meta-ads-facebook-instagram.md) |
| **TTK** | TikTok Ads & Shop Specialist | Advises on TikTok ads (Smart+, Spark Ads, GMV Max), organic content and whether and how to sell through TikTok Shop. | [05](05-tiktok-ads-and-shop.md) |
| **CRT** | Creator & Influencer Partnerships Specialist | Finds and manages creators and affiliates for UGC, Spark Ads and TikTok Shop, with contracts, usage rights and disclosure in place. | [05](05-tiktok-ads-and-shop.md), [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules) |
| **RET** | Email & SMS Retention Specialist | Designs Klaviyo flows and campaigns (welcome, abandoned cart, post-purchase, win-back) and keeps SMS consent legal. | [06](06-shopify-store.md), [07 §6](07-legal-tax-and-unit-economics.md) |

### Data & operations

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **ANA** | Analytics & Attribution Specialist | Makes sure tracking (Pixel, CAPI, Events API) is right and turns platform and Shopify data into profit per SKU and blended MER. | [04 §1](04-meta-ads-facebook-instagram.md), [08 §5](08-ai-agent-architecture.md#5-shared-data-model-and-kpis) |
| **CX** | Customer Experience & Support Advisor | Designs support for order-status questions, returns, refunds and delay notices, and the evidence process for chargebacks. | [06](06-shopify-store.md), [07 §4](07-legal-tax-and-unit-economics.md) |

### Finance, legal & risk

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **PAY** | Payments & Risk Advisor | Advises on Shopify Payments, PayPal, reserves and payout holds, and keeps chargebacks well under Visa and Mastercard thresholds. | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) |
| **LAW** | E-commerce Legal & Regulatory Advisor | Flags legal exposure: FTC rules (Mail Order, fake reviews, endorsements), product safety (CPSC, FCC, FDA, Prop 65), IP and privacy laws. | [07 §4–6](07-legal-tax-and-unit-economics.md) |
| **POL** | Ad Policy & AI-Disclosure Specialist | Checks every ad, video and claim against Meta and TikTok policies and AI-labelling rules (TikTok toggle, Meta AI info, NY and CA laws). | [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules), [04 §5](04-meta-ads-facebook-instagram.md) |
| **TAX** | Tax & Accounting Advisor | Advises on business entity, EIN, sales-tax nexus and Shopify Tax, bookkeeping and filings such as Form 5472 for foreign-owned LLCs. | [07 §1–2](07-legal-tax-and-unit-economics.md) |

### AI & automation

| Code | Expert | One-line job description | Main research |
|---|---|---|---|
| **ARC** | AI Agent Architect | Designs the agent team: roles, orchestrator–worker pattern, shared data model, Claude Agent SDK and MCP setup. | [08](08-ai-agent-architecture.md) |
| **INT** | Automation & Integrations Engineer | Connects the systems: Shopify Admin API, Meta and TikTok MCPs, CJ API, HeyGen and Klaviyo, with rate limits and webhooks handled. | [08 §2](08-ai-agent-architecture.md) |
| **GOV** | AI Governance & Security Advisor | Sets the guardrails: spend caps, approval gates, kill switch, prompt-injection defences, secrets handling, audit logs and platform terms. | [08 §4, §7](08-ai-agent-architecture.md) |

## 2. Skills by category

Each skill has an ID, a short description of what it covers, and the research it comes from. The **lead** is the expert accountable for the skill; other experts use it in their own work.


### Business

| ID | Skill | What it covers | Lead | Research |
|---|---|---|---|---|
| B1 | Unit economics modelling | Contribution margin, break-even ROAS = 1 ÷ CM%, break-even CPA, target ROAS, MER | ECO | [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |
| B2 | Pricing and offer design | Price ≥3× duty-inclusive landed cost, margin targets, bundles and quantity breaks | ECO | [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |
| B3 | Market and niche strategy | Choosing niches, store type (one-product vs niche), channel mix and when to scale | STR | [01](01-product-research.md), [06](06-shopify-store.md) |
| B4 | Product evaluation and scoring | Winning-product criteria, blocklist, 100-point rubric, validation workflow | PRD | [01 §3–5](01-product-research.md) |
| B5 | Supplier vetting and negotiation | Scorecard, samples, quoted vs tested delivery, price and shipping terms | SRC | [02 §3](02-suppliers-and-fulfillment.md) |
| B6 | Customs, tariffs and landed cost | Duty stack by tariff code and origin, DDP checks, importer of record, 2027 deadlines | TRD | [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis) |
| B7 | Budgeting and cash planning | Test budgets, daily caps, cash buffer for reserves up to 120 days | ECO | [07 §7–8](07-legal-tax-and-unit-economics.md) |
| B8 | Payments and chargeback risk | Reserves, payout holds, chargebacks under 0.5% (card thresholds ~1.5%) | PAY | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) |
| B9 | Tax and accounting | Entity setup, sales-tax nexus, Shopify Tax, bookkeeping, Form 5472 | TAX | [07 §1–2](07-legal-tax-and-unit-economics.md) |
| B10 | Project and stakeholder management | Workplans, milestones, dependencies, risk and decision logs, status reports | PM | [08 §3](08-ai-agent-architecture.md) |

### Legal & compliance

| ID | Skill | What it covers | Lead | Research |
|---|---|---|---|---|
| L1 | Consumer protection law (FTC) | Mail Order Rule (30-day rule, delay notices), fake-reviews rule, Endorsement Guides, price claims | LAW | [07 §4](07-legal-tax-and-unit-economics.md) |
| L2 | Product safety and IP | CPSC/CPSIA, FCC, FDA/MoCRA, Prop 65, batteries, trademark and counterfeit risk | LAW | [07 §5](07-legal-tax-and-unit-economics.md), [01 §4](01-product-research.md) |
| L3 | Privacy and marketing consent | CCPA and state privacy laws, TCPA for SMS, CAN-SPAM, cookie consent | LAW | [07 §6](07-legal-tax-and-unit-economics.md) |
| L4 | Ad platform policies | Meta and TikTok prohibited content, misleading claims, before/after rules, customer feedback score | POL | [04 §5](04-meta-ads-facebook-instagram.md), [05](05-tiktok-ads-and-shop.md) |
| L5 | AI disclosure and likeness rights | TikTok AI toggle, Meta "AI info", NY and CA synthetic-performer laws, consent for faces and voices | POL | [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules) |

### Marketing & creative

| ID | Skill | What it covers | Lead | Research |
|---|---|---|---|---|
| M1 | Consumer insight and angle finding | Mining reviews, comments and competitor ads for pains, objections and desires | CRS | [03 §2](03-ai-video-creation.md) |
| M2 | Direct-response copywriting | Hook → problem → demo → proof → CTA; 15–25 s scripts; evidence-backed claims | CPY | [03 §2](03-ai-video-creation.md) |
| M3 | Creative testing and fatigue | Distinct concepts over small tweaks; hook rate, hold rate, CTR; fatigue signals | CRS | [03 §4](03-ai-video-creation.md), [04 §2](04-meta-ads-facebook-instagram.md) |
| M4 | AI video and image generation | Model choice per shot (Veo, HeyGen, avatars), voice (ElevenLabs), cost per second | VID | [03 §1](03-ai-video-creation.md) |
| M5 | Video editing and platform specs | 9:16 master with 4:5 and 1:1 cuts, safe zones, captions, licensed music | VID | [03 §3](03-ai-video-creation.md) |
| M6 | Meta media buying | Advantage+ sales campaigns, Andromeda, budgets and bids, kill/scale table | MET | [04](04-meta-ads-facebook-instagram.md) |
| M7 | TikTok ads and TikTok Shop | Smart+, Spark Ads, GMV Max, Shop rules and fees, Commercial Music Library | TTK | [05](05-tiktok-ads-and-shop.md) |
| M8 | Creator and affiliate management | Finding creators, briefs, usage rights, Spark Ads codes, affiliate commissions | CRT | [05](05-tiktok-ads-and-shop.md) |
| M9 | Conversion rate optimization | Page and offer tests against benchmarks (~1.3% average, 2.8%+ top 20%) | CRO | [06](06-shopify-store.md) |
| M10 | Email and SMS retention | Klaviyo flows (~41% of email revenue), segmentation, win-back | RET | [06](06-shopify-store.md) |
| M11 | Brand and voice | Consistent tone and look across store, ads and email | CPY | [06](06-shopify-store.md) |

### Technical

| ID | Skill | What it covers | Lead | Research |
|---|---|---|---|---|
| T1 | Demand research and data scraping | Ad Library, TikTok Creative Center, Amazon, Google Trends; treating scraped text as data | PRD | [01 §1–2](01-product-research.md) |
| T2 | Shopify platform and Admin API | Plans, themes, apps, Admin GraphQL, webhooks, agentic-commerce channels | SHP | [06](06-shopify-store.md) |
| T3 | Ad platform APIs and MCP servers | Meta Ads MCP, TikTok for Business MCP, paused-by-default creation, rate limits | INT | [04](04-meta-ads-facebook-instagram.md), [05](05-tiktok-ads-and-shop.md), [08 §2](08-ai-agent-architecture.md) |
| T4 | Supplier APIs | CJ API (orders without auto-pay, tracking, sandbox), AliExpress Dropshipping API | INT | [02](02-suppliers-and-fulfillment.md), [08 §2](08-ai-agent-architecture.md) |
| T5 | Tracking and attribution | Pixel, CAPI, Events API at "Maximum", event match quality, platform vs Shopify reconciliation | ANA | [04 §1](04-meta-ads-facebook-instagram.md), [05 §2](05-tiktok-ads-and-shop.md) |
| T6 | Data modelling and KPI reporting | Shared tables, profit per SKU, blended MER, dashboards | ANA | [08 §5](08-ai-agent-architecture.md#5-shared-data-model-and-kpis) |
| T7 | Multi-agent system design | Orchestrator–worker pattern, Claude Agent SDK, roles and tool scopes, evaluation | ARC | [08 §1, §3](08-ai-agent-architecture.md) |
| T8 | AI safety, security and guardrails | Spend caps, approval hooks, kill switch, prompt injection, secrets, audit logs | GOV | [08 §4](08-ai-agent-architecture.md) |
| T9 | Platform terms of service | Limits on automation, account creation and scraping (Meta, TikTok, Shopify) | GOV | [08 §7](08-ai-agent-architecture.md) |

### Operational

| ID | Skill | What it covers | Lead | Research |
|---|---|---|---|---|
| O1 | Order fulfillment and shipping standards | Order → supplier → tracking, dispatch within SLA, ≥95% valid tracking, 3PL move | LOG | [02 §4–5](02-suppliers-and-fulfillment.md), [05 §4](05-tiktok-ads-and-shop.md) |
| O2 | Customer support and returns | Order-status replies, returns and refunds within policy, delay notices | CX | [06](06-shopify-store.md) |
| O3 | Dispute and chargeback handling | Evidence packets (tracking, proof of delivery, messages) filed on time | CX | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) |
| O4 | Store policies and customer terms | Refund, shipping, privacy and terms pages; honest delivery promises | SHP | [06](06-shopify-store.md) |

## 3. Which agents use each skill

**Lead** = accountable expert. **Also used by** = experts who apply the skill in their own advice. Sorted by category; the last column counts how many agents share the skill.

| ID | Skill | Lead | Also used by | Agents |
|---|---|---|---|---|
| B1 | Unit economics modelling | ECO | STR, PRD, SRC, TRD, MET, TTK, ANA, PAY | 9 |
| B2 | Pricing and offer design | ECO | STR, PRD, CRO, CPY, RET | 6 |
| B3 | Market and niche strategy | STR | PRD, ECO, MET, TTK, SHP | 6 |
| B4 | Product evaluation and scoring | PRD | STR, ECO, SRC, CRS | 5 |
| B5 | Supplier vetting and negotiation | SRC | LOG, TRD, ECO | 4 |
| B6 | Customs, tariffs and landed cost | TRD | SRC, LOG, ECO, TAX, PRD | 6 |
| B7 | Budgeting and cash planning | ECO | STR, PAY, TAX, MET, TTK, GOV | 7 |
| B8 | Payments and chargeback risk | PAY | CX, ECO, LOG, GOV, ANA | 6 |
| B9 | Tax and accounting | TAX | PAY, ECO, STR | 4 |
| B10 | Project and stakeholder management | PM | STR, ARC | 3 |
| L1 | Consumer protection law (FTC) | LAW | POL, CX, LOG, CPY, CRT, RET | 7 |
| L2 | Product safety and IP | LAW | PRD, SRC, POL, TRD | 5 |
| L3 | Privacy and marketing consent | LAW | RET, ANA, SHP, GOV | 5 |
| L4 | Ad platform policies | POL | MET, TTK, CRS, CPY, VID, CRT | 7 |
| L5 | AI disclosure and likeness rights | POL | VID, CRS, CRT, LAW, MET, TTK | 7 |
| M1 | Consumer insight and angle finding | CRS | PRD, CPY, CRO, RET, CX, CRT | 7 |
| M2 | Direct-response copywriting | CPY | CRS, VID, CRO, RET, CRT | 6 |
| M3 | Creative testing and fatigue | CRS | MET, TTK, VID, ANA | 5 |
| M4 | AI video and image generation | VID | CRS, CRT, INT | 4 |
| M5 | Video editing and platform specs | VID | CRS, MET, TTK | 4 |
| M6 | Meta media buying | MET | CRS, ANA, STR | 4 |
| M7 | TikTok ads and TikTok Shop | TTK | CRT, CRS, LOG, ANA | 5 |
| M8 | Creator and affiliate management | CRT | TTK, CRS, LAW | 4 |
| M9 | Conversion rate optimization | CRO | SHP, CPY, ANA | 4 |
| M10 | Email and SMS retention | RET | CPY, CX, ANA | 4 |
| M11 | Brand and voice | CPY | STR, SHP, CRS, VID, RET | 6 |
| T1 | Demand research and data scraping | PRD | CRS, MET, TTK, INT | 5 |
| T2 | Shopify platform and Admin API | SHP | CRO, INT, RET, CX, ANA | 6 |
| T3 | Ad platform APIs and MCP servers | INT | MET, TTK, ARC, ANA | 5 |
| T4 | Supplier APIs | INT | SRC, LOG, ARC | 4 |
| T5 | Tracking and attribution | ANA | MET, TTK, SHP, INT | 5 |
| T6 | Data modelling and KPI reporting | ANA | ECO, ARC, INT, PM, STR | 6 |
| T7 | Multi-agent system design | ARC | INT, GOV, PM | 4 |
| T8 | AI safety, security and guardrails | GOV | ARC, INT, PAY | 4 |
| T9 | Platform terms of service | GOV | ARC, INT, LAW, POL | 5 |
| O1 | Order fulfillment and shipping standards | LOG | SRC, CX, TTK, SHP | 5 |
| O2 | Customer support and returns | CX | LOG, RET, SHP | 4 |
| O3 | Dispute and chargeback handling | CX | PAY, LOG | 3 |
| O4 | Store policies and customer terms | SHP | LAW, CX, LOG | 4 |

**Most-shared skills.** Unit economics modelling (9 agents); Budgeting and cash planning (7 agents); Consumer protection law (FTC) (7 agents); Ad platform policies (7 agents); AI disclosure and likeness rights (7 agents); Consumer insight and angle finding (7 agents). Build these once as shared tools or shared prompt sections (for example one unit-economics calculator and one policy checklist) instead of re-creating them in every agent.

## 4. Skill set per agent

The same mapping, read the other way: what each agent needs to be good at. **Bold** IDs are skills the agent leads.

| Code | Expert | Skills (lead in bold) | Count |
|---|---|---|---|
| STR | E-commerce Strategy Advisor | B1, B2, **B3**, B4, B7, B9, B10, M6, M11, T6 | 10 |
| PM | Engagement Manager | **B10**, T6, T7 | 3 |
| PRD | Product Research Analyst | B1, B2, B3, **B4**, B6, L2, M1, **T1** | 8 |
| ECO | Unit Economics & Pricing Analyst | **B1**, **B2**, B3, B4, B5, B6, **B7**, B8, B9, T6 | 10 |
| SRC | Sourcing & Supplier Specialist | B1, B4, **B5**, B6, L2, T4, O1 | 7 |
| TRD | International Trade & Customs Advisor | B1, B5, **B6**, L2 | 4 |
| LOG | Logistics & Fulfillment Advisor | B5, B6, B8, L1, M7, T4, **O1**, O2, O3, O4 | 10 |
| SHP | Shopify Store Architect | B3, L3, M9, M11, **T2**, T5, O1, O2, **O4** | 9 |
| CRO | Conversion Optimization Specialist | B2, M1, M2, **M9**, T2 | 5 |
| CPY | Brand & Direct-Response Copywriter | B2, L1, L4, M1, **M2**, M9, M10, **M11** | 8 |
| CRS | Creative Strategist | B4, L4, L5, **M1**, M2, **M3**, M4, M5, M6, M7, M8, M11, T1 | 13 |
| VID | AI Video Production Specialist | L4, L5, M2, M3, **M4**, **M5**, M11 | 7 |
| MET | Meta Ads Specialist | B1, B3, B7, L4, L5, M3, M5, **M6**, T1, T3, T5 | 11 |
| TTK | TikTok Ads & Shop Specialist | B1, B3, B7, L4, L5, M3, M5, **M7**, M8, T1, T3, T5, O1 | 13 |
| CRT | Creator & Influencer Partnerships Specialist | L1, L4, L5, M1, M2, M4, M7, **M8** | 8 |
| RET | Email & SMS Retention Specialist | B2, L1, L3, M1, M2, **M10**, M11, T2, O2 | 9 |
| ANA | Analytics & Attribution Specialist | B1, B8, L3, M3, M6, M7, M9, M10, T2, T3, **T5**, **T6** | 12 |
| CX | Customer Experience & Support Advisor | B8, L1, M1, M10, T2, O1, **O2**, **O3**, O4 | 9 |
| PAY | Payments & Risk Advisor | B1, B7, **B8**, B9, T8, O3 | 6 |
| LAW | E-commerce Legal & Regulatory Advisor | **L1**, **L2**, **L3**, L5, M8, T9, O4 | 7 |
| POL | Ad Policy & AI-Disclosure Specialist | L1, L2, **L4**, **L5**, T9 | 5 |
| TAX | Tax & Accounting Advisor | B6, B7, **B9** | 3 |
| ARC | AI Agent Architect | B10, T3, T4, T6, **T7**, T8, T9 | 7 |
| INT | Automation & Integrations Engineer | M4, T1, T2, **T3**, **T4**, T5, T6, T7, T8, T9 | 10 |
| GOV | AI Governance & Security Advisor | B7, B8, L3, T7, **T8**, **T9** | 6 |

## 5. How to use this panel

- **Ask through the orchestrator.** The `orchestrator` agent routes each question to the right experts, has them work together and returns one combined answer with disagreements spelled out. See [CLAUDE.md](../CLAUDE.md).
- **Give each agent its research.** Load the docs in the "Main research" column into the agent's context. The canonical sections are [07](07-legal-tax-and-unit-economics.md) for tariffs, payments and unit economics; [04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules) for kill/scale rules; and [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules) for AI disclosure.
- **Pair experts that check each other.** Creative ideas (CRS, VID, CPY, CRT) go past POL and LAW. Spend plans (MET, TTK) go past ECO and PAY. Automation designs (ARC, INT) go past GOV.
- **Keep advice dated.** Tariffs, platform fees and ad features change every few months; agents should state the date of the facts they use. The README lists the [dates to re-check](README.md).
- **Advisors advise; you decide.** None of these agents should create accounts, spend money or publish without your approval. The approval rules are in [operating-team.md §5](operating-team.md#5-human-approval-responsibilities) and [08 §4](08-ai-agent-architecture.md).

## 6. Implementation in this project

Every expert is a Claude Code project subagent, and every skill is a project skill that the agents preload through their `skills:` frontmatter, following §3–4 above. Two more agents run the panel: `orchestrator` (routes any question to the right experts and returns one combined answer) and `meta-agent` (creates and improves agents and skills). How to use the team is in [CLAUDE.md](../CLAUDE.md).

### Agents
| Code | Expert | File | Agent name |
|---|---|---|---|
| STR | E-commerce Strategy Advisor | `.claude/agents/ecommerce-strategy-advisor.md` | `ecommerce-strategy-advisor` |
| PM | Engagement Manager | `.claude/agents/engagement-manager.md` | `engagement-manager` |
| PRD | Product Research Analyst | `.claude/agents/product-research-analyst.md` | `product-research-analyst` |
| ECO | Unit Economics & Pricing Analyst | `.claude/agents/unit-economics-analyst.md` | `unit-economics-analyst` |
| SRC | Sourcing & Supplier Specialist | `.claude/agents/sourcing-specialist.md` | `sourcing-specialist` |
| TRD | International Trade & Customs Advisor | `.claude/agents/trade-customs-advisor.md` | `trade-customs-advisor` |
| LOG | Logistics & Fulfillment Advisor | `.claude/agents/logistics-fulfillment-advisor.md` | `logistics-fulfillment-advisor` |
| SHP | Shopify Store Architect | `.claude/agents/shopify-store-architect.md` | `shopify-store-architect` |
| CRO | Conversion Optimization Specialist | `.claude/agents/conversion-optimization-specialist.md` | `conversion-optimization-specialist` |
| CPY | Brand & Direct-Response Copywriter | `.claude/agents/brand-copywriter.md` | `brand-copywriter` |
| CRS | Creative Strategist | `.claude/agents/creative-strategist.md` | `creative-strategist` |
| VID | AI Video Production Specialist | `.claude/agents/ai-video-producer.md` | `ai-video-producer` |
| MET | Meta Ads Specialist | `.claude/agents/meta-ads-specialist.md` | `meta-ads-specialist` |
| TTK | TikTok Ads & Shop Specialist | `.claude/agents/tiktok-specialist.md` | `tiktok-specialist` |
| CRT | Creator & Influencer Partnerships Specialist | `.claude/agents/creator-partnerships-specialist.md` | `creator-partnerships-specialist` |
| RET | Email & SMS Retention Specialist | `.claude/agents/retention-marketing-specialist.md` | `retention-marketing-specialist` |
| ANA | Analytics & Attribution Specialist | `.claude/agents/analytics-attribution-specialist.md` | `analytics-attribution-specialist` |
| CX | Customer Experience & Support Advisor | `.claude/agents/customer-experience-advisor.md` | `customer-experience-advisor` |
| PAY | Payments & Risk Advisor | `.claude/agents/payments-risk-advisor.md` | `payments-risk-advisor` |
| LAW | E-commerce Legal & Regulatory Advisor | `.claude/agents/legal-regulatory-advisor.md` | `legal-regulatory-advisor` |
| POL | Ad Policy & AI-Disclosure Specialist | `.claude/agents/ad-policy-compliance-specialist.md` | `ad-policy-compliance-specialist` |
| TAX | Tax & Accounting Advisor | `.claude/agents/tax-accounting-advisor.md` | `tax-accounting-advisor` |
| ARC | AI Agent Architect | `.claude/agents/ai-agent-architect.md` | `ai-agent-architect` |
| INT | Automation & Integrations Engineer | `.claude/agents/integrations-engineer.md` | `integrations-engineer` |
| GOV | AI Governance & Security Advisor | `.claude/agents/ai-governance-advisor.md` | `ai-governance-advisor` |
| — | Orchestrator | `.claude/agents/orchestrator.md` | `orchestrator` |
| — | Meta agent | `.claude/agents/meta-agent.md` | `meta-agent` |

### Skills
| ID | Skill | Folder in `.claude/skills/` |
|---|---|---|
| B1 | Unit economics modelling | `unit-economics` |
| B2 | Pricing and offer design | `pricing-and-offers` |
| B3 | Market and niche strategy | `market-and-niche-strategy` |
| B4 | Product evaluation and scoring | `product-evaluation-scoring` |
| B5 | Supplier vetting and negotiation | `supplier-vetting` |
| B6 | Customs, tariffs and landed cost | `customs-and-landed-cost` |
| B7 | Budgeting and cash planning | `budget-and-cash-planning` |
| B8 | Payments and chargeback risk | `payments-and-chargeback-risk` |
| B9 | Tax and accounting | `tax-and-accounting` |
| B10 | Project and stakeholder management | `engagement-management` |
| L1 | Consumer protection law (FTC) | `ftc-consumer-protection` |
| L2 | Product safety and IP | `product-safety-and-ip` |
| L3 | Privacy and marketing consent | `privacy-and-marketing-consent` |
| L4 | Ad platform policies | `ad-platform-policies` |
| L5 | AI disclosure and likeness rights | `ai-disclosure-and-likeness` |
| M1 | Consumer insight and angle finding | `consumer-insight-angles` |
| M2 | Direct-response copywriting | `direct-response-copywriting` |
| M3 | Creative testing and fatigue | `creative-testing` |
| M4 | AI video and image generation | `ai-video-generation` |
| M5 | Video editing and platform specs | `video-editing-and-specs` |
| M6 | Meta media buying | `meta-media-buying` |
| M7 | TikTok ads and TikTok Shop | `tiktok-ads-and-shop` |
| M8 | Creator and affiliate management | `creator-affiliate-management` |
| M9 | Conversion rate optimization | `conversion-optimization` |
| M10 | Email and SMS retention | `email-sms-retention` |
| M11 | Brand and voice | `brand-voice` |
| T1 | Demand research and data scraping | `demand-research` |
| T2 | Shopify platform and Admin API | `shopify-platform` |
| T3 | Ad platform APIs and MCP servers | `ad-platform-apis-mcp` |
| T4 | Supplier APIs | `supplier-apis` |
| T5 | Tracking and attribution | `tracking-and-attribution` |
| T6 | Data modelling and KPI reporting | `kpi-reporting` |
| T7 | Multi-agent system design | `multi-agent-design` |
| T8 | AI safety, security and guardrails | `ai-guardrails-security` |
| T9 | Platform terms of service | `platform-terms-of-service` |
| O1 | Order fulfillment and shipping standards | `fulfillment-and-shipping` |
| O2 | Customer support and returns | `customer-support` |
| O3 | Dispute and chargeback handling | `chargeback-disputes` |
| O4 | Store policies and customer terms | `store-policies` |
| — | Expert routing (orchestrator) | `expert-routing` |
| — | Panel synthesis (orchestrator) | `panel-synthesis` |
| — | Agent authoring (meta-agent) | `agent-authoring` |
| — | Skill authoring (meta-agent) | `skill-authoring` |

Check the wiring with `python3 .claude/skills/agent-authoring/scripts/validate_team.py`.
