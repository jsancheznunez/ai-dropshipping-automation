---
name: ad-platform-apis-mcp
description: "Use the Meta Ads MCP, Meta Marketing API, TikTok for Business MCP and Marketing API safely: auth, rate limits, paused-by-default creation and audit. Use when designing or reviewing ad automation."
---

# Ad platform APIs and MCP servers

Use this skill for ad-platform automation (sources: `docs/04-meta-ads-facebook-instagram.md` §6, `docs/05-tiktok-ads-and-shop.md` §7, `docs/08-ai-agent-architecture.md` §2, §4).

## Meta
- Official Ads MCP: `https://mcp.facebook.com/ads` (open beta Apr 29, 2026; open to any developer app July 2026; phased rollout). OAuth via Login for Business.
- Write tools create entities **paused**; a separate activation tool starts spend; **edits to running campaigns (incl. budgets) go live immediately**.
- Ads MCP rules per ad account: deny create/edit budget/targeting/creative/status; budget rules act as ceilings (limited availability).
- Raw Marketing API: `ads_read`/`ads_management` standard access is enough for own accounts. Rate limit ≈ 100,000 calls per ad account per hour (300 on dev tier) + 40 × active ads.
- Never use browser agents that log into Ads Manager — Meta's terms forbid it.

## TikTok
- TikTok for Business MCP (May 2026): full endpoint `…/open_mcp/tt-ads-mcp-flat` (~400 tools) or progressive `…/tt-ads-mcp-layer` (~40 core tools). Prefer progressive for a scoped agent to save context.
- Marketing API needs a developer account and approved app (days to two weeks).
- TikTok Shop Partner API: separate US OAuth domain; verify HMAC-SHA256 webhook signatures.
- TikTok MCP spend controls are undocumented: enforce spend gates in your own agent hooks.

## Safe agent loop
Upload media → create creative → create campaign/ad set/ad (paused) → policy check → **owner approval** → activate → pull insights every 24–72 h → propose changes → owner approval for budgets → reconcile with activity logs.

## Output
Integration design: endpoints, auth, scopes, rate limits, which actions are gated, and audit plan.

---
Skill T3 in `docs/expert-roster.md`. Lead: `integrations-engineer`. Used by: `integrations-engineer`, `meta-ads-specialist`, `tiktok-specialist`, `ai-agent-architect`, `analytics-attribution-specialist`.
