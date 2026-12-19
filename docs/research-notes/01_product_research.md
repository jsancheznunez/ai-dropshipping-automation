# Product Research: Finding Profitable Dropshipping Products with Proven US Demand (as of Dec 2026)

> Research date: 2026-12-19. Purpose: playbook for an AI "product research agent". Every key claim carries a URL. Vendor and supplier blogs (CJdropshipping, USAdrop, Delzonic, SearchTheTrend, Sell The Trend, Minea) have a commercial interest, so treat their "trending" lists and competitor comparisons as directional. Older info is marked **[pre-2026]**.

---

## 1. Which signals prove demand, and how should each be read?

### Takeaway
No single signal proves demand. The strongest evidence is **sustained paid promotion** (Meta/TikTok ads that stay live for weeks, with several active creatives per product), together with **rising search interest** (Google Trends) and **marketplace sales rank movement** (Amazon, TikTok Shop GMV). Meta's free Ad Library shows ad longevity but, for commercial ads outside the EU/UK, no spend or reach. An agent has to group ads by product itself, or pay for a tool that does.

### Cited Findings
**Meta Ad Library (Facebook/Instagram)**
- What each signal means: *Active ads* = how many ads a store or product has live now (says nothing about profit). *Days running* = an ad the store keeps paying for (does not say why). *Ad Rank* = which of a page's ads gets pushed most. *Estimated revenue* = a range, not exact orders. *EU spend* = budget size, but only for ads shown in the EU/UK — [SearchTheTrend, Dec 11 2026](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- "Meta only publishes reach for ads shown in the EU and UK." Outside Europe, use days running, countries and Ad Rank instead — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data), citing [Meta Ad Library tools](https://transparency.meta.com/researchtools/ad-library-tools/) and [Facebook Help: searching the Ad Library](https://www.facebook.com/help/259468828226154)
- For regular (non-political) ads, the Ad Library shows no spend and has no product, store, revenue or traffic data (checked 29 Oct 2026). You have to group the ads by product yourself — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- Recommended routine: on a fixed day each month, search a fixed keyword/niche list. Sort by active ads, then by days running. **Ignore products with only 1–2 new ads (likely tests).** Check the store behind each product (real brand vs general store, same product in many ads, price changes, traffic) and which countries get the ads. Save 3–5 products a month, then label each against last month as new / growing / flat / dropped — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- Dropship.io's Meta ad view shows a live/stopped status dot and days running (e.g. "6d Dec 4 → now"). It estimates EU-only ad spend and reach over the last 30 days — [Dropship.io Help](https://help.dropship.io/en/articles/11840829-find-winning-ads-with-meta-ads); [Dropship.io pricing](https://www.dropship.io/pricing)
- Practitioner rule of thumb: "If your competitor's ad has been live for 1000 days, it's profitable. Nobody pays to run a loser that long." (A heuristic from a marketing agency's social post, not data.) — [Haywire Marketing (Facebook)](https://www.facebook.com/HaywireMarketingg/videos/if-your-competitors-ad-has-been-live-for-1000-days-its-profitable-nobody-pays-to/5670003753223801/)
- Practitioners on r/dropshipping question whether the Ad Library shows every ad a business runs — [Reddit r/dropshipping](https://www.reddit.com/r/dropshipping/comments/1xjq2kt/does_meta_ads_library_show_every_ad_a_business/)

**TikTok Creative Center / TikTok Shop**
- Creative Center (reached from TikTok Ads Manager) shows Top Ads by industry and region, trending sounds and trending hashtags — [dropshiptool.io, 2026](https://www.dropshiptool.io/blog/tiktok-ads-for-dropshipping)
- Top Ads pages show CTR, CVR, clicks, conversion and "remain" (retention) metrics. CTR = clicks ÷ impressions — [TikTok Creative Center Top Ads (example page)](https://ads.tiktok.com/business/creativecenter/topads/7694538970823606279/pc/en)
- Third-party TikTok Shop analytics (Kalodata, FastMoss, EchoTik) add GMV, sales, creator and video history. Kalodata advertises 1,000 days of history, 200M products, 250M creators and 400M videos/livestreams. FastMoss Ultimate offers 1,200 days of history — [Delzonic, Kalodata pricing 2026](https://delzonic.com/blogs/kalodata-pricing-2026/)

**Google Trends**
- Shopify's guidance: enter the product name in Google Trends and look at how search interest has changed. Cross-check with Pinterest Trends and trade publications, and recheck over time — [Shopify blog, "What to sell on Shopify" (2027 ed.)](https://www.shopify.com/blog/12-things-to-sell-on-shopify-other-than-products)
- "A sudden spike in search volume often points to an emerging trend, but deeper keyword research helps confirm whether that interest reflects a lasting shift or a short-lived fad." Shopify recommends two methods: rising search volume, plus bestseller and trending pages on Amazon, eBay and Etsy. It separates evergreen products (home décor, skin care, gardening) from seasonal ones (puffer jackets, holiday items) — [Shopify, "20 Trending Products" (Apr 27 2026)](https://www.shopify.com/blog/trending-products)
- **Official Google Trends API (alpha)** was announced July 24 2025. Access goes to a limited number of developers on a rolling basis through an application form — [Google Search Central blog](https://developers.google.com/search/blog/2025/07/trends-api); [API page](https://developers.google.com/search/apis/trends). Some applicants report getting no response weeks later — [Google support thread](https://support.google.com/webmasters/thread/430972036/google-trends-api-alpha-access-application-%E2%80%94-no-response-received?hl=en). In 2026, access is still described as limited and application-based — [ScrapeGraphAI 2026](https://scrapegraphai.com/blog/google-trends-api)

**Amazon / marketplaces**
- Shopify recommends watching marketplace bestseller and trending pages (Amazon, eBay, Etsy) as a primary trend method — [Shopify trending products](https://www.shopify.com/blog/trending-products)

**Shopify store spying / cross-source**
- Store-spy tools add revenue estimates, store visits and weekly price history per product. All of these are estimates or ranges, not exact orders — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- Organic channels (Reddit, X) work for demonstrable products ("I tried this $20 pet hair gadget and it actually works!") — [CJdropshipping Jan 2026](https://cjdropshipping.com/blogs/winning-products/Best-trending-dropshipping-products-January-2026)

### Inferences
- **Signal weighting for an agent** (my synthesis of the above):
  - (a) Meta: ≥3 active creatives for the same product across ≥2 independent advertisers, with at least one ad live ≥30 days.
  - (b) TikTok: rising GMV or units over 7/30 days in Kalodata/FastMoss, with several creators (not one viral video).
  - (c) Google Trends (US): rising or stable 12-month line, not a single spike, and seasonality noted.
  - (d) Amazon: product or close substitute appears in Best Sellers, Movers & Shakers or Hot New Releases.

  Two or more independent signals make a candidate. One signal alone is a watch-list item.
- Because Meta exposes spend only for the EU/UK, EU reach estimates (Dropship.io etc.) can serve as a *proxy for scaling intensity*, even for US-targeted products run by the same advertiser.
- Tracking month-over-month change matters more than any absolute list. Public "top product" lists are seen by everyone at once.

### Gaps
- I found no authoritative quantitative threshold for "days running = profitable" (7/14/30 days are common practitioner rules, but unsourced here).
- Not verified this session: Amazon Movers & Shakers refresh cadence, Pinterest Trends features in 2026, and the TikTok Creative Center "Top Products" tab's exact metrics in late 2026.
- I did not confirm whether Meta's Ad Library API exposes commercial (non-political) US ads programmatically in 2026. Assume no spend data for US commercial ads.

---

## 2. Product research tools in 2026: pricing, coverage, API availability

### Takeaway
The market splits into: (1) **Meta/TikTok ad-spy + store-spy tools** (Minea, Dropship.io, Sell The Trend, PiPiADS, SearchTheTrend, TrendTrack). (2) **TikTok Shop analytics** (Kalodata, FastMoss, EchoTik). (3) **Amazon tools** (Jungle Scout, Helium 10, not researched in depth here). Entry plans cost about $10–$50/month. Full-featured plans run $90–$300/month. Public APIs are rare, but third-party data APIs (e.g., the Firecrawl/Alexandria providers seen in this research) expose TikTok Creative Center top ads, TikTok trending hashtags, Meta Ad Library search, Amazon Best Sellers, Google Trends, 1688 and Alibaba programmatically.

### Cited Findings
| Tool | Coverage | Pricing (USD, as reported 2026) | Source |
|---|---|---|---|
| **Minea** | Meta ads (Starter); TikTok ads, Pinterest ads, Shopify & TikTok stores (Premium+); credit-based | $49 / $99 / $199 per month, or $39 / $79 / $158 billed quarterly | [minea.com/pricing](https://www.minea.com/pricing) |
| Minea (alt. report) | Starter 10k credits; Premium 100k credits; Business 150k credits + top-100 products refreshed every 8h; 200 free credits | Annual: $34 / $69 / $299 per month (conflicts with vendor page; Business price differs) | [dodropshipping.com](https://dodropshipping.com/minea-review/); [winninghunter.com](https://winninghunter.com/insights/minea-review) says up to $399 for 150k credits — **sources conflict** |
| **Dropship.io** | Products, stores, Meta ads; price dynamics; EU ad spend and reach (30d); "Dropship inside your AI assistant" | Basic $39, Standard $59, Premium $99 billed monthly; up to 50% off yearly | [dropship.io/pricing](https://www.dropship.io/pricing); [dropship.io](https://www.dropship.io/) |
| **Sell The Trend** | AI product discovery, store builder (Funnel included) | Essential $49.97 / Pro $99.97 / Pro+ $299.97 per month; yearly $32.97 / ~$66.64 / $199.97 | [sellthetrend.com/pricing](https://www.sellthetrend.com/pricing); [Dropified comparison](https://www.sellthetrend.com/compare/sell-the-trend-vs-pipiads) |
| **PiPiADS** | TikTok (and other) ad spy | ~$49/month Starter (reported by competitor Sell The Trend) | [Sell The Trend vs PipiAds](https://www.sellthetrend.com/compare/sell-the-trend-vs-pipiads) |
| **Kalodata** | TikTok Shop: categories, shops, creators, products, videos & ads, livestreams; 1,000-day history; team out of TikTok's e-commerce division | **Not published** (7-day trial, signup needed). Another source cites ~$38/mo annual for Starter | [Delzonic](https://delzonic.com/blogs/kalodata-pricing-2026/); [Trenz comparison](https://www.trenz.ai/resource/trenz-vs-kalodata-vs-fastmoss-vs-pipiads-comparison) |
| **FastMoss** | TikTok Shop analytics; Basic 150 detail views; history 90 / 180 / 1,200 days | Basic $49 ($47 annual), Pro $89 ($72), Ultimate $139 ($91) | [Delzonic (verified Sep 2026)](https://delzonic.com/blogs/tiktok-shop-product-research-tools-2026/) |
| **EchoTik** | TikTok Shop analytics; Pro 200 searches/day per data type | Free; Basic $13.90 ($9.90 annual, 30d history); Pro $29 ($19.10, 90d); Enterprise $57 ($29.10, unlimited) | [Delzonic](https://delzonic.com/blogs/kalodata-pricing-2026/) |
| **SearchTheTrend** | Meta ads only: products, revenue ranges, visits, weekly price, Radar alerts | Free (limited); Starter $29; Pro $49; Team $69 (4 seats) | [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data) |
| **TrendTrack** | Meta, TikTok and Google ads + store email flows; no free plan | (see vendor) | [trendtrack.io/pricing](https://www.trendtrack.io/pricing) via SearchTheTrend |
| **Gethookd** | Meta only, alerts, ad cloning; trial only; no spend/revenue estimates | (see vendor) | [gethookd.ai](https://www.gethookd.ai/) via SearchTheTrend |
| **AdSpy** | Single plan, unlimited | $149/month | [dodropshipping.com](https://dodropshipping.com/minea-review/) |
| **Google Trends API** | Official, alpha, application-only | Free (limited access) | [Google](https://developers.google.com/search/apis/trends) |

- Delzonic's recommendation (note: Delzonic is itself a competing free tool): start free (EchoTik free + validator). FastMoss Ultimate is "the only one that credibly supports client reporting" — [Delzonic](https://delzonic.com/blogs/tiktok-shop-product-research-tools-2026/)
- Programmatic data providers found during research cover: TikTok Creative Center top-ads search (by keyword, objective, performance percentile); TikTok trending hashtags per country and industry; Meta Ad Library keyword/advertiser search; Amazon US Best Sellers and Hot New Releases by category; Google Trends interest over time, related queries, by region; 1688 and Alibaba supplier search with MOQ and price ladders; HTS tariff lookup; CPSC recall search — (listed by the Firecrawl Alexandria catalog in [firecrawl_search results]; provider names: `anyapi tiktok/top-ads-search`, `anyapi tiktok/trending-hashtags`, `adyntel meta-ads/library/search`, `amazon-com products/bestsellers`, `firecrawl-trends`, `www-1688-com retail/search`, `alibaba retail/search`, `hts-usitc-gov tariff-schedule`, `cpsc-gov product-recalls`). No public URL; these are tool-catalog entries, so verify before use.

### Inferences
- For an automated agent, the cheapest high-coverage stack is: Google Trends (API alpha, or a scraping provider) + Meta Ad Library via a data provider + one TikTok Shop analytics seat (EchoTik Pro/Enterprise for budget, Kalodata/FastMoss for depth) + one Meta store-spy (Dropship.io or SearchTheTrend). That comes to roughly **$70–$200/month**.
- Most vendors (Minea, Kalodata, FastMoss, Sell The Trend) publish **no official public API**. Automation will rely on third-party data APIs, browser automation within each tool's terms of service, or exports.

### Gaps
- Not researched: Jungle Scout and Helium 10 2026 pricing, Ecomhunt, AutoDS's product-research module pricing, Exploding Topics pricing, and PiPiADS's own pricing page.
- No vendor confirmed an official public REST API for Minea, Kalodata, FastMoss, PiPiADS or Sell The Trend.

---

## 3. Criteria for a "winning product"

### Takeaway
Classic criteria still apply: a problem-solving or "wow" product that shows well on video, perceived value ≥3× landed cost, light and non-fragile, not commoditized in local stores, and free of IP, regulatory or ad-policy issues. Since 2025, **landed cost must include duties and fees**, because de minimis duty-free entry is gone. That raises the minimum viable retail price. Margin rules should come from **break-even ROAS**, not a fixed markup alone.

### Cited Findings
- Example economics from a supplier blog: pet hair remover sourced at $3–$5, sold at $15–$25 (~60% margin). Silicone food bags sourced at $1–$3 each, sold at $15–$30 per set. Mini projectors sourced at $30–$60, sold at $70–$150 — [CJdropshipping, Jan 2026](https://cjdropshipping.com/blogs/winning-products/Best-trending-dropshipping-products-January-2026)
- Demonstrability: "Show the gross yet satisfying pile of fur it collected, then how easily it opens" — the before/after demo is the selling mechanism — [CJdropshipping](https://cjdropshipping.com/blogs/winning-products/Best-trending-dropshipping-products-January-2026)
- **Break-even ROAS = 1 ÷ contribution margin**, where margin is what is left after product cost, shipping, payment fees, etc. — [Market Correct 2026](https://mrktcorrect.com/blog/break-even-roas-calculator). Example: a 40% margin breaks even at 2.5× ROAS — [BTB Audits 2026](https://www.btbaudits.com/blog/what-is-a-good-roas-for-ecommerce)
- Dropshipping margins are typically 15–35%, versus 30–60% for owned inventory — [ROIChecker](https://www.roichecker.com/en/guides/cpa/dropshipping)
- Ad hygiene: "Check Meta's ad policies for your product type before you spend" — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- Electronics dropshippers frequently skip FCC (US) and similar certifications. Practitioners discuss this as a non-compliance risk — [Quora discussion](https://www.quora.com/Are-most-electronics-dropshippers-who-sell-worldwide-from-China-omitting-some-of-the-required-certifications-e-g-CE-for-EU-FCC-for-US-RCM-for-AUS-and-just-accepting-non-compliance-fines-if-they-come); lithium-battery products raise regulatory and shipping questions for dropshippers — [Reddit r/dropshipping](https://www.reddit.com/r/dropshipping/comments/1qh9h4x/selling_lithium_battery_containing_products/)
- A November 2026 Section 232 investigation into **batteries and their derivatives** was opened (rates TBD). This is a tariff risk for battery-powered gadgets — [CRS R49481, Dec 18 2026](https://www.everycrsreport.com/reports/R49481.html)

### Inferences (proposed thresholds for the agent; synthesized, not sourced)
- **Price:** retail $25–$80 sweet spot for impulse buys on paid social. Avoid below $20 unless bundled, because post-de-minimis duty, fees and ad CPA leave too little margin.
- **Markup:** retail ≥ 3× fully landed cost (product + shipping + duties/fees). Contribution margin before ads ≥ 50%, which gives break-even ROAS ≤ 2.0.
- **Physical:** ≤ 1 kg (2.2 lb), small and not fragile; no liquids, aerosols, magnets or lithium cells unless the supplier ships from a US warehouse with documentation.
- **Demand proof:** at least 2 independent signals (section 1).
- **Market gap:** not sold at Walmart/Target/Amazon for under half your price. Check Amazon buy-box price for the same item; if Amazon sells it at ≤ your landed cost × 1.5, reject.
- **Video-demonstrability:** a clear 3-second hook (before/after, transformation, ASMR, satisfying demo).
- **Return/defect risk:** avoid sizing-heavy apparel, fragile glass and complex electronics.
- **Legal/IP:** no brand names or logos, no patented designs (check the listing for "patent" or brand-store presence), and not a recall subject (CPSC recall search).
- **Restricted:** exclude ingestibles/supplements, medical-claim devices, children's products (<12 yrs, CPSIA), weapons and vapes. Classify battery/RF electronics as high-risk.

### Gaps
- I found no authoritative 2026 source giving benchmark return rates by dropshipping category.
- Official CPSC (Children's Product Certificate) and Meta Advertising Standards pages were not fetched this session. The agent should consult https://www.cpsc.gov and https://transparency.meta.com/policies/ad-standards/ directly. Specific rules are a gap here.

---

## 4. Trending vs. saturated or risky US categories, 2025–2026

### Takeaway
Shopify's own US merchant data (Apr 2026) lists apparel, skin care, makeup, supplements, auto parts, activewear, bedding and kitchen appliances as top sellers, with fast-growing sub-trends: facial peels, tallow skincare, eye/lash products, pet supplements, dashboard and car accessories, overshirts. Supplier blogs push beauty-tech (LED masks), pet tech, home/kitchen, recovery and fitness gear, and gadgets. Supplements, ingestibles and children's items carry regulatory and ad-policy risk. Battery electronics now carry added tariff risk.

### Cited Findings
**Shopify US merchant data (Apr 27 2026)** — [Shopify, 20 Trending Products](https://www.shopify.com/blog/trending-products)
- Top 20 categories sold by US Shopify merchants: shirts, skin care, makeup, vitamins & supplements, pants, dresses, motor vehicle parts, activewear, coats & jackets, sneakers & boots, arts & crafts, shampoo & soap, underwear, bedding, cycling, hats & accessories, alcoholic beverages, kitchen appliances, meat, perfume & cologne.
- Fastest YoY sales growth as of Sept 2025: sports trading cards, printable fabric, instant coffee, wall tiles, digestive supplements.
- Skin care: facial peel sales +51%; "beef tallow for skin" searches +2,600% (2023→2025).
- Makeup: eye makeup (mascara, lash accessories) is trending.
- Supplements: pet supplements sales +89%; herbal remedies generate the most supplement orders.
- Auto: dashboard accessories sales +140% YoY; >100k monthly searches for "dash cams"; rising interest in MagSafe phone mounts and car diffusers; >70M wheel parts sold by Shopify merchants in 2024.
- Apparel: barrel-fit jeans +500% searches; sweatpants revenue doubled; overshirts sales +166%; dance dresses/costumes +46%; foldover/flare/butt-lifting leggings searches rising.
- Shopify Collective is offered as a built-in sourcing channel for US-brand products, with no inventory.

**Supplier/vendor "trending" lists (directional, commercial bias)**
- CJdropshipping (Jan 2026): mini projectors, smart security cameras, silicone food bags, pet hair remover rollers, pet water fountains, heated throw blankets, electric lunch boxes, HEPA air purifiers, custom name necklaces (POD), heated jackets, smart fitness rings, under-desk treadmills (~30% margin, retail $300–$600), massage guns, pickleball sets, LED face masks (retail $80–$130) — [CJdropshipping](https://cjdropshipping.com/blogs/winning-products/Best-trending-dropshipping-products-January-2026)
- USAdrop (Mar 2026): laser hair-growth comb, pelvic pillow, keratin hair treatment, exfoliating antibacterial shower towel, beard shaper comb — [USAdrop](https://usadrop.com/best-trending-dropshipping-products-in-march/)
- Pet products are cited as having among the strongest economics in 2026 — [Funnelish](https://funnelish.com/blog/dropshipping-products)
- SearchTheTrend publishes a weekly "least crowded niches on Meta ads" ranking and a weekly "viral products" list (products gaining the most active Meta ads in 7 days) — [SearchTheTrend niches](https://www.searchthetrend.com/blog/dropshipping-niches); [viral products](https://www.searchthetrend.com/blog/viral-products)

**Risky categories**
- Battery products face a new Section 232 investigation (Nov 2026). Drones/UAS face 10–25% duties for drones ≤25 kg, and drone components get 10–25% from Feb 9 2027. Pharmaceuticals face 10–100% duties. PPE/medical consumables are under investigation — [CRS R49481](https://www.everycrsreport.com/reports/R49481.html)
- Lithium-battery and electronics compliance (FCC) is a recurring practitioner pain point — [Reddit](https://www.reddit.com/r/dropshipping/comments/1qh9h4x/selling_lithium_battery_containing_products/); [Quora](https://www.quora.com/Are-most-electronics-dropshippers-who-sell-worldwide-from-China-omitting-some-of-the-required-certifications-e-g-CE-for-EU-FCC-for-US-RCM-for-AUS-and-just-accepting-non-compliance-fines-if-they-come)

### Inferences
- **Best-fit niches for an AI-video, paid-social dropshipping model:**
  - Pet care gadgets (grooming, hair removal, fountains, calming)
  - Non-ingestible beauty/personal-care tools (lash/brow tools, scalp massagers, facial tools; avoid medical claims)
  - Car interior accessories (dash organizers, MagSafe mounts, diffusers)
  - Home organization and cleaning gadgets
  - Kitchen gadgets (non-electric, or low-voltage with certs)
  - Fitness recovery and posture items
  - Seasonal home comfort (heated items in Q4)

  These line up with Shopify growth data (pet supplements +89%, dashboard accessories +140%, facial peels +51%) and supplier lists.
- **Avoid or treat as high-risk:** supplements/ingestibles and topical "active" skincare (claims, FDA, ad rejections); kids' toys/products (CPSIA testing/certificates); high-wattage or lithium electronics (FCC/UL, battery shipping, new 232 tariff risk); medical devices (LED masks/hair-growth lasers often make health claims); branded or licensed lookalikes; drones.
- Apparel is the top Shopify category but a poor dropshipping fit (sizing returns, low perceived novelty), except for POD or one-size accessories.

### Gaps
- No independent 2026 data source (e.g., Kalodata public reports, Jungle Scout's Consumer Trends report) was fetched for US TikTok Shop top categories. This should be pulled live by the agent.
- No quantitative saturation metric (e.g., number of advertisers per product) was found beyond SearchTheTrend's weekly niche ranking.

---

## 5. Tariffs and the end of the $800 de minimis exemption

### Takeaway
Since **Aug 29 2025**, every US-bound parcel from every country pays applicable duties and goes through formal or informal entry; the $800 duty-free path is gone. The Supreme Court struck down **IEEPA tariffs on Feb 20 2026** (*Learning Resources v. Trump*). The **de minimis suspension remains in force**: it was re-issued by executive order (91 FR 17839, Apr 9 2026), and Congress's One Big Beautiful Bill Act **repeals de minimis by statute effective July 1 2027**. Current duties on China-origin goods come from Section 301 (legacy China lists plus new 2026 actions) and Section 232. Proposed new Section 301 rates of 15–35% on 14 economies, including China, Vietnam and others, are pending, with hearings in January 2027. Product selection must now model **duty-inclusive landed cost** and favor US/local-warehouse stock.

### Cited Findings
- The de minimis suspension applied first to China/Hong Kong (order effective May 2 2025). Carriers must report shipments and remit duties. More than 90% of packages entering the US came via de minimis, ~60% of those from China — [FulfillmentIQ, citing Reuters](https://fulfillmentiq.com/the-end-of-de-minimis-a-guide-for-supply-chains/)
- From Aug 29 2025 the suspension applied globally, to commercial and postal shipments alike; some postal carriers paused US deliveries — [Bleckmann, Oct 2025](https://www.bleckmann.com/resources/shipping-goods-to-the-us-heres-how-the-end-of-the-de-minimis-exemption-is-impacting-european-fashion-brands); US-bound shipments reportedly fell 81% — [SDCExec](https://www.sdcexec.com/safety-security/regulations/article/22952321/e2open-llc-the-end-of-the-de-minimis-exemption-how-one-policy-change-means-global-consequences)
- "Every shipment now faces potential duties, handling fees, and documentation expenses. Brands that haven't modeled for duty-inclusive pricing could see margins erode" — [FulfillmentIQ](https://fulfillmentiq.com/the-end-of-de-minimis-a-guide-for-supply-chains/)
- Non-postal former de-minimis shipments now go through informal entry (<$2,500) or formal entry (≥$2,500). Postal shipments use interim procedures where carriers or qualified parties collect and remit duties — [LA Lawyer / LACBA, Jul 10 2026](https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959)
- SCOTUS (*Learning Resources, Inc. v. Trump*; *Trump v. V.O.S. Selections*) held that IEEPA does not authorize tariffs. Refunds run through CBP's CAPE system: phase 1 started Apr 20 2026; by May 11 2026, $25.46B in principal and interest had been calculated for 8.3M entries. Only the importer of record or its broker can claim — [LACBA](https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959). (A law-firm alert seen only as a search snippet said CAPE phase 3 was set for Oct 6 2026. Unverified, no fetchable URL.)
- The de minimis suspension is legally separate. The government argues that suspending it is not an IEEPA tariff, only a removal of a privilege. The issue is still contested (*Axle of Dearborn* case) — [LACBA](https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959). A CIT decision reportedly confirmed the President can eliminate de minimis treatment *(search snippet only)*. After the ruling, the President "terminated these tariff actions while continuing the use of IEEPA to suspend the de minimis exemption" *(CRS snippet)*
- Active as of Dec 16 2026: "Suspension of duty-free de minimis treatment — Global" under IEEPA, 91 FR 17839 (Apr 9 2026) — [CRS R49481](https://www.everycrsreport.com/reports/R49481.html); [Ballotpedia EO "Continuing the Suspension…" (2026)](https://ballotpedia.org/Executive_Order:_Continuing_the_Suspension_of_Duty-free_De_Minimis_Treatment_for_All_Countries_(Donald_Trump,_2026))
- Statutory end: the One Big Beautiful Bill Act ends the $800 de minimis exemption on **July 1 2027** — [SupplyChain247](https://www.supplychain247.com/article/de-minimis-exemption-to-officially-end-in-2027-under-trumps-trade-bill); [WWD/Sourcing Journal](https://wwd.com/sourcing-journal/trade/big-beautiful-bill-ends-de-minimis-exception-trade-policy-1238853787/)
- Post-SCOTUS tariff path:
  - Section 122 global 10% surcharge (Feb 2026, 150-day limit) expired **July 24 2026**.
  - Section 301 "forced labor" tariffs of **10–12.5% on 60 economies** took effect July 2026 (91 FR 47318).
  - **Proposed** Section 301 "structural excess capacity" tariffs of **15–35% on 14 economies, including China, Vietnam, India, Indonesia, Malaysia, Thailand, Cambodia, Bangladesh, Taiwan, Korea, Japan, EU** (Mexico: none), are not yet final; first hearing January 2027.
  - Section 232 duties on steel/aluminum/copper derivatives (10–50%) can hit metal kitchenware, tools and similar goods.

  — [CRS R49481 (updated Dec 18 2026)](https://www.everycrsreport.com/reports/R49481.html); [Thompson Coburn via JD Supra](https://www.jdsupra.com/legalnews/81-july-6-2026-emerging-tariff-2095755/)
- The CIT invalidated the Section 122 tariffs for named plaintiffs; the Federal Circuit stayed that ruling on June 11 2026 — [Gibson Dunn](https://www.gibsondunn.com/section-122-global-tariffs-invalidated-by-the-court-of-international-trade-ruling-and-next-steps/); [Mallory Group](https://www.mallorygroup.com/blog-posts/section-122-tariffs-hold-inside-the-federal-circuits-stay-and-what-it-means-for-importers)
- **[pre-2026, superseded]** Early 2025: de minimis removed for China in February 2025, with an additional 10% tariff on China — [Warehut](https://warehut.com/resources/de-minimis). The IEEPA "fentanyl/reciprocal" rates of 2025 no longer apply after Feb 20 2026.

### Inferences
- **Economic impact on selection:**
  - (1) The per-unit duty (product HTS rate + Section 301 China lists + new 301 rates) plus carrier/broker fees falls hardest on low-ticket items. A $5 item selling at $19.99 loses a much bigger share of margin than a $15 item selling at $49.99. Raise minimum AOV, prefer bundles.
  - (2) US-warehouse dropshipping (CJ US, USAdrop, Spocket US suppliers, Shopify Collective) gains relative advantage: faster delivery and duties already paid in bulk at entry.
  - (3) Metal-heavy products (Section 232 steel/aluminum derivatives) and battery products (pending 232) carry extra tariff risk.
  - (4) Tariff rates may change in Jan–Feb 2027 (Section 301 hearings) and the statutory repeal lands July 1 2027. The agent should re-price landed cost monthly and keep a tariff buffer of 10–20% of COGS.
- Agent step: look up each candidate's HTS code (USITC HTS search), add the base MFN rate, add the applicable Section 301 rate for the origin country, and add estimated broker/carrier duty-collection fees. The result is the landed cost used in the scoring rubric.

### Gaps
- Exact current effective duty rate for typical China-origin consumer gadgets in Dec 2026 (stacked MFN + legacy 301 lists 1–4A at 7.5–25% + 2026 "forced labor" 301 rate, if China is among the 60 economies). The CRS table does not list China's specific forced-labor rate. Verify per HTS code.
- Typical per-parcel carrier/postal duty-collection fees in 2026 were not found.
- Whether the *Axle* litigation could restore de minimis before July 2027 is unresolved. Assume no.

---

## 6. Scoring rubric and step-by-step validation workflow (automatable)

### Takeaway
Use a gated pipeline: **discover → hard-filter (compliance/logistics) → score (demand, margin, competition, creative potential) → micro-validate with test ads → scale or kill.** Ad kill and scale decisions should use break-even ROAS and break-even CPA derived from each product's own margin.

### Cited Findings
- Monthly or recurring discovery cadence with month-over-month change tracking; follow keywords, stores and competitor pages with alerts — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- Study the hook (first seconds), format (UGC, talking head, demo, unboxing), offer (price, bundle, discount, gift) and landing page of long-running ads. Make your own version rather than copying — [SearchTheTrend](https://www.searchthetrend.com/blog/winning-products-of-the-month-live-meta-ad-data)
- Break-even ROAS = 1 ÷ contribution margin; compare actual ROAS against break-even, not zero; calculate it per product — [Market Correct](https://mrktcorrect.com/blog/break-even-roas-calculator); [YouTube guide](https://www.youtube.com/watch?v=DDqtCDYbiwU)
- Example max CPA for dropshipping ≈ $32 at typical margins — [ROIChecker](https://www.roichecker.com/en/guides/cpa/dropshipping)

### Inferences — Proposed rubric (100 pts; synthesized by the researcher, to be tuned with real data)
**Gate 0 — Hard filters (any fail = reject):**
- Restricted or regulated category: ingestible, children's (<12), medical claim, weapon, vape, adult, branded/IP.
- Lithium battery or RF device without FCC/UL docs.
- Weight > 2 kg or fragile.
- CPSC recall hit.
- Meta/TikTok ad-policy conflict.
- Contribution margin before ads < 40%, using duty-inclusive landed cost.
- Supplier shipping time to US > 12 days, or no US warehouse option for products under $25.

**Scored dimensions:**
| Dimension | Pts | Scoring guide |
|---|---|---|
| Demand signals | 25 | Meta: ≥3 active ads across ≥2 advertisers, oldest ≥30d (10). TikTok Shop GMV/units rising 7d & 30d, ≥5 creators (8). Google Trends US 12-mo slope ≥0, not a single spike (4). Amazon BSR / Movers & Shakers presence (3) |
| Unit economics | 25 | Retail ÷ landed cost: ≥4× (25), 3–4× (18), 2.5–3× (8), <2.5× (0). Break-even ROAS ≤ 2.0 required for full points |
| Competition / saturation | 15 | Fewer than ~20 advertisers on Meta for the exact product; not sold on Amazon/Walmart below 1.5× your landed cost; room for differentiation (bundle, angle) |
| Creative / video potential | 15 | Visual problem→solution in under 3s; before/after; works with AI UGC; ≥3 distinct angles |
| Logistics & risk | 10 | Light, small, low return risk, US warehouse available, stable supplier rating |
| Trend durability | 10 | Evergreen (10), seasonal with runway ≥8 weeks (6), fad spike (2) |

**Thresholds:** ≥75 = test now; 60–74 = watch list (re-score in 2 weeks); <60 = reject.

**Validation workflow:**
1. **Discover (daily/weekly):** pull candidates from TikTok Creative Center top ads/hashtags (US), TikTok Shop analytics top movers, Meta Ad Library keyword sweeps, Amazon Movers & Shakers/Hot New Releases, Google Trends rising queries, Reddit/Pinterest.
2. **Deduplicate and cluster** by product (image hash plus title similarity), then match to supplier listings (CJ, AliExpress, 1688, US warehouses) to get cost, shipping time and reviews.
3. **Landed cost:** product + shipping + duty (HTS lookup + 301/232) + payment fees (~3%) + Shopify app fees per order.
4. **Gate 0 compliance filter**, then **score** with the rubric above.
5. **Creative pre-test (optional, cheap):** post 3–5 organic AI-UGC videos on TikTok/IG Reels. Products whose hooks get above-account-median 3-second hold or engagement move forward.
6. **Paid micro-test (Meta and/or TikTok):** ~$20–$50/day per product for 3–5 days, with 3–5 creatives × 1 broad US audience (ages chosen by persona), optimizing for purchase.
   - **Kill early** if spend ≥ 1× break-even CPA with no add-to-cart, or ≥ 2× break-even CPA with 0 purchases, or link CTR well below platform norms after ~1,000+ impressions per creative.
   - **Keep iterating** if ROAS is near break-even.
   - **Scale** (raise budget 20–30% per day, duplicate winners, add angles) if ROAS ≥ 1.3× break-even ROAS over ≥3 days with ≥5 purchases.
7. **Post-launch monitoring:** watch refund rate, chargebacks, supplier stock/price changes, and new competitors in the Ad Library. Re-check tariffs monthly.

(These ad thresholds are common practitioner heuristics, synthesized here. Section 6's Gaps lists what remains unverified.)

### Gaps
- I found no authoritative 2026 source for platform CTR/CPM benchmarks for US dropshipping test campaigns, or for a standard test budget. The $20–$50/day × 3–5 days and kill rules above are practitioner conventions, not cited data. The ad-platform research notes should validate them.
- Rubric weights are the researcher's proposal and have not been validated against outcome data.
