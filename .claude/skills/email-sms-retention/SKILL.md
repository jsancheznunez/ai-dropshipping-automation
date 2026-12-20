---
name: email-sms-retention
description: "Design Klaviyo email and SMS flows and campaigns (welcome, abandoned cart, post-purchase, win-back) with benchmarks and consent rules. Use when building or improving retention marketing."
---

# Email and SMS retention

Use this skill for email/SMS (source: `docs/06-shopify-store.md` §7; consent rules in `docs/07-legal-tax-and-unit-economics.md` §6).

## Benchmarks (Klaviyo 2026, 183k+ brands)
- Automated email flows: **~41% of email revenue from 5.3% of sends**; SMS flows 45.2% from 7.6%.
- Abandoned cart: revenue per recipient $6.77 email / $4.48 SMS (top 10%: $13.70 / $8.69).
- Welcome: $3.33 per recipient (top 10% $7.07).

## Flow priority [heuristic]
1. Abandoned checkout/cart
2. Welcome with discount
3. Browse abandonment
4. Post-purchase with shipping reassurance and tracking (cuts "where is my order" tickets and chargebacks)
5. Review request after delivery (real buyers only)
6. Win-back at 60–90 days

## Rules
- SMS only with TCPA-compliant prior express written consent, quiet hours and stored consent logs.
- CAN-SPAM: honest subject lines, postal address, opt-out within 10 business days.
- Discounts must be real (FTC pricing rules).
- Klaviyo MCP: `https://mcp.klaviyo.com/mcp` (OAuth, 260+ tools).

## Output
Flow map (trigger, timing, message goal, offer), copy briefs, and KPIs to track.

---
Skill M10 in `docs/expert-roster.md`. Lead: `retention-marketing-specialist`. Used by: `retention-marketing-specialist`, `brand-copywriter`, `customer-experience-advisor`, `analytics-attribution-specialist`.
