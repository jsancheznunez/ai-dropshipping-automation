# Building and Operating a High-Converting Shopify Dropshipping Store (US market, as of Dec 2026)

Research date: 2026-12-19. Sources fetched or searched in this session are cited inline. Anything marked **[older]** predates mid-2026. Anything marked **[secondary]** comes from a third-party or vendor blog rather than Shopify, Klaviyo, Baymard, or the FTC.

## 1. Shopify plans, pricing, US payment fees, Shopify Payments reserves/holds, wallets

### Takeaway
As of late 2026, Shopify's public plans are **Basic, Grow, Advanced, and Plus**. "Grow" has replaced the plan previously called "Shopify", and there is a new **$0/mo Agentic plan** for selling only in AI channels. A new US dropshipping store on Basic pays $39/mo, or $29/mo billed yearly, plus 2.9% + 30¢ per online card payment through Shopify Payments. Shopify adds a 2% fee if the store uses a third-party payment gateway instead. The main payments risk for dropshippers is reserves and holds triggered by long fulfillment times, refunds, or chargebacks.

### Cited Findings
- **Plans (shopify.com/pricing, fetched Dec 2026):**
  - Basic: $39/mo, or $29/mo billed yearly.
  - Grow: $105/mo, or $79/mo yearly.
  - Advanced: $399/mo, or $299/mo yearly.
  - Plus: from $2,300/mo.
  - Trial: "Try 3 days free, then $1/month for 3 months."
  - Source: [Shopify Pricing](https://www.shopify.com/pricing)
- **US online card rates (standard / premium cards):**
  - Basic: 2.9% + 30¢ / 3.5% + 30¢
  - Grow: 2.7% + 30¢ / 3.3% + 30¢
  - Advanced: 2.5% + 30¢ / 3.1% + 30¢
  - Plus: 2.25% + 30¢ / 2.95% + 30¢
  - Source: [Shopify Pricing](https://www.shopify.com/pricing)
- **Third-party gateway transaction fee** (charged when Shopify Payments is not used): 2% on Basic, 1% on Grow, 0.6% on Advanced, 0.2% on Plus. — [Shopify Pricing](https://www.shopify.com/pricing)
- **Staff accounts:** none extra on Basic, 5 on Grow, 15 on Advanced, unlimited on Plus. — [Shopify Pricing](https://www.shopify.com/pricing)
- **Agentic plan:** $0/mo for selling in AI channels. US online card rates start at 2.9% + 30¢, and you pay only when you make a sale. If the store uses a third-party payment provider, Shopify transaction fees apply on top of the provider's fees. — [Shopify Pricing](https://www.shopify.com/pricing); [Shopify blog: How agentic commerce works (Nov 30 2026)](https://www.shopify.com/blog/how-agentic-commerce-works)
- **Reserve types (Shopify Help Center):**
  - Fixed-amount reserve. Shopify's example is $1,000 held for 120 days.
  - Percentage reserve. Shopify's example is 10% of each transaction held for 120 days.
  - Source: [Shopify Help – Reserves](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves)
- **Why Shopify applies reserves:**
  - Losses from unfulfilled orders, damaged products, or unprocessed refunds
  - Elevated chargebacks
  - High refund rate tied to fulfillment or product quality
  - Extended delivery timelines
  - Sudden volume surges
  - Source: [Shopify Help – Reserves](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves)
- **Removing or shortening a reserve:**
  - For a manual-review reserve, reply to the reserve email to request removal, a shorter period, or a lower amount. Changes aren't guaranteed.
  - For an automatic reserve, meet the requirements listed in the email and the reserve "is removed automatically."
  - Source: [Shopify Help – Reserves](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves)
- **How Shopify reviews risk (acceptable business practices page):**
  - Reviews compare "Shipping and fulfillment timelines compared to promises" against actual delivery.
  - Merchants should "Fulfill orders within the timeframes that you promise to customers" and "set realistic delivery expectations."
  - "Chargeback rate is one of many signals used to assess risk." Shopify says it holds stores to a higher standard than the Visa and Mastercard published thresholds, and may act before the card networks do.
  - Rapid sales spikes and address or ownership mismatches can trigger a review or hold.
  - Custom payout schedules "might take from 5 to 20 business days."
  - Source: [Shopify Help – Acceptable business practices](https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices)
- **During a payout hold:** customers can usually still check out, but the merchant isn't paid for those orders until the hold is resolved. In some cases the store can't accept new orders. — [Shopify Help – Account holds](https://help.Shopify.com/en/manual/payments/shopify-payments/account-holds)
- **Anecdotal reports [community, not official]:** merchants report roughly 20% reserves tied to dropshipping, attributed to chargeback risk from extended fulfillment times, and 120-day holds on new stores. — [Shopify Community – 20% reserve because of dropshipping](https://community.shopify.com/t/20-reserve-on-payouts-because-of-dropshipping/347340); [Shopify Community – 120-day hold](https://community.shopify.com/t/583187)

### Inferences
- **Recommended setup:** start on Basic with Shopify Payments. Using a third-party gateway adds 2% per order on Basic, which wipes out thin dropshipping margins. Upgrading to Grow pays off on card fees alone once monthly GMV is roughly above $30k: Grow saves 0.2% of GMV, while the yearly-billing price difference is $50/mo.
- **Avoiding reserves:**
  - Use US or near-US warehouses where possible.
  - State realistic delivery windows.
  - Fulfill and upload tracking numbers quickly.
  - Keep refunds and chargebacks low.
  - Ramp ad spend gradually rather than spiking.
- **Cash flow:** budget for a possible 10–20% reserve held for up to 120 days. This can constrain ad spend while the store scales.

### Gaps
- I didn't verify the current Shopify Payments US eligibility requirements (US entity or SSN/EIN, US bank account) or the standard payout timing for new US accounts. The reserves page doesn't cover payout timing.
- I didn't fetch PayPal's current US merchant rates, or confirm whether Shop Pay, Apple Pay, and Google Pay carry any extra fee beyond Shopify Payments rates. Commonly they are included in Shopify Payments rates, but this was not verified this session.
- No official Shopify statement singles out dropshipping for reserves. The link to dropshipping comes only from community anecdotes.

## 2. Store types (one-product vs niche vs general), themes, high-converting product page structure

### Takeaway
The consensus in 2025–2026 is that a **branded niche store** is the best default. One-product stores are high-risk and depend heavily on ads. General stores are hard to scale with paid ads because you target many audiences, and they build little brand trust. These sources are vendor blogs, so there is no hard data behind this consensus.

On themes:
- Shopify's free **Dawn** is fast and the most common choice among dropshippers.
- **Horizon**, Shopify's newer block-based free theme launched in 2025 and now the default for new merchants, has more built-in conversion features, but some users report update friction.
- Paid options include Impulse and Booster.

### Cited Findings
- **Store types [secondary]:**
  - General stores reach a broad audience, but they are "hard to scale … because you have to target multiple stores."
  - Niche stores focus on one audience where every item serves a similar need.
  - One-product stores are rated high risk and need heavy ad optimization.
  - Sources: [WinningHunter – General vs Niche vs One-Product (2026)](https://winninghunter.com/blog/general-vs-niche-vs-one-product-dropshipping-store); [DoDropshipping – General vs Niche](https://dodropshipping.com/general-vs-niche-dropshipping-store/); [Oberlo – Branded niche store](https://oberlo.com/videos/branded-niche-store-why-it-works-and-six-reasons-to-start-one)
- **One-product price points [secondary, vendor sample]:** ProductLair analyzed 5,943 products and reports that 68.4% of one-product-store candidates are priced $15–50. — [ProductLair](https://productlair.com/blog/one-product-store-vs-niche-store-vs-general-store)
- **Dawn vs Horizon [secondary]:**
  - Adoption among dropshipping stores: Dawn 15.2%, Horizon 6.8%.
  - PageSpeed score: Dawn 71/100, Horizon 63/100.
  - Source: [ShopThemeDetector – Themes for dropshipping](https://shopthemedetector.com/blog/shopify-themes-for-dropshipping/)
- **Horizon features [secondary]:** stock counters, promo banners, and quick view are built in. Some users report mobile dropdown issues and theme customizations being overwritten on update. — [Identixweb – Dawn vs Horizon](https://www.identixweb.com/dawn-vs-horizon-shopify/); [Shopify Community – Is Horizon the new Dawn?](https://community.shopify.com/t/is-horizon-the-new-dawn/556102); [Horizon on Shopify Theme Store](https://themes.shopify.com/themes/horizon)
- **Horizon case study [vendor case study]:** Shopify reports a +9% conversion rate after Dermalogica switched from Dawn to Horizon. — [Shopify – Dermalogica Horizon case study](https://www.shopify.com/kr/case-studies/dermalogica-horizon-theme)
- **Paid themes [secondary]:** Impulse (about $500) for promotion-heavy stores; Booster for high-volume paid-ad stores. — [ShopThemeDetector](https://shopthemedetector.com/blog/shopify-themes-for-dropshipping/)
- **Product page guidance (Shopify, Dec 2026):**
  - Keep the product title, price, and Add to Cart button visible on the first mobile screen.
  - Make product galleries load fast on mobile.
  - Use heatmaps and session recordings (e.g., Microsoft Clarity) to find where shoppers stall.
  - Mobile is a median 66% of sessions.
  - Source: [Shopify – Ecommerce benchmarks (Dec 8 2026)](https://www.shopify.com/blog/ecommerce-benchmarks)
- **Checkout friction (Baymard):**
  - 40% of shoppers abandon over extra costs (shipping, tax, fees).
  - 20% over slow delivery.
  - 19% because they didn't trust the site with card details.
  - 18% because account creation was forced.
  - 13% over an unsatisfactory returns policy.
  - 12% because they couldn't see the total cost up front.
  - 9% over too few payment methods.
  - Source: [Baymard – Cart abandonment (updated Oct 28 2026)](https://baymard.com/lists/cart-abandonment-rate)

### Inferences
- **Recommended product page layout,** derived from the Baymard reasons and Shopify's mobile guidance above:
  1. **Above the fold on mobile:** title, price with compare-at price, star rating with review count, a short gallery that starts with a demo video, a variant picker, quantity-break or bundle tiles, the ATC button, and express wallets (Shop Pay, Apple Pay, Google Pay, PayPal).
  2. **Next to the ATC:** a delivery-estimate line ("Ships in X days, arrives by DATE") and short trust and returns badges.
  3. **Below:** benefits, UGC video, a reviews widget, an FAQ accordion covering shipping times, returns, and sizing, and a comparison block.
  4. **Avoid:** hidden extra costs. Use free shipping built into the price or a clear threshold. Never force account creation.
- **Theme choice:** start on Dawn or Horizon (free and fast). Only add apps for features the theme lacks, to protect page speed.
- **Urgency elements:** use only truthful stock or deadline counters. Fake scarcity risks FTC deceptive-practice exposure (see section 5).

### Gaps
- I found no rigorous, non-vendor data comparing conversion or profit across store types in 2025–2026.
- I found no independent A/B data on the lift from specific elements (trust badges, quantity breaks, sticky ATC).

## 3. Essential apps (sourcing connectors, reviews, upsells, email/SMS, tracking, channels, analytics)

### Takeaway
The core dropshipping app stack is:
- **Sourcing connector:** DSers (free tier, AliExpress), AutoDS (from about $19.90/mo), CJ (no platform fee, pay per order), or Zendrop (free tier, paid plans about $49–79/mo).
- **Reviews app**
- **Upsell/bundle app**
- **Email/SMS:** Klaviyo is the benchmark leader.
- **Tracking page app**
- **Native channels:** Facebook & Instagram by Meta, and TikTok.
- **Optional attribution:** e.g., Triple Whale.

Pricing for most apps came only from secondary sources.

### Cited Findings
- **DSers [secondary]:** free Basic plan covers 3 stores and 3,000 products. The cheapest paid tier is Advanced at $19.90/mo. — [Dropified – Dropshipping app pricing compared (Dec 2026)](https://www.dropified.com/blog/dropshipping-app-pricing-compared/); [Avada – DSers pricing](https://avada.io/blog/dsers-pricing/)
- **AutoDS [secondary]:**
  - Entry price about $19.90/mo.
  - Other listed tiers: Starter at $39.90 for 500 products, Advanced at $66.90 for 1,000 products.
  - A $1 trial, not a free plan.
  - Sources disagree on the tiers.
  - Source: [Dropified](https://www.dropified.com/blog/dropshipping-app-pricing-compared/); [Capterra – AutoDS pricing](https://www.capterra.com/p/210453/AutoDS/pricing/)
- **Zendrop [secondary]:** free plan capped at 50 orders/mo; Pro $49/mo; Plus $79/mo. — [Dropified](https://www.dropified.com/blog/dropshipping-app-pricing-compared/); [Ecommerce-Platforms – DSers vs Zendrop 2026](https://ecommerce-platforms.com/articles/dsers-vs-zendrop)
- **CJ Dropshipping [secondary]:** $0 monthly platform fee; you pay per order. — [Dropified](https://www.dropified.com/blog/dropshipping-app-pricing-compared/)
- **Klaviyo 2026 benchmarks (183,000+ brands):**
  - Automated email flows generate about 41% of email revenue from 5.3% of sends.
  - SMS flows generate 45.2% of SMS revenue from 7.6% of sends.
  - Sources: [Klaviyo – Email benchmarks](https://klaviyo.com/products/email-marketing/benchmarks); [Shopify – Ecommerce benchmarks](https://www.shopify.com/blog/ecommerce-benchmarks)
- **Meta AI channel:** shoppable ads in Meta AI require the Facebook & Instagram by Meta sales channel. — [Shopify – How agentic commerce works](https://www.shopify.com/blog/how-agentic-commerce-works)

### Inferences
- **Suggested lean stack for an AI-operated store:**
  - Sourcing: DSers (AliExpress) or CJ, plus AutoDS if you want price and stock monitoring.
  - Reviews: Judge.me, which has a free tier.
  - Bundles: one bundle/quantity-break app.
  - Email/SMS: Klaviyo.
  - Tracking: a branded tracking page app (AfterShip or Parcel Panel).
  - Channels: Facebook & Instagram by Meta, TikTok.
  - Analytics: Shopify analytics first; add Triple Whale once ad spend justifies it.
- **App count:** each extra app adds script weight. Prefer features built into the theme.

### Gaps
- I did not verify current pricing or features this session for: Judge.me, Loox, Klaviyo, Omnisend, Postscript, Shopify Email, AfterShip, 17TRACK, Parcel Panel, the Facebook/TikTok channel apps, or Triple Whale. Check them on the [Shopify App Store](https://apps.shopify.com) before recommending.
- The DSers, AutoDS, and Zendrop pricing figures conflict across secondary sources. Confirm them on the vendor sites.

## 4. CRO benchmarks (conversion rate, AOV, cart abandonment, page speed)

### Takeaway
- **Shopify store averages:** about 1.3% conversion, with the top 20% at 2.8% or higher (Littledata, Nov 2026). Average AOV is about $111.
- **Funnel:** about 6.9% median add-to-cart rate and 47% checkout completion.
- **Cart abandonment:** about 70% (Baymard).
- **Benchmark caveat:** different datasets range from 1.3% to 2.7%, so prefer medians.

### Cited Findings
- **Littledata Shopify benchmarks, as reported by Shopify (Dec 8 2026; conversion data as of Nov 2026):**
  - Conversion: 1.3% average; top 20% at 2.8% or higher.
  - Median conversion by device: mobile 1.5%, desktop 1.2%. Mobile is a median 66% of sessions.
  - Add-to-cart: median 6.9%; top 20% at 13% or higher; bottom 20% at 3.5% or lower.
  - Checkout completion: 47% average; top 20% at 64% or higher.
  - AOV: $111 average; top 20% at $305 or higher; top 10% at $611 or higher.
  - Source: [Shopify – Ecommerce benchmarks](https://www.shopify.com/blog/ecommerce-benchmarks)
- **Other datasets [secondary]:**
  - Shogun (745 stores, Jan–Jun 2026): 2.61% mean, 1.74% median.
  - Dynamic Yield (global, larger retailers): about 2.72%.
  - IRP Commerce: 1.83% in Oct 2026.
  - Category conversion: about 3.2% for food & beverage, 3.0% for beauty, 1.1% for automotive.
  - Sources: [Red Stag – Avg Shopify conversion 2026](https://redstagfulfillment.com/average-conversion-rate-for-shopify-stores/); [Blend Commerce – Benchmarks 2026](https://blendcommerce.com/blogs/shopify/ecommerce-conversion-rate-benchmarks-2026); [Triple Whale – Ecommerce benchmarks](https://www.triplewhale.com/blog/ecommerce-benchmarks)
- **Cart abandonment:** 70.22% average across 50 studies (range 55–84%). The page was updated Oct 28 2026. — [Baymard](https://baymard.com/lists/cart-abandonment-rate)
- **Page speed guidance:** Shopify advises monitoring Core Web Vitals in its web performance reports and keeping galleries fast on mobile. It gives no numeric target. — [Shopify – Ecommerce benchmarks](https://www.shopify.com/blog/ecommerce-benchmarks)

### Inferences
- **Targets for a dropshipping store's AI agent:**
  - Conversion: at least 1.5% as a viable baseline, 2.8% or higher as top-quintile.
  - Add-to-cart: at least 7–10%.
  - Checkout completion: at least 50%.
- **AOV levers:** use bundles and quantity breaks to push AOV above the ~$111 average. This matters because paid-social CAC usually forces AOV above $50–60 for dropshipping. That threshold is a rule of thumb, not sourced.

### Gaps
- I found no authoritative 2026 dataset of conversion benchmarks specific to dropshipping.
- I found no official numeric page-speed or LCP threshold tied to conversion in Shopify sources this session.

## 5. Required policies and pages; shipping-time transparency; legal exposure

### Takeaway
Shopify's AI channels require **terms of service, a privacy policy, and a return/refund policy**. A shipping policy and contact page are standard best practice.

US law (the FTC Mail, Internet, or Telephone Order Merchandise Rule) requires:
- A reasonable basis for any stated ship time, or shipment within 30 days if none is stated.
- Delay-option notices when the seller can't ship on time.
- Prompt refunds.

The FTC holds the merchant responsible even when a dropship supplier causes the delay. Shopify Payments risk reviews also compare promised against actual delivery times.

### Cited Findings
- **Required for agentic channels:** a store must have terms of service, a privacy policy, and a return/refund policy to qualify. — [Shopify – How agentic commerce works](https://www.shopify.com/blog/how-agentic-commerce-works)
- **FTC rule on ship times:**
  - Sellers must have a reasonable basis to expect shipping within the stated time, or within 30 days if none is stated.
  - If the seller can't ship on time, it must send a delay-option notice and get the buyer's consent to the delay, or refund.
  - If the revised date is 30 days or less, silence counts as consent.
  - Customers who don't agree can cancel and must get a prompt refund.
  - Source: [FTC – Business Guide to the Mail, Internet, or Telephone Order Merchandise Rule](https://ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule); [FTC – Rule text](https://Www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule)
- **Dropshipping liability:** the FTC enforces the 30-day rule against business owners whose drop shippers fail to deliver. — [FindLaw – The 30-Day Rule](https://www.findlaw.com/legalblogs/small-business/the-30-day-rule-holiday-shipping-to-customers/) [secondary]
- **Shopify Payments:** risk reviews look at fulfillment timelines compared to promises, and at refund and dispute practices. — [Shopify Help – Acceptable business practices](https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices)
- **Returns policy and abandonment:** 13% of shoppers abandon over an unsatisfactory returns policy. — [Baymard](https://baymard.com/lists/cart-abandonment-rate)

### Inferences
- **Publish these pages:**
  - Shipping policy with processing time plus transit time, broken out by region
  - Refund/return policy (at least 30 days recommended)
  - Privacy policy
  - Terms of service
  - Contact page with an email address and business address
  - FAQ
  - Order-tracking page
- **Show the delivery estimate** on the product page and at checkout.
- **Automate FTC delay-option emails** (e.g., with Shopify Flow plus email) whenever an order is unfulfilled past its promised window.

### Gaps
- I didn't fetch Shopify's built-in policy generator help page this session. Shopify admin offers policy templates under Settings → Policies, but that wasn't verified here.
- The FTC business guide sources are **[older]** (the rule was last amended in 2014). The current FTC page should be checked for any 2025–2026 updates.
- Not covered: state-level rules (e.g., California privacy/CCPA, auto-renewal laws).

## 6. Shopify built-in AI, Admin GraphQL API, webhooks, Flow, custom apps, MCP servers, agentic commerce

### Takeaway
**Sidekick** (Shopify's admin AI) can:
- Answer store-data questions
- Generate product descriptions, blog posts, and images
- Fill product forms
- Build reports, segments, theme edits, and email campaigns

It can't talk to customers, and it can't change the live store without approval. Later editions expanded it with app extensions, voice input, and Pulse.

For automation:
- The **GraphQL Admin API** is the required path. REST has been legacy since Oct 2024, and new public apps must use GraphQL since April 2025.
- Agentic commerce went live in Winter '26 (Dec 2025). **Agentic Storefronts** put Shopify Catalog products into ChatGPT, Copilot, Google AI Mode and Gemini, and Meta AI. The **Universal Commerce Protocol (UCP)**, co-developed with Google, handles checkout.
- Shopify's agent tooling now includes Shop MCP, Global Catalog MCP, Storefront Catalog MCP, the Catalog API, and Customer Accounts MCP. The old Storefront MCP is being migrated to a UCP endpoint at `https://{shop}/api/ucp/mcp`.

### Cited Findings
- **Sidekick capabilities:**
  - Answers questions using store data.
  - Generates blog posts, product descriptions, and images. Generated fields are highlighted purple for review.
  - Fills product forms.
  - Handles analytics reports, customer segments, theme edits, email campaigns, and Shopify Payments questions.
  - **Limits:** it "can't talk to your customers" and can't change the live store without approval.
  - Sources: [Shopify Help – Sidekick](https://help.shopify.com/en/manual/ai-powered-tools/sidekick); [Generating content with Sidekick](https://help.shopify.com/en/manual/ai-powered-tools/sidekick/generate-content); [Sidekick guidance](https://help.shopify.com/en/manual/ai-powered-tools/sidekick/help-and-guidance)
- **Edition updates (June 17 2026, titled "Spring '26"):**
  - Sidekick App Extensions are live for 15+ partners, including Klaviyo, Loop, and Smile.
  - Sidekick Pulse appears on the Admin home.
  - Sidekick is available by typing or voice on every screen of the Shopify app.
  - Sources: [Shopify – Spring '26 Edition (merchant)](https://www.shopify.com/news/spring-26-edition-merchant); [Shopappy – Summer '26](https://shopappy.com/ecommerce/shopify-editions-summer-26-what-shopify-actually-announced) [secondary]
  - The naming conflicts: Shopify's page says "Spring '26" while third parties say "Summer '26."
  - A Fall 2026 Edition (late Oct) with 150+ updates, including Sidekick staging multiple store changes, was reported only by an aggregator and is unverified. — [Digg](https://digg.com/ai/yma465st)
- **API policy:**
  - The REST Admin API has been legacy since Oct 1 2024.
  - Since Apr 1 2025, all new public apps must use GraphQL only.
  - Public apps had to adopt the new GraphQL Product APIs by Feb 1 2025.
  - Sources: [Shopify changelog – new public apps must use GraphQL](https://shopify.dev/changelog/starting-april-2025-new-public-apps-submitted-to-shopify-app-store-must-use-graphql); [Admin REST docs](https://shopify.dev/docs/api/admin-rest); [Product APIs changelog](https://shopify.dev/changelog/posts/public-apps-must-use-new-graphql-product-apis-to-be-accepted-in-the-shopify-app-store.md)
  - Community reports say organizations created after April 2025 can use only GraphQL for custom apps. This is unverified. — [Shopify Community](https://community.shopify.com/t/rest-api-deprecated/415158.md)
- **Agentic Storefronts launch (Winter '26, Dec 2025):**
  - Merchants appear in ChatGPT, Perplexity, and Microsoft Copilot, with Shopify-handled checkout.
  - Shopify Catalog was opened to all developers via MCP tools or REST API.
  - Sources: [Shopify – Winter '26 Agentic Storefronts](https://www.shopify.com/news/winter-26-edition-agentic-storefronts); [Shopify – Winter '26 dev](https://www.shopify.com/news/winter-26-edition-dev); [PYMNTS](https://www.pymnts.com/artificial-intelligence-2/2025/shopify-brings-merchant-catalogs-to-chatgpt-perplexity-and-copilot/)
- **Expansion (Mar 2026):** millions of merchants can sell to ChatGPT users. Channels now include ChatGPT, Copilot, AI Mode in Google Search, and the Gemini app. Shop Pay is coming to Copilot. — [Shopify – Agentic commerce momentum](https://shopify.com/news/agentic-commerce-momentum)
- **Current channel status (Shopify, Nov 30 2026):**
  - **ChatGPT:** product discovery and agentic checkout are on by default for eligible stores selling to US buyers. Some purchases complete in the chat; others open the merchant's checkout.
  - **Copilot:** agentic checkout on by default for US buyers.
  - **Google AI Mode / Gemini:** checkout rolling out in the US, Canada, and Australia. Requires Google Merchant Center.
  - **Meta AI:** products are discoverable via Catalog.
  - **Exclusions:** Google, Copilot, and Meta agentic checkout excludes bundles, customizable products, and subscription-only purchases.
  - **Settings:** managed under Sales channels → Agentic. Setting a product to "Unlisted" hides it from agentic channels and Catalog. Refunds are processed in Shopify admin.
  - **Placement:** "Catalog inclusion guarantees neither placement nor a particular ranking."
  - **Perplexity** is not mentioned in the late-2026 page.
  - Source: [Shopify – How agentic commerce works](https://www.shopify.com/blog/how-agentic-commerce-works)
- **UCP:** an open standard co-developed with Google, enabled by default for Shopify merchants. In Spring '26, Shopify removed the approval step: developers register an agent profile in the Developer Dashboard and call the public MCP endpoint. — [Shopify – Spring '26 dev](https://www.shopify.com/news/spring-26-edition-dev); [Shopify – AI commerce at scale](https://www.shopify.com/news/ai-commerce-at-scale)
- **Agent tooling (shopify.dev/docs/agents):**
  - **Shop MCP:** a hosted MCP server, recommended for most agents. Covers product search, carts, checkout, Shop Pay, and order history. No API key needed.
  - **UCP:** for direct integration. Completing checkout inside your own agent requires Shopify's permission.
  - **Global Catalog MCP:** discovery across all Shopify merchants.
  - **Storefront Catalog MCP:** discovery within a single store.
  - **Catalog API:** search only.
  - Source: [Shopify Dev – Agents](https://shopify.dev/docs/agents); [Storefront Catalog](https://shopify.dev/docs/agents/catalog/storefront-catalog)
- **Storefront MCP migration:**
  - UCP now provides Storefront MCP's capabilities at `https://{shop}/api/ucp/mcp`. — [Shopify Dev – Migrate from Storefront MCP](https://shopify.dev/docs/apps/build/storefront-mcp)
  - A third party reports the cutover happened Apr 22 2026. This is unverified. — [DEV Community](https://dev.to/no7software-uk/hydrogen-mcp-ucp-migration-production-cutover-before-june-15-i9b)
  - The Customer Accounts MCP endpoint is discovered via `https://{shop}/.well-known/customer-account-api` (`mcp_api` field) and requires OAuth 2.0 with PKCE. — [Shopify Dev – Customer Accounts MCP](https://shopify.dev/docs/apps/build/customer-accounts-mcp); [Shopify Community](https://community.shopify.dev/t/shopify-storefront-private-token-and-storefront-mcp/31686)
- **Developer tooling:** the Shopify Dev MCP server has been rebranded as the "Shopify AI Toolkit." It provides docs search and GraphQL schema validation for coding agents. — [Shopify Dev – AI Toolkit](https://shopify.dev/docs/apps/build/devmcp); [@shopify/dev-mcp README](https://unpkg.com/@shopify/dev-mcp@1.17.0/README.md)

### Inferences
- **Architecture for the store agent:**
  1. Create a custom app (Dev Dashboard) with Admin GraphQL scopes for products, inventory, orders, fulfillments, and customers.
  2. Use GraphQL mutations for products (`productSet` / `productCreate`) and for fulfillment (`fulfillmentCreate` with tracking info).
  3. Subscribe to webhooks: `orders/create`, `fulfillments/update`, `refunds/create`, `products/update`.
  4. Use Shopify Flow for in-admin rules, e.g., tagging high-risk orders or sending delay notices.
  5. Use the Shopify AI Toolkit when an agent writes or validates code.
- **Agentic channels as free distribution:** they are on by default for US-selling stores. Keep product data clean (titles, GTINs where possible, accurate shipping and policies) to improve the odds of being surfaced. Placement isn't guaranteed.
- **Bundle caveat:** bundles are excluded from agentic checkout on Google, Copilot, and Meta. Also list single-unit SKUs, not only bundles.

### Gaps
- I didn't fetch shopify.dev pages on webhook topics, Shopify Flow triggers and actions, or Admin API rate limits this session. The mutation and webhook names above come from general knowledge and should be verified against the current API version (2026-10 or 2027-01).
- I couldn't confirm whether "Shopify Magic" is still a separate brand or fully folded into Sidekick, or whether any Sidekick features are plan-gated.
- Perplexity's status as a channel in late 2026 is unclear. It was named at the Dec 2025 launch but is absent from Shopify's Mar 2026 and Nov 2026 pages.

## 7. Email/SMS flows and revenue share

### Takeaway
Automated flows drive a disproportionate share of email revenue: about 41% of email revenue from 5.3% of sends (Klaviyo 2026). Abandoned cart is the top flow by revenue per recipient, and the welcome series has the highest engagement.

### Cited Findings
- **Revenue share:**
  - Email flows: about 41% of email revenue from 5.3% of sends. Nearly 48% of flow-driven email revenue comes from new buyers.
  - SMS flows: 45.2% of SMS revenue from 7.6% of sends.
  - Sources: [Klaviyo – Email benchmarks](https://klaviyo.com/products/email-marketing/benchmarks); [Shopify – Ecommerce benchmarks](https://www.shopify.com/blog/ecommerce-benchmarks)
- **Abandoned cart (Klaviyo 2026):**
  - Revenue per recipient (RPR): $6.77 for email, $4.48 for SMS.
  - Top 10% RPR: $13.70 for email, $8.69 for SMS.
  - Average email click rate 6%; top 10% at 11.3%.
  - Source: [Klaviyo – Abandoned cart benchmarks](https://www.klaviyo.com/blog/abandoned-cart-benchmarks)
- **Welcome flow (Klaviyo 2026):**
  - RPR: $3.33 average; top 10% at $7.07.
  - Click rate: 10.0%, the highest of any flow, per one version of the blog. Another version says 6.5%, with the top 10% at 13.3%. The sources conflict.
  - Source: [Klaviyo – Abandoned cart benchmarks](https://www.klaviyo.com/blog/abandoned-cart-benchmarks)
- **[older] 2024 Klaviyo data:** abandoned cart RPR of $3.65, top 10% at $28.89. Don't mix these with the 2026 figures. — [Klaviyo blog](https://www.klaviyo.com/blog/abandoned-cart-benchmarks)

### Inferences
- **Priority order for the flows:**
  1. Abandoned checkout or cart
  2. Welcome series with a discount
  3. Browse abandonment
  4. Post-purchase, which in dropshipping should include shipping-time reassurance and tracking to cut WISMO tickets and chargebacks
  5. Review request after delivery
  6. Win-back at 60–90 days
- **SMS:** run it alongside email, with TCPA-compliant opt-in for US shoppers.

### Gaps
- I didn't find 2026 Klaviyo RPR figures for browse abandonment, post-purchase, or win-back flows this session.
- I didn't verify Klaviyo, Omnisend, or Postscript pricing.

## 8. Customer support automation and WISMO

### Takeaway
Gorgias's AI Agent charges per resolution: about $0.90–$1.00, with $1.50 overage. Each AI resolution also counts as a billable helpdesk ticket. Sidekick can't handle customer conversations. WISMO ("where is my order") is the dominant ticket type in dropshipping. It is best reduced proactively with post-purchase tracking emails and a branded tracking page, then automated with an AI agent.

### Cited Findings
- **Gorgias AI Agent pricing [secondary]:**
  - About $0.90 per resolution billed annually, $1.00 month-to-month.
  - $1.50 overage beyond the plan bundle.
  - One guide lists tier-dependent rates: $1.00 on Starter, $0.90 on Basic and Pro, $0.85 on Advanced.
  - Each resolution also counts as a billable helpdesk ticket.
  - Gorgias markets "up to 60%" automation; reviewers report lower real-world rates.
  - Sources: [eesel – Gorgias automate pricing per resolution 2026](https://www.eesel.ai/blog/gorgias-automate-pricing-per-resolution-2026); [MyAskAI – Gorgias $0.90 per-resolution math](https://myaskai.com/blog/gorgias-ai-agent-pricing-explained); [Ringly – Gorgias Automate pricing](https://www.ringly.io/blog/gorgias-automate-pricing)
- **Sidekick:** cannot talk to customers or handle support conversations. — [Shopify Help – Sidekick](https://help.shopify.com/en/manual/ai-powered-tools/sidekick/help-and-guidance)
- **Customer Accounts MCP:** gives an AI agent authenticated access to a customer's account data (orders, etc.) via OAuth 2.0 with PKCE. This makes it a possible building block for a custom WISMO bot. — [Shopify Dev – Customer Accounts MCP](https://shopify.dev/docs/apps/build/customer-accounts-mcp)

### Inferences
- **WISMO playbook:**
  1. Show realistic delivery dates up front (product page and checkout).
  2. Sync tracking to Shopify immediately via the sourcing app.
  3. Send shipping-update emails or SMS through the tracking app or Klaviyo.
  4. Add a branded tracking page and link it in all emails.
  5. Use an AI agent (Gorgias, Tidio Lyro, or a custom agent on the Admin API or Customer Accounts MCP) to answer order-status questions automatically and escalate refunds or disputes to a human.
- **Cost math:** at about $1 per AI resolution, a store with 30% WISMO tickets should compare this cost against the cost of a chargeback lost through non-response.

### Gaps
- I didn't verify current pricing or features this session for Tidio (Lyro AI), Shopify Inbox, or Gorgias's base helpdesk plans.
- I found no reliable 2026 statistic on WISMO's share of ecommerce support tickets.
