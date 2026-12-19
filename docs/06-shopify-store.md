# Build a fast, honest Shopify store

**Summary.** A US dropshipping store in December 2026 should start on **Shopify Basic ($39/mo, or $29 billed yearly) with Shopify Payments (2.9% + 30¢)** — a third-party gateway adds a 2% Shopify fee that wipes out thin margins. The default format is a **branded niche store** on a free, fast theme (Dawn or Horizon), with a mobile-first product page that answers the top abandonment causes up front: Baymard finds 40% of shoppers abandon over extra costs and 20% over slow delivery, so show the total price, a delivery-date estimate and "duties included" next to the Add to Cart button. Benchmarks to beat: Shopify stores average **~1.3% conversion (top 20% ≥2.8%)**, **6.9% add-to-cart** and **47% checkout completion**. The biggest store-level business risk is payments: Shopify applies reserves and holds when promised and actual delivery diverge or chargebacks rise (canonical thresholds in [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds)). For automation, the **GraphQL Admin API** is the only forward path (REST is legacy), Sidekick handles admin tasks but can't talk to customers, and Shopify's **agentic channels** (ChatGPT, Copilot, Google AI Mode/Gemini, Meta AI) are on by default for eligible US stores — free distribution if product data and policies are clean. Klaviyo flows (abandoned cart first) and proactive tracking communications reduce both lost revenue and "where is my order" tickets.

**Owner:** Shopify Store Ops Agent. **Labels:** **[sourced]**, **[heuristic]**, **[conflict]**, **[older]**.

## Key takeaways for the agent

- **Plan:** Basic + Shopify Payments; consider Grow once monthly GMV > ~$30k (0.2% card savings vs $50/mo yearly-price difference) **[heuristic]**.
- **PDP above the fold (mobile):** title, price/compare-at (only genuine), rating + count, gallery starting with a demo video, variant picker, bundle/quantity tiles, ATC, express wallets; next to ATC: "Ships in X days, arrives by DATE", duties included, returns badge.
- **Never:** hidden costs, forced account creation, fake timers or fake scarcity, fake reviews.
- **Required pages:** shipping policy (processing + transit by region), refund/return (≥30 days **[heuristic]**), privacy, terms, contact (email + address), FAQ, tracking page. ToS, privacy and refund policies are required for agentic channels.
- **Automate FTC delay notices** (Shopify Flow) when an order passes its promised ship window.
- **Targets [heuristic]:** CVR ≥1.5% viable, ≥2.8% top quintile; ATC ≥7–10%; checkout completion ≥50%; AOV pushed toward ≥$50–60 via bundles.
- **API:** custom app with GraphQL Admin scopes; respect cost-based rate limits (Standard: 100 pts/s, 2,000-pt bucket; max 1,000 pts/query); webhooks for orders, fulfillments, refunds, products.
- **Agentic channels:** keep single-unit SKUs (bundles are excluded from Google/Copilot/Meta agentic checkout); set "Unlisted" to hide a product.
- **Flows priority:** abandoned checkout/cart → welcome → browse abandonment → post-purchase with tracking → review request → win-back.
- **Support:** AI agent answers order status; refunds and disputes escalate to a human; refund rules as code.

---

## 1. Plans, payment fees and reserves

**Plans (shopify.com/pricing, Dec 2026)** ([Shopify Pricing](https://www.shopify.com/pricing)):

| Plan | Monthly (yearly) | US online card (standard / premium) | 3rd-party gateway fee | Staff |
|---|---|---|---|---|
| **Basic** | $39 ($29) | 2.9% + 30¢ / 3.5% + 30¢ | 2% | none extra |
| Grow (formerly "Shopify") | $105 ($79) | 2.7% + 30¢ / 3.3% + 30¢ | 1% | 5 |
| Advanced | $399 ($299) | 2.5% + 30¢ / 3.1% + 30¢ | 0.6% | 15 |
| Plus | from $2,300 | 2.25% + 30¢ / 2.95% + 30¢ | 0.2% | unlimited |
| **Agentic** | **$0** — sell only in AI channels; cards from 2.9% + 30¢ | — | fees apply | — |

Trial: 3 days free, then $1/month for 3 months. Agentic plan details: [Shopify blog, Nov 30, 2026](https://www.shopify.com/blog/how-agentic-commerce-works).

**Reserves and holds** — canonical detail in [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds). In short: fixed or percentage reserves (Shopify's examples: $1,000 or 10% for 120 days), triggered by extended delivery timelines, chargebacks, refunds or volume spikes; automatic reserves lift when the email's requirements are met; manual-review reserves can be appealed by replying ([Shopify Help](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves)). Custom payout schedules can take 5–20 business days ([Shopify Help](https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices)). Community reports of ~20% dropshipping reserves are anecdotal.

**Reserve-avoidance checklist [heuristic]:** US/near-US warehouses where possible · realistic delivery windows · tracking uploaded fast · low refunds and chargebacks · gradual ad-spend ramps · budget a 10–20% reserve for up to 120 days.

---

## 2. Store type, theme and product-page structure

**Store type [secondary consensus, no hard data]:** branded niche store is the best default; one-product stores are high-risk and ad-dependent; general stores are hard to scale with paid ads and build little trust ([WinningHunter](https://winninghunter.com/blog/general-vs-niche-vs-one-product-dropshipping-store); [DoDropshipping](https://dodropshipping.com/general-vs-niche-dropshipping-store/); [Oberlo](https://oberlo.com/videos/branded-niche-store-why-it-works-and-six-reasons-to-start-one)). ProductLair's 5,943-product sample found 68.4% of one-product-store candidates priced $15–50 ([ProductLair](https://productlair.com/blog/one-product-store-vs-niche-store-vs-general-store)).

| Theme | Facts | Source |
|---|---|---|
| **Dawn** (free) | 15.2% adoption among dropshipping stores; PageSpeed 71/100 | [ShopThemeDetector](https://shopthemedetector.com/blog/shopify-themes-for-dropshipping/) |
| **Horizon** (free, block-based, default for new merchants since 2025) | 6.8% adoption; PageSpeed 63/100; built-in stock counters, promo banners, quick view; some report mobile dropdown issues and customizations overwritten on update; Dermalogica +9% CVR after switching (vendor case study) | same; [Identixweb](https://www.identixweb.com/dawn-vs-horizon-shopify/); [Shopify case study](https://www.shopify.com/kr/case-studies/dermalogica-horizon-theme) |
| Impulse / Booster (paid) | Impulse ~$500 for promo-heavy; Booster for high-volume paid ads | [ShopThemeDetector](https://shopthemedetector.com/blog/shopify-themes-for-dropshipping/) |

**Shopify PDP guidance (Dec 8, 2026):** keep title, price and ATC on the first mobile screen; fast galleries; use heatmaps/session recordings (e.g., Microsoft Clarity); mobile is a median **66% of sessions** ([Shopify benchmarks](https://www.shopify.com/blog/ecommerce-benchmarks)).

**Baymard abandonment reasons (updated Oct 28, 2026)** ([Baymard](https://baymard.com/lists/cart-abandonment-rate)):

| Reason | Share | Store fix |
|---|---|---|
| Extra costs (shipping, tax, fees) | 40% | Free shipping built into price or clear threshold; duties included |
| Slow delivery | 20% | US-warehouse SKUs; honest delivery date near ATC |
| Didn't trust site with card | 19% | Express wallets, trust/returns badges, real contact page |
| Forced account creation | 18% | Guest checkout |
| Unsatisfactory returns policy | 13% | ≥30-day returns |
| Couldn't see total cost up front | 12% | Show total early |
| Too few payment methods | 9% | Shop Pay, Apple Pay, Google Pay, PayPal |

**PDP layout [heuristic, derived from the above]:**
1. **Above the fold:** title · price + genuine compare-at · stars + count · gallery opening on a demo video · variant picker · quantity-break/bundle tiles · ATC · express wallets.
2. **Beside ATC:** "Ships in X days, arrives by DATE" · duties included · trust/returns badges.
3. **Below:** benefits · UGC video · reviews widget · FAQ accordion (shipping, returns, sizing) · comparison block.
4. **Avoid:** hidden costs, forced accounts, untruthful urgency (FTC exposure — [07 §4](07-legal-tax-and-unit-economics.md)), app bloat (each app adds script weight).

---

## 3. Essential app stack

| Function | Recommendation | Pricing (secondary unless noted) | Source |
|---|---|---|---|
| Sourcing | DSers (AliExpress) or CJ; AutoDS for price/stock monitoring; Zendrop | DSers free / $19.90; CJ $0 platform fee; AutoDS from $19.90 (annual Import tier) / $26.90 monthly; Zendrop $49–79 (free tier limits conflict) | [Dropified](https://www.dropified.com/blog/dropshipping-app-pricing-compared/); detail in [02 §1](02-suppliers-and-fulfillment.md) |
| Reviews | Judge.me (free tier) — import only real buyer reviews | not verified | — |
| Bundles/upsell | One quantity-break app | not verified | — |
| Email/SMS | **Klaviyo** (official MCP, see §6) | not verified | [Klaviyo benchmarks](https://klaviyo.com/products/email-marketing/benchmarks) |
| Tracking page | AfterShip or Parcel Panel | not verified | — |
| Channels | Facebook & Instagram by Meta (required for Meta AI shoppable ads); TikTok | free | [Shopify](https://www.shopify.com/blog/how-agentic-commerce-works) |
| TikTok Shop sync | DPL, CedCommerce, QuickSync, OmuSync, AfterShip | $9–19/mo or free tier | [05 §4](05-tiktok-ads-and-shop.md) |
| Analytics | Shopify analytics first; Triple Whale once spend justifies | not verified | — |
| Support | Gorgias AI Agent or custom agent | ~$0.90–1.00/resolution | §8 |

Verify all app prices on the [Shopify App Store](https://apps.shopify.com) before recommending.

---

## 4. Conversion benchmarks to manage against

**Littledata via Shopify (Dec 8, 2026; conversion data Nov 2026)** ([Shopify benchmarks](https://www.shopify.com/blog/ecommerce-benchmarks)):

| Metric | Average / median | Top 20% | Bottom 20% |
|---|---|---|---|
| Conversion rate | 1.3% avg (mobile 1.5%, desktop 1.2% median) | ≥2.8% | — |
| Add-to-cart | 6.9% median | ≥13% | ≤3.5% |
| Checkout completion | 47% avg | ≥64% | — |
| AOV | $111 avg | ≥$305 (top 10% ≥$611) | — |

Other datasets: Shogun 745 stores (H1 2026) 2.61% mean / 1.74% median; Dynamic Yield ~2.72%; IRP 1.83% (Oct 2026); category: food & beverage ~3.2%, beauty ~3.0%, automotive ~1.1% ([Red Stag](https://redstagfulfillment.com/average-conversion-rate-for-shopify-stores/); [Blend Commerce](https://blendcommerce.com/blogs/shopify/ecommerce-conversion-rate-benchmarks-2026)) **[conflict — use medians]**. Cart abandonment averages **70.22%** (range 55–84%) ([Baymard](https://baymard.com/lists/cart-abandonment-rate)). Shopify gives no numeric page-speed target; monitor Core Web Vitals.

**Diagnostic rule:** if Meta CTR is healthy but CVR is low, the problem is post-click — run the ATC → checkout funnel against these benchmarks ([04 §3](04-meta-ads-facebook-instagram.md)).

---

## 5. Required policies and the FTC Mail Order Rule

- **Agentic channel eligibility:** terms of service, privacy policy and return/refund policy required ([Shopify](https://www.shopify.com/blog/how-agentic-commerce-works)).
- **FTC Mail Order Rule:** reasonable basis for stated ship time, or ship within 30 days; delay-option notice and consent (silence = consent if revised date ≤30 days) or prompt refund ([FTC guide](https://ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule) **[older: rule last amended 2014]**). The FTC holds the merchant responsible when a drop shipper fails to deliver ([FindLaw](https://www.findlaw.com/legalblogs/small-business/the-30-day-rule-holiday-shipping-to-customers/)). Full legal table: [07 §4](07-legal-tax-and-unit-economics.md).
- **Shopify Payments** compares promised vs actual fulfillment in risk reviews ([Shopify Help](https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices)).

**Page checklist:**
- [ ] Shipping policy: processing time + transit time by region; "duties included"
- [ ] Refund/return policy (≥30 days)
- [ ] Privacy policy (+ "Do Not Sell or Share" / GPC handling — [07 §6](07-legal-tax-and-unit-economics.md))
- [ ] Terms of service
- [ ] Contact page: email + business address
- [ ] FAQ; order-tracking page
- [ ] Delivery estimate on PDP and at checkout
- [ ] Shopify Flow: unfulfilled past promised window → delay-option email

---

## 6. Shopify AI, Admin API and agent tooling

### Admin GraphQL API

| Item | Detail | Source |
|---|---|---|
| REST status | Legacy since Oct 1, 2024; new public apps GraphQL-only since Apr 1, 2025 | [Shopify changelog](https://shopify.dev/changelog/starting-april-2025-new-public-apps-submitted-to-shopify-app-store-must-use-graphql) |
| Rate limits (calculated cost, leaky bucket per app+store) | Standard 100 pts/s, 2,000 bucket; Advanced 200/4,000; Plus 1,000/20,000; Enterprise 2,000/40,000 | [Shopify rate limits](https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits) |
| Per-query cap | 1,000 pts (`MAX_COST_EXCEEDED`); use Bulk Operations for large reads; log `extensions.cost` | [Admin GraphQL](https://shopify.dev/docs/api/admin-graphql/latest) |
| Capacity example (Standard) | 250 products w/ variants (90 pts) ≈ 66/min; 50 orders (9 pts) ≈ 666/min | [Shopify](https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits) |
| Versioning | e.g., `/admin/api/2026-01/graphql.json` | [Shopify](https://shopify.dev/docs/api/admin-graphql/2026-01) |

**Store-agent architecture [heuristic; verify mutation/webhook names against current API version]:**
1. Custom app (Dev Dashboard) with scopes for products, inventory, orders, fulfillments, customers.
2. Products via `productSet` / `productCreate`; fulfillment via `fulfillmentCreate` with tracking.
3. Webhooks: `orders/create`, `fulfillments/update`, `refunds/create`, `products/update`.
4. Shopify Flow for in-admin rules (tag high-risk orders, delay notices).
5. Shopify AI Toolkit (formerly Dev MCP) when an agent writes or validates code: `claude plugin install shopify-ai-toolkit@claude-plugins-official` ([Shopify Dev](https://shopify.dev/docs/apps/build/devmcp); [RunnerAI](https://www.runnerai.com/blog/shopify-mcp)).

### Sidekick

Answers store-data questions; generates descriptions, blog posts and images (highlighted purple for review); fills product forms; builds reports, segments, theme edits and email campaigns. **Limits:** can't talk to customers; can't change the live store without approval ([Shopify Help](https://help.shopify.com/en/manual/ai-powered-tools/sidekick); [guidance](https://help.shopify.com/en/manual/ai-powered-tools/sidekick/help-and-guidance)). June 17, 2026 edition (Shopify calls it "Spring '26"; third parties "Summer '26" **[conflict]**): App Extensions for 15+ partners incl. Klaviyo, Pulse on Admin home, voice on every screen ([Shopify](https://www.shopify.com/news/spring-26-edition-merchant)). A Fall 2026 edition with multi-change staging is unverified ([Digg](https://digg.com/ai/yma465st)).

### Agentic commerce (status Nov 30, 2026)

| Channel | Status | Source |
|---|---|---|
| ChatGPT | Discovery + agentic checkout **on by default** for eligible US-selling stores | [Shopify](https://www.shopify.com/blog/how-agentic-commerce-works) |
| Microsoft Copilot | Agentic checkout on by default for US buyers | same |
| Google AI Mode / Gemini | Checkout rolling out in US/CA/AU; requires Google Merchant Center | same |
| Meta AI | Discoverable via Catalog; needs Facebook & Instagram channel | same |
| Perplexity | Named at Dec 2025 launch; absent from Mar and Nov 2026 pages | [Shopify Winter '26](https://www.shopify.com/news/winter-26-edition-agentic-storefronts); [momentum](https://shopify.com/news/agentic-commerce-momentum) |

Exclusions: Google, Copilot and Meta agentic checkout exclude bundles, customizable products and subscription-only purchases. Managed under Sales channels → Agentic; "Unlisted" hides a product; refunds processed in Shopify admin; inclusion guarantees no placement.

**Agent tooling family:** Shop MCP (hosted, product search/carts/checkout/Shop Pay/order history, no API key); **UCP** (Universal Commerce Protocol, co-developed with Google, on by default; approval step removed Spring '26 — register an agent profile); Global Catalog MCP; Storefront Catalog MCP; Catalog API (search). **Storefront MCP at `/api/mcp` was removed** — use Shop MCP or UCP at `https://{shop}/api/ucp/mcp` (a third party reports cutover Apr 22, 2026, unverified). Customer Accounts MCP is discovered via `https://{shop}/.well-known/customer-account-api` and needs OAuth 2.0 + PKCE ([Shopify Dev – Agents](https://shopify.dev/docs/agents); [Migrate](https://shopify.dev/docs/apps/build/storefront-mcp); [Customer Accounts MCP](https://shopify.dev/docs/apps/build/customer-accounts-mcp); [Spring '26 dev](https://www.shopify.com/news/spring-26-edition-dev)). Shopify's MCPs do **not** report ad performance ([Meerkads](https://meerkads.com/blog/ad-platform-mcp-servers)).

**Agentic SEO [heuristic]:** clean titles, GTINs where possible, accurate shipping and policies, single-unit SKUs alongside bundles.

---

## 7. Email and SMS flows

**Klaviyo 2026 (183,000+ brands):** automated email flows produce **~41% of email revenue from 5.3% of sends** (nearly 48% of flow revenue from new buyers); SMS flows **45.2% from 7.6% of sends** ([Klaviyo](https://klaviyo.com/products/email-marketing/benchmarks); [Shopify](https://www.shopify.com/blog/ecommerce-benchmarks)).

| Flow | 2026 benchmark | Source |
|---|---|---|
| Abandoned cart | RPR **$6.77** email / $4.48 SMS; top 10% $13.70 / $8.69; click 6% (top 10% 11.3%) | [Klaviyo](https://www.klaviyo.com/blog/abandoned-cart-benchmarks) |
| Welcome | RPR $3.33 (top 10% $7.07); click 10.0% vs 6.5% in another version **[conflict]** | same |
| 2024 data | Abandoned cart RPR $3.65 — **[older], don't mix** | same |

**Priority [heuristic]:** 1) abandoned checkout/cart · 2) welcome with discount · 3) browse abandonment · 4) post-purchase with shipping reassurance and tracking (cuts WISMO and chargebacks) · 5) review request after delivery · 6) win-back at 60–90 days. SMS only with TCPA-compliant opt-in ([07 §6](07-legal-tax-and-unit-economics.md)). **Klaviyo MCP:** `https://mcp.klaviyo.com/mcp`, OAuth, >260 tools; `claude mcp add --transport http klaviyo https://mcp.klaviyo.com/mcp` ([Klaviyo Developers](https://developers.klaviyo.com/en/agents)).

---

## 8. Customer support and WISMO

- **Gorgias AI Agent:** ~$0.90/resolution annual, $1.00 monthly, $1.50 overage; tiered $0.85–1.00; each resolution also counts as a billable helpdesk ticket; "up to 60%" automation marketed, lower in reviews ([eesel](https://www.eesel.ai/blog/gorgias-automate-pricing-per-resolution-2026); [MyAskAI](https://myaskai.com/blog/gorgias-ai-agent-pricing-explained)).
- **Sidekick** can't handle customer conversations.
- **Customer Accounts MCP** gives authenticated order access — a building block for a custom WISMO bot ([Shopify Dev](https://shopify.dev/docs/apps/build/customer-accounts-mcp)).

**WISMO playbook:** realistic dates up front → tracking synced immediately from the sourcing app → shipping-update email/SMS → branded tracking page linked everywhere → AI agent answers status; **refunds, disputes and exceptions escalate to a human** with refund rules encoded as policy (Project Vend's losses came from sycophantic discounting — [08 §6](08-ai-agent-architecture.md)). At ~$1 per AI resolution, compare against the cost of a chargeback lost through non-response.

---

## Open questions / gaps to verify

- Shopify Payments US eligibility (entity, SSN/EIN, bank) and standard payout timing for new accounts; whether wallets carry fees beyond Shopify Payments rates; PayPal rates.
- Pricing for Judge.me, Loox, Klaviyo, Omnisend, Postscript, AfterShip, Parcel Panel, Triple Whale, Tidio Lyro, Gorgias base plans.
- Independent data on store-type profitability and on lift from trust badges, sticky ATC, quantity breaks.
- Dropshipping-specific conversion benchmarks; numeric page-speed thresholds.
- Current webhook topics, Flow triggers and mutation names for API 2026-10/2027-01; whether "Shopify Magic" is still a separate brand; plan-gating of Sidekick.
- Perplexity agentic status; Fall 2026 Edition contents.
- Klaviyo 2026 RPR for browse, post-purchase and win-back flows; WISMO share of tickets.
- State privacy and auto-renewal specifics (see [07 §6](07-legal-tax-and-unit-economics.md)).

## Sources

- Shopify Pricing — https://www.shopify.com/pricing
- Shopify Help: Reserves; Acceptable business practices; Account holds; Sidekick (linked inline)
- Shopify blog: How agentic commerce works (Nov 30, 2026) — https://www.shopify.com/blog/how-agentic-commerce-works
- Shopify Ecommerce benchmarks (Dec 8, 2026) — https://www.shopify.com/blog/ecommerce-benchmarks
- Baymard cart abandonment — https://baymard.com/lists/cart-abandonment-rate
- Shopify Dev: rate limits, Admin GraphQL, Agents, Storefront MCP migration, Customer Accounts MCP, AI Toolkit (linked inline)
- Shopify news: Winter '26, Spring '26, agentic momentum (linked inline)
- Klaviyo benchmarks and abandoned-cart blog; Klaviyo Developers agents page
- ShopThemeDetector; Identixweb; WinningHunter; DoDropshipping; Oberlo; ProductLair; Red Stag; Blend Commerce
- FTC Mail Order Rule guide; FindLaw
- eesel; MyAskAI (Gorgias pricing)
- Meerkads — https://meerkads.com/blog/ad-platform-mcp-servers
