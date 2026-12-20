---
name: supplier-apis
description: "Use the CJdropshipping API and AliExpress Dropshipping API for product search, shipping quotes, orders without auto-pay and tracking. Use when automating sourcing or order flow."
---

# Supplier APIs

Use this skill for supplier automation (sources: `docs/02-suppliers-and-fulfillment.md` §6, `docs/08-ai-agent-architecture.md` §2).

## CJdropshipping API 2.0
Most complete public supplier API: product search, inventory by warehouse, shipping methods by SKU, order create, pay from balance, tracking, proof of delivery; webhooks; sandbox (`isSandbox=1`); tokens last 180 days; point-based rate limits (exact limits unverified). New endpoints added Oct 26, 2026; docs mention an MCP tool list.

## AliExpress
Dropshipping API exists but needs an approved developer app.

## Others
No public order API docs found for Zendrop, Spocket, AutoDS, DSers or Syncee.

## Rules
- Create supplier orders **without auto-pay**; paying the balance (`payBalance`) requires owner approval and must match paid Shopify orders.
- Test every flow in the sandbox first.
- Use per-SKU shipping quotes to run the DDP duty sanity check.
- Store tokens as secrets, never in the repo.

## Output
Integration plan: endpoints used, data mapping to Shopify orders, gated actions, error handling.

---
Skill T4 in `docs/expert-roster.md`. Lead: `integrations-engineer`. Used by: `integrations-engineer`, `sourcing-specialist`, `logistics-fulfillment-advisor`, `ai-agent-architect`.
