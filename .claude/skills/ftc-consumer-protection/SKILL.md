---
name: ftc-consumer-protection
description: "Apply FTC rules to listings, ads, reviews, endorsements and shipping promises: Mail Order Rule, fake-reviews rule, Endorsement Guides, pricing and Made in USA. Use before publishing claims or setting delivery promises."
---

# Consumer protection law (FTC)

Use this skill to keep listings and ads within FTC rules (source: `docs/07-legal-tax-and-unit-economics.md` §4). Not legal advice.

## Rules
| Rule | Requirement |
|---|---|
| Mail Order Rule (16 CFR 435) | Reasonable basis for any stated ship time; ship within 30 days if none stated; delay-option notice and consent or refund if late. The FTC holds the store liable when its drop shipper fails to deliver. |
| Reviews & Testimonials Rule (16 CFR 465, since Oct 21, 2024) | No fake reviews (incl. AI-generated or from non-users), bought reviews, undisclosed insider reviews, review suppression, fake social proof. Up to ~$53,088 per violation. |
| Endorsement Guides (16 CFR 255) | Disclose material connections ("#ad", "Paid partnership"); the advertiser is liable for creator claims and must monitor them. |
| Made in USA (16 CFR 323) | Unqualified claim needs "all or virtually all" US content — never for China-sourced goods. |
| Deceptive Pricing (16 CFR 233) | "Was" prices need a genuine prior price; no fake timers or false scarcity. |
| Click-to-cancel | 2024 rule vacated July 2025; ROSCA and state auto-renewal laws still apply. |
| Junk fees | California SB 478 and others require all-in pricing. |

## Guardrails [heuristic]
- Base delivery windows on the supplier's actual 90th-percentile delivery time.
- Auto-send delay notices when tracking slips.
- Never generate customer reviews; import only real buyer reviews.
- AI avatars must not deliver first-person purchase claims unless reproducing a real, documented, consented review (`docs/03-ai-video-creation.md` §5).

## Output
Pass/fail per rule with the offending text quoted and a compliant rewrite.

---
Skill L1 in `docs/expert-roster.md`. Lead: `legal-regulatory-advisor`. Used by: `legal-regulatory-advisor`, `ad-policy-compliance-specialist`, `customer-experience-advisor`, `logistics-fulfillment-advisor`, `brand-copywriter`, `creator-partnerships-specialist`, `retention-marketing-specialist`.
