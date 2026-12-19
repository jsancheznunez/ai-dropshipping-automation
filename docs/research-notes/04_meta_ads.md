# Meta (Facebook + Instagram) Ads for a US Shopify Dropshipping Store — state as of December 2026

Research date: 2026-12-19. Sources labelled by date. "OLDER" marks information from before 2025 or that may be out of date. Most tactical guidance (kill rules, ABO/CBO, ads per ad set) comes from practitioner/vendor blogs, not from Meta. Treat it as rules of thumb.

## 1. Account setup, tracking and avoiding bans

### Takeaway
Setup: Business Portfolio (Business Manager) → ad account, Facebook Page and Instagram account → Shopify "Facebook & Instagram" app with data sharing set to **Maximum** (Pixel + Conversions API). The 8-event AEM ranking requirement is gone. The main risk for a new dropshipping advertiser is getting restricted. The usual causes are policy violations and payment problems, made worse by spending, editing or duplicating heavily early on.

### Cited Findings
- Shopify's Facebook & Instagram app has a "Maximum" data-sharing setting. It uses Facebook's Conversions API plus the Meta pixel and keeps up with Meta's latest ad technology — [Shopify Help: Facebook data sharing](https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing)
- Setup path from community guides: Shopify admin → Facebook & Instagram → Data Sharing Settings → choose Maximum. In Events Manager you can also connect through the partner integration (choose "Shopify"). CAPI events can take a few hours to show up. If Purchase is missing, use the Event Setup Tool or reinstall the channel app — [Shopify Community](https://community.shopify.com/t/shopify-problems-enabling-the-meta-conversion-api/392566); [Stape guide (Oct 2026)](https://stape.io/blog/facebook-conversion-api-for-shopify)
- Some community posts say only Purchase reached the server side, while AddToCart etc. did not. Some "missing" conversions are privacy losses rather than broken tracking — [Shopify Community](https://community.shopify.com/t/anyone-else-seeing-missing-conversions-in-ads-manager/579010)
- **Aggregated Event Measurement (AEM):** the original requirements were to configure and rank 8 events and verify the domain. Jon Loomer and Adviso say these were removed in 2023 (Meta announcement of May 15, 2023) — [Jon Loomer: AEM glossary](https://www.jonloomer.com/glossary/aggregated-event-measurement/); [Adviso](https://www.adviso.ca/en/blog/evolution-aggregated-measurement-meta). Conversios dates the removal of the 8-event limit to mid-2025 — [Conversios (May 2025)](https://www.conversios.io/blog/meta-aggregated-event-measurement/). Meta's SKAdNetwork developer page still mentions an 8-event limit, which looks stale or app-specific — [Meta dev docs](https://developers.facebook.com/docs/app-ads/SKAdNetwork-aem-and-limitations/). **Conflict noted.** All sources agree that event ranking is no longer required for web campaigns.
- Restriction causes in one provider's data: violations of Advertising Standards or other policies made up 45% of restrictions, payment issues 34%. Restrictions can land on the personal profile, the Business Manager or the Page, not only the ad account — [Leadsie](https://www.leadsie.com/blog/recover-disabled-facebook-ad-account) (third-party)
- Practitioner warm-up advice: start with a small budget and scale gradually. Avoid sharp spend swings, bulk campaign creation and frequent edits on a new account. Don't open replacement accounts or reuse the same card after a ban, because linked accounts get disabled quickly. Check Account Quality and don't file repeated appeals — [IPFoxy/DEV (2026)](https://dev.to/ipfoxy/facebook-ad-account-disabled-2026-meta-risk-control-update-how-to-avoid-bans-5h8p); [GoLogin](https://gologin.com/blog/facebook-ad-account-disabled/); [Shopify Community: banned on first day](https://community.shopify.com/t/facebook-banned-ad-account-on-my-first-day-need-help-to-appeal/64475) (anecdotal)
- Creating a new account while an appeal is open can turn a temporary restriction into a permanent one — [Bitbrowser (2026)](https://www.bitbrowser.net/blog/recover-a-disabled-facebook-ad-account) (third-party)

### Inferences
- The agent should check Pixel and CAPI health in Events Manager / dataset quality before launch. The Meta Ads MCP exposes `ads_get_dataset_quality`-type tools (see §6). Event Match Quality and deduplication between browser and server events matter more than event ranking now.
- On a new account, ramp budget by ≤20–30% per step and batch edits. Never script mass duplication on day one.

### Gaps
- I found no official 2026 Meta page on new-advertiser spending limits, advertiser verification steps, domain verification (still recommended for link-editing permissions, but I didn't confirm the current requirement) or accepted payment methods. Check Meta Business Help Center directly.

## 2. Campaign structures in 2025–2026 (Advantage+, Andromeda, ABO/CBO, budgets, learning, bidding)

### Takeaway
The default is now a single unified **Advantage+ sales campaign**: objective `OUTCOME_SALES`, campaign budget, Advantage+ audience, Advantage+ placements. Legacy ASC was deprecated in the API across v24–v26. Andromeda, Meta's retrieval engine, groups similar ads together, so the lever is **diverse creative concepts, not audience segmentation**. Practitioners mostly test in ABO or isolated ad sets and scale in CBO/Advantage+. Learning still needs about 50 optimization events per ad set in 7 days.

### Cited Findings
**Advantage+ sales campaigns (official)**
- Meta introduced the unified "Advantage+ campaign experience for Sales and App" in June 2025 — [Meta dev blog (Jun 3, 2025)](https://developers.facebook.com/blog/post/2025/06/03/advantage-plus-campaign-experience-for-sales-and-app/)
- API: `advantage_state` is read-only. It becomes `ADVANTAGE_PLUS_SALES` when three levers are all on: (1) campaign-level budget with a supported bid strategy (`LOWEST_COST_WITHOUT_CAP` recommended, also `COST_CAP`, `LOWEST_COST_WITH_BID_CAP`, `LOWEST_COST_WITH_MIN_ROAS`); (2) no ad-set placement targeting or exclusions (account-level exclusions are allowed); (3) Advantage+ audience (`targeting_automation.advantage_audience: 1`), OR geo-only targeting, OR targeting inputs used as suggestions — [Meta Marketing API: Advantage+ Campaign Experience](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- `existing_customer_budget_percentage` isn't available in new Advantage+ campaigns. Meta's workaround is two ad sets, one including and one excluding an existing-customer custom audience, with `targeting_relaxation_types` = 0 for the custom audiences plus `daily_min_spend_target` / `daily_spend_cap` — [same](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- Deprecation: from v24.0 (Oct 8, 2025), new legacy ASC/AAC campaigns can't be created. From v25.0 (Feb 2026), creating or updating them fails on all versions after 90 days (~May 19, 2026). v26.0 pauses remaining legacy campaigns that use ECBC and blocks edits and migration — [Meta dev blog (Oct 8, 2025)](https://developers.facebook.com/blog/post/2025/10/08/upcoming-asc-and-aac-mapi-deprecation-migration-options-to-advantage-plus/); [Meta dev blog (Feb 13, 2026)](https://developers.facebook.com/blog/post/2026/02/13/asc-and-aac-deprecation-mapi-v25/). Graph/Marketing API v26.0 was released Jul 29, 2026 — [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/29/introducing-graph-api-v26-and-marketing-api-v26/). The current docs show request examples on v27.0.
- Since Feb 2026, new Sales campaigns launch with all Advantage+ Creative enhancements on by default. Practitioners advise reviewing them — [Admove (2026)](https://admove.ai/blog/meta-advantage-creative-best-practices-for-2026) (vendor; not confirmed by Meta)

**Andromeda**
- Andromeda is the retrieval stage. It narrows tens of millions of ad candidates to a few thousand, with 10,000x model capacity, running on NVIDIA Hopper GPUs. Meta reported +6% recall and +8% ads quality on selected segments (OLDER: Dec 2, 2024) — [Meta Engineering](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/); [MediaPost](https://www.mediapost.com/publications/article/401591/meta-discloses-andromeda-ad-retrieval.html?edition=136623)
- A second-generation Andromeda was published Oct 28, 2026. Meta says it lifted Facebook conversions 2.4% since 2025, at ~300x fewer inference FLOPs than the 2024 model — [Meta Engineering (Oct 2026)](https://engineering.fb.com/2026/10/28/ml-applications/meta-andromeda-next-gen-ads-retrieval-gpu-co-design/); [PPC Land](https://ppc.land/meta-says-andromeda-lifted-facebook-conversions-2-4-since-2025/)
- Practitioner reading: creative diversity means meaningfully different concepts (pain points, personas, emotional triggers, formats). Variations of the same core idea get "one ticket to the auction" — [Jon Loomer](https://www.jonloomer.com/meta-andromeda-creative-diversification/amp/); [AdExchanger](https://www.adexchanger.com/data-driven-thinking/what-metas-andromeda-update-actually-changes-and-what-it-doesnt/); [Common Thread Collective (2026)](https://commonthreadco.com/blogs/coachs-corner/meta-andromeda-roas-creative-strategy-2026)
- One vendor claims Andromeda groups visually similar ads (e.g., 10 ads with the same product photo and different headlines) under one entity, i.e., one retrieval ticket. It also reports creative fatigue windows shrinking from 6+ weeks to 2–3 weeks, and brands testing 20+ new ads per month seeing 65% higher ROAS than those testing under 10 — [TheOptimizer (2026)](https://theoptimizer.io/blog/how-to-test-ad-creatives-on-meta-after-the-andromeda-update-2026-playbook) (vendor; unverified)
- One blog mentions a "Creative Similarity Score" that adds a CPM penalty. **Not confirmed by Meta documentation.**

**ABO vs CBO / structure**
- 2026 consensus in practitioner guides: test in ABO (isolated ad sets for a fair read) and move winners to CBO/Advantage+ for scaling. Some add a third "catch-all" campaign for fatigued ads — [Superscale (2026)](https://superscale.ai/learn/cbo-vs-abo-advantage-plus/); [Segwise](https://segwise.ai/blog/abo-cbo-meta-ads-budget-strategies); [Jetfuel](https://jetfuel.agency/meta-ads-campaign-structure-in-2026-abo-vs-cbo-and-budget-architecture-for-dtc-brands/)
- Consolidate campaigns and add creative variety rather than splitting audiences. Advantage+ sales campaigns run with only location targeting, and new vs existing customers are separated with custom-audience inclusions and exclusions — [Triple Whale](https://www.triplewhale.com/blog/creative-targeting-ai-driven-delivery); [Meta API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- Legacy ASC ad sets with >50 ads can't be migrated. The new Advantage+ docs give no explicit per-ad-set ad limit — [Meta API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- Motion's Jan 2026 talk "10 ads vs 100 ads" covers testing volume — [Motion](https://motionapp.com/library/talk/the-new-meta-ads-testing-strategy-10-ads-vs-100-ads/) (content not retrieved)

**Learning phase and budgets**
- Learning phase exit: about 50 optimization events in the 7 days after an ad set's last significant edit. Significant edits include targeting, placements, optimization event, bid strategy, adding a new ad, pausing more than 7 days, and large budget or bid changes — [PPC Land](https://ppc.land/learning-phase/); [Ignite Visibility](https://ignitevisibility.com/?p=54586)
- Budget heuristic: minimum daily budget ≈ target CPA × 50 ÷ 7 — [Pixis](https://pixis.ai/blog/ai-learning-phases-why-advertisers-kill-campaigns-too-early/). Jon Loomer observed an account where exit took only 10 events in 3 days — [Jon Loomer](https://www.jonloomer.com/learning-phase/). Pixis claims an April 2026 change made resets more frequent and stretched exit to 7–14 days (single source, unverified).
- Testing budget per variant: about 2–3× target CPA; 10–20% of total spend set aside for testing; 3–5× CPA per concept before a keep/kill call in more conservative frameworks. Avoid $5/day per-variant tests, which give inconclusive results — [Adlibrary](https://adlibrary.com/posts/facebook-ads-creative-testing-small-budget); [Echai Ventures](https://echai.ventures/how-founders-use-ai/ads-performance/how-much-should-founders-budget-for-ad-testing-and-when-should-they-kill-or-scale-a-creative); [Agrowth](https://agrowth.io/blogs/facebook-ads/facebook-ads-creative-testing-engine)

### Inferences
- With a $40 CPA, the 50-events rule implies about $285/day per ad set. Most new dropshippers can't afford that, so they'll run in partial learning. Consolidating into fewer ad sets, or optimizing for a higher-volume event early on, are the usual workarounds.
- Default structure for the agent: (a) one Advantage+ sales campaign, US, broad (Advantage+ audience), lowest cost, holding proven winners; (b) one ABO testing campaign where each ad set holds one concept with 2–4 variants of it; (c) existing-customer handling through include/exclude ad sets. Vertical scaling: budget increases of about 20% every few days to avoid big learning resets. Horizontal scaling: new concepts and new ad sets. Cost cap or min-ROAS bidding only after there is enough conversion history.
- Each ad set should hold genuinely distinct concepts (different hook, angle, format, persona). Ten copy tweaks on one video add little under Andromeda.

### Gaps
- No Meta-published number for optimal ads per ad set, or for "budget = X × CPA" scaling rules. These are practitioner heuristics only.
- I didn't verify a current official Meta page on cost cap / bid cap best practices for 2026.

## 3. Key metrics and benchmarks (US e-commerce), break-even ROAS, seasonality

### Takeaway
Triple Whale data for Dec 2025–Nov 2026 (36.5k brands, global, platform-reported medians): **CPM $15.93, CTR 2.51%, CVR 1.52%, CPA $40.10, ROAS 1.89, AOV $75.74**. CPMs rose about 13.5% YoY. US-only CPMs run higher, around $16–20. CPMs spike 35–85% around BFCM, but cost per purchase often falls because conversion rates rise.

### Cited Findings
- Triple Whale, Dec 1 2025–Nov 30 2026, 36,532 brands. Year-over-year: CPA $40.10 (+4.68%), CPM $15.93 (+13.5%), CVR 1.52% (−6.67%), ROAS 1.89 (+0.8%), AOV $75.74 (+4.5%), CTR 2.51% (+17.6%), MER 0.48. Meta took 67.41% of these brands' ad spend — [Triple Whale (updated Dec 9, 2026)](https://www.triplewhale.com/blog/facebook-ads-benchmarks)
- By industry (Triple Whale, same period):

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
— [Triple Whale](https://www.triplewhale.com/blog/facebook-ads-benchmarks)
- US-specific e-commerce CPM: about $16.08 (Lebesgue 2026) and about $20.48 (AdManage, Jan 2025–Jan 2026). Methodologies differ — [Lebesgue](https://lebesgue.io/?p=305); [AdManage](https://admanage.ai/blog/facebook-cpm-benchmarks-by-industry). Meta's Q1 2026 earnings reported US ad prices up 14% YoY (cited via search summary of [Coupler](https://blog.coupler.io/facebook-ads-statistics/); primary earnings release not retrieved).
- Seasonality: Meta's own Cyber 5 2026 readout (Nov 26–30, 2026) shows median CPM 36% above the Oct 1–28 baseline, but cost per purchase 13% lower (19% lower on Cyber Monday) because conversion rates rose — [PPC Land](https://ppc.land/meta-says-cyber-5-purchases-cost-advertisers-13-less-than-in-october/). In 2025, Lebesgue's median brand saw CPM +59% in BF week and +84% on Black Friday vs September, with cost per purchase −20% that week — [Lebesgue](https://lebesgue.io/facebook-ads/are-meta-ads-worth-it-black-friday). Supermetrics found CPMs 22–57% above September by BF week, depending on sector — [Supermetrics](https://supermetrics.com/ebook/black-friday-retail-playbook)
- Creative-level kill thresholds used by practitioners: hook rate (3-second views ÷ impressions) under 20% is weak; outbound CTR under 1.0% is weak; hold rate under 10% is weak — [Segwise](https://segwise.ai/blog/when-to-kill-a-creative)

### Inferences
- **Break-even ROAS** = 1 ÷ contribution margin before ads, where margin = (price − COGS − shipping − payment fees − apps/returns allowance) ÷ price. Example: $40 price, $12 product + shipping, ~$1.50 fees → margin ≈ 66% → BE-ROAS ≈ 1.52. Break-even CPA ≈ $26.50. Since the median ROAS is only 1.89, dropshipping offers need a 2.5–3× markup (BE-ROAS ≈ 1.3–1.6) to be viable. Track blended **MER** (total revenue ÷ total ad spend) from Shopify as the source of truth, because platform ROAS is modelled and privacy-limited.
- Funnel diagnostic chain for the agent: CPM → hook rate / CTR (creative problem) → landing-page ATC rate → checkout CVR (store/offer problem). A Triple Whale-style rise in CTR alongside a fall in CVR points to post-click friction.
- Plan for Q4: test products and creatives in Sep–Oct, when CPMs are cheaper. Push spend on proven winners through BFCM even with higher CPM.

### Gaps
- No reliable 2026 US benchmark for hook rate or ATC rate specifically. Superads/Varos/Motion figures weren't retrieved. WordStream/LocaliQ 2026 data wasn't retrieved.

## 4. Kill / scale decision rules for small-budget testing

### Takeaway
No official Meta rules exist. Practitioners converge on staged checks tied to target CPA: early creative signals at 0.5–1× CPA spend, kill at 2–3× CPA spend with zero purchases, and read results every 2–3 days rather than daily.

### Cited Findings
- Staged framework: at 0.5× target CPA spend, kill if hook rate is under 20%. At 1×, kill if outbound CTR is under 1% or hold rate is under 10%. At 2×, kill if there are zero conversions — [Segwise](https://segwise.ai/blog/when-to-kill-a-creative)
- Kill at 2× CPA spend with no conversion — [AdManage](https://admanage.ai/blog/when-to-kill-a-facebook-ad). 2–3× — [Coinis](https://coinis.com/blog/when-to-kill-meta-ads-decision-framework). 3× — [LeadEnforce](https://leadenforce.com/blog/when-to-pause-kill-or-scale-an-ad-set)
- Monitor daily but decide every 2–3 days. Killing after 2 days of high CPA is a common mistake, and new ads can be starved of delivery — [Coinis](https://coinis.com/blog/when-to-kill-meta-ads-decision-framework); [Madgicx](https://madgicx.com/blog/facebook-campaign-testing)

### Inferences
- Suggested rule set for the agent, tied to break-even CPA (BE-CPA):
  - **Kill** if spend ≥ 1× BE-CPA with CTR < 1% and no ATC.
  - **Kill** if spend ≥ 2× BE-CPA with 0 purchases.
  - **Iterate** (new hooks on the same concept) if CTR is good but CVR is poor, and check the landing page too.
  - **Scale** if CPA stays under BE-CPA for 3+ days with ≥3–5 purchases: move to the scaling campaign and raise budget about 20% every 48–72 hours.
  - **Kill a product** after 3–5 distinct concepts all fail.
- Ignore single-day noise and attribution lag. Compare Meta-reported purchases with Shopify orders.

### Gaps
- None of these thresholds is validated by Meta or by controlled studies. They're practitioner opinion.

## 5. Ad policies relevant to dropshipping

### Takeaway
Meta doesn't ban dropshipping as a model. It enforces against the behaviours common in it: misleading claims, ads that don't match the landing page, low-quality sites, undisclosed long shipping times and bad customer experience. The customer feedback score can throttle or block delivery. AI-generated media gets an automatic "AI info" label as of June 2026. Explicit disclosure is required only for political/social-issue ads.

### Cited Findings
- **Unacceptable business practices:** bans deceptive or misleading practices, specific claims without qualifiers, and testimonials promising specific results without a disclaimer — [Meta Advertising Standards](https://transparency.meta.com/policies/ad-standards/fraud-scams/unacceptable-business-practices/). Unrealistic outcomes — [Meta](https://transparency.meta.com/policies/ad-standards/deceptive-content/unrealistic-outcomes)
- **Low-quality or disruptive experiences:** bans landing pages with little original content, sensationalized headlines and engagement bait. Lower-quality ads that don't violate policy can still see reduced delivery — [Meta](https://transparency.meta.com/policies/ad-standards/objectionable-content/low-quality-or-disruptive-experiences)
- **Non-functional landing page:** the destination must work and must accurately reflect the advertised product — [Meta](https://transparency.meta.com/policies/ad-standards/product-format-specific-policies/non-functional-landing-page/)
- Review covers images, video, text, targeting and the landing page — [Meta Advertising Standards intro](https://transparency.meta.com/policies/ad-standards/)
- **Personal attributes:** ads can't assert or imply personal attributes (e.g., "you/your" plus a health condition, body characteristic, etc.) — [Meta: Privacy violations & personal attributes](https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/)
- **Before/after:** general cosmetic before/after imagery is allowed for audiences 18+. Weight-loss side-by-side before/after imagery is restricted — [Meta: Health & Wellness](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness); [Meta: Personal health and appearance](https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance). Third-party guides disagree on how strict this is, so check the live page.
- **Customer feedback score (0–5):** introduced in 2018. Meta surveys people who bought through ads. High negative feedback reduces delivery and can remove eligibility to advertise (OLDER: 2018, still referenced) — [Meta Newsroom (Jun 2018)](https://about.fb.com/news/2018/06/improving-customer-service/amp/). Third-party sources say a score of 1–2 brings a delivery penalty and below 1 blocks advertising. Shipping time and misrepresented products are the main dropshipping risks — [Bir.ch](https://bir.ch/blog/facebook-feedback-score); [DoDropshipping](https://dodropshipping.com/low-feedback-score-on-facebook/) (thresholds not confirmed by Meta)
- Third-party view: no written ban on dropshipping. Enforcement targets price mismatches between ad and store, warranty claims the store doesn't honour, undisclosed shipping costs and poor support — [Agrowth](https://agrowth.io/blogs/facebook-ads/facebook-dropshipping-ban)
- **AI content:** from June 1, 2026, Meta automatically detects ad media created or edited with third-party generative AI and adds an "AI info" label under "About this ad". No advertiser action is needed. Photorealistic AI humans may get the label next to "Sponsored". Minor edits (resizing, colour correction) aren't labelled. Political/social-issue ads still require advertiser disclosure — [Meta Newsroom (Feb 2025, updated)](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/); [Meta Help Center](https://www.meta.com/en-gb/help/artificial-intelligence/355108217670024/); [Meta 2026 midterms update](https://about.fb.com/news/2026/02/meta-prepares-for-2026-us-midterms/). Common Thread Collective claims undisclosed AI content is a rejection reason, which **conflicts with Meta's own pages** — [CTC (Jul 2026)](https://commonthreadco.com/blogs/coachs-corner/meta-ai-ad-labels-mandatory-disclosure-ecommerce-2026)

### Inferences
- Agent guardrails:
  - State delivery times truthfully on product pages and at checkout. Prefer US-warehouse suppliers with 3–8 day delivery.
  - Avoid "you" + attribute copy, unqualified health claims, fake scarcity and fake reviews.
  - Make sure ad price equals store price.
  - Keep refund and contact pages real.
- AI UGC avatars presenting fake testimonials risk "misleading claims" enforcement even though the AI label itself isn't a penalty.

### Gaps
- Meta hasn't published how the feedback score is calculated or its current thresholds. I didn't retrieve a 2026 Meta page confirming the score's current name or location (Page/Account Quality).

## 6. Meta Marketing API and AI-agent tooling (incl. official Ads MCP)

### Takeaway
An AI agent can work in two ways. (a) **Meta's official hosted Ads MCP server** (`https://mcp.facebook.com/ads`): open beta April 2026, opened to any developer app July 2026, with permission "rules" to limit what the agent can do. (b) **Marketing API** directly with `ads_management` / `ads_read`. Standard/Limited access is enough for your own ad accounts. Rate limits follow the Business Use Case formula tied to active ads.

### Cited Findings
- Ads MCP server: Meta-hosted MCP at `https://mcp.facebook.com/ads`. Tool categories: reporting; ad creation and management; catalog management; signals and datasets; help/troubleshooting; A/B tests and conversion lift; activity logs. Works with any MCP-compatible agent — [Meta dev docs: Ads MCP overview](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview)
- Opened to any developer with a Meta app (Jul 16, 2026, updated Sep 22, 2026). Setup: App Dashboard → Use cases → Add "Create & manage ads with ads MCP server". Advanced Access on `ads_mcp_management` is only needed if you manage other businesses' data. Authentication is OAuth via Facebook Login for Business or a pre-obtained token. "Ads MCP server rules" limit agent actions per ad account or catalog (e.g., read-only, or no budget changes). They can be set in Business Suite or in bulk through a new Marketing API endpoint. Capabilities: create/edit/delete campaigns, ad sets and ads; custom audiences; catalogs; reporting (spend, CTR, ROAS, breakdowns); signal diagnostics; A/B tests — [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/)
- Open beta launch Apr 29, 2026, with 29 tools, free during beta — [PPC Land](https://ppc.land/meta-opens-its-ad-system-to-claude-and-chatgpt-with-new-ai-connectors/?year=2026); [DEV](https://dev.to/mattkundo/meta-ads-mcp-launch-ai-agents-can-now-run-your-campaigns-mkdm-4gnl) (secondary sources; pricing after beta unknown). Third-party MCPs (Pipeboard, etc.) use Marketing API tokens — [PyPI meta-ads-mcp](https://pypi.org/project/meta-ads-mcp)
- Permissions: for your own ad account, standard access to `ads_read` and `ads_management` is enough. Managing other people's accounts needs advanced access through App Review — [Meta: Marketing API authorization](https://developers.facebook.com/documentation/ads-commerce/marketing-api/get-started/authorization)
- Access tiers renamed effective May 4, 2026: "Ads Management Standard Access" became "Marketing API Access Tier" (Limited vs Full). Full Access qualification dropped to 500 API calls in the past 15 days (previously 1,500 in 30 days, <10% error rate) — [Meta dev blog](https://developers.meta.com/blog/updates-to-ads-management-standard-access-feature/); [Meta Insights best practices](https://developers.facebook.com/documentation/ads-commerce/marketing-api/insights/best-practices) (conflict between older and newer docs noted)
- Rate limits: Business Use Case (BUC) limits. ads_management quota per ad account per hour ≈ 100,000 (standard tier) or 300 (dev tier) + 40 × active ads. The tier appears in `ads_api_access_tier` in usage headers — [Meta: Marketing API rate limiting](https://developers.facebook.com/docs/marketing-api/overview/rate-limiting)
- Creating Advantage+ sales campaigns via API: objective `OUTCOME_SALES`, campaign budget, `targeting_automation.advantage_audience: 1`, no placement restrictions. Read `advantage_state_info` — [Meta API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- Meta added a webhooks push model (Jul 2026 blog, "Stop polling, start pushing") — [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/21/the-case-for-webhooks/) (not read in full)

### Inferences
- This environment already exposes a "Meta_Adds" MCP connector with tools such as `ads_create_campaign`, `ads_create_ad_set`, `ads_create_creative`, `ads_creative_upload_media`, `ads_get_ad_entities`, `ads_insights_performance_trend`, `ads_get_dataset_quality`, `ads_catalog_*` and `ads_experiment_abtest_create_test`. The agent team can use it directly, with ads MCP rules set to require approval for budget or status changes at first.
- Typical agent loop: upload media → create creative → create ad(s) in the paused state → human or policy check → activate → pull insights every 24–72h → apply the kill/scale rules in §4.

### Gaps
- Exact current tool list and post-beta pricing for the official MCP not confirmed. Per-call insights rate limits not detailed here.

## 7. Retargeting, catalog (Advantage+ catalog) ads, lookalikes / Advantage+ audience in 2026

### Takeaway
In Advantage+ sales campaigns, custom audiences and lookalikes act mainly as **suggestions** (Advantage+ audience), not hard targeting. Separate retargeting campaigns matter less. Existing-customer control is done with include/exclude ad sets. Catalogs remain important for dynamic product ads and can be fully managed through the API/MCP.

### Cited Findings
- Advantage+ audience eligibility accepts Advantage Lookalike, Advantage Custom Audience and Advantage Detailed Targeting, i.e., inputs with relaxation, as well as age/gender as suggestions — [Meta API doc](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- To control existing-customer spend, use one ad set including and one excluding the customer custom audience, with relaxation off, plus spend floors and caps — [same](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md)
- Lower-funnel efforts, where signals are strongest, may do best with fewer concepts and more performance-oriented variants — [Common Thread Collective](https://commonthreadco.com/blogs/coachs-corner/meta-andromeda-roas-creative-strategy-2026)
- Ads MCP supports creating catalogs, adding products, product sets and fixing product disapprovals. It also handles custom audience CRUD — [Meta dev blog](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/)
- The Shopify Facebook & Instagram app syncs the product catalog to Meta (in-app channel feature) — [Shopify Help](https://help.shopify.com/en/manual/promoting-marketing/analyze-marketing/meta-data-sharing) (catalog sync detail inferred from the app's function; not separately verified)

### Inferences
- For a small store: start with one broad Advantage+ sales campaign. Add a catalog (dynamic) ad set once there are 1,000+ monthly visitors to make retargeting worthwhile. Use purchasers as an exclusion or "existing customer" list rather than running a separate retargeting campaign early.

### Gaps
- I didn't retrieve a 2026 Meta Help Center page on Advantage+ catalog ads or on the status of manual lookalike audiences. A vendor claim of 23% higher ROAS from catalog ads is unverified.
