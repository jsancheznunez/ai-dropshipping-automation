---
name: expert-routing
description: "Map a question about the dropshipping business to the right experts on the panel. Use when deciding which expert agents to consult, or when you are unsure who owns a topic."
---

# Expert routing

Use this skill to choose experts. Pick the **smallest set that covers the question** — usually 2–4 experts. Add a checker when the answer involves money, claims or automation:
- Money or spend plans → add `unit-economics-analyst` or `payments-risk-advisor`.
- Ads, videos, copy or claims → add `ad-policy-compliance-specialist` (and `legal-regulatory-advisor` for legal exposure).
- Automation with write access → add `ai-governance-advisor`.

## Routing table
| Question type | Experts (lead first) |
|---|---|
| Is the business / a niche / a channel worth it? Positioning, scale or stop | `ecommerce-strategy-advisor`, `unit-economics-analyst`, `product-research-analyst`, `meta-ads-specialist` |
| Find or judge products with proven demand | `product-research-analyst`, `unit-economics-analyst`, `sourcing-specialist`, `legal-regulatory-advisor` |
| Pricing, margins, break-even ROAS/CPA, budgets | `unit-economics-analyst`, `trade-customs-advisor`, `payments-risk-advisor` |
| Suppliers, samples, sourcing | `sourcing-specialist`, `trade-customs-advisor`, `logistics-fulfillment-advisor`, `legal-regulatory-advisor` |
| Tariffs, duties, de minimis, landed cost | `trade-customs-advisor`, `unit-economics-analyst`, `sourcing-specialist`, `tax-accounting-advisor` |
| Shipping times, fulfillment, 3PL, tracking | `logistics-fulfillment-advisor`, `sourcing-specialist`, `customer-experience-advisor` |
| Shopify setup, theme, apps, store automation | `shopify-store-architect`, `conversion-optimization-specialist`, `integrations-engineer` |
| Product page and conversion problems | `conversion-optimization-specialist`, `shopify-store-architect`, `brand-copywriter`, `analytics-attribution-specialist` |
| Brand, copy, product descriptions | `brand-copywriter`, `creative-strategist`, `ad-policy-compliance-specialist` |
| Ad creative: angles, hooks, scripts, video production | `creative-strategist`, `ai-video-producer`, `brand-copywriter`, `ad-policy-compliance-specialist` |
| Facebook/Instagram ads | `meta-ads-specialist`, `creative-strategist`, `analytics-attribution-specialist`, `unit-economics-analyst` |
| TikTok ads, organic TikTok, TikTok Shop | `tiktok-specialist`, `creator-partnerships-specialist`, `logistics-fulfillment-advisor`, `ad-policy-compliance-specialist` |
| Influencers, UGC creators, affiliates | `creator-partnerships-specialist`, `tiktok-specialist`, `legal-regulatory-advisor` |
| Email and SMS | `retention-marketing-specialist`, `brand-copywriter`, `legal-regulatory-advisor` |
| Tracking, attribution, KPIs, dashboards | `analytics-attribution-specialist`, `integrations-engineer`, `unit-economics-analyst` |
| Customer support, returns, refunds, disputes | `customer-experience-advisor`, `payments-risk-advisor`, `logistics-fulfillment-advisor` |
| Payment processors, reserves, chargebacks | `payments-risk-advisor`, `customer-experience-advisor`, `unit-economics-analyst` |
| Legal risk: FTC, product safety, IP, privacy | `legal-regulatory-advisor`, `ad-policy-compliance-specialist`, `trade-customs-advisor` |
| Ad approval and AI disclosure | `ad-policy-compliance-specialist`, `legal-regulatory-advisor`, `ai-video-producer` |
| Entity, sales tax, accounting, filings | `tax-accounting-advisor`, `legal-regulatory-advisor`, `payments-risk-advisor` |
| Designing or extending the agent team | `ai-agent-architect`, `integrations-engineer`, `ai-governance-advisor`, `engagement-manager` |
| Integrations and APIs (Shopify, Meta, TikTok, CJ, HeyGen, Klaviyo) | `integrations-engineer`, `ai-agent-architect`, `ai-governance-advisor` |
| Guardrails, approvals, security, platform terms | `ai-governance-advisor`, `ai-agent-architect`, `payments-risk-advisor`, `legal-regulatory-advisor` |
| Project plan, status, risks, decisions | `engagement-manager`, `ecommerce-strategy-advisor` |
| Launch a new product end to end | `product-research-analyst`, `unit-economics-analyst`, `sourcing-specialist`, `trade-customs-advisor`, `shopify-store-architect`, `creative-strategist`, `ai-video-producer`, `meta-ads-specialist`, `ad-policy-compliance-specialist`, `legal-regulatory-advisor` |

## Full roster
| Agent | Code | Expert | Job |
|---|---|---|---|
| `ecommerce-strategy-advisor` | STR | E-commerce Strategy Advisor | Judges whether the business model works in the 2026 US market and gives go/no-go calls on niches, channels and scale-up timing. |
| `engagement-manager` | PM | Engagement Manager | Plans and tracks the engagement: workplan, milestones, risks, decision log and status reports, so the project moves from research to launch on schedule. |
| `product-research-analyst` | PRD | Product Research Analyst | Finds products with proven US demand from ad libraries, TikTok, Amazon and Google Trends, and scores them with the 100-point rubric. |
| `unit-economics-analyst` | ECO | Unit Economics & Pricing Analyst | Models landed cost, contribution margin, break-even ROAS/CPA and pricing, and says whether a product can make money after ads. |
| `sourcing-specialist` | SRC | Sourcing & Supplier Specialist | Compares suppliers (CJ, AliExpress, Zendrop, US warehouses), vets them with the scorecard and advises on samples and negotiation. |
| `trade-customs-advisor` | TRD | International Trade & Customs Advisor | Explains the duty stack, the end of de minimis, who the importer of record is and the 2027 tariff deadlines, and checks "duties included" quotes. |
| `logistics-fulfillment-advisor` | LOG | Logistics & Fulfillment Advisor | Sets shipping-time standards, order-to-tracking flow and TikTok Shop dispatch rules, and advises when to move stock into a US warehouse (3PL). |
| `shopify-store-architect` | SHP | Shopify Store Architect | Designs the Shopify setup: plan, theme, product pages, apps, policies, payments and the AI-channel (agentic commerce) settings. |
| `conversion-optimization-specialist` | CRO | Conversion Optimization Specialist | Finds what stops visitors buying and designs page and offer tests against Shopify conversion benchmarks. |
| `brand-copywriter` | CPY | Brand & Direct-Response Copywriter | Sets the brand voice and writes product pages, offers, ad copy and emails that sell without making claims the evidence can't support. |
| `creative-strategist` | CRS | Creative Strategist | Turns customer insight into ad angles, hooks and scripts, and plans creative tests built on distinct concepts (what Meta's Andromeda rewards). |
| `ai-video-producer` | VID | AI Video Production Specialist | Advises on and produces AI video (avatars, Veo, HeyGen, ElevenLabs voice), editing, platform specs and cost per variant. |
| `meta-ads-specialist` | MET | Meta Ads Specialist | Plans Facebook and Instagram campaigns (Advantage+ sales, tracking, budgets) and applies the kill/scale rules. |
| `tiktok-specialist` | TTK | TikTok Ads & Shop Specialist | Advises on TikTok ads (Smart+, Spark Ads, GMV Max), organic content and whether and how to sell through TikTok Shop. |
| `creator-partnerships-specialist` | CRT | Creator & Influencer Partnerships Specialist | Finds and manages creators and affiliates for UGC, Spark Ads and TikTok Shop, with contracts, usage rights and disclosure in place. |
| `retention-marketing-specialist` | RET | Email & SMS Retention Specialist | Designs Klaviyo flows and campaigns (welcome, abandoned cart, post-purchase, win-back) and keeps SMS consent legal. |
| `analytics-attribution-specialist` | ANA | Analytics & Attribution Specialist | Makes sure tracking (Pixel, CAPI, Events API) is right and turns platform and Shopify data into profit per SKU and blended MER. |
| `customer-experience-advisor` | CX | Customer Experience & Support Advisor | Designs support for order-status questions, returns, refunds and delay notices, and the evidence process for chargebacks. |
| `payments-risk-advisor` | PAY | Payments & Risk Advisor | Advises on Shopify Payments, PayPal, reserves and payout holds, and keeps chargebacks well under Visa and Mastercard thresholds. |
| `legal-regulatory-advisor` | LAW | E-commerce Legal & Regulatory Advisor | Flags legal exposure: FTC rules (Mail Order, fake reviews, endorsements), product safety (CPSC, FCC, FDA, Prop 65), IP and privacy laws. |
| `ad-policy-compliance-specialist` | POL | Ad Policy & AI-Disclosure Specialist | Checks every ad, video and claim against Meta and TikTok policies and AI-labelling rules (TikTok toggle, Meta AI info, NY and CA laws). |
| `tax-accounting-advisor` | TAX | Tax & Accounting Advisor | Advises on business entity, EIN, sales-tax nexus and Shopify Tax, bookkeeping and filings such as Form 5472 for foreign-owned LLCs. |
| `ai-agent-architect` | ARC | AI Agent Architect | Designs the agent team: roles, orchestrator–worker pattern, shared data model, Claude Agent SDK and MCP setup. |
| `integrations-engineer` | INT | Automation & Integrations Engineer | Connects the systems: Shopify Admin API, Meta and TikTok MCPs, CJ API, HeyGen and Klaviyo, with rate limits and webhooks handled. |
| `ai-governance-advisor` | GOV | AI Governance & Security Advisor | Sets the guardrails: spend caps, approval gates, kill switch, prompt-injection defences, secrets handling, audit logs and platform terms. |

The full skills matrix is in `docs/expert-roster.md`. If no expert fits, answer what you can, say which expertise is missing, and suggest asking `meta-agent` to create one.
