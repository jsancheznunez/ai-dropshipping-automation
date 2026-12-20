---
name: shopify-platform
description: "Advise on Shopify plans and fees, themes, apps, Admin GraphQL API limits, webhooks, Flow, Sidekick and agentic-commerce channels. Use for any Shopify setup, app-stack or API question."
---

# Shopify platform and Admin API

Use this skill for Shopify (source: `docs/06-shopify-store.md` §1, §3, §6).

## Plans (Dec 2026, monthly / yearly)
Basic $39/$29 (2.9% + 30¢; 2% third-party gateway fee) · Grow $105/$79 (2.7%) · Advanced $399/$299 (2.5%) · Plus from $2,300 (2.25%) · Agentic $0 (AI channels only).

## Themes
Dawn (free, PageSpeed 71); Horizon (free, block-based, default since 2025, PageSpeed 63); Impulse/Booster paid.

## App stack
Sourcing (DSers, CJ, AutoDS, Zendrop) · reviews (Judge.me; real buyers only) · one bundle/quantity-break app · Klaviyo · tracking page (AfterShip/Parcel Panel) · Facebook & Instagram and TikTok channels · Shopify analytics first. Verify app prices; each app adds script weight.

## Admin GraphQL API
- REST is legacy (since Oct 2024); new public apps GraphQL-only (Apr 2025).
- Rate limits: Standard 100 points/s, 2,000 bucket; per-query cap 1,000 points; use Bulk Operations for big reads; log `extensions.cost`.
- Custom app scopes: products, inventory, orders, fulfillments, customers. Webhooks such as `orders/create`, `fulfillments/update`, `refunds/create` (verify names against the current API version).
- Shopify Flow for in-admin rules (e.g. delay-notice emails).

## AI features
- Sidekick: content, forms, reports; can't talk to customers.
- Agentic commerce: ChatGPT and Copilot checkout on by default for US-selling stores; Google AI Mode rolling out; Meta AI via catalog. Bundles excluded on Google/Copilot/Meta checkout.
- Storefront MCP removed; use Shop MCP or UCP at `https://{shop}/api/ucp/mcp`.

## Output
Recommendation with plan, theme, apps and settings, or an API approach with cost and limits.

---
Skill T2 in `docs/expert-roster.md`. Lead: `shopify-store-architect`. Used by: `shopify-store-architect`, `conversion-optimization-specialist`, `integrations-engineer`, `retention-marketing-specialist`, `customer-experience-advisor`, `analytics-attribution-specialist`.
