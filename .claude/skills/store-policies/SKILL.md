---
name: store-policies
description: "Write and check required store pages: shipping, refund/return, privacy, terms and contact, with honest delivery promises. Use when launching a store or changing policies."
---

# Store policies and customer terms

Use this skill for store policies (sources: `docs/06-shopify-store.md` §5, `docs/07-legal-tax-and-unit-economics.md` §4, §6).

## Required pages
- [ ] Shipping policy: processing time + transit time by region; "duties included"
- [ ] Refund/return policy (≥30 days)
- [ ] Privacy policy, with "Do Not Sell or Share" / Global Privacy Control handling
- [ ] Terms of service
- [ ] Contact page: email + business address
- [ ] FAQ and order-tracking page
- [ ] Delivery estimate on product page and at checkout
- [ ] Shopify Flow: unfulfilled past promised window → delay-option email

Terms, privacy and refund policies are required for Shopify's agentic (AI) channels.

## Rules
- Shipping times need a reasonable basis (Mail Order Rule); base them on the supplier's actual 90th-percentile delivery time.
- Policies must match what support actually does.
- Meta reviews landing pages: missing contact or refund pages hurt approval.

## Output
Policy drafts or a gap checklist. Flag that final wording should be reviewed by counsel.

---
Skill O4 in `docs/expert-roster.md`. Lead: `shopify-store-architect`. Used by: `shopify-store-architect`, `legal-regulatory-advisor`, `customer-experience-advisor`, `logistics-fulfillment-advisor`.
