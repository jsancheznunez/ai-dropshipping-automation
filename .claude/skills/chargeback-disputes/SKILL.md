---
name: chargeback-disputes
description: "Prevent and respond to chargebacks with evidence packets, dispute alerts and fast refunds. Use when a dispute arrives or when chargeback rates rise."
---

# Dispute and chargeback handling

Use this skill to win or avoid disputes (source: `docs/07-legal-tax-and-unit-economics.md` §7).

## Prevention
- Honest delivery promises, tracking within 48 h, fast replies.
- Dispute alerts (Visa RDR, Ethoca/Verifi via apps such as Chargeflow); 3DS for high-risk orders.
- Refund quickly when the customer has a fair complaint — a refund costs less than a chargeback ($15 fee plus ratio damage).
- Keep the chargeback ratio <0.5% (alert at 0.4%); Visa's US excessive threshold is 1.5% from Apr 1, 2026 (one source says 0.9%), Mastercard 1.5% with 100+ chargebacks. Shopify is stricter than the networks.

## Evidence packet
Order details · tracking with carrier delivery scan / proof of delivery · product page and policy screenshots as shown at purchase · all customer messages · delay notices sent · refund/return offers.

## Procedure
1. Classify the reason (not received, not as described, fraud).
2. Decide: refund/accept (weak case) or contest (strong evidence).
3. Assemble the packet and submit before the deadline.
4. Log the outcome and root cause; feed it to logistics and product experts.

## Output
Decision with reasoning, evidence checklist, and response text.

---
Skill O3 in `docs/expert-roster.md`. Lead: `customer-experience-advisor`. Used by: `customer-experience-advisor`, `payments-risk-advisor`, `logistics-fulfillment-advisor`.
