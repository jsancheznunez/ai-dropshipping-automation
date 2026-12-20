# Operating team: agents that run the store

> The advisory panel of experts who advise on the project is in [expert-roster.md](expert-roster.md). This doc covers the agents that operate the business day to day, with their permissions, handoffs and human approvals.

This doc replaces the earlier plan of six agents. Instead, 18 specialized AI experts each own one area of the business. Each expert has a narrow job, its own tools and permissions, and a clear handoff to the next expert. The project's direction stays the same: product discovery → profitability validation → supplier research → Shopify → video creation → advertising → sales operations.

The experts are grouped into **seven pods**. The pods match the six roles in [08 §1](08-ai-agent-architecture.md#1-the-six-agent-roles), plus a separate Governance pod. So the data model, tool gates and guardrails in doc 08 still apply; they are just divided among more specialists.

> **Status:** design proposal, Dec 2026. Thresholds marked **[heuristic]** are starting values to tune with the store's own data. Doc references (e.g. [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules)) point to the evidence behind each rule.

---

## 1. Expert roster

| Code | Expert | Pod | One-line job description | Primary docs | Phase |
|---|---|---|---|---|---|
| **ORC** | Chief of Staff (Orchestrator) | Governance | Plans the week, routes tasks between experts, tracks the task queue and prepares every approval request for the human owner | [08](08-ai-agent-architecture.md) | Launch |
| **FIN** | Finance Controller | Governance | Keeps the budget ledger, enforces spend caps, reconciles revenue, ad spend and payouts daily, and watches cash, payment reserves and chargebacks | [07 §7–8](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) | Launch |
| **CMP** | Compliance Reviewer (Evaluator) | Governance | Independently checks every ad, claim, listing and video for platform policy, FTC, AI-disclosure and product-safety rules before it goes live | [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules), [07 §4–6](07-legal-tax-and-unit-economics.md) | Launch |
| **TRD** | Trend Scout | Discovery | Sweeps Meta Ad Library, TikTok Creative Center and Shop data, Amazon movers and Google Trends, and clusters ads into product candidates with ≥2 independent demand signals | [01 §1–3](01-product-research.md) | Launch |
| **PRF** | Profitability Analyst | Discovery | Validates each candidate: landed cost with duties, contribution margin, break-even ROAS and CPA, and the 100-point score, then recommends test, watch or reject | [01 §5](01-product-research.md), [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) | Launch |
| **TAR** | Customs & Tariff Analyst | Discovery | Classifies products by tariff code, keeps the `tariff_rates` table current, checks suppliers' "duties included" (DDP) quotes, and flags tariff deadline changes | [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis), [02](02-suppliers-and-fulfillment.md) | Launch (light), grows with scale |
| **SUP** | Supplier Sourcing Analyst | Supply | Finds and compares suppliers (CJ, AliExpress, US warehouses), runs the supplier scorecard, orders samples and negotiates price and shipping | [02](02-suppliers-and-fulfillment.md) | Launch |
| **LOG** | Fulfillment & Logistics Manager | Supply | Turns paid Shopify orders into supplier orders, syncs tracking, watches dispatch and delivery times, and plans the move to a US warehouse (3PL) | [02 §4–5](02-suppliers-and-fulfillment.md), [05 §4](05-tiktok-ads-and-shop.md) | Launch |
| **STO** | Shopify Store Builder | Store | Builds and maintains the theme, product pages, collections, policies and apps, and runs conversion (CRO) tests | [06](06-shopify-store.md) | Launch |
| **CPY** | Brand & Copywriter | Store | Writes the brand voice, product descriptions, offers, ad copy and email copy, with claims kept inside what the evidence supports | [06](06-shopify-store.md), [04 §5](04-meta-ads-facebook-instagram.md) | Launch |
| **CRM** | Retention Marketer (Email/SMS) | Store | Builds and tunes Klaviyo flows (welcome, abandoned cart, post-purchase, win-back) and campaigns, with consent kept compliant with the TCPA and CAN-SPAM laws | [06](06-shopify-store.md), [07 §6](07-legal-tax-and-unit-economics.md) | Month 2 |
| **SUPT** | Customer Support Agent | Sales Ops | Answers order-status ("where is my order") and product questions, handles returns and refunds within policy, and prepares chargeback evidence | [06](06-shopify-store.md), [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) | Launch |
| **CRS** | Creative Strategist | Creative | Turns product insights and reviews into angles, hooks, scripts and creative briefs, and plans which concepts to test | [03 §2–4](03-ai-video-creation.md) | Launch |
| **VID** | AI Video Producer | Creative | Produces avatar, demo and b-roll videos with HeyGen, Veo, ElevenLabs and similar tools, edits, captions and exports variants to each platform's specs and safe zones | [03 §1, §3, §6](03-ai-video-creation.md) | Launch |
| **MET** | Meta Media Buyer | Advertising | Builds paused Facebook and Instagram campaigns, uploads creatives, reads results and proposes kill, iterate and scale decisions | [04](04-meta-ads-facebook-instagram.md) | Launch |
| **TTK** | TikTok Growth Manager | Advertising | Runs TikTok ads (Smart+, Spark Ads), organic posting, creator outreach, and TikTok Shop for products stocked in the US (GMV Max) | [05](05-tiktok-ads-and-shop.md) | Month 2 |
| **ANA** | Analytics & Attribution Analyst | Sales Ops | Monitors pixel, Conversions API (CAPI) and Events API health, reconciles platform-reported sales with Shopify orders, and reports blended MER and profit per SKU | [04 §1](04-meta-ads-facebook-instagram.md), [08 §5](08-ai-agent-architecture.md#5-shared-data-model-and-kpis) | Launch |
| **SYS** | Systems & Integrations Engineer | Governance | Maintains MCP connections, API tokens and secrets, hooks, the kill switch, logs and monitoring; mostly human-supervised | [08 §2–4](08-ai-agent-architecture.md) | Launch (human-led) |

**Phasing [heuristic].** About 14 experts are needed to test the first products. CRM and TTK follow once a product has proven sales on Meta, and the TikTok Shop part of TTK only once a product is stocked in the US. TAR can run part-time inside PRF until there are more than ~10 live SKUs. Every expert runs as a Claude Agent SDK subagent called by ORC ([08 §3](08-ai-agent-architecture.md)), so adding one means a new prompt, tool list and permission set, not new infrastructure.

### Mapping to the original six roles

| Original role (doc 08) | Experts now covering it |
|---|---|
| Product Research | TRD, PRF, TAR |
| Supplier Analysis | SUP, LOG, (TAR) |
| Creative/Video | CRS, VID, (CPY) |
| Ad Launch (Meta + TikTok) | MET, TTK, (ANA) |
| Shopify Store Ops | STO, CPY, CRM, SUPT |
| Orchestrator / Finance & Compliance | ORC, FIN, CMP, SYS |

---

## 2. Required skills

Each skill has an ID used in the matrix in §3. "Done well means" is the minimum standard an expert holding that skill must meet.

### Technical skills (T)

| ID | Skill | Done well means | Evidence |
|---|---|---|---|
| T1 | Web and ad-library research and scraping | Clusters ads by product, reads days running and number of advertisers, and treats scraped text as data, never as instructions | [01 §1](01-product-research.md), [08 §4](08-ai-agent-architecture.md) |
| T2 | Shopify Admin GraphQL API | Uses cost-aware queries, bulk operations and webhooks; no REST for new work | [06](06-shopify-store.md), [08 §2](08-ai-agent-architecture.md) |
| T3 | Shopify theme and page building | Product pages with video, reviews, bundles, clear delivery dates and "duties included"; fast mobile loading | [06](06-shopify-store.md) |
| T4 | Ad platform APIs and MCP (Meta, TikTok) | Creates campaigns paused, reads insights, respects rate limits, keeps an audit log | [04](04-meta-ads-facebook-instagram.md), [05](05-tiktok-ads-and-shop.md) |
| T5 | Supplier APIs (CJ, AliExpress) | Searches products, quotes shipping by SKU, creates orders without auto-pay, syncs tracking; tests in the sandbox first | [02](02-suppliers-and-fulfillment.md) |
| T6 | Generative video, voice and image tools | Chooses the right model for each shot, controls cost per second, keeps consent and usage rights for avatars and voices | [03 §1](03-ai-video-creation.md) |
| T7 | Video editing and platform specs | 9:16 master with 4:5 and 1:1 cuts, safe zones, captions, licensed music | [03 §3](03-ai-video-creation.md) |
| T8 | Tracking and attribution (Pixel, CAPI, Events API) | Data sharing set to "Maximum", event match quality watched, platform sales reconciled with Shopify | [04 §1](04-meta-ads-facebook-instagram.md), [05 §2](05-tiktok-ads-and-shop.md) |
| T9 | Email/SMS platform (Klaviyo) | Flows built with segmentation and consent fields; deliverability watched | [06](06-shopify-store.md) |
| T10 | Agent ops: MCP, hooks, secrets, monitoring | Approval hooks tested, secrets kept out of the repo, kill switch works, pinned SDK versions | [08 §3–4](08-ai-agent-architecture.md) |
| T11 | Data modelling and SQL | Writes to the shared tables with schema-valid rows that carry `evidence_urls` and `as_of` | [08 §5](08-ai-agent-architecture.md#5-shared-data-model-and-kpis) |

### Business skills (B)

| ID | Skill | Done well means | Evidence |
|---|---|---|---|
| B1 | Unit economics | Computes contribution margin, break-even ROAS = 1 ÷ CM%, break-even CPA and target ROAS per SKU | [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |
| B2 | Pricing and offer design | Price ≥3× landed cost incl. duty; margin ≥50% target, reject <40%; bundles and quantity breaks | [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |
| B3 | Customs, tariffs and landed cost | Builds the duty stack by tariff code and origin; checks DDP quotes; knows 2027 deadlines | [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis) |
| B4 | Supplier evaluation and negotiation | Applies the scorecard, orders samples, compares quoted vs tested delivery times | [02 §3](02-suppliers-and-fulfillment.md) |
| B5 | Budgeting and cash management | Daily ledger, caps, reserve exposure (up to 120-day holds), cash buffer | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) |
| B6 | Legal and regulatory compliance | FTC Mail Order Rule, fake-reviews rule, endorsement guides, CPSC/FCC/FDA, Prop 65, sales-tax nexus | [07 §2–6](07-legal-tax-and-unit-economics.md) |
| B7 | Product and market judgment | Spots problem-solving, demonstrable, non-commodity products; avoids the blocklist | [01 §3–4](01-product-research.md) |
| B8 | Risk management | Watches chargebacks (<0.5%), refunds, account restrictions and reserve notices; trips the kill switch | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds), [08 §4](08-ai-agent-architecture.md) |

### Marketing skills (M)

| ID | Skill | Done well means | Evidence |
|---|---|---|---|
| M1 | Consumer insight and angle finding | Mines reviews, comments and competitors' ads for pains, objections and desires | [03 §2](03-ai-video-creation.md) |
| M2 | Direct-response copywriting | Hook → problem → demo → proof → CTA; 15–25 s scripts; claims backed by evidence | [03 §2](03-ai-video-creation.md) |
| M3 | Creative testing | Many distinct concepts rather than small tweaks (Andromeda); reads hook rate, hold rate and CTR; spots fatigue | [03 §4](03-ai-video-creation.md), [04 §2](04-meta-ads-facebook-instagram.md) |
| M4 | Meta media buying | Advantage+ sales campaigns, budget and bid rules, the kill/scale table | [04](04-meta-ads-facebook-instagram.md) |
| M5 | TikTok marketing | Smart+, Spark Ads, GMV Max, organic trends, Commercial Music Library, creator affiliates | [05](05-tiktok-ads-and-shop.md) |
| M6 | Conversion optimization (CRO) | Tests page elements against benchmarks (≈1.3% average conversion, 2.8%+ top 20%) | [06](06-shopify-store.md) |
| M7 | Retention marketing | Flows that bring ~41% of email revenue; win-back and post-purchase upsell | [06](06-shopify-store.md) |
| M8 | Brand and voice | Consistent tone and visual identity across store, ads and email | [06](06-shopify-store.md) |
| M9 | AI-disclosure and ad-policy literacy | TikTok AI toggle, Meta "AI info", NY/CA synthetic-performer laws, no fake testimonials, no banned before/after claims | [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules), [04 §5](04-meta-ads-facebook-instagram.md) |

### Operational skills (O)

| ID | Skill | Done well means | Evidence |
|---|---|---|---|
| O1 | Order fulfillment and tracking | Paid order → supplier order → tracking within SLA; ≥95% valid tracking | [02](02-suppliers-and-fulfillment.md), [05 §4](05-tiktok-ads-and-shop.md) |
| O2 | Customer service | Fast, honest replies; delay notices as the Mail Order Rule requires; refunds within policy | [06](06-shopify-store.md), [07 §4](07-legal-tax-and-unit-economics.md) |
| O3 | Dispute and chargeback handling | Evidence packets (tracking, proof of delivery, communications) filed on time | [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds) |
| O4 | KPI reporting and analytics | Daily per-SKU profit, blended MER, CPA vs break-even CPA; flags anomalies | [08 §5](08-ai-agent-architecture.md#5-shared-data-model-and-kpis) |
| O5 | Project coordination | Task queue, deadlines, dependencies, weekly plan and review | [08 §3](08-ai-agent-architecture.md) |
| O6 | Approval request writing | Request states amount, product, break-even rationale, rule triggered and rollback plan | [08 §4](08-ai-agent-architecture.md) |
| O7 | Documentation and knowledge upkeep | Updates canonical docs (07, 04 §4, 03 §5) when facts change; logs decisions | [README](README.md) |

---

## 3. Skills matrix

**●** = primary owner (accountable for the standard) · **○** = uses the skill regularly. Every skill has exactly one primary owner.

| Skill | ORC | FIN | CMP | TRD | PRF | TAR | SUP | LOG | STO | CPY | CRM | SUPT | CRS | VID | MET | TTK | ANA | SYS | Shared by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 Research & scraping | | | | ● | ○ | | ○ | | | | | | ○ | | ○ | ○ | | | 6 |
| T2 Shopify Admin API | | | | | | | | ○ | ● | | ○ | ○ | | | | | ○ | ○ | 6 |
| T3 Theme & page building | | | | | | | | | ● | ○ | | | | | | | | | 2 |
| T4 Ad APIs & MCP | | | | | | | | | | | | | | | ● | ○ | ○ | ○ | 4 |
| T5 Supplier APIs | | | | | | | ● | ○ | | | | | | | | | | ○ | 3 |
| T6 Generative video/voice/image | | | | | | | | | ○ | | | | ○ | ● | | ○ | | | 4 |
| T7 Editing & platform specs | | | | | | | | | | | | | ○ | ● | ○ | ○ | | | 4 |
| T8 Tracking & attribution | | ○ | | | | | | | ○ | | | | | | ○ | ○ | ● | ○ | 6 |
| T9 Klaviyo | | | | | | | | | | ○ | ● | ○ | | | | | ○ | | 4 |
| T10 Agent ops & security | ○ | | | | | | | | | | | | | | | | | ● | 2 |
| T11 Data modelling & SQL | ○ | ○ | | ○ | ○ | ○ | ○ | ○ | | | | | | | | | ○ | ● | 9 |
| B1 Unit economics | ○ | ○ | | | ● | ○ | ○ | | | | | | | | ○ | ○ | ○ | | 8 |
| B2 Pricing & offers | | ○ | | | ● | | | | ○ | ○ | ○ | | ○ | | | | | | 6 |
| B3 Customs & landed cost | | ○ | | | ○ | ● | ○ | ○ | | | | | | | | | | | 5 |
| B4 Supplier evaluation | | | | | | ○ | ● | ○ | | | | | | | | | | | 3 |
| B5 Budget & cash | ○ | ● | | | | | | | | | | | | | ○ | ○ | | | 4 |
| B6 Legal & regulatory | ○ | ○ | ● | | | ○ | ○ | ○ | ○ | ○ | ○ | ○ | | | | | | | 10 |
| B7 Product & market judgment | ○ | | | ● | ○ | | ○ | | | | | | ○ | | | ○ | | | 6 |
| B8 Risk management | ○ | ● | ○ | | | | | ○ | | | | ○ | | | ○ | ○ | ○ | ○ | 9 |
| M1 Consumer insight | | | | ○ | | | | | | ○ | ○ | ○ | ● | | | ○ | | | 6 |
| M2 DR copywriting | | | | | | | | | ○ | ● | ○ | | ○ | ○ | | ○ | | | 6 |
| M3 Creative testing | | | | | | | | | | | | | ● | ○ | ○ | ○ | ○ | | 5 |
| M4 Meta media buying | | | | | | | | | | | | | ○ | | ● | | ○ | | 3 |
| M5 TikTok marketing | | | | ○ | | | | | | | | | ○ | ○ | | ● | ○ | | 5 |
| M6 CRO | | | | | | | | | ● | ○ | | | | | | | ○ | | 3 |
| M7 Retention marketing | | | | | | | | | | ○ | ● | ○ | | | | | ○ | | 4 |
| M8 Brand & voice | | | | | | | | | ○ | ● | ○ | ○ | ○ | ○ | | ○ | | | 7 |
| M9 Disclosure & ad policy | | | ● | | | | | | | ○ | ○ | | ○ | ○ | ○ | ○ | | | 7 |
| O1 Fulfillment & tracking | | | | | | | ○ | ● | ○ | | | ○ | | | | ○ | | | 5 |
| O2 Customer service | | | | | | | | ○ | | | ○ | ● | | | | ○ | | | 4 |
| O3 Disputes & chargebacks | | ○ | | | | | | ○ | | | | ● | | | | | | | 3 |
| O4 KPI reporting | ○ | ○ | | | ○ | | | ○ | | | ○ | | | | ○ | ○ | ● | | 8 |
| O5 Project coordination | ● | | | | | | | | | | | | | | | | | ○ | 2 |
| O6 Approval requests | ● | ○ | | | ○ | | ○ | | ○ | | | ○ | | | ○ | ○ | | | 8 |
| O7 Knowledge upkeep | ● | ○ | ○ | | | ○ | | | | | | | | | | | | ○ | 5 |

**What the matrix shows**
- **Most-shared skills:** legal/regulatory (10 experts), data modelling (9), risk management (9), unit economics (8), KPI reporting (8) and approval writing (8). These belong in a shared base prompt and shared tools: one `unit_economics` calculator, one policy checklist and one approval-request template. They should not be re-implemented per expert.
- **Single points of failure:** theme building (STO), agent ops (SYS) and project coordination (ORC) each have only one backup. Keep their procedures documented so another expert or a human can step in.
- **Independence:** CMP owns policy checks but does no content creation, so its review stays independent. Doc 08 recommends a differently prompted, ideally different, model for it.

---

## 4. Agent collaboration

### 4.1 Main pipeline (product to sale)

```
TRD ──candidates──▶ PRF ◀──duty rates── TAR
                     │  (score ≥75 → test)          ◀── SUP supplier offers & landed cost
                     ▼
             ORC: test proposal ──▶ HUMAN approves test budget + product
                     │
     ┌───────────────┼──────────────────────┐
     ▼               ▼                      ▼
   SUP/LOG        STO + CPY             CRS ──briefs──▶ VID
 (samples,     (product page,                │
  order flow)   policies, offer)             ▼
     │               │                CMP policy check ◀── also checks pages & copy
     │               ▼                      │
     │        ANA verifies tracking         ▼
     │               │              MET / TTK build PAUSED campaigns
     │               └──────────────────────┤
     │                                      ▼
     │                    ORC ──▶ HUMAN approves activation & daily cap
     ▼                                      ▼
 LOG fulfils orders ◀── Shopify orders ◀── live ads
     │                                      │
     ▼                                      ▼
 SUPT handles customers           ANA daily report ──▶ MET/TTK kill/iterate/scale proposals
     │                                      │
     └──────────▶ FIN ledger & profit ◀─────┘ ──▶ ORC weekly review ──▶ HUMAN
```

### 4.2 Handoffs and artifacts

Experts exchange **schema-valid records in the shared tables** ([08 §5](08-ai-agent-architecture.md#5-shared-data-model-and-kpis)), not free text. Every record carries `created_by_agent`, `status`, `evidence_urls` and `as_of`.

| From → To | Artifact (table / object) | Trigger | Acceptance check |
|---|---|---|---|
| TRD → PRF | `product_candidates` (signals, links, competitor ads) | Daily/weekly sweep | ≥2 independent demand signals; not on blocklist |
| TAR → PRF, SUP, FIN | `tariff_rates` (HTS code, duty stack, as-of) | New candidate; monthly; tariff event | Source URL ≤30 days old |
| SUP → PRF | `supplier_offers` (unit cost, DDP shipping, days to US, scorecard) | Candidate passes first filter | ≥2 offers compared; DDP quote passes TAR check |
| PRF → ORC | Test proposal (score, CM%, break-even ROAS/CPA, budget ask) | Score ≥75 **[heuristic]** | Break-even ROAS ≤ ~2.0 (median Meta ROAS 1.89) |
| ORC → HUMAN | Approval request ([§5](#5-human-approval-responsibilities)) | Any gated action | Uses the O6 template |
| CRS → VID | Creative brief (angle, hook set, script, shot list, disclosure notes) | Test approved; fatigue signal | 3–5 distinct concepts per product |
| VID → CMP | `creatives` rows + files | Render complete | Specs and safe zones met; AI flag set |
| STO/CPY → CMP | Draft product page, offer and claims | Before publish | Delivery dates and "duties included" shown; policies present |
| CMP → MET/TTK/STO | Pass/fail with reasons | Every asset | Fail = blocked; rework goes back to the author |
| ANA → MET/TTK | Tracking-health check | Before any campaign build | Pixel/CAPI firing; test purchase recorded |
| MET/TTK → ORC | Paused campaign + activation request | Assets passed CMP | Budget within the approved test cap |
| ANA → MET/TTK, FIN | Daily `performance` + reconciled orders | Daily | Platform sales vs Shopify gap explained |
| MET/TTK → ORC | Kill/iterate/scale proposal | Every 2–3 days | Follows the [04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules) table |
| LOG → SUPT, ANA | `orders` status (supplier order, tracking, delays) | Event-driven | Delay ⇒ customer notice drafted |
| SUPT → CRS, PRF, LOG | Complaint themes, refund reasons | Weekly | Product or quality issue ⇒ flagged to SUP |
| FIN → ORC, all | `budget_ledger`, `unit_economics`, cap status | Daily | Ledger matches platform and Shopify |
| Any → ORC | Escalation | Rule breach, anomaly, policy doubt | Goes to ORC within the same run |

### 4.3 Collaboration rules

1. **ORC is the only router.** Experts do not call each other directly; ORC queues the tasks. This keeps an audit trail and stops loops.
2. **Least privilege.** Each expert gets only the tools in its row of doc 08's gate table. TRD and other experts that read scraped content get **no write tools**, which contains prompt injection.
3. **Separation of duties.** Whoever makes an asset cannot approve it (CMP checks). Whoever spends cannot keep the ledger (FIN). Whoever proposes a budget cannot activate it (human).
4. **Disagreement goes up, not around.** If two experts conflict (e.g. CRS wants a claim that CMP rejects), ORC records both positions, and a human decides when it touches money or legal risk.
5. **Anyone can pause.** Every expert may pause a campaign or trip the kill switch. Pausing is always allowed because it is the safe direction ([08 §4](08-ai-agent-architecture.md)).
6. **Canonical facts live in one place.** Tariffs, payments thresholds and unit economics are in doc 07, kill/scale rules in doc 04 §4 and AI disclosure in doc 03 §5. Experts read those docs and do not keep private copies.

### 4.4 Cadence [heuristic]

| Rhythm | What happens | Who |
|---|---|---|
| Event-driven | Orders → supplier → tracking; customer tickets; kill-switch triggers | LOG, SUPT, FIN |
| Daily | Performance pull, reconciliation, ledger, cap check, anomaly scan | ANA, FIN, MET, TTK |
| Every 2–3 days | Kill/iterate/scale decisions | MET, TTK → ORC → human for budget changes |
| Weekly | Discovery sweep and scoring, creative batch, complaint review, ORC report to owner | TRD, PRF, CRS, VID, SUPT, ORC |
| Monthly | Tariff and policy refresh, nexus check, supplier re-score, doc updates | TAR, FIN, SUP, CMP, ORC |

---

## 5. Human approval responsibilities

The human owner keeps authority over **money, accounts, legal exposure and brand-defining choices**. Experts prepare decisions; they don't make these ones. Doc 08's lessons apply: an AI "CEO" running on the same model approved lenient requests about 8× as often as it denied them, so approvals cannot be delegated to another agent.

### 5.1 Decisions that always need the owner

| # | Decision | Prepared by | Evidence the request must include | Enforced by |
|---|---|---|---|---|
| H1 | **Create or verify any account** (Shopify, Meta, TikTok, bank, supplier, Klaviyo, HeyGen) and grant API access | SYS | Purpose, scopes requested, where the secret is stored | Platform terms forbid automated account creation ([08 §7](08-ai-agent-architecture.md)) |
| H2 | **Approve a product for testing** and its total test budget | PRF → ORC | Score, CM%, break-even ROAS/CPA, supplier offer, compliance check, budget and stop-loss | ORC queue |
| H3 | **Activate any campaign** or ad (Meta, TikTok) | MET/TTK → ORC | Campaign IDs, daily cap, creatives with CMP pass, tracking check | `canUseTool` deny rule on activation tools |
| H4 | **Raise any budget or bid**, or scale a winner | MET/TTK → ORC | Rule triggered (04 §4), 3+ days of data, CPA vs break-even CPA, new daily total vs cap, rollback plan | PreToolUse cap check + approval |
| H5 | **Pay suppliers** (CJ balance top-up, `payBalance`, sample or bulk orders) | SUP/LOG → FIN | Matched paid Shopify orders or sample plan, amount vs daily supplier cap | `canUseTool` on payment tools |
| H6 | **Commit to inventory**: bulk purchase, US warehouse/3PL contract, private label | SUP/LOG → FIN | Sales velocity, cash impact, reserve exposure, contract terms | Human signature |
| H7 | **Change spend caps** (daily ad cap, supplier cap, monthly budget) | FIN | Current spend, profit trend, cash buffer | Only the owner edits cap config |
| H8 | **Publish brand-defining or bulk store changes**: theme publish, store launch, bulk price or status changes | STO → ORC | Preview, list and count of affected items, CMP pass | `canUseTool` on bulk mutations / theme publish |
| H9 | **Refunds or credits beyond written policy**, and goodwill payments | SUPT | Order history, reason, amount | Shopify refund tool gated above the policy limit |
| H10 | **Legal and regulatory filings**: LLC, EIN, sales-tax registration, Form 5472, responding to any regulator, platform or legal notice | FIN/CMP | Deadline, draft prepared for a professional, recommended adviser | Human only; not legal or tax advice |
| H11 | **Use a real person's likeness or voice**, sign creator or affiliate deals, run creator-made Spark Ads | CRS/TTK | Signed consent and usage terms, fee, disclosure plan | Human signature |
| H12 | **Organic social publishing** from brand accounts (until trust is earned) | VID/TTK | Final video, AI disclosure verified, CMP pass | `canUseTool` on publish tools |
| H13 | **Enter a new sales channel or category**: TikTok Shop, new country, restricted category (kids, electronics, cosmetics) | ORC | Rules summary, compliance checks (CPSIA, FCC, MoCRA), fulfillment readiness | ORC queue |
| H14 | **Reset the kill switch** after it trips | FIN/SYS | Cause, fix, current spend and risk status | Only the owner clears the flag |
| H15 | **Change an expert's permissions or tools** | SYS | Tool, scope, reason, rollback | Config change by the owner only |

### 5.2 What experts may do without asking [heuristic]

- **Reads:** research, reporting, drafting, generating creative files.
- **Creating paused campaigns** and draft listings (after the CMP check).
- **Creating supplier orders without payment.**
- **Refunds within written policy**, up to a set amount per order (suggested starting limit: the order value, max $50).
- **Pausing campaigns and tripping the kill switch.**

### 5.3 How approvals work

1. **Request format (O6):** action, amount, product/SKU, evidence links, rule triggered, expected outcome, rollback plan, expiry time.
2. **Channel:** ORC batches routine requests into a daily digest, and sends urgent ones (account restriction, reserve notice, chargeback spike) immediately.
3. **No answer means no.** An expired request is never treated as approval. Spend stays paused.
4. **Every decision is logged** in `approvals` with approver, time and outcome. FIN reconciles approved vs actual spend daily.
5. **Earned autonomy [heuristic]:** after about 4–8 weeks of clean logs, the owner may pre-approve narrow standing rules, such as "+20% budget on campaigns beating break-even CPA by 25%, up to $X/day total". Hard caps (H7) and the kill switch (H14) stay with the human permanently.

### 5.4 Automatic escalation to the owner

These trip the kill switch or page the owner immediately, as in [08 §4](08-ai-agent-architecture.md):
- Daily spend over the cap.
- Chargeback ratio over 0.5%.
- A Shopify reserve or hold notice.
- A Meta or TikTok account restriction.
- A ledger mismatch.
- A regulator or legal notice.
- A product safety complaint.

---

## Open questions

- **Model choice for CMP.** Use a different model vendor for independence, or the same model with a separate prompt? Doc 08 recommends "differently prompted, ideally a different model".
- **Refund auto-approval limit and test-budget defaults** need the owner's numbers.
- **When to add TTK's TikTok Shop scope.** This depends on choosing a US-warehouse supplier ([05 §4](05-tiktok-ads-and-shop.md)).
- **Whether SYS stays human-led** or becomes an agent with very narrow write access once monitoring is stable.
