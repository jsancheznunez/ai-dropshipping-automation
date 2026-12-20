---
name: fulfillment-and-shipping
description: "Run the order-to-tracking flow, set delivery promises, meet TikTok Shop dispatch SLAs and decide when to move stock into a US warehouse or 3PL. Use for any shipping, tracking or fulfillment question."
---

# Order fulfillment and shipping standards

Use this skill for fulfillment (sources: `docs/02-suppliers-and-fulfillment.md` §4–5, `docs/05-tiktok-ads-and-shop.md` §4).

## Customer expectations
66% abandon when the delivery offer misses expectations; 62% over surprise customs charges; slow delivery causes 20% of cart abandonment.

## Standards
- Show a delivery-date estimate and "duties included" on the product page and at checkout.
- Upload tracking to Shopify within 48 h; ≥95% valid tracking.
- TikTok Shop: carrier scan within 2 business days; delivered within 6; late dispatch ≤4%; on-time ≥80%; no tracking in 5 business days = auto-cancel.
- FTC Mail Order Rule: ship within the promised time (or 30 days); send delay notices and offer refunds when late.
- Slow delivery raises disputes, Shopify reserve risk and Meta customer-feedback penalties.

## Flow
Paid Shopify order → supplier order (no auto-pay; payment approved) → tracking synced → shipping-update email/SMS → delivered → review request. Flag any order past its promised window for a delay notice.

## Scale path [heuristic]
| Stage | Trigger | Action |
|---|---|---|
| Test | 0–10 orders/day | Dropship; prefer US-warehouse SKUs or China DDP ≤12 days |
| Validated | 10–20/day for 2+ weeks at target ROAS, refunds ≤3% | Bulk into supplier's US warehouse; custom packaging |
| Scale | 250–500+ orders/month on one SKU family | Private label into a US 3PL (ShipBob: ~$975 setup, $275/mo minimum) |
Chinese New Year Feb 6, 2027 — factories slow from mid-January.

## Output
Fulfillment plan or health report: SLA metrics vs targets, late orders, actions.

---
Skill O1 in `docs/expert-roster.md`. Lead: `logistics-fulfillment-advisor`. Used by: `logistics-fulfillment-advisor`, `sourcing-specialist`, `customer-experience-advisor`, `tiktok-specialist`, `shopify-store-architect`.
