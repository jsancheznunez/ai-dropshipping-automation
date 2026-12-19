# Let creative do the targeting on Meta

**Summary.** On Meta in December 2026 the default structure is a single **Advantage+ sales campaign** — objective `OUTCOME_SALES`, campaign budget, Advantage+ audience, Advantage+ placements — because legacy Advantage+ Shopping (ASC) campaigns were deprecated across Marketing API v24–v26. Meta's **Andromeda** retrieval engine (second generation published Oct 28, 2026) groups similar ads, so the performance lever is **meaningfully different creative concepts, not audience segmentation**: ten headline tweaks on one video get roughly "one ticket to the auction." Benchmarks are sobering: Triple Whale's Dec 2025–Nov 2026 panel of 36.5k brands shows **median CPM $15.93, CPA $40.10 and ROAS 1.89**, so a dropshipping product needs a break-even ROAS near 2 or below to be viable (see [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules)). For automation, Meta now hosts an **official Ads MCP server** (`https://mcp.facebook.com/ads`, open beta Apr 29, 2026, opened to all developer apps July 2026) that creates entities **paused by default** and supports per-account "rules" (e.g., budget ceilings) that restrict what an agent can do. New-account bans, usually from policy or payment problems, are the main operational risk.

**Owner:** Ad Launch Agent (Meta + TikTok). **Labels:** **[sourced]**, **[heuristic]**, **[conflict]**. Most tactical guidance (kill rules, ABO/CBO, ads per ad set) comes from practitioners, not Meta.

## Key takeaways for the agent

- **Tracking first:** Shopify "Facebook & Instagram" app with data sharing set to **Maximum** (Pixel + Conversions API); check dataset quality / Event Match Quality before launch. The 8-event AEM ranking is no longer required for web campaigns.
- **Structure:** (a) one ABO testing campaign, one concept per ad set with 2–4 variants; (b) one Advantage+ sales campaign (US, broad, lowest cost) for proven winners; (c) existing-customer control via include/exclude ad sets **[heuristic]**.
- **Learning:** ~50 optimization events per ad set in 7 days; minimum daily budget ≈ target CPA × 50 ÷ 7 (a $40 CPA implies ~$285/day per ad set).
- **Canonical kill/scale rules (§4):** kill at ≥1× BE-CPA with CTR <1% and no ATC; kill at ≥2× BE-CPA with 0 purchases; scale when CPA < BE-CPA for 3+ days with ≥3–5 purchases, +20% budget every 48–72 h; kill the product after 3–5 failed concepts. Decide every 2–3 days, not daily.
- **New accounts:** ramp budget ≤20–30% per step, batch edits, never mass-duplicate on day one, never open a replacement account during an appeal.
- **Policy guardrails:** ad price = store price; truthful delivery times; no "you" + personal attribute copy; no unqualified health claims; no fake scarcity or fake reviews.
- **Automation:** use the official Ads MCP; creations stay paused; **activation and budget edits require human approval**; set Meta account rules (budget ceiling) before granting write access.
- **Source of truth:** Shopify-recorded revenue / blended MER, not Meta-reported ROAS.
- **Q4:** test in Sep–Oct; BFCM CPMs rise 36–85% but cost per purchase often falls.

---

## 1. Account setup, tracking and avoiding bans

**Setup path [sourced]:** Business Portfolio → ad account, Facebook Page, Instagram account → Shopify admin → Facebook & Instagram app → Data Sharing → **Maximum** (Conversions API + pixel) ([Shopify Help](https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing)). CAPI events can take hours to appear; if Purchase is missing, use the Event Setup Tool or reinstall ([Shopify Community](https://community.shopify.com/t/shopify-problems-enabling-the-meta-conversion-api/392566); [Stape, Oct 2026](https://stape.io/blog/facebook-conversion-api-for-shopify)). Some merchants see only Purchase server-side; some "missing" conversions are privacy loss, not broken tracking ([Shopify Community](https://community.shopify.com/t/anyone-else-seeing-missing-conversions-in-ads-manager/579010)).

**AEM [conflict, resolved]:** Jon Loomer and Adviso date the removal of the 8-event ranking requirement to May 2023; Conversios to mid-2025; a Meta SKAdNetwork page still mentions 8 events (app-specific/stale). All agree ranking is **not required for web campaigns** ([Jon Loomer](https://www.jonloomer.com/glossary/aggregated-event-measurement/); [Adviso](https://www.adviso.ca/en/blog/evolution-aggregated-measurement-meta); [Conversios](https://www.conversios.io/blog/meta-aggregated-event-measurement/)). Focus on Event Match Quality and browser/server deduplication instead.

**Restrictions:** in one provider's data, ad-standards/policy violations caused 45% of restrictions and payment issues 34%; restrictions can hit the profile, Business Manager or Page ([Leadsie](https://www.leadsie.com/blog/recover-disabled-facebook-ad-account)). Practitioner warm-up: small budget, gradual scaling, no sharp spend swings, bulk creation or frequent edits; don't reuse a card or open replacement accounts after a ban; don't file repeated appeals ([IPFoxy/DEV](https://dev.to/ipfoxy/facebook-ad-account-disabled-2026-meta-risk-control-update-how-to-avoid-bans-5h8p); [GoLogin](https://gologin.com/blog/facebook-ad-account-disabled/)). Creating a new account during an open appeal can make a temporary restriction permanent ([Bitbrowser](https://www.bitbrowser.net/blog/recover-a-disabled-facebook-ad-account)). Meta says connecting through its official MCP server is unlikely to cause bans; an account connected via an unsupported client was anecdotally banned ([The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/)).

**Pre-launch checklist:**
- [ ] Human created and verified Business Portfolio, ad account, Page, IG account, payment method (agents never create accounts — [08 §7](08-ai-agent-architecture.md)).
- [ ] Pixel + CAPI at Maximum; test Purchase event fires server-side.
- [ ] Dataset quality / EMQ checked (`ads_get_dataset_quality`).
- [ ] Store passes policy review (§5): working pages, real contact/refund pages, delivery estimate shown.
- [ ] Meta account rules set (budget ceiling; activation blocked for agent).

---

## 2. Campaign structure under Advantage+ and Andromeda

### Advantage+ sales campaign mechanics [sourced]

Meta unified Advantage+ for Sales in June 2025 ([Meta dev blog](https://developers.facebook.com/blog/post/2025/06/03/advantage-plus-campaign-experience-for-sales-and-app/)). The read-only `advantage_state` becomes `ADVANTAGE_PLUS_SALES` when all three levers are on ([Meta Marketing API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)):

1. **Campaign budget** with a supported bid strategy — `LOWEST_COST_WITHOUT_CAP` (recommended), `COST_CAP`, `LOWEST_COST_WITH_BID_CAP`, `LOWEST_COST_WITH_MIN_ROAS`.
2. **No ad-set placement targeting or exclusions** (account-level exclusions allowed).
3. **Advantage+ audience** (`targeting_automation.advantage_audience: 1`), or geo-only targeting, or targeting inputs as suggestions.

`existing_customer_budget_percentage` is unavailable; Meta's workaround is two ad sets, one including and one excluding an existing-customer custom audience with `targeting_relaxation_types` = 0, plus `daily_min_spend_target` / `daily_spend_cap` (same).

**Deprecation timeline:** v24.0 (Oct 8, 2025) — no new legacy ASC/AAC; v25.0 (Feb 2026) — create/update fails on all versions after 90 days (~May 19, 2026); v26.0 (released July 29, 2026) — pauses remaining legacy ECBC campaigns; current docs show v27.0 examples ([Meta dev blog Oct 2025](https://developers.facebook.com/blog/post/2025/10/08/upcoming-asc-and-aac-mapi-deprecation-migration-options-to-advantage-plus/); [Feb 2026](https://developers.facebook.com/blog/post/2026/02/13/asc-and-aac-deprecation-mapi-v25/); [v26](https://developers.facebook.com/blog/post/2026/07/29/introducing-graph-api-v26-and-marketing-api-v26/)). Since Feb 2026 new Sales campaigns reportedly launch with all Advantage+ Creative enhancements on — review them ([Admove](https://admove.ai/blog/meta-advantage-creative-best-practices-for-2026), vendor; see [03 §1](03-ai-video-creation.md)).

### Andromeda: creative is the targeting

Andromeda is Meta's retrieval stage, narrowing tens of millions of candidates to a few thousand (2024: +6% recall, +8% ads quality on selected segments) ([Meta Engineering, Dec 2024](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/)). The second generation (Oct 28, 2026) lifted Facebook conversions **2.4% since 2025** at ~300× fewer inference FLOPs ([Meta Engineering, Oct 2026](https://engineering.fb.com/2026/10/28/ml-applications/meta-andromeda-next-gen-ads-retrieval-gpu-co-design/); [PPC Land](https://ppc.land/meta-says-andromeda-lifted-facebook-conversions-2-4-since-2025/)). Practitioners read this as: diversity means different pain points, personas, emotional triggers and formats; variations of one idea share one ticket ([Jon Loomer](https://www.jonloomer.com/meta-andromeda-creative-diversification/amp/); [AdExchanger](https://www.adexchanger.com/data-driven-thinking/what-metas-andromeda-update-actually-changes-and-what-it-doesnt/); [CTC](https://commonthreadco.com/blogs/coachs-corner/meta-andromeda-roas-creative-strategy-2026)). Vendor claims (unverified): visually similar ads grouped as one entity; fatigue windows shrinking from 6+ to 2–3 weeks; brands testing 20+ new ads/month seeing 65% higher ROAS ([TheOptimizer](https://theoptimizer.io/blog/how-to-test-ad-creatives-on-meta-after-the-andromeda-update-2026-playbook)). A "Creative Similarity Score" CPM penalty is **not confirmed** by Meta.

### ABO vs CBO, learning and budgets

| Topic | Guidance | Label / source |
|---|---|---|
| Test vs scale | Test in ABO (isolated ad sets), scale in CBO/Advantage+; optional catch-all for fatigued ads | practitioner — [Superscale](https://superscale.ai/learn/cbo-vs-abo-advantage-plus/); [Jetfuel](https://jetfuel.agency/meta-ads-campaign-structure-in-2026-abo-vs-cbo-and-budget-architecture-for-dtc-brands/) |
| Consolidation | Fewer campaigns, more creative variety; location-only targeting in Advantage+ | [Triple Whale](https://www.triplewhale.com/blog/creative-targeting-ai-driven-delivery) |
| Learning exit | ~50 optimization events in 7 days after last significant edit (targeting, placement, optimization event, bid strategy, new ad, pause >7 days, large budget/bid change) | [PPC Land](https://ppc.land/learning-phase/) |
| Budget for learning | Min daily ≈ target CPA × 50 ÷ 7; one account exited on 10 events in 3 days; Pixis claims an Apr 2026 change lengthened exit to 7–14 days (unverified) | [Pixis](https://pixis.ai/blog/ai-learning-phases-why-advertisers-kill-campaigns-too-early/); [Jon Loomer](https://www.jonloomer.com/learning-phase/) |
| Test budget per variant | ~2–3× target CPA; 10–20% of spend reserved for testing; 3–5× CPA per concept in conservative frameworks; avoid $5/day tests | [Adlibrary](https://adlibrary.com/posts/facebook-ads-creative-testing-small-budget); [Echai](https://echai.ventures/how-founders-use-ai/ads-performance/how-much-should-founders-budget-for-ad-testing-and-when-should-they-kill-or-scale-a-creative) |
| Ads per ad set | No Meta-published number; legacy ASC ad sets >50 ads couldn't migrate | [Meta API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md) |

Most new dropshippers can't fund ~$285/day per ad set, so they run in partial learning; consolidate ad sets or optimize for a higher-volume event early **[heuristic]**. Use cost cap / min-ROAS only after enough conversion history.

---

## 3. Benchmarks and break-even math

**Triple Whale, Dec 1, 2025 – Nov 30, 2026, 36,532 brands (global, platform-reported medians)** ([Triple Whale, updated Dec 9, 2026](https://www.triplewhale.com/blog/facebook-ads-benchmarks)): CPM **$15.93** (+13.5% YoY), CTR **2.51%** (+17.6%), CVR **1.52%** (−6.67%), CPA **$40.10** (+4.68%), ROAS **1.89**, AOV **$75.74**, MER 0.48; Meta took 67.41% of these brands' ad spend.

| Industry | CPM | CTR | CVR | CPA | ROAS |
|---|---|---|---|---|---|
| Home & Garden | $15.20 | 2.48% | 1.22% | $48.99 | 2.30 |
| Beauty | $19.81 | 2.55% | 1.75% | $41.06 | 1.52 |
| Health & Wellness | $22.50 | 3.06% | 1.43% | $43.37 | 1.42 |
| Pets | $17.24 | 2.45% | 1.60% | $40.19 | 1.57 |
| Electronics | $15.72 | 2.50% | 1.17% | $51.01 | 1.99 |
| Apparel & Accessories | $14.31 | 2.56% | 1.49% | $37.97 | 2.27 |
| Sports & Outdoors | $12.59 | 2.08% | 1.27% | $45.36 | 2.38 |
| Toys/Art/Collectibles | $13.20 | 2.43% | 1.55% | $35.06 | 2.00 |
| Baby | $12.27 | 2.08% | 1.87% | $29.82 | 2.28 |
| Automotive | $10.77 | 2.38% | 1.20% | $35.65 | 2.78 |

US-only CPM runs ~$16.08 (Lebesgue 2026) to ~$20.48 (AdManage) ([Lebesgue](https://lebesgue.io/?p=305); [AdManage](https://admanage.ai/blog/facebook-cpm-benchmarks-by-industry)). Other vendor panels put median Meta DTC ROAS at 2.55–2.70 **[conflict — use 1.89 as conservative prior]** ([07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules)).

**Seasonality:** Meta's Cyber 5 2026 readout (Nov 26–30) — median CPM +36% vs Oct 1–28 but cost per purchase **−13%** (−19% Cyber Monday) ([PPC Land](https://ppc.land/meta-says-cyber-5-purchases-cost-advertisers-13-less-than-in-october/)); 2025 Lebesgue median brand CPM +59% BF week, +84% Black Friday vs September, cost per purchase −20% ([Lebesgue](https://lebesgue.io/facebook-ads/are-meta-ads-worth-it-black-friday)); Supermetrics +22–57% ([Supermetrics](https://supermetrics.com/ebook/black-friday-retail-playbook)).

**Break-even [canonical formula in 07]:** BE-ROAS = 1 ÷ CM%; BE-CPA = CM per order. Example: $40 price, $12 product + shipping, ~$1.50 fees → CM ≈ 66% → BE-ROAS ≈ 1.52, BE-CPA ≈ $26.50 (note 04's example, which excludes duties — add duties per 07 for China goods).

**Funnel diagnostic chain:** CPM → hook rate / CTR (creative) → landing-page ATC rate → checkout CVR (store/offer). Rising CTR with falling CVR (as in Triple Whale's YoY data) points to post-click friction ([06 §4](06-shopify-store.md)).

---

## 4. Kill and scale decision rules

This is the **canonical rule set** used by both Meta and TikTok agents. No official Meta rules exist; practitioners converge on staged checks tied to CPA, with early creative signals at 0.5–1× CPA and a kill at 2–3× CPA with zero purchases ([Segwise](https://segwise.ai/blog/when-to-kill-a-creative); [AdManage](https://admanage.ai/blog/when-to-kill-a-facebook-ad); [Coinis](https://coinis.com/blog/when-to-kill-meta-ads-decision-framework); [LeadEnforce](https://leadenforce.com/blog/when-to-pause-kill-or-scale-an-ad-set)). Monitor daily, decide every 2–3 days; killing after two days of high CPA is a common mistake ([Coinis](https://coinis.com/blog/when-to-kill-meta-ads-decision-framework); [Madgicx](https://madgicx.com/blog/facebook-campaign-testing)).

**Reconciliation.** Notes 01, 04 and 07 proposed slightly different thresholds (01: kill at 1× BE-CPA with no ATC or 2× with no purchase, scale at ROAS ≥1.3× BE-ROAS with ≥5 purchases; 04: as below; 07: kill at 1.5–2× BE-CPA). They are merged here, using **break-even CPA (BE-CPA)** from [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules). All thresholds are **[heuristic]**.

| Stage (spend per creative/ad set) | Condition | Action |
|---|---|---|
| ≥0.5× BE-CPA | Hook rate <20% (Meta) / <25% (TikTok) | Kill creative; rewrite first 3 s |
| ≥1× BE-CPA | Outbound CTR <1% **or** hold rate <10%, and no add-to-cart | Kill creative |
| ≥1× BE-CPA | Good CTR, poor CVR | Iterate hooks on same concept **and** audit landing page/offer |
| ≥2× BE-CPA | 0 purchases | Kill (tolerate up to 3× only if ATC/IC signals are strong) |
| Any | CPA ≈ BE-CPA | Keep iterating; don't scale |
| ≥3 days | CPA < BE-CPA (or ROAS ≥1.3× BE-ROAS) with ≥3–5 purchases | **Scale:** move to Advantage+ scaling campaign; +20% budget every 48–72 h; duplicate into new concepts horizontally |
| Product level | 3–5 distinct concepts all failed | Kill product; return to research |
| Live winners | Frequency ↑, CPM ↑, CTR ↓ | Fatigue → ship next creative batch ([03 §4](03-ai-video-creation.md)) |

Ignore single-day noise and attribution lag; compare Meta purchases with Shopify orders. Every budget increase and activation passes the approval gate in [08 §4](08-ai-agent-architecture.md).

**Typical test budget:** ~$20–50/day per product for 3–5 days (note 01) to $30–100/day for 3–7 days (note 07) **[heuristic]**; on TikTok the platform minimums (>$50/day campaign, >$20/day ad group) apply ([05 §2](05-tiktok-ads-and-shop.md)).

---

## 5. Ad policies that catch dropshippers

Meta doesn't ban dropshipping; it enforces against the behaviors common in it ([Agrowth](https://agrowth.io/blogs/facebook-ads/facebook-dropshipping-ban)).

| Policy | What it bans / requires | Source |
|---|---|---|
| Unacceptable business practices | Deceptive practices; specific claims without qualifiers; testimonials promising results without disclaimer | [Meta](https://transparency.meta.com/policies/ad-standards/fraud-scams/unacceptable-business-practices/) |
| Unrealistic outcomes | Exaggerated results | [Meta](https://transparency.meta.com/policies/ad-standards/deceptive-content/unrealistic-outcomes) |
| Low-quality or disruptive experiences | Thin landing pages, sensational headlines, engagement bait; lower-quality ads get reduced delivery even if compliant | [Meta](https://transparency.meta.com/policies/ad-standards/objectionable-content/low-quality-or-disruptive-experiences) |
| Non-functional landing page | Destination must work and match the advertised product | [Meta](https://transparency.meta.com/policies/ad-standards/product-format-specific-policies/non-functional-landing-page/) |
| Personal attributes | No asserting/implying attributes ("you" + health condition, body characteristic) | [Meta](https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/) |
| Before/after | Cosmetic before/after allowed for 18+; weight-loss side-by-side restricted (third parties disagree on strictness — check live page) | [Meta Health & Wellness](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness) |
| Review scope | Images, video, text, targeting **and landing page** | [Meta](https://transparency.meta.com/policies/ad-standards/) |
| Customer feedback score (0–5) | Buyer surveys; high negative feedback reduces delivery and can remove eligibility (2018, still referenced). Third parties: 1–2 = penalty, <1 = blocked (unconfirmed). Shipping time and misrepresentation are the main risks | [Meta Newsroom 2018](https://about.fb.com/news/2018/06/improving-customer-service/amp/); [Bir.ch](https://bir.ch/blog/facebook-feedback-score) |
| AI content | Auto "AI info" label since June 1, 2026; advertiser disclosure required only for political/social ads | canonical in [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules) |

AI avatars delivering fake testimonials risk "misleading claims" enforcement even though the AI label itself carries no penalty.

---

## 6. Marketing API and the official Ads MCP

| Item | Detail | Source |
|---|---|---|
| Endpoint | `https://mcp.facebook.com/ads` (Meta-hosted, any MCP client; officially ChatGPT, Claude, Claude Code, Perplexity) | [Meta dev docs](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) |
| Timeline | Open beta Apr 29, 2026 (29 tools, free in beta); opened to any developer app July 16, 2026 (updated Sep 22); phased rollout — not all ad accounts yet | [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/); [PPC Land](https://ppc.land/meta-opens-its-ad-system-to-claude-and-chatgpt-with-new-ai-connectors/?year=2026) |
| Auth | Facebook OAuth (Login for Business) or pre-obtained token; Advanced Access on `ads_mcp_management` only for other businesses' data; no added Meta cost reported | [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/); [The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/) |
| Tool categories | Reporting; ad creation/management; catalog; signals/datasets; help; A/B tests & conversion lift; activity logs; **Ad Library search** | same |
| Safety behavior | Write tools create entities **paused**; separate activation tool starts spend; **edits to running campaigns (incl. budgets) are live**. Blog says "delete" but tool page lists no campaign-delete tool **[conflict]** | [The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/) |
| Ads MCP rules | Per ad account/catalog deny lists: create campaign/ad set/ad, edit budget, targeting, creative, status, or all; **budget rules are ceilings** (e.g., $1,000 cap blocks higher requests); set in Business Suite → Settings → Integrations or via a bulk Marketing API endpoint; limited availability; no rule for deleting audiences, pixels or tests | [Meta rules best practices](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices) |
| Raw Marketing API | `ads_read`/`ads_management` standard access suffices for own accounts; tiers renamed May 4, 2026 to "Marketing API Access Tier" (Limited/Full); Full qualification 500 calls in 15 days | [Meta authorization](https://developers.facebook.com/documentation/ads-commerce/marketing-api/get-started/authorization); [Meta dev blog](https://developers.meta.com/blog/updates-to-ads-management-standard-access-feature/) |
| Rate limits | BUC: ads_management per ad account per hour ≈ 100,000 (standard) or 300 (dev) + 40 × active ads | [Meta rate limiting](https://developers.facebook.com/docs/marketing-api/overview/rate-limiting) |
| Webhooks | Push model announced July 2026 ("Stop polling, start pushing") | [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/21/the-case-for-webhooks/) |

The research environment exposed a Meta Ads MCP with tools such as `ads_create_campaign`, `ads_create_ad_set`, `ads_create_creative`, `ads_creative_upload_media`, `ads_get_ad_entities`, `ads_insights_performance_trend`, `ads_get_dataset_quality`, `ads_activate_entity`, `ads_update_entity`, `ads_library_search`, `ads_catalog_*`, `ads_experiment_abtest_create_test`, `ads_account_get_activity_logs` (first-hand observation). Agencies advise starting with read jobs (signal health, change history, reporting) before granting writes ([The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/)); Ad Age reports advertisers hitting automation challenges ([Ad Age](https://adage.com/technology/ai/aa-how-advertisers-are-navigating-meta-ads-mcp-server/)).

**Agent loop:**
1. `ads_creative_upload_media` → `ads_create_creative` (AI enhancements reviewed).
2. `ads_create_campaign` / `ads_create_ad_set` / `ads_create_ad` — all **paused**.
3. Policy-evaluator check → human approval → `ads_activate_entity`.
4. Pull insights every 24–72 h (`ads_get_ad_entities`, trend tools); write `performance` snapshots.
5. Apply §4 rules; budget changes via `ads_update_entity` only after approval and ledger check.
6. Reconcile with `ads_account_get_activity_logs` for the audit log.

**Never** use browser agents that log into Ads Manager — Meta's terms forbid unpermitted automated access ([Meerkads](https://meerkads.com/blog/ad-platform-mcp-servers)).

---

## 7. Retargeting, catalogs and audiences in 2026

In Advantage+ sales campaigns, custom audiences and lookalikes act mainly as **suggestions** (Advantage Lookalike, Advantage Custom Audience, Advantage Detailed Targeting, age/gender) rather than hard targeting ([Meta API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)). Existing-customer control uses include/exclude ad sets with relaxation off. Lower-funnel efforts may do best with fewer concepts and more performance variants ([CTC](https://commonthreadco.com/blogs/coachs-corner/meta-andromeda-roas-creative-strategy-2026)). The Ads MCP handles catalogs, product sets, product disapprovals and custom audiences ([Meta dev blog](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/)); the Shopify Facebook & Instagram app syncs the catalog and is required for shoppable ads in Meta AI ([Shopify](https://www.shopify.com/blog/how-agentic-commerce-works)).

**Rule [heuristic]:** start with one broad Advantage+ sales campaign; add a catalog (dynamic) ad set once there are ~1,000+ monthly visitors; use purchasers as an exclusion/existing-customer list instead of a separate retargeting campaign early.

---

## Open questions / gaps to verify

- Official 2026 pages on new-advertiser spending limits, advertiser verification, domain verification and accepted payment methods.
- Post-beta pricing and exact current tool list of the Ads MCP; per-call insights rate limits.
- Meta-published guidance on ads per ad set, cost cap/bid cap best practice, Advantage+ catalog ads and manual lookalike status.
- Customer feedback score calculation, thresholds and current location in the UI.
- No reliable 2026 US benchmark for hook rate or ATC rate; WordStream/Varos/Motion data not retrieved.
- Kill/scale thresholds are unvalidated practitioner opinion.

## Sources

- Meta Marketing API: Advantage+ campaigns — https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md
- Meta dev blog (ASC deprecation; v26; Ads MCP; webhooks) — https://developers.facebook.com/blog/post/2025/10/08/upcoming-asc-and-aac-mapi-deprecation-migration-options-to-advantage-plus/ ; https://developers.facebook.com/blog/post/2026/02/13/asc-and-aac-deprecation-mapi-v25/ ; https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/
- Meta Ads MCP overview and rules — https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview ; https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices
- Meta Engineering Andromeda (2024, 2026) — https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/ ; https://engineering.fb.com/2026/10/28/ml-applications/meta-andromeda-next-gen-ads-retrieval-gpu-co-design/
- Triple Whale Facebook benchmarks — https://www.triplewhale.com/blog/facebook-ads-benchmarks
- PPC Land (Cyber 5, learning phase, MCP launch)
- Meta Advertising Standards pages (linked in §5)
- Shopify Help: Meta data sharing — https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing
- The Remarkable Agency — https://theremarkableagency.com/blog/meta-ads-mcp/
- Meerkads — https://meerkads.com/blog/ad-platform-mcp-servers
- Jon Loomer; AdExchanger; Common Thread Collective; TheOptimizer; Superscale; Jetfuel; Segwise; Coinis; AdManage; LeadEnforce; Madgicx; Pixis; Leadsie; Lebesgue; Supermetrics (practitioner sources cited inline)
