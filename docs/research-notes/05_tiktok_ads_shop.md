# TikTok Ads & TikTok Shop for US Dropshipping (as of Dec 2026)

> Research date: 2026-12-19. About 20 search/fetch calls. Several primary pages (Triple Whale, the TikTok API for Business portal) blocked fetching or rendered empty, so some figures come from search-result summaries of those pages. Wherever a claim rests on a vendor blog rather than TikTok's own documentation, the notes say so. **Before acting, an agent should re-verify any policy number in TikTok Seller Center or Ads Help Center.**

## 1. US regulatory status of TikTok (divest-or-ban law → US joint venture)

### Takeaway
The ban threat is resolved. A majority-American "TikTok USDS Joint Venture LLC" was formed and announced on **Jan 23, 2026**: Oracle, Silver Lake and MGX each hold 15%, and ByteDance keeps 19.9%. Adam Presser is CEO. For advertisers this removes the existential risk from 2024–25. The first week did bring outages and complaints, and ByteDance still licenses the algorithm, so some political and operational risk remains.

### Cited Findings
- Planned structure: 50% to new investors (Oracle, Silver Lake and MGX at 15% each), 30.1% to affiliates of existing ByteDance investors, and 19.9% kept by ByteDance. The deal was signed in Dec 2025 with a target close of Jan 22, 2026. — [Fortune, Dec 19 2025](https://fortune.com/2025/12/19/tiktok-agrees-u-s-joint-venture-deal-with-oracle-silver-lake-and-mgx/); [Variety](https://au.variety.com/2025/digital/global/tiktok-us-joint-venture-deal-close-date-oracle-silver-lake-31293/)
- TikTok's newsroom announced the JV on Jan 23, 2026. Adam Presser (formerly head of operations and trust & safety) became CEO and Will Farrell became CSO. The board has seven members and is majority American; Shou Chew is a director. — [TikTok Newsroom](https://newsroom.tiktok.com/announcement-from-the-new-tiktok-usds-joint-venture-llc?lang=en); [Variety: deal closes](https://au.variety.com/2026/digital/news/tiktok-us-joint-venture-deal-closes-adam-presser-ceo-32240/); [Silver Lake](https://www.silverlake.com/tiktok-usds-joint-venture-llc-established-in-compliance-with-u-s-regulatory-requirements/)
- The JV is responsible for US user data, algorithm security and content moderation, with US data held in Oracle's US cloud. Its safeguards also cover CapCut and Lemon8. — [The Register](https://www.theregister.com/2026/01/23/jv_announces_tiktok_us_acquisition/); [Hypebeast](https://hypebeast.com/2026/1/tiktok-usds-joint-venture-puts-u-s-user-data-in-oracle-cloud)
- The algorithm is licensed to the JV from ByteDance, and Oracle manages and retrains it for US users. — [PBS NewsHour](https://www.pbs.org/newshour/nation/tiktoks-algorithm-to-be-licensed-to-u-s-joint-venture-led-by-tech-giant-oracle-and-investment-firm-silver-lake); [NPR, Sep 2025](https://www.npr.org/2025/09/22/nx-s1-5550152/tiktok-deal-joint-venture)
- In its first week, the US spinoff had outages and faced claims of censorship. — [Retail TouchPoints](https://www.retailtouchpoints.com/topics/market-news/tiktok-u-s-spinoff-becomes-a-reality-adam-presser-named-ceo)
- eMarketer's analysis is titled "TikTok officially secures a US future." — [eMarketer](https://www.emarketer.com/content/tiktok-officially-secures-us-future--what-happens-next)
- One source estimates about 170M US users. — [Modern Retail](https://www.modernretail.co/operations/tiktok-halts-plan-to-end-independent-shipping-for-u-s-sellers-after-backlash/)

### Inferences
- In 2026 the platform risk is operational (policy churn, outages, migrations of ad and commerce systems), not a ban. A US advertiser can plan on TikTok as a core channel but should still diversify across Meta and Google.
- Data now lives in Oracle's US cloud, so Ads Manager, pixel and API endpoints may be re-homed. Watch for re-authentication or migration notices on API integrations.

### Gaps
- Background (2024 PAFACA law, Jan 19 2025 brief shutdown, and the executive-order extensions through 2025) is not re-sourced here; it is general knowledge. I found no 2026 reporting on specific ad-platform disruptions after closing beyond the first-week outages.

## 2. TikTok Ads Manager: setup, tracking, campaign types, Smart+/GMV Max, Spark Ads, budgets, learning phase

### Takeaway
For a Shopify dropshipper, the core stack is the official TikTok app for Shopify set to **"Maximum" data sharing** (Pixel, Events API, Advanced Matching and Shopify APIs). Campaigns are Sales/Web conversions, increasingly run through **Smart+** automation. Spark Ads should use creator content. TikTok Shop ads must run as **GMV Max**. Minimum daily budgets are more than $50 per campaign and more than $20 per ad group. The learning phase needs about 50 conversions in 7 days.

### Cited Findings
- **Shopify integration:** the official TikTok app in Shopify supports Pixel plus Events API. Merchants should set data sharing to "Enhanced" or "Maximum"; Maximum uses TikTok Pixel, Events API, Advanced Matching and Shopify APIs. The app also syncs the product catalog, builds creative, and manages ads and performance from inside Shopify. — [TikTok for Business blog](https://ads.tiktok.com/business/en-US/blog/shopify-ecommerce-integration-pixel-events-api)
- **Budgets:** the daily campaign budget must exceed $50 and the daily ad group budget must exceed $20. The minimum lifetime ad group budget is days × the daily minimum. Budget type can't be changed once the campaign or ad group is live. — [TikTok Ads Help: budgets](https://ads.tiktok.com/resources/help/article/budget); [Budget best practices](https://ads.tiktok.com/help/article/budget-best-practices)
- **Learning phase:** ad groups usually exit after about 50 conversions following any significant edit. Budget enough to reach 50 conversions in 7 days; ideally the budget is about 50× target CPA. — [TikTok Business blog: fundamentals](https://www.tiktok.com/business/blog/tiktok-fundamentals-unlock-full-potential-tiktok-advertising)
- **Spark Ads:** the creator generates an authorization code in the TikTok app and picks a duration of 7, 30, 60 or 365 days. The advertiser enters it under Tools → Creative library → Spark ads posts. Up to 20 video codes can be batch-authorized at once. Spark Ads work in both Smart+ and manual/search campaigns. — [Help: Spark Ads for Smart+](https://ads.tiktok.com/help/article/how-to-create-spark-ads-for-smart-campaigns-on-tiktok-ads-manager); [Help: Spark Ads for Manual & Search](https://ads.tiktok.com/help/article/spark-ads-creation-guide?lang=en)
- **GMV Max (TikTok Shop):** TikTok's help center says GMV Max is the default and only supported campaign type for TikTok Shop Ads from July 2025. Legacy LIVE Shopping, Product Shopping and Video Shopping Ads can no longer be created with the Sales objective and TikTok Shop as the destination. Video Shopping Ads with Showcase as destination remain. — [Help: GMV Max migration](https://ads.tiktok.com/resources/help/article/gmv-max-migration-tiktok-shop-ads)
  - Conflicting dates for the mandate: Business Insider via IMH reported Sep 1, and SaleSmartly reported July 15, 2025. IMH also reports that GMV Max takes credit for all Shop purchases during a campaign, even from customers who never saw an ad. — [Influencer Marketing Hub](https://influencermarketinghub.com/tiktok-shop-gmv-max-advertisers); [SaleSmartly](https://www.salesmartly.com/en/blog/docs/tiktok-gmv-max-ads)
  - TikTok reportedly required sellers to use GMV Max to take part in Black Friday and holiday promotions. — [eMarketer](https://www.emarketer.com/content/tiktok-tightens-grip-on-sellers-ahead-of-holiday-promotions)
  - May 2026 GMV Max updates: Pro ROI features, Creative Hub, LIVE tools and "GMV Max Spillover" reporting. Affiliate Creative for Ads lets merchants use affiliate content inside GMV Max. — [TikTok: GMV Max growth engine](https://ads.tiktok.com/business/en-US/blog/gmv-max-automate-shop-roi?tt4b_lang_redirect=1); [MediaPost](https://www.mediapost.com/publications/article/404557/tiktok-expands-smart-catalog-ads-and-more.html?edition=137913)
- **Q4 2026 product preview (Oct 30, 2026):** no rollout dates were given for any of these.
  - **GMV Max Pro** optimizes ad spend together with coupons, affiliate costs and platform commissions.
  - **Growth Autopilot** handles cold-start launches of new products: you set a 7-day ROI target and it balances ad spend against coupon subsidy.
  - **Smart+ Creative Selection** replaces Auto-selection. It recommends creator content, AI-generated assets and past brand creatives, which you can auto-add or approve.
  - **Promotional formats for Web Traffic** show up to 35 offers (percent-off, cash-off, free shipping) on the CTA button, pulled from Shopify, URLs or the Catalog.
  - **CTA Enhancement** generates AI CTAs.
  - **Search Ads** gets Impression Share metrics and Keyword Packs.
  - GMV Max is not available in Canada.
  - Source: [TikTok Q4 2026 Product Preview](https://ads.tiktok.com/business/en-US/blog/tiktok-product-preview-4q26)
- Smart+ also has ecommerce and in-stream sales variants and automated targeting options for the holidays. — [Social Media Today](https://www.socialmediatoday.com/news/tiktok-smart-plus-ecommerce-in-stream-sales-services/743513/); [Social Media Today](https://www.socialmediatoday.com/news/tiktok-rolls-out-automated-ad-targeting-options-for-the-holidays/729142/)

### Inferences
- **Recommended testing structure for a Shopify dropshipper (inferred from the minimums and learning-phase rules above):**
  - Use one Sales campaign optimized for Complete Payment/Purchase via Pixel + Events API.
  - Either run Smart+ with 3–10 creatives or a manual setup with 1–3 ad groups at $20–$50/day each, using broad targeting.
  - Give each test at least about 7 days or about 50 conversions before judging. Avoid large edits, since they reset learning.
  - Because budget should be about 50× CPA, a $25 CPA product needs about $1,250/week per ad group to exit learning. Below that, judge on CPC, CTR and add-to-cart rates instead.
- Running TikTok Shop alongside Shopify means two ad systems: GMV Max for Shop GMV, and Smart+ or manual web campaigns for Shopify.

### Gaps
- I could not fetch the official Smart+ help pages to confirm Smart+ budget minimums, how far targeting can be controlled, or Smart+ vs manual best practice in 2026.
- Ad account setup steps (Business Center, payment, verification) were not sourced.
- Bidding options (Cost Cap, Lowest Cost, Minimum ROAS / Value-based optimization) were not re-verified for 2026.

## 3. Benchmarks for US e-commerce on TikTok vs Meta

### Takeaway
2026 vendor benchmarks put TikTok e-commerce CPMs at about **$4–$5.40** and median CPC at about **$0.26–$0.62**. Triple Whale claims TikTok CPMs are about 4× cheaper than Meta. ROAS/CPA figures are weak and vary by panel. Treat all of these as rough priors.

### Cited Findings
- Triple Whale's 2026 benchmark (Nov 2025–Oct 2026) gives an overall TikTok CPM of $4.08, down from $5.04 the prior year. It claims TikTok CPMs run about 4× cheaper than Meta. These figures come from a search-result summary; the page itself returned 403. — [Triple Whale: TikTok benchmarks](https://www.triplewhale.com/blog/tiktok-benchmarks); [Triple Whale: TikTok vs Facebook](https://www.triplewhale.com/blog/tiktok-ads-vs-facebook-ads)
- Other CPM figures: Lebesgue averages $4.80, Improvado says a typical CPM is $4.16, and Digital Applied puts retail/eCommerce in-feed CPM at $5.40. — [Lebesgue](https://lebesgue.io/questions/categories/tiktok-ads); [Improvado](https://improvado.io/benchmarks/segments/ecommerce); [Digital Applied](https://www.digitalapplied.com/blog/tiktok-ads-benchmarks-2026-cpc-cpm-cvr-industry)
- Top Growth Marketing reports a median CPC of about $0.62 in one panel and $0.26 in a second panel of 2,500+ advertisers. It puts Meta CPC at $1.11–$1.72. — [Top Growth Marketing](https://topgrowthmarketing.com/dtc-ecommerce-benchmarks/tiktok-ads-benchmarks/)
- More CPM comparisons: [TrendTrack: TikTok vs Meta CPM 2026](https://www.trendtrack.io/blog-post/tiktok-vs-meta-cpm); [Metricool](https://metricool.com/tiktok-ads-cost/)

### Inferences
- TikTok usually wins on cheap reach and clicks but tends to convert lower on the Shopify site than Meta. An agent should compare on blended CPA/MER, not CPM.
- Planning priors for a dropship test: CPM about $4–6, CPC about $0.30–$1.00, and a breakeven CPA set by product margin.

### Gaps
- I found no reliable 2026 TikTok CTR, CVR, CPA or ROAS numbers specific to US e-commerce. The pages that hold them (Triple Whale, Digital Applied) were not fully readable, so the agent should pull live figures from its own account.

## 4. TikTok Shop US: eligibility, dropshipping rules, SLAs, fees, affiliate program, Shopify connection

### Takeaway
TikTok Shop US allows third-party or partner fulfillment from **US-located inventory**. It prohibits classic retail arbitrage: buying from another retailer and shipping straight to the buyer. Integrated suppliers (CJ, Supliful, Trendsi) are listed as approved dropship services.
- **SLA:** orders must be in transit within 2 business days and delivered within 6, with valid tracking.
- **Referral fee:** most categories are officially 6%, but an 8% increase from Aug 2026 is disputed.
- **Shipping:** the plan to force everyone onto TikTok logistics was **paused in Feb 2026**.
- **Shopify:** there are many connectors. Conventional overseas AliExpress dropshipping is a poor fit for TikTok Shop and fits Shopify + TikTok ads better.

### Cited Findings
- The Order Packaging Requirements, as quoted by Dropified, say: "Do not purchase products from another online retailer and have the order shipped directly to a TikTok Shop customer." Third-party fulfillment is allowed if you own the inventory. US-based sellers reportedly cannot use international third-party suppliers (Best Practices for Order Fulfillment). Fulfillment Policy SLAs: in transit (carrier scan) within 2 business days, delivered within 6 business days of "Awaiting Shipment." Orders with no tracking within 5 business days are auto-cancelled. TikTok can take action above a 10% late-dispatch rate. Dropified cites a "Sep 28, 2026" policy update; verify this. — [Dropified: TikTok Shop dropshipping](https://www.dropified.com/tiktok-shop-dropshipping/)
- CJdropshipping says TikTok Shop's US shipping documentation lists CJ, Supliful and Trendsi as integrated dropshipping services. — [CJdropshipping](https://cjdropshipping.com/blogs/dropshipping-knowledge/tiktok-shop-dropshipping)
- Guides conflict on dropshipping. Doba says it isn't banned, but conditions apply. Other guides say TikTok US generally requires goods to be in the US and every label needs a return warehouse address set in Seller Center. — [Doba](https://www.doba.com/blog/dropshipping-platforms/tiktok-shop-dropshipping/tiktok-shop-dropshipping-rules-setup--fulfillment-39077); [AMZ Prep](https://amzprep.com/tiktok-shop-fulfillment-requirements-guide/); [ShipStation](https://www.shipstation.com/blog/tiktok-shop-shipping-rules/)
- A Shop Probation Program can cap the listings and daily orders of new US sellers. — per the search summary of [CJdropshipping guide](https://www.cjdropshipping.com/blogs/dropshipping-knowledge/TikTok-Shop-Dropshipping-Beginner-Guide)
- **Shipping mandate:**
  - In Jan 2026, TikTok announced it would phase out seller-arranged shipping in the US from late Feb, with full transition by the end of March, routing sellers to Fulfilled by TikTok (FBT) or approved integrated tools.
  - After backlash, TikTok emailed sellers in Feb 2026: "At this time, Seller Shipping remains unchanged, and previously shared deadlines are not going into effect."
  - Some brands report FBT delays and inventory errors.
  - Sources: [Modern Retail, Jan 28 2026](https://www.modernretail.co/operations/exclusive-some-tiktok-shop-sellers-are-pulling-back-as-the-platform-moves-to-end-independent-shipping-in-the-u-s/); [Modern Retail, Feb 18 2026](https://www.modernretail.co/operations/tiktok-halts-plan-to-end-independent-shipping-for-u-s-sellers-after-backlash/); [Easyship](https://www.easyship.com/blog/tiktok-shop-reverses-us-shipping-mandate)
- For US cross-border POP sellers, a standardized US$1,500 security deposit per store applies from Dec 15, 2025. — [Shoplazza](https://www.shoplazza.com/blog/tiktok-shop-policy-update)
- **Fees:**
  - The standard US referral fee is 6% for most categories and 5% for some jewelry and pre-owned items, per a TikTok rate table revised May 2026.
  - Some seller resources claim most non-food categories rose to 8% on Aug 4, 2026. This conflicts with the official table.
  - New-seller promo: 3% for 30 days after an eligible first sale within 60 days of onboarding.
  - Affiliate commissions are separate and set by the seller, typically 10–20%.
  - Sources: [Dropified: fees](https://www.dropified.com/blog/tiktok-shop-fees/); [beBOLD: 8% fee](https://www.bebolddigital.com/news/tiktok-shop-8-percent-referral-fee); [FastMoss: US seller costs 2026](https://www.fastmoss.com/blog/tiktok-shop-seller-costs-in-the-us-2026-fees-creator-commissions-fulfillment-returns-real-profit/); [ttcalculator](https://ttcalculator.net/learn/tiktok-shop-commission-rates/)
- **Shopify ↔ TikTok Shop sync:** many third-party Shopify apps handle two-way product, inventory and order sync.
  - DPL: from $14.99/mo.
  - CedCommerce: from $9/mo.
  - QuickSync: from $19/mo; pitched as an alternative to the official app.
  - OmuSync: free tier.
  - AfterShip for TikTok Shop: some reviewers prefer it to the native integration.
  - The official TikTok Shopify app also syncs catalog.
  - Sources: [DPL](https://apps.shopify.com/tiktok-shop-integration-dpl); [CedCommerce](https://apps.shopify.com/cedcommerce-tiktok-shop); [QuickSync](https://apps.shopify.com/quicksync-for-tiktok); [OmuSync](https://apps.shopify.com/omusync-for-tiktok-shop); [AfterShip](https://apps.shopify.com/automizely-shopping/reviews?ratings%5B%5D=5); [TikTok blog](https://ads.tiktok.com/business/en-US/blog/shopify-ecommerce-integration-pixel-events-api)
- Amazon MCF can fulfill TikTok Shop orders. However, guides warn not to use an Amazon warehouse as the return address. — [Amazon MCF for TikTok Shop](https://supplychain.amazon.com/learn/amazon-mcf-for-tiktok-shop); [AMZ Prep](https://amzprep.com/tiktok-shop-fulfillment-requirements-guide/)

### Inferences
- **Recommended model for the agent team:**
  - (a) Shopify store + TikTok web-conversion ads for products shipped from overseas suppliers. Disclose shipping times, and 7–12 day delivery is acceptable for a Shopify store.
  - (b) A TikTok Shop listing only for products stocked in US warehouses: CJ US warehouses, Supliful or Trendsi integrations, or a 3PL/FBT. That way the 2-day dispatch / 6-day delivery SLA can be met.
- Model margins at **8% referral + 10–20% affiliate commission + GMV Max ad spend** to be conservative, given the fee uncertainty.

### Gaps
- I couldn't access official Seller Center pages (seller-us.tiktok.com) to confirm the dropshipping language, US seller eligibility, the FBT fee schedule, or the current prohibited-products list.
- I couldn't resolve the 6% vs 8% referral fee conflict.
- The status of the official "TikTok" Shopify app's TikTok Shop order sync in 2026 was not confirmed.
- No affiliate program mechanics were sourced (open vs targeted collaborations, sample requests, minimum follower counts).

## 5. Organic strategy: frequency, formats, trends/sounds, multiple accounts, link in bio, Commercial Music Library

### Takeaway
Business accounts **must use the Commercial Music Library (CML)**, even for unpaid organic posts. The general library is off-limits for commercial use. I found no reliable 2026 sourcing on posting frequency, multi-account rules or link-in-bio thresholds.

### Cited Findings
- Businesses cannot use the general music library for commercial use and must use the CML, which has about 1M+ pre-cleared tracks. — [TikTok Ads Help: Commercial Music Library](https://ads.tiktok.com/resources/help/article/commercial-music-library); [Soundstripe](https://www.soundstripe.com/blogs/tiktok-music-licensing-rules)
- The CML restriction covers any content that promotes a product, including unpaid organic posts. A personal account that adds a paid-partnership tag becomes subject to commercial music rules. TikTok music licenses do not cover cross-posting to other platforms. These points come from vendor guides. — [Soundstripe: music library](https://www.soundstripe.com/blogs/tiktok-music-library-explained); [Soundstripe: copyright](https://www.soundstripe.com/blogs/tiktok-copyright)
- General 2026 business playbooks: [Buffer](https://buffer.com/library/tiktok-for-business/); [Hootsuite](https://blog.hootsuite.com/tiktok-for-business/)

### Inferences
- Trending, non-commercial sounds that creators use in their own Spark-authorized posts are a gray area. The safer route is CML sounds, or original voiceover made with AI TTS.
- If AI is used to cross-post the same video to Instagram or Facebook, strip TikTok music first.

### Gaps
- I found no authoritative 2026 data on optimal posting frequency (practitioners commonly suggest 1–3 posts per day, but I did not source this).
- TikTok's rules on running multiple accounts per business, and the follower threshold for link in bio on business accounts, were not verified.

## 6. Ad policies: prohibited products, misleading claims, AIGC labeling, Spark codes, creator disclosure

### Takeaway
TikTok enforces strict North America ad policies against weight-loss and "easy results" claims and misleading or false content. Advertisers must toggle **"This ad contains AI-generated content"** for AI-made or heavily AI-edited ads. Symphony output is labeled automatically. A product that is legal to sell may still be ineligible to advertise.

### Cited Findings
- Regional policy reference: [Ad Policy Handbook: North America](https://ads.tiktok.com/help/article/ad-policy-handbook-north-america?lang=en).
- Weight management policy: ads may not claim weight loss or gain without diet or exercise, and may not exaggerate results or suggest weight change is easy or guaranteed. Weight-loss supplements and meal replacements are restricted, and content promoting disordered eating is barred. — [TikTok Ads Policy: Weight Management & Body Image](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-weight-management)
- Ads must not contain inaccurate, misleading or false content. — [TikTok Ads Policy: Misleading and false content](https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-misleading-and-false-content); also see [Dangerous products or services](https://ads.tiktok.com/help/article/tiktok-ads-policy-dangerous-products-or-services)
- Enforcement gap: Media Matters found TikTok Shop listing "fat burning" or "weight loss" products despite the policy. — [Media Matters](https://www.mediamatters.org/tiktok/tiktoks-new-shopping-feature-selling-users-everything-weight-loss-pills-diy-lipo-injections?page=0)
- Being legal to sell does not make a product ad-eligible, and the TikTok Shop Prohibited Products Policy bans categories common in dropshipping. This comes from a vendor blog. — [tlinky](https://tlinky.com/tiktok-ads-for-dropshipping/)
- **AIGC rules:**
  - Creators must label realistic AI-generated content.
  - TikTok auto-labels detected AIGC, including C2PA Content Credentials, and creators cannot remove an auto label.
  - TikTok is testing invisible watermarking and a feed control for how much AIGC users see (Nov 2025).
  - For ads, advertisers turn on the "This ad contains AI-generated content" tag in Ads Manager (per a Hootsuite guide).
  - Sources: [TikTok Support: AI-generated content](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content); [TikTok Transparency](https://www.tiktok.com/transparency/en/supporting-responsible-transparent-ai-generated-content/); [TikTok Newsroom, Nov 24 2025](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-generated-content?lang=en-GB); [Hootsuite](https://blog.hootsuite.com/ai-disclosure-policy-for-tiktok/); [TikTok: creative integrity & generative AI](https://ads.tiktok.com/business/ar/blog/creative-integrity-generative-ai)
- **Creator disclosure:** branded content must follow TikTok's Branded Content Policy and country requirements; use the paid-partnership / content disclosure toggle. — [Branded Content Policy](https://www.tiktok.com/legal/bc-policy); [Country-specific requirements](https://ads.tiktok.com/help/article/branded-content-policy-country-specific-requirements)
- **Spark codes:** durations are 7/30/60/365 days, entered in Creative library (see Section 2). — [TikTok Help](https://ads.tiktok.com/help/article/how-to-create-spark-ads-for-smart-campaigns-on-tiktok-ads-manager)

### Inferences
- The AI creative agent should:
  - always set the AIGC disclosure toggle for AI avatar or AI video ads;
  - avoid before/after, "guaranteed" or medical claims;
  - avoid supplements, weight-loss products, weapons-adjacent items and IP-infringing "dupes".
- Pre-screen products against both the Ads policy and the TikTok Shop Prohibited Products list.

### Gaps
- I did not find TikTok's exact before/after imagery rule or the full prohibited-products list. These need the official handbook page.
- FTC disclosure rules for creators (e.g. #ad) were not researched here.

## 7. Automation: TikTok API for Business (Marketing API), Shop Partner API, Symphony

### Takeaway
Programmatic ad management uses the **TikTok API for Business / Marketing API** at business-api.tiktok.com. This is separate from TikTok for Developers, and it requires a developer account plus an approved app. **Symphony** is TikTok's generative-AI creative suite: script and video generation, stock and custom AI avatars, translation and dubbing. Everything it produces is auto-labeled "AI-generated."

### Cited Findings
- TikTok for Developers products do not offer marketing or ad functionality. Those APIs (the Marketing and Ad Campaign APIs) sit under TikTok for Business. — [TikTok for Developers FAQ](https://developers.tiktok.com/doc/getting-started-faq)
- Marketing API access needs a developer account and an approved application. You register on the Marketing API portal and manage apps under "My Apps." This comes from a third-party guide. — [Treasure Data guide](https://docs.treasuredata.com/int/guides-for-creating-tiktok-marketing-api-developer-account-and-application); portal: [TikTok API for Business](https://business-api.tiktok.com/portal/docs?id=1735712062490625) (it rendered empty when fetched)
- General TikTok developer app review takes from several days to two weeks. Developers must verify URL properties, and apps not yet approved must use a sandbox to demonstrate the integration. US launch has its own approval process. — [App review guidelines](https://developers.tiktok.com/doc/app-review-guidelines); [US launch approval process](https://developers.tiktok.com/doc/us-launch-approval-process)
- **Symphony:** an AI creative suite covering video and image generation, avatars, translation and dubbing.
  - Stock avatars are licensed actors that speak 30+ languages; custom avatars come from Symphony Creative Studio's "Generate Avatar."
  - All Creative Studio output is labeled "AI-generated," and downloads are watermarked.
  - Sources: [Meet TikTok Symphony](https://ads.tiktok.com/business/en/blog/tiktok-symphony-ai-creative-suite); [Symphony Creative Studio](https://ads.tiktok.com/business/en/blog/symphony-creative-studio)
- Smart+ Creative Selection (Q4 2026) pulls in AI-generated assets automatically. — [Q4 2026 preview](https://ads.tiktok.com/business/en-US/blog/tiktok-product-preview-4q26)
- TikTok also has a Commercial Content API (ad transparency library) that could be useful for competitor ad research. — [TikTok for Developers: Commercial Content API](https://developers.tiktok.com/products/commercial-content-api)

### Inferences
- **Agent architecture:**
  - Use the Marketing API for campaign, ad group and ad CRUD, video uploads, reporting and audiences.
  - Use the Events API (or the Shopify app at Maximum) for server-side conversions.
  - Use the TikTok Shop Partner API (partner.tiktokshop.com) for products and orders, if Shop is used.
  - Use the Commercial Content API for competitive ad research.
  - Use Symphony or third-party AI video tools for creative, always with AIGC disclosure.
- Expect a lead time for API app approval and keep a human-in-the-loop fallback through the Ads Manager UI.

### Gaps
- I could not render the Marketing API docs, so I could not confirm the endpoint list. From background knowledge, it covers campaign, ad group, ad and creative management, video and image upload, synchronous and async reporting, custom audiences and Business Center endpoints, at API v1.3. This is not verified for late 2026.
- The TikTok Shop Partner API (Open Platform) requirements, the US partner approval process and its scopes were not researched within the tool budget.
- I could not confirm whether Symphony is exposed through the API, or whether Symphony Creative Studio is free and available to all US advertisers in late 2026.
