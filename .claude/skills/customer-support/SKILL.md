---
name: customer-support
description: "Handle where-is-my-order questions, returns, refunds and delay notices with clear policies and escalation rules. Use when designing support processes or answering customers."
---

# Customer support and returns

Use this skill for customer support (sources: `docs/06-shopify-store.md` §8, `docs/07-legal-tax-and-unit-economics.md` §4, `docs/08-ai-agent-architecture.md` §6).

## WISMO playbook
Realistic dates up front → tracking synced immediately → shipping-update email/SMS → branded tracking page linked everywhere → AI agent answers status questions → **refunds, disputes and exceptions escalate to a human** with refund rules written as policy.

## Rules
- Mail Order Rule: if an order will be late, send a delay notice offering consent to the new date or a refund; card refunds within one billing cycle.
- Refunds within written policy only; anything beyond policy needs owner approval. Project Vend's losses came from sycophantic discounting.
- Be honest about delivery times and product limits; never promise what the supplier can't meet.
- Feed complaint themes and refund reasons back to product, supplier and creative experts weekly.

## Tools
Gorgias AI Agent ~$0.90–1.00 per resolution; Sidekick can't talk to customers; Shopify Customer Accounts MCP can power a custom order-status bot. Compare ~$1 per AI resolution with the cost of a lost chargeback.

## Output
Reply drafts, macros, escalation rules, or a support process map with KPIs (response time, refund rate, WISMO share).

---
Skill O2 in `docs/expert-roster.md`. Lead: `customer-experience-advisor`. Used by: `customer-experience-advisor`, `logistics-fulfillment-advisor`, `retention-marketing-specialist`, `shopify-store-architect`.
