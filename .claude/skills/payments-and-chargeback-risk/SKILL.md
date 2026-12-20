---
name: payments-and-chargeback-risk
description: "Manage Shopify Payments reserves, payout holds and chargeback ratios against Visa and Mastercard thresholds. Use for payment-processor choice, reserve risk, dispute rates or a hold notice."
---

# Payments and chargeback risk

Use this skill to keep the store's payments healthy (canonical source: `docs/07-legal-tax-and-unit-economics.md` §7).

## Facts
- Shopify reserves: fixed (e.g. $1,000 for 120 days) or percentage (e.g. 10% for 120 days), triggered by unfulfilled orders, chargebacks, high refunds, **extended delivery timelines** and volume surges. Shopify holds merchants to a higher standard than card-network thresholds. ~20% dropshipping reserves are reported anecdotally.
- Visa VAMP: US "excessive" merchant threshold **1.5% from Apr 1, 2026** (one source says 0.9% — conflict); acquirer "above standard" from 0.5%.
- Mastercard: 100+ chargebacks and 1.5% (ECM); 300+ and 3% (High ECM).
- Shopify Payments chargeback fee $15 (verify). Card rates: Basic 2.9% + 30¢; third-party gateway adds 2% on Basic.

## Operating thresholds [heuristic]
- Chargeback rate target <0.5%; alert at 0.4%; above 0.5% trips the kill switch.
- Tracking uploaded within 48 h; realistic delivery promises.
- Refund fast rather than fight weak disputes.
- Use dispute alerts (Visa RDR, Ethoca/Verifi via apps such as Chargeflow) and 3DS on high-risk orders.
- Ramp ad spend gradually; budget a 10–20% reserve for up to 120 days.

## On a reserve or hold notice
Stop scaling spend, escalate to the owner immediately, read the email's requirements, fix delivery/refund causes, and reply to appeal manual-review reserves.

## Output
Current ratios vs thresholds, reserve exposure in dollars, risks, and the actions to take.

---
Skill B8 in `docs/expert-roster.md`. Lead: `payments-risk-advisor`. Used by: `payments-risk-advisor`, `customer-experience-advisor`, `unit-economics-analyst`, `logistics-fulfillment-advisor`, `ai-governance-advisor`, `analytics-attribution-specialist`.
