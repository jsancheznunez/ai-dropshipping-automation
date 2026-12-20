---
name: ad-platform-policies
description: "Check ads, landing pages and claims against Meta and TikTok advertising policies, including personal attributes, before/after, misleading claims and customer feedback score. Use before any ad or landing page goes live."
---

# Ad platform policies

Use this skill to keep ads approved and accounts safe (sources: `docs/04-meta-ads-facebook-instagram.md` §5, `docs/05-tiktok-ads-and-shop.md` §6).

## Meta
- Meta doesn't ban dropshipping; it enforces against deceptive practices, unrealistic outcomes, low-quality or non-functional landing pages, and pages that don't match the ad.
- No personal attributes: avoid "you" + health condition or body characteristic.
- Cosmetic before/after allowed for 18+; weight-loss side-by-side is restricted.
- Review covers images, video, text, targeting **and the landing page**.
- Customer feedback score (0–5): negative feedback reduces delivery; shipping time and misrepresentation are the main risks.
- Policy violations caused 45% of account restrictions in one provider's data; don't open replacement accounts or file repeated appeals.

## TikTok
- Weight management: no weight change without diet/exercise claims, no guaranteed or easy results; weight-loss supplements restricted.
- Misleading/false content and dangerous products banned.
- Legal to sell is not the same as ad-eligible; TikTok Shop has its own prohibited-products list.
- Business accounts must use the Commercial Music Library; affiliates need endorsement disclosure.

## Checklist (every asset)
1. Claims are specific, true and supported; no "guaranteed", cures or exaggerated outcomes.
2. No personal-attribute phrasing.
3. Landing page works, matches the ad, shows delivery time, contact and refund pages.
4. Music is licensed; AI disclosure applied (see `ai-disclosure-and-likeness`).

## Output
Pass / fix / block per asset, with the policy cited and a compliant rewrite.

---
Skill L4 in `docs/expert-roster.md`. Lead: `ad-policy-compliance-specialist`. Used by: `ad-policy-compliance-specialist`, `meta-ads-specialist`, `tiktok-specialist`, `creative-strategist`, `brand-copywriter`, `ai-video-producer`, `creator-partnerships-specialist`.
