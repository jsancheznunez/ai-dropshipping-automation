---
name: tracking-and-attribution
description: "Set up and verify Meta Pixel + Conversions API and TikTok Pixel + Events API through Shopify, check event match quality, and reconcile platform-reported sales with Shopify orders. Use before launching ads or when numbers disagree."
---

# Tracking and attribution

Use this skill to make ad data trustworthy (sources: `docs/04-meta-ads-facebook-instagram.md` §1, `docs/05-tiktok-ads-and-shop.md` §2–3).

## Setup
- Meta: Shopify Facebook & Instagram app → Data Sharing → **Maximum** (Pixel + CAPI). CAPI events can take hours to appear; if Purchase is missing, use the Event Setup Tool or reinstall. Ranking 8 events (AEM) is not needed for web campaigns; focus on Event Match Quality and browser/server deduplication.
- TikTok: official Shopify app, Pixel + Events API at **Maximum**.

## Verification checklist
1. Place a test order; confirm Purchase on both platforms, server-side.
2. Check deduplication (event IDs) and Event Match Quality.
3. Confirm values and currency match Shopify.

## Reconciliation
- Compare platform purchases with Shopify orders daily; some missing conversions are privacy loss, not broken tracking.
- TikTok revenue is under-captured by the pixel: judge TikTok on blended MER or holdout tests.
- Source of truth: **Blended MER = Shopify revenue ÷ total ad spend**.

## Output
Tracking health report (events, match quality, gaps vs Shopify) and fixes.

---
Skill T5 in `docs/expert-roster.md`. Lead: `analytics-attribution-specialist`. Used by: `analytics-attribution-specialist`, `meta-ads-specialist`, `tiktok-specialist`, `shopify-store-architect`, `integrations-engineer`.
