---
name: privacy-and-marketing-consent
description: "Apply CCPA and state privacy laws, TCPA rules for SMS, CAN-SPAM for email and cookie/opt-out handling. Use when setting up tracking pixels, email or SMS marketing, or privacy pages."
---

# Privacy and marketing consent

Use this skill for privacy and consent (source: `docs/07-legal-tax-and-unit-economics.md` §6). Not legal advice.

## Rules
| Law | Applies when | Key duty |
|---|---|---|
| CCPA/CPRA | ~$26.6M+ revenue, or sharing PI of 100k+ CA consumers (pixel "sharing" counts), or 50%+ revenue from selling PI | "Do Not Sell or Share" link; honor Global Privacy Control |
| Other state laws | ~20 states | Opt-out of sale/share/targeted ads; universal opt-out signals |
| TCPA (SMS) | Marketing texts | Prior express written consent; quiet hours; revoke by any reasonable means; **$500–1,500 per text** |
| CAN-SPAM | Commercial email | Honest headers/subjects, postal address, opt-out honored within 10 business days |

## Defaults [heuristic]
- Use Shopify's Customer Privacy API or a US opt-out banner; configure pixels to respect GPC.
- SMS only through Klaviyo/Postscript/Attentive with double opt-in and stored consent logs.
- Get counsel before SMS at scale (state mini-TCPAs such as Florida's add risk).
- Privacy policy page required, including opt-out handling (`docs/06-shopify-store.md` §5).

## Output
Checklist of what is compliant, what is missing, and the fix for each gap.

---
Skill L3 in `docs/expert-roster.md`. Lead: `legal-regulatory-advisor`. Used by: `legal-regulatory-advisor`, `retention-marketing-specialist`, `analytics-attribution-specialist`, `shopify-store-architect`, `ai-governance-advisor`.
