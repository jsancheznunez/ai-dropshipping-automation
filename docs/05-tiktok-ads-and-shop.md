# Run TikTok ads broadly, TikTok Shop only from US stock

**Summary.** TikTok is a safe core channel for US advertisers in December 2026: the ban threat ended when the majority-American **TikTok USDS Joint Venture** was announced on **Jan 23, 2026** (Oracle, Silver Lake and MGX at 15% each; ByteDance 19.9%; US data in Oracle's cloud). Remaining risk is operational — policy churn, outages, system migrations. For a Shopify dropshipper, the core setup is the official TikTok app for Shopify at **"Maximum" data sharing**, Sales/Web-conversion campaigns (increasingly via **Smart+**), with daily budgets above **$50 per campaign and $20 per ad group**, and ~50 conversions in 7 days to exit learning. TikTok media is cheap — 2026 vendor benchmarks put e-commerce CPMs at about **$4–5.40** versus ~$16 on Meta — but on-site conversion tends to be weaker, so compare channels on blended CPA/MER. **TikTok Shop is a different business:** it requires sellers to fulfill from **US-located inventory**, dispatch within **2 business days** and deliver within 6, prohibits buying from another retailer and shipping to the buyer, and runs ads only through **GMV Max**. The practical split is Shopify + TikTok web ads for overseas-shipped products, and TikTok Shop listings only for US-warehouse SKUs.

**Owner:** Ad Launch Agent (ads) with Supplier and Store Ops Agents (Shop fulfillment and sync). **Labels:** **[sourced]**, **[heuristic]**, **[conflict]**. Re-verify every policy number in TikTok Seller Center or Ads Help Center before acting.

## Key takeaways for the agent

- **Tracking:** official TikTok app in Shopify at **Maximum** (Pixel + Events API + Advanced Matching + Shopify APIs).
- **Budgets:** campaign >$50/day, ad group >$20/day; budget type can't change after launch; ideal weekly budget ≈ 50× target CPA (a $25 CPA needs ~$1,250/week per ad group). Below that, judge on CPC, CTR and ATC.
- **Test structure [heuristic]:** one Sales campaign optimized for Complete Payment; Smart+ with 3–10 creatives, or 1–3 manual ad groups at $20–50/day, broad targeting; wait ~7 days or ~50 conversions; avoid big edits.
- **Kill/scale:** use the canonical rules in [04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules) with TikTok's hook floor of 25%.
- **AI toggle:** always tick "This ad contains AI-generated content"; it resets on campaign duplication and isn't available for Spark Ads.
- **Music:** business accounts must use the **Commercial Music Library**, even organically; strip TikTok music before cross-posting.
- **TikTok Shop gate:** list only SKUs with US inventory (CJ US warehouse, Supliful, Trendsi, 3PL, or FBT) that can hit 2-day dispatch, ≥95% valid tracking and ≤4% late dispatch.
- **Shop margin model (conservative):** 8% referral + 10–20% affiliate commission + GMV Max ad spend (official referral table says 6% — **[conflict]**).
- **Measure on blended MER**, not in-platform ROAS; GMV Max credits all Shop purchases during a campaign.
- **Automation:** official TikTok for Business MCP — prefer the ~40-tool progressive endpoint for a narrowly scoped agent.

---

## 1. US regulatory status: resolved, with operational risk

| Fact | Detail | Source |
|---|---|---|
| Structure | 50% new investors (Oracle, Silver Lake, MGX 15% each), 30.1% affiliates of existing ByteDance investors, **19.9% ByteDance**; signed Dec 2025 | [Fortune](https://fortune.com/2025/12/19/tiktok-agrees-u-s-joint-venture-deal-with-oracle-silver-lake-and-mgx/) |
| Announcement | **Jan 23, 2026**; CEO Adam Presser; seven-member majority-American board | [TikTok Newsroom](https://newsroom.tiktok.com/announcement-from-the-new-tiktok-usds-joint-venture-llc?lang=en); [Variety](https://au.variety.com/2026/digital/news/tiktok-us-joint-venture-deal-closes-adam-presser-ceo-32240/) |
| Data and algorithm | US data in Oracle's US cloud; algorithm licensed from ByteDance, retrained by Oracle; covers CapCut and Lemon8 | [The Register](https://www.theregister.com/2026/01/23/jv_announces_tiktok_us_acquisition/); [PBS](https://www.pbs.org/newshour/nation/tiktoks-algorithm-to-be-licensed-to-u-s-joint-venture-led-by-tech-giant-oracle-and-investment-firm-silver-lake) |
| First week | Outages and censorship complaints | [Retail TouchPoints](https://www.retailtouchpoints.com/topics/market-news/tiktok-u-s-spinoff-becomes-a-reality-adam-presser-named-ceo) |
| Reach | ~170M US users (one estimate) | [Modern Retail](https://www.modernretail.co/operations/tiktok-halts-plan-to-end-independent-shipping-for-u-s-sellers-after-backlash/) |

**Implication [heuristic]:** plan TikTok as a core channel but diversify across Meta; watch for re-authentication or migration notices on API integrations as systems re-home.

---

## 2. Ads Manager: setup, Smart+, Spark Ads, GMV Max

| Topic | Rule | Source |
|---|---|---|
| Shopify integration | Official app: Pixel + Events API; set "Enhanced" or "**Maximum**"; syncs catalog, builds creative, manages ads in Shopify | [TikTok blog](https://ads.tiktok.com/business/en-US/blog/shopify-ecommerce-integration-pixel-events-api) |
| Budgets | Campaign daily **>$50**; ad group daily **>$20**; lifetime min = days × daily min; budget type fixed once live | [TikTok Help: budgets](https://ads.tiktok.com/resources/help/article/budget); [best practices](https://ads.tiktok.com/help/article/budget-best-practices) |
| Learning | Exit after ~50 conversions following a significant edit; budget ~50× target CPA | [TikTok fundamentals](https://www.tiktok.com/business/blog/tiktok-fundamentals-unlock-full-potential-tiktok-advertising) |
| Spark Ads | Creator generates auth code (7/30/60/365 days); enter under Tools → Creative library → Spark ads posts; batch up to 20 codes; works in Smart+ and manual/search | [Spark for Smart+](https://ads.tiktok.com/help/article/how-to-create-spark-ads-for-smart-campaigns-on-tiktok-ads-manager); [Spark manual](https://ads.tiktok.com/help/article/spark-ads-creation-guide?lang=en) |
| GMV Max | **Default and only** campaign type for TikTok Shop ads from July 2025 (legacy LIVE/Product/Video Shopping Ads can't be created with Sales + Shop destination; Showcase video ads remain). Mandate date conflicts: July 15 vs Sep 1, 2025 **[conflict]**. Credits all Shop purchases during a campaign, even unexposed buyers. Required for holiday promotions | [TikTok Help](https://ads.tiktok.com/resources/help/article/gmv-max-migration-tiktok-shop-ads); [IMH](https://influencermarketinghub.com/tiktok-shop-gmv-max-advertisers); [eMarketer](https://www.emarketer.com/content/tiktok-tightens-grip-on-sellers-ahead-of-holiday-promotions) |
| GMV Max May 2026 | Pro ROI features, Creative Hub, LIVE tools, Spillover reporting, Affiliate Creative for Ads | [TikTok blog](https://ads.tiktok.com/business/en-US/blog/gmv-max-automate-shop-roi?tt4b_lang_redirect=1); [MediaPost](https://www.mediapost.com/publications/article/404557/tiktok-expands-smart-catalog-ads-and-more.html?edition=137913) |
| Smart+ | Automated campaigns incl. ecommerce and in-stream sales variants | [Social Media Today](https://www.socialmediatoday.com/news/tiktok-smart-plus-ecommerce-in-stream-sales-services/743513/) |

**Q4 2026 product preview (Oct 30, 2026; no rollout dates)** ([TikTok](https://ads.tiktok.com/business/en-US/blog/tiktok-product-preview-4q26)): **GMV Max Pro** (optimizes ads together with coupons, affiliate costs and commissions); **Growth Autopilot** (cold-start launches with a 7-day ROI target balancing ad spend and coupon subsidy); **Smart+ Creative Selection** (recommends creator, AI-generated and past assets; auto-add or approve); **promotional formats for Web Traffic** (up to 35 offers on the CTA, pulled from Shopify/URLs/catalog); **CTA Enhancement** (AI CTAs); Search Ads Impression Share and Keyword Packs; GMV Max not in Canada.

Running Shop alongside Shopify means two ad systems: GMV Max for Shop GMV, Smart+/manual web campaigns for Shopify.

---

## 3. Benchmarks: cheap reach, weaker site conversion

| Metric | Value | Source |
|---|---|---|
| CPM | Triple Whale $4.08 (Nov 2025–Oct 2026, from $5.04); Lebesgue $4.80; Improvado $4.16; Digital Applied retail in-feed $5.40 | [Triple Whale](https://www.triplewhale.com/blog/tiktok-benchmarks) (search summary; page 403); [Lebesgue](https://lebesgue.io/questions/categories/tiktok-ads); [Improvado](https://improvado.io/benchmarks/segments/ecommerce); [Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry) |
| vs Meta | TikTok CPM ~4× cheaper (Triple Whale) | [Triple Whale](https://www.triplewhale.com/blog/tiktok-ads-vs-facebook-ads) |
| CPC | Median ~$0.62 (one panel), ~$0.26 (2,500+ advertisers); Meta $1.11–1.72 | [Top Growth Marketing](https://topgrowthmarketing.com/dtc-ecommerce-benchmarks/tiktok-ads-benchmarks/) |
| Outbound CTR | Median ~0.84%, top 10% ≥1.80% | [Adminting](https://www.adminting.com/blogs/high-converting-ugc-hook-formulas-script-frameworks) |
| Hook rate | 30–40% competitive, 40%+ elite; <25% → rewrite first 3 s | same |

**Planning priors [heuristic]:** CPM $4–6, CPC $0.30–1.00, break-even CPA from product margin ([07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules)). No reliable 2026 US e-commerce TikTok CVR/CPA/ROAS figures were found — pull live from the account. Much TikTok-driven revenue isn't captured by the pixel; judge on blended MER or holdout tests ([TrendTrack](https://www.trendtrack.io/blog-post/what-is-the-average-roas-for-tiktok-ads)).

---

## 4. TikTok Shop US: rules, SLAs, fees, Shopify sync

### Dropshipping rules

- **Prohibited:** "Do not purchase products from another online retailer and have the order shipped directly to a TikTok Shop customer." Third-party fulfillment allowed if you own the inventory; US sellers reportedly can't use international third-party suppliers ([Dropified](https://www.dropified.com/tiktok-shop-dropshipping/), citing a Sep 28, 2026 update — verify).
- **Approved integrated dropship services** listed in TikTok's US shipping docs: **CJ, Supliful, Trendsi** ([CJdropshipping](https://cjdropshipping.com/blogs/dropshipping-knowledge/tiktok-shop-dropshipping)).
- Guides conflict on whether dropshipping is "allowed"; consensus is goods must be in the US with a US return warehouse address on every label ([Doba](https://www.doba.com/blog/dropshipping-platforms/tiktok-shop-dropshipping/tiktok-shop-dropshipping-rules-setup--fulfillment-39077); [AMZ Prep](https://amzprep.com/tiktok-shop-fulfillment-requirements-guide/); [ShipStation](https://www.shipstation.com/blog/tiktok-shop-shipping-rules/)) **[conflict]**.
- A **Shop Probation Program** can cap new sellers' listings and daily orders ([CJ guide](https://www.cjdropshipping.com/blogs/dropshipping-knowledge/TikTok-Shop-Dropshipping-Beginner-Guide)).
- US cross-border POP sellers: **$1,500 security deposit per store** from Dec 15, 2025 ([Shoplazza](https://www.shoplazza.com/blog/tiktok-shop-policy-update)).
- Amazon MCF can fulfill TikTok Shop orders, but don't use an Amazon warehouse as return address ([Amazon](https://supplychain.amazon.com/learn/amazon-mcf-for-tiktok-shop)).

### SLA and account-health thresholds (Dec 2026)

| Metric | Threshold | Source |
|---|---|---|
| Dispatch (carrier scan) | Within **2 business days** | [cruva.com](https://cruva.com/blog/tiktok-shop-holiday-shipping-deadlines); [Dropified](https://www.dropified.com/tiktok-shop-dropshipping/) |
| Delivery | Within **6 business days** of Awaiting Shipment | same; [TikTok Seller University](https://seller-it.tiktok.com/university/essay?knowledge_id=3995852763301633) (non-US page) |
| No tracking | Auto-cancel after 5 business days | [Dropified](https://www.dropified.com/tiktok-shop-dropshipping/) |
| Late dispatch rate | ≤4% target; **>10%** → Account Health deductions, volume limits, longer settlement (FBT orders excluded) | [cruva.com](https://cruva.com/blog/tiktok-shop-holiday-shipping-deadlines) |
| On-time delivery | ≥80% weekly | same |
| Valid tracking | ≥95% (Seller Shipping) | same |
| Seller-fault cancellation | ≤2.5% | same |

**Shipping mandate history:** Jan 2026 plan to end seller-arranged shipping by end of March → **paused Feb 2026** ("Seller Shipping remains unchanged") after backlash; some brands report FBT delays and inventory errors; USPS labels must be bought through TikTok Shipping since Jan 1, 2026 ([Modern Retail, Jan 28](https://www.modernretail.co/operations/exclusive-some-tiktok-shop-sellers-are-pulling-back-as-the-platform-moves-to-end-independent-shipping-in-the-u-s/); [Modern Retail, Feb 18](https://www.modernretail.co/operations/tiktok-halts-plan-to-end-independent-shipping-for-u-s-sellers-after-backlash/); [Easyship](https://www.easyship.com/blog/tiktok-shop-reverses-us-shipping-mandate)).

### Fees

| Fee | Value | Source |
|---|---|---|
| Referral (official table, revised May 2026) | **6%** most categories; 5% some jewelry/pre-owned | [Dropified](https://www.dropified.com/blog/tiktok-shop-fees/); [ttcalculator](https://ttcalculator.net/learn/tiktok-shop-commission-rates/) |
| Referral (seller resources) | **8%** most non-food from Aug 4, 2026 **[conflict — unresolved; model 8%]** | [beBOLD](https://www.bebolddigital.com/news/tiktok-shop-8-percent-referral-fee); [FastMoss](https://www.fastmoss.com/blog/tiktok-shop-seller-costs-in-the-us-2026-fees-creator-commissions-fulfillment-returns-real-profit/) |
| New-seller promo | 3% for 30 days after first sale within 60 days of onboarding | [Dropified](https://www.dropified.com/blog/tiktok-shop-fees/) |
| Affiliate commission | Seller-set, typically 10–20% | same |
| Sales tax | TikTok Shop collects/remits as marketplace facilitator | [07 §2](07-legal-tax-and-unit-economics.md) |

### Shopify ↔ TikTok Shop sync apps

DPL (from $14.99/mo), CedCommerce (from $9/mo), QuickSync (from $19/mo), OmuSync (free tier), AfterShip for TikTok Shop; the official TikTok app also syncs catalog ([DPL](https://apps.shopify.com/tiktok-shop-integration-dpl); [CedCommerce](https://apps.shopify.com/cedcommerce-tiktok-shop); [QuickSync](https://apps.shopify.com/quicksync-for-tiktok); [OmuSync](https://apps.shopify.com/omusync-for-tiktok-shop); [AfterShip](https://apps.shopify.com/automizely-shopping/reviews?ratings%5B%5D=5)). AutoDS links TikTok Shop via OAuth ([AutoDS](https://help.autods.com/en/articles/12699963-tiktok-shop-how-to-add-set-up-and-operate-your-store)).

### Channel decision rule [heuristic]

| SKU situation | Channel |
|---|---|
| Ships from overseas (China DDP 7–12 days) | Shopify store + TikTok web-conversion ads; disclose delivery time |
| Stocked in a US warehouse meeting 2-day dispatch | Also list on TikTok Shop; GMV Max; recruit affiliates |
| Can't meet ≥95% valid tracking / ≤4% late dispatch | Not on TikTok Shop |

---

## 5. Organic posting and the Commercial Music Library

Business accounts **cannot use the general music library** for commercial content and must use the **CML** (~1M+ pre-cleared tracks) ([TikTok CML](https://ads.tiktok.com/resources/help/article/commercial-music-library)). Vendor guides add: the restriction covers unpaid organic product posts; a personal account with a paid-partnership tag becomes subject to commercial rules; TikTok licenses don't cover cross-posting elsewhere ([Soundstripe](https://www.soundstripe.com/blogs/tiktok-music-library-explained); [Soundstripe](https://www.soundstripe.com/blogs/tiktok-copyright)). Creator-used trending sounds in Spark-authorized posts are a gray area — use CML sounds or AI TTS voiceover **[heuristic]**. No reliable 2026 data on posting frequency (1–3/day is an unsourced practitioner norm), multi-account rules or link-in-bio thresholds.

---

## 6. Ad policies and AI labeling

| Policy | Rule | Source |
|---|---|---|
| North America handbook | Regional reference | [TikTok](https://ads.tiktok.com/help/article/ad-policy-handbook-north-america?lang=en) |
| Weight management | No weight change without diet/exercise claims, no exaggerated/easy/guaranteed results; weight-loss supplements and meal replacements restricted | [TikTok](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-weight-management) |
| Misleading/false content | Banned | [TikTok](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-misleading-and-false-content) |
| Dangerous products | Banned | [TikTok](https://ads.tiktok.com/help/article/tiktok-ads-policy-dangerous-products-or-services) |
| Shop vs ads | Legal to sell ≠ ad-eligible; Shop Prohibited Products list bans categories common in dropshipping | [tlinky](https://tlinky.com/tiktok-ads-for-dropshipping/) |
| AIGC (ads) | Toggle "This ad contains AI-generated content"; TikTok auto-labels detected AIGC incl. C2PA (labels can't be removed); testing invisible watermarks (Nov 2025) | [TikTok Support](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content); [TikTok Newsroom](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-generated-content?lang=en-GB); [Hootsuite](https://blog.hootsuite.com/ai-disclosure-policy-for-tiktok/) |
| Branded content | Paid-partnership toggle; Branded Content Policy and country rules | [TikTok BC policy](https://www.tiktok.com/legal/bc-policy) |

Enforcement is imperfect (Media Matters found "fat burning" products on Shop despite the policy — [Media Matters](https://www.mediamatters.org/tiktok/tiktoks-new-shopping-feature-selling-users-everything-weight-loss-pills-diy-lipo-injections?page=0)), but don't rely on that. Full AI/FTC disclosure checklist: [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules). Affiliate creators need FTC endorsement disclosure ([07 §4](07-legal-tax-and-unit-economics.md)).

---

## 7. Automation surfaces

| Surface | Use | Key facts | Source |
|---|---|---|---|
| **TikTok for Business MCP Server** | Campaigns, reporting, audiences, creative ops | Launched TikTok World May 2026 (help updated Dec 2026); no developer credential or API-key management. Endpoints: **full** `https://business-api.tiktok.com/open_mcp/tt-ads-mcp-flat` (~400 tools; "recommended for Claude") and **progressive** `.../tt-ads-mcp-layer` (~40 core tools, rest on demand). Companion "Agentic Hub" for AI Skills; separate TikTok Social MCP | [TikTok Help](https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server) |
| Marketing API (API for Business) | Campaign/ad group/ad CRUD, uploads, reporting, audiences | At business-api.tiktok.com, separate from TikTok for Developers; needs developer account + approved app | [TikTok for Developers FAQ](https://developers.tiktok.com/doc/getting-started-faq); [Treasure Data](https://docs.treasuredata.com/int/guides-for-creating-tiktok-marketing-api-developer-account-and-application) |
| App review | Days to two weeks; URL verification; sandbox until approved; separate US launch approval | [App review](https://developers.tiktok.com/doc/app-review-guidelines); [US launch](https://developers.tiktok.com/doc/us-launch-approval-process) |
| **TikTok Shop Partner API** | Products, orders | OAuth with **separate US domain** `partner.us.tiktokshop.com/open/authorize`; App Key/Secret exchange; webhooks signed **HMAC-SHA256** in `Authorization` header — verify before parsing; affiliate/creator APIs need partner-manager allow-listing | [Partner auth](https://partner.tiktokshop.com/docv2/page/678e3a3292b0f40314a92d75); [Deltologic](https://www.deltologic.com/blog/tiktok-shop-api-integration-guide); [Affiliate guide](https://partner.tiktokshop.com/docv2/page/affiliate-integration) |
| Events API | Server-side conversions | Via Shopify app at Maximum | [TikTok blog](https://ads.tiktok.com/business/en-US/blog/shopify-ecommerce-integration-pixel-events-api) |
| Commercial Content API | Competitor ad research | Ad transparency library | [TikTok](https://developers.tiktok.com/products/commercial-content-api) |
| Symphony | AI creative | Auto-labeled, watermarked downloads; API exposure unconfirmed | [Symphony](https://ads.tiktok.com/business/en/blog/tiktok-symphony-ai-creative-suite) |

**Design notes [heuristic]:** the ~400-tool flat endpoint consumes large context — use the progressive endpoint or deferred tool loading for a scoped ad agent; TikTok MCP's own budget/approval controls are undocumented, so enforce spend gates in the Agent SDK ([08 §4](08-ai-agent-architecture.md)); keep a human fallback via the Ads Manager UI during API approval; one anecdotal TikTok ad-account ban took a month to recover ([The Remarkable Agency](https://theremarkableagency.com/blog/meta-ads-mcp/)).

---

## Open questions / gaps to verify

- Official Smart+ help pages (budget minimums, targeting control, Smart+ vs manual best practice); bidding options for 2026.
- Ad account setup steps (Business Center, payment, verification).
- Seller Center (seller-us.tiktok.com) dropshipping language, eligibility, FBT fees, prohibited-products list.
- **6% vs 8% referral fee**; GMV Max mandate date; rollout dates for Q4 2026 features.
- Affiliate program mechanics; FTC creator disclosure specifics; before/after imagery rule.
- Whether the Marketing API/MCP can set the AIGC toggle; Symphony API availability.
- TikTok MCP approval/budget controls; Shop Partner API scopes and US partner approval.
- Reliable 2026 US e-commerce TikTok CTR/CVR/CPA/ROAS.

## Sources

- TikTok Newsroom JV announcement — https://newsroom.tiktok.com/announcement-from-the-new-tiktok-usds-joint-venture-llc?lang=en
- Fortune; Variety; The Register; PBS; Retail TouchPoints; Modern Retail (JV and shipping)
- TikTok Ads Help: budgets, GMV Max migration, Spark Ads, CML, MCP server, policies (linked inline)
- TikTok Q4 2026 product preview — https://ads.tiktok.com/business/en-US/blog/tiktok-product-preview-4q26
- TikTok Shopify integration blog — https://ads.tiktok.com/business/en-US/blog/shopify-ecommerce-integration-pixel-events-api
- Triple Whale TikTok benchmarks — https://www.triplewhale.com/blog/tiktok-benchmarks
- Top Growth Marketing; Lebesgue; Improvado; Digital Applied; Adminting; TrendTrack (benchmarks)
- Dropified TikTok Shop dropshipping and fees — https://www.dropified.com/tiktok-shop-dropshipping/ ; https://www.dropified.com/blog/tiktok-shop-fees/
- cruva.com — https://cruva.com/blog/tiktok-shop-holiday-shipping-deadlines
- beBOLD; FastMoss; ttcalculator; Shoplazza; CJdropshipping; Doba; AMZ Prep; ShipStation; Easyship
- TikTok Shop Partner Center docs — https://partner.tiktokshop.com/docv2/page/678e3a3292b0f40314a92d75
- Deltologic — https://www.deltologic.com/blog/tiktok-shop-api-integration-guide
- Soundstripe; Hootsuite; Media Matters; tlinky
