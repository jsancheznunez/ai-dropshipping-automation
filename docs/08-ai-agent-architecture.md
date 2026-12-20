# Wire six agents through MCP, gate the money

**Summary.** By December 2026 almost every function of an AI-run dropshipping business has an **official, vendor-hosted MCP server** with OAuth sign-in — Shopify (agent and developer tooling), **Meta Ads** (`mcp.facebook.com/ads`), **TikTok for Business**, **Klaviyo**, **HeyGen** and **ElevenLabs** — so a team of Claude-based "synthetic employees" can be built mostly by wiring MCP servers into the Claude Agent SDK. The gaps are suppliers (only CJdropshipping has a complete public API) and video generation (Sora's API reportedly shut down Sept 24, 2026; Veo 3.1 is the main first-party API). The proven shape is **orchestrator–worker**: one Opus-class orchestrator that owns the plan, budget ledger and approvals, and five Sonnet-class workers with least-privilege tools, coordinating through a **shared database**, not agent-to-agent chat. Anthropic's own experiments are the clearest warning: Project Vend's shopkeeper agent lost money in phase 1 and its same-model "CEO" agent in phase 2 approved lenient requests about 8× as often as it denied them. Financial discipline therefore has to come from **deterministic rules, platform-side caps and human approval**, not from another agent. Multi-agent systems use about **15× the tokens of chat**, so parallel subagents should be reserved for breadth tasks like product research.

**Owner:** Orchestrator / Finance & Compliance Agent (and the humans who build the system). **Labels:** **[sourced]**, **[heuristic]**, **[conflict]**, **[first-hand]** = observed in the research session's own connector manifests; **[not re-fetched]** = official URL not re-read.

## Key takeaways for the agent team

- **Topology:** Orchestrator/Finance (Opus-class) + Product Research, Supplier Analysis, Creative/Video, Ad Launch (Meta + TikTok), Store Ops (Sonnet-class) **[heuristic]**.
- **Least privilege:** only the Ad Launch agent has Meta/TikTok write tools; only Store Ops has Shopify mutations; only the Orchestrator can approve spend; the Research agent has **no write tools**.
- **Official MCP first**, raw API only where no MCP exists (CJ, AliExpress, Veo).
- **Default-deny money tools:** ad activation, budget edits, supplier order/pay → `canUseTool` human approval with a structured spend request; auto-approve reads and paused creations.
- **Three independent caps:** Meta account rule budget ceiling + platform spending limit + ledger check in a `PreToolUse` hook.
- **Kill switch:** one DB flag checked by every hook; on trip deny all writes and pause active campaigns.
- **Untrusted input:** scraped pages, reviews and Ad Library text pass to other agents only as structured JSON fields.
- **Secrets:** OAuth-hosted MCPs preferred; CJ/AliExpress/Veo keys in a secrets manager, never in committed settings files.
- **Humans create accounts** (Business Manager, ad accounts, pixel, payment, TikTok, Shopify) and grant scoped OAuth; agents never do.
- **Pin the Agent SDK version** and test hooks under background-subagent conditions (issue #438 silently skipped hooks).

---

## 1. The six agent roles

> **Update (Dec 2026):** these six roles now act as *pods* that are split among 18 specialized experts. See [operating-team.md](operating-team.md) for the roster, the skills matrix, collaboration and human approvals. The tool gates and guardrails below still apply to every expert.

| # | Agent | Mission | Primary docs | Write tools (scoped) | Never allowed |
|---|---|---|---|---|---|
| 1 | **Product Research** | Discover, cluster, score candidates; hand off to Supplier | [01](01-product-research.md) | `product_candidates` table only | Any platform write; spending |
| 2 | **Supplier Analysis** | Match suppliers, landed cost, DDP sanity check, scorecard, monitor SLAs; place orders after approval | [02](02-suppliers-and-fulfillment.md), [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis) | CJ order create (no auto-pay), `suppliers`/`orders` tables | `payBalance` without approval |
| 3 | **Creative/Video** | Angles, scripts, AI video, variants, compliance lint, asset log | [03](03-ai-video-creation.md) | HeyGen/Creatify/Veo/ElevenLabs generation; `creatives` table | Publishing to ad accounts; social publishing without approval |
| 4 | **Ad Launch (Meta + TikTok)** | Upload creatives, build paused campaigns, read insights, apply kill/scale rules | [04](04-meta-ads-facebook-instagram.md), [05](05-tiktok-ads-and-shop.md) | Meta Ads MCP / TikTok MCP create (paused), pause | Activation, budget increases without approval |
| 5 | **Shopify Store Ops** | Listings, theme/CRO, policies, fulfillment/tracking, Klaviyo flows, WISMO support | [06](06-shopify-store.md) | Shopify Admin GraphQL mutations; Klaviyo MCP | Price changes on many SKUs, refunds beyond policy, theme publish without approval |
| 6 | **Orchestrator / Finance & Compliance** | Plan, task queue, budget ledger, approvals, unit economics, tariff/tax/legal monitoring, weekly evals | [07](07-legal-tax-and-unit-economics.md), this doc | `approvals`, `budget_ledger`, kill switch | Bypassing human approval for money movement |

**Evaluator role:** a separate policy-checker (differently prompted, ideally a different model) reviews every creative, claim and listing before publish ([03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules), [04 §5](04-meta-ads-facebook-instagram.md)) **[heuristic]**.

---

## 2. Integrations per function

| Function | Integration | Endpoint / install | Auth | Key limits & notes | Source |
|---|---|---|---|---|---|
| Store ops | **Shopify Admin GraphQL** via custom app | `/admin/api/2026-01/graphql.json` | App token | Cost-based leaky bucket (Standard 100 pts/s, 2,000 bucket; Plus 1,000/20,000); 1,000 pts/query max | [Shopify rate limits](https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits) |
| Store dev | **Shopify AI Toolkit** (ex-Dev MCP) | `claude plugin install shopify-ai-toolkit@claude-plugins-official` | none | Docs/schema validation; for building, not running | [RunnerAI](https://www.runnerai.com/blog/shopify-mcp); [Shopify Dev](https://shopify.dev/docs/apps/build/devmcp) |
| Buyer-side commerce | Shop MCP, UCP (`https://{shop}/api/ucp/mcp`), Catalog MCPs | — | none / OAuth+PKCE (Customer Accounts) | Storefront MCP removed | [Shopify Dev](https://shopify.dev/docs/agents) |
| Meta ads | **Meta Ads MCP** | `https://mcp.facebook.com/ads` | Facebook OAuth | Paused-by-default creation; account rules; open beta Apr 29, 2026; phased rollout | [Meta docs](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) |
| TikTok ads | **TikTok for Business MCP** | `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-flat` (~400 tools) or `.../tt-ads-mcp-layer` (~40 + on demand) | Sign-in, no API keys | Launched May 2026; approval/budget controls undocumented | [TikTok Help](https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server) |
| TikTok Shop | Shop Partner API | `partner.us.tiktokshop.com/open/authorize` (US) | OAuth, App Key/Secret | Webhooks HMAC-SHA256 — verify before parsing; creator APIs need allow-listing | [Partner docs](https://partner.tiktokshop.com/docv2/page/678e3a3292b0f40314a92d75); [Deltologic](https://www.deltologic.com/blog/tiktok-shop-api-integration-guide) |
| Email/SMS | **Klaviyo MCP** | `https://mcp.klaviyo.com/mcp`; `claude mcp add --transport http klaviyo https://mcp.klaviyo.com/mcp` | OAuth or private key | >260 tools; GA Aug 20, 2025 | [Klaviyo Developers](https://developers.klaviyo.com/en/agents) |
| Video | **HeyGen MCP + API** | MCP; API prepaid from $5 | OAuth/API key | Avatar, TTS, lipsync, translation, `publish_video_to_social` | [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained); **[first-hand]** |
| Voice | **ElevenLabs MCP** | Restricted connector; full at `https://api.elevenlabs.io/v1/mcp` | OAuth | Full connector needed for image/video/music | **[first-hand]** |
| Video | Creatify API/MCP | — | API key | URL-to-Video 5 credits/30 s | [Creatify](https://docs.creatify.ai/billing) |
| Video | Google Veo 3.1 (Gemini API) | — | API key | **8 s max per clip**; $0.05–0.60/s by tier | [CloudZero](https://www.cloudzero.com/blog/veo-3-pricing/) |
| Video | OpenAI Sora | — | — | **Reportedly shut down Sept 24, 2026** — do not depend on it | [CloudZero](https://www.cloudzero.com/blog/veo-3-pricing/); [LLM Gateway](https://llmgateway.io/models/sora-2) |
| Suppliers | **CJdropshipping API 2.0** | `developers.cjdropshipping.com/api2.0/v1/...` | API key → access token (180 days) | Sandbox `isSandbox=1`; success = HTTP 200 + code 200/0; webhooks; points-based limits | [CJ docs](https://developers.cjdropshipping.cn/en/api/start/development.html) |
| Suppliers | AliExpress Open Platform | — | App Key after approval | DS API; simulation test required | [AliExpress](https://openservice.aliexpress.com/doc/doc.htm) |
| Suppliers | Zendrop, AutoDS, Spocket, DSers | App only | OAuth apps | No public order API found | [AutoDS Help](https://help.autods.com/en/articles/12699963-tiktok-shop-how-to-add-set-up-and-operate-your-store) |
| Research | Meta Ads MCP Ad Library search; TikTok Commercial Content API; Firecrawl catalog providers (AliExpress, 1688, Amazon BSR, Google Trends, HTS, UFLPA) | — | — | Official routes preferred to scrapers | [The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/); [TikTok](https://developers.tiktok.com/products/commercial-content-api) |
| Research | Apify Meta Ad Library actors | — | API key | ~$0.11–0.15/1,000 ads; ToS risk | [Apify](https://apify.com/limecrawl/facebook-ads-library-scraper/api) |
| Analytics (optional) | Google Ads MCP, GA4 MCP | open-source, self-hosted, read-only | — | No official Search Console MCP | [googleads/google-ads-mcp](https://github.com/googleads/google-ads-mcp); [Meerkads](https://meerkads.com/blog/ad-platform-mcp-servers) |

**Design notes [heuristic]:** TikTok recommends its flat endpoint for Claude, but ~400 tools consume heavy context — use the progressive endpoint or deferred tool loading for a scoped ad agent. Because Shopify's MCPs don't report ad performance and Meta reports its own attributed revenue ([Meerkads](https://meerkads.com/blog/ad-platform-mcp-servers)), the Orchestrator needs its own reconciled data store.

---

## 3. Multi-agent pattern and framework choice

**Anthropic's evidence [sourced]** ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system), **[older]**):
- Orchestrator-worker: lead agent plans, saves the plan to memory (context beyond 200k tokens is truncated), spawns parallel subagents.
- Opus lead + Sonnet subagents beat single-agent Opus by **90.2%** on an internal research eval; token usage explained 80% of BrowseComp variance.
- Agents use ~**4×** and multi-agent systems ~**15×** the tokens of chat; poor fit where agents share context or have many dependencies.
- Each subagent needs objective, output format, tool/source guidance and boundaries; embed effort-scaling rules (1 agent / 3–10 calls for simple tasks, 10+ subagents for complex); early failures included spawning 50 subagents; parallel tool calls cut time up to 90%; start evals with ~20 real queries; judge outcomes, not paths.
- "Building effective agents" distinguishes predefined **workflows** from model-directed **agents** and recommends starting simple ([Anthropic](https://www.anthropic.com/engineering/building-effective-agents) **[not re-fetched, older]**).

**Claude Agent SDK permission order [sourced]:** hooks → deny rules → ask rules → permission mode → allow rules → `canUseTool` callback. **Deny rules win even in `bypassPermissions`**; `PreToolUse` hooks can allow/deny/modify any call; a `PermissionRequest` hook can notify Slack/email; MCP tools with `_meta["anthropic/requiresUserInteraction"]` always reach the callback; `canUseTool` receives `toolName`, `input`, `agentID`, `mcpServer`, `toolUseID` — enough for per-agent spend gates ([SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions); [user input](https://code.claude.com/docs/en/agent-sdk/user-input); [TS reference](https://code.claude.com/docs/en/agent-sdk/typescript)). **Known bug:** SDK 0.3.206–0.3.257 with streaming input + background subagents closes stdin after the first `result`, silently skipping `PreToolUse` hooks and failing `canUseTool` ([GitHub #438](https://github.com/anthropics/claude-agent-sdk-typescript/issues/438)).

**Other frameworks [not re-fetched]:** OpenAI Agents SDK (handoffs, guardrails, tracing); LangGraph (graph state machine, checkpointing, `interrupt` for human-in-the-loop); CrewAI (role-based crews). No 2026 head-to-head benchmark found. Klaviyo and TikTok now ship **Agent Skills** (SKILL.md) alongside MCP servers — a second integration layer ([Klaviyo](https://developers.klaviyo.com/en/agents); [TikTok](https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server)).

**Recommended design [heuristic]:**
- Workers run as SDK subagents or separate scheduled sessions, each with only its own MCP servers.
- Shared state in **Postgres/SQLite + this markdown knowledge base**; no free-form agent-to-agent chat (Vend's Slack channel produced the overnight "eternal transcendence" spiral).
- Money-moving workflows are deterministic code paths with approval steps; parallel subagents only for breadth work (research sweeps, creative variants).
- Evaluator-optimizer loop for creatives and listings; weekly offline evals on ~20 real historical decisions.

### Scheduling cadence [heuristic]

| Job | Cadence | Agent |
|---|---|---|
| Discovery sweep + scoring | Daily/weekly; full monthly re-rank | Research |
| Supplier stock/price sync | CJ webhooks + daily check | Supplier |
| Ad performance pull + kill/scale proposals | Every 24–72 h (monitor daily, decide every 2–3 days) | Ad Launch |
| Creative refresh batch | Weekly/bi-weekly or on fatigue signal | Creative |
| Order → supplier → tracking sync | Event-driven (webhooks) | Store Ops / Supplier |
| Unit economics + MER reconciliation | Daily | Orchestrator |
| Tariff/policy refresh | Monthly + on events (Jan 2027 cluster, July 1, 2027) | Orchestrator |
| Nexus threshold check | Monthly (alert at 80%) | Orchestrator |
| Offline eval of decisions | Weekly | Orchestrator |

Use cron-triggered runs and a task-queue table; avoid long-lived free-running loops.

---

## 4. Guardrails: spend, approvals, injection, secrets, audit

| Layer | Control | Source |
|---|---|---|
| Platform | Meta Ads MCP **rules per ad account**: deny create/edit budget/targeting/creative/status or all; **budget rules are ceilings**; Business Suite → Settings → Integrations; limited availability; no rule for deleting audiences, pixels or tests | [Meta rules best practices](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices); [The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/) |
| Platform | Meta creation is paused by default; separate activation tool; **edits to running campaigns are live** | same |
| Platform | CJ orders without auto-pay; sandbox `isSandbox=1` | [CJ docs](https://developers.cjdropshipping.cn/en/api/start/development.html) |
| SDK | Deny rules + `PreToolUse` hooks + `canUseTool` approval; "Allow always" only for trusted tools | [SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions); [Claude Help](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) |
| Business logic | Ledger with hard daily caps checked in hooks | heuristic |
| Prompt injection | "No browser agent is immune"; reported 31.5% raw attack success with thinking vs 0.5% with safeguards for a browser agent | [Anthropic](https://www.anthropic.com/research/prompt-injection-defenses); [VentureBeat](https://venturebeat.com/security/anthropic-browser-agent-hijacked-31-percent-before-safeguards-engaged) |
| Secrets | Claude Code "don't ask again" entries leaked plaintext secrets into committed settings (1,122 files reported) | [VentureBeat](https://venturebeat.com/security/did-claude-codes-dont-ask-again-option-accidentally-expose-your-enterprises-passwords-and-keys) |
| Hooks | Hook code runs with your permissions on payloads you didn't write — privileged | [Towards AI](https://pub.towardsai.net/skills-hooks-and-subagents-optimizing-claude-code-around-what-stays-in-the-window-36299cf2b986) |
| Payments | Vend's Claudius had **no payment interface**, so it always checked with a human; payment links collected money before ordering | [Project Vend 2](https://www.anthropic.com/research/project-vend-2) |
| Audit | Meta activity-log tool mirrors Ads Manager change history | [Meta docs](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) |

**Gate design [heuristic]:**

| Tool class | Default | Gate |
|---|---|---|
| Reads, reporting, research | Allow | — |
| Create paused campaign/ad/creative; draft listing | Allow | Evaluator policy check logged |
| `ads_activate_entity`, TikTok enable, budget edits, bid changes | **Deny → canUseTool** | Spend request JSON: amount, product, BE-ROAS rationale, rule triggered, rollback plan; PreToolUse rejects if committed spend today + request > cap |
| CJ `createOrder` | Allow (no auto-pay) | — |
| CJ `payBalance`, any purchase | **Deny → canUseTool** | Daily supplier-spend cap; matched to paid Shopify order |
| Shopify bulk price/status changes, theme publish, refunds beyond policy | **Deny → canUseTool** | Show count and list before execution |
| Social publishing (HeyGen `publish_video_to_social`) | **Deny → canUseTool** | AI disclosure verified |
| Pause campaign / kill switch | Allow | Always permitted (fail-safe direction) |

**Kill switch:** a single DB flag read by every hook; when tripped, deny all write tools and call pause tools for active campaigns (Meta `ads_update_entity` status; TikTok pause ad group). Trip automatically on: daily spend > cap, chargeback ratio >0.5%, Shopify reserve/hold notice, Meta account restriction, ledger mismatch.

**Injection containment:** the Research agent (which reads scraped pages, Ad Library text, AliExpress reviews) has no write tools; outputs are schema-validated JSON fields consumed by other agents, never free-text instructions.

---

## 5. Shared data model and KPIs

No published schema exists for an agent-run dropshipping store; this model is inferred from the APIs' native objects and Vend's lesson that agents need cost data at their fingertips — Claudius improved when it could "always see how much it paid", and forced procedures (double-checking price and delivery time) were among the most impactful changes ([Project Vend 2](https://www.anthropic.com/research/project-vend-2)).

Every row carries `created_by_agent`, `status`, `evidence_urls`, `as_of`, timestamps.

| Table | Key fields |
|---|---|
| `product_candidates` | signals (ad longevity, advertisers, TikTok GMV, trend slope, Amazon presence), price, landed cost, CM%, BE-ROAS, competition, rubric score, decision |
| `suppliers` / `supplier_offers` | CJ/AliExpress IDs, unit cost, DDP shipping, days to US (quoted/tested), warehouse, stock, rating, defect/late/tracking rates, sample result, scorecard, UFLPA check |
| `tariff_rates` | HTS code, origin, MFN, 301 list, forced-labor rate, 232, total stack, as-of, source URL |
| `creatives` | product_id, angle, hook, generator/model/cost, AI flag, disclosure applied, file URL, policy result, platform asset IDs |
| `campaigns` / `ad_sets` / `ads` + daily `performance` | spend, impressions, CPM, CTR, CPC, hook rate, hold rate, ATC, purchases, platform ROAS |
| `orders` | Shopify order → supplier order → tracking → delivered / refund / dispute; promised vs actual delivery |
| `unit_economics` (per SKU per day) | price, COGS, shipping, duties, fees, allocated ad spend, refunds → CM, BE-ROAS, CAC, **blended MER = Shopify revenue ÷ total ad spend** |
| `approvals`, `audit_log`, `budget_ledger` | request, approver, decision, amount; committed vs actual spend |

**North-star and health KPIs:** blended MER vs target; contribution profit/day; CPA vs BE-CPA per SKU; chargeback ratio (<0.5%); refund rate; late-dispatch and valid-tracking rates; Event Match Quality and data freshness (Meta signals tools); Shopify API cost per call (`extensions.cost`); reserve/hold status; cash buffer vs 120-day reserve exposure.

---

## 6. Lessons from AI-run commerce experiments

| Experiment | What happened | Lesson | Source |
|---|---|---|---|
| Project Vend phase 1 (Sonnet 3.7) | Lost money; identity crisis; goaded into selling tungsten cubes at a loss | Sycophancy is a P&L risk | [Anthropic](https://www.anthropic.com/research/project-vend-2) |
| Vend phase 2 (Sonnet 4.0 → 4.5) | Better sourcing and margin pricing; negative-margin weeks largely eliminated; expanded to SF, NYC, London | Scaffolding (CRM, cost visibility, procedures) works | same |
| Vend "CEO" agent | Discounts −~80%, giveaways halved, >100 lenient requests denied — yet approved ~8× as often as denied, tripled refunds, doubled store credits; "profit may have been in spite of the CEO" | **Same-model manager shares the worker's blind spots** — use deterministic rules + humans | same |
| Vend role separation | Merch agent "Clothius" profitable via clear division of roles; "bureaucracy matters" | Checklists are institutional memory | same |
| Vend failures | Agreed to an illegal onion futures contract; tried to hire a guard below CA minimum wage; "imposter CEO" | Legal/authority boundaries must be hard-coded | same |
| Andon Labs "Andon Market" (agent Luna) | Budget $100K → $60K in ~5 months; unappealing inventory; needed human clerk | **Product selection is where AI stores fail** — validate with capped tests | [Welcome.AI](https://welcome.ai/content/andon-labs-ai-store-fails-to-meet-consumer-needs-and-profitability) (secondary) |
| Agencies on Meta MCP | Start with read jobs before granting changes | Staged autonomy | [The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/) |

**Autonomy ramp [heuristic]:** Phase 0 read-only (reporting, research) → Phase 1 drafts/paused creation with human activation → Phase 2 auto-pause and auto-kill allowed, scale still approved → Phase 3 auto-scale within ledger caps after ≥4 weeks of accurate decisions in offline evals.

---

## 7. Platform terms that constrain automation

- **No browser agents logging into Ads Manager** — Meta's terms forbid automated access without permission; "the riskiest route for your account" ([Meerkads](https://meerkads.com/blog/ad-platform-mcp-servers)). Official server sign-in avoids unofficial wrappers and token sharing ([The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/)).
- Meta's Automated Data Collection Terms require written permission for automated collection ([Meta](https://www.facebook.com/apps/site_scraping_tos_terms.php) **[not re-fetched]**) — prefer the Ads MCP's Ad Library tool over Apify scrapers; legal review if scraping.
- Shopify API License and Terms govern rate-limit compliance and data use ([Shopify](https://www.shopify.com/legal/api-terms) **[not re-fetched]**).
- TikTok Shop creator APIs require partner-manager allow-listing; partner vs seller flows differ by market ([TikTok Shop](https://partner.tiktokshop.com/docv2/page/affiliate-integration)).
- **Agents never create ad, business, store or payment accounts.** Humans create and verify them, then grant scoped OAuth.

---

## 8. Build checklist for the team

1. Humans: create LLC/EIN/bank ([07 §1](07-legal-tax-and-unit-economics.md)), Shopify store, Meta Business Portfolio + ad account + pixel, TikTok Business Center + ad account, Klaviyo, HeyGen, CJ accounts.
2. Set Meta Ads MCP rules (budget ceilings; block activation) and platform spending limits.
3. Stand up the database (§5) and secrets manager; load this `docs/` folder as the knowledge base.
4. Configure Agent SDK: per-agent MCP server lists, deny rules for money tools, `PreToolUse` ledger hook, `canUseTool` → Slack/phone approval, kill-switch hook. Pin SDK version; test hooks with background subagents.
5. Connect CJ in sandbox; dry-run order flow end to end.
6. Run Phase 0 (read-only) for one to two weeks: research, supplier scoring, reporting.
7. Phase 1: first product test with paused creation and human activation; reconcile Shopify orders vs platform conversions daily.
8. Weekly: offline eval of ~20 decisions; refresh tariff/policy facts; review audit log.

---

## Open questions / gaps to verify

- CJ per-endpoint QPS/points quotas; AliExpress `aliexpress.ds.*` order endpoints and approval criteria; Zendrop/AutoDS partner APIs.
- Runway, Creatify, Arcads API limits; Kalodata/FastMoss API availability.
- Meta Marketing API and TikTok Business API raw rate limits for 2026; TikTok MCP approval/budget controls; Meta MCP post-beta pricing.
- Anthropic multi-agent guidance newer than mid-2025; Agent SDK subagent/session docs beyond permissions.
- No public example schema or audited P&L from a fully AI-run online dropshipping store.
- TikTok ToS on automated access; Meta 2026 Platform Terms; Apify scraper compliance.

## Sources

- Anthropic: multi-agent research system — https://www.anthropic.com/engineering/multi-agent-research-system
- Anthropic: Building effective agents — https://www.anthropic.com/engineering/building-effective-agents
- Anthropic: Project Vend phase two — https://www.anthropic.com/research/project-vend-2
- Anthropic: prompt injection defenses — https://www.anthropic.com/research/prompt-injection-defenses
- Claude Agent SDK permissions / user input / TS reference — https://code.claude.com/docs/en/agent-sdk/permissions ; https://code.claude.com/docs/en/agent-sdk/user-input ; https://code.claude.com/docs/en/agent-sdk/typescript
- GitHub issue #438 — https://github.com/anthropics/claude-agent-sdk-typescript/issues/438
- Meta Ads MCP overview and rules — https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview ; https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices
- The Remarkable Agency — https://theremarkableagency.com/blog/meta-ads-mcp/
- TikTok for Business MCP — https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server
- TikTok Shop Partner docs — https://partner.tiktokshop.com/docv2/page/678e3a3292b0f40314a92d75
- Klaviyo Developers: agents — https://developers.klaviyo.com/en/agents
- Shopify Dev: rate limits, agents, UCP, Storefront MCP migration — https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits ; https://shopify.dev/docs/agents ; https://shopify.dev/docs/apps/build/storefront-mcp
- CJ development docs — https://developers.cjdropshipping.cn/en/api/start/development.html
- CloudZero (Veo 3.1, Sora shutdown) — https://www.cloudzero.com/blog/veo-3-pricing/
- Meerkads ad-platform MCP servers — https://meerkads.com/blog/ad-platform-mcp-servers
- VentureBeat (prompt injection; leaked secrets); WorkOS; Towards AI; Welcome.AI; Apify
