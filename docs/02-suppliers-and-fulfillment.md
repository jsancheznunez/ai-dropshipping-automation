# Ship from US warehouses or explain the wait

**Summary.** Supplier choice in late 2026 is shaped by two facts: every US-bound parcel now pays duty (de minimis suspended since Aug 29, 2025; statutory repeal July 1, 2027 — canonical detail in [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis)), and US shoppers and platforms punish slow delivery. China-origin catalogs (AliExpress via DSers/AutoDS, CJdropshipping, Zendrop) still have the lowest product cost but take 7–20+ days unless you pick US-warehouse stock. US/EU supplier marketplaces (Spocket, Syncee, others) deliver in 2–7 days with thinner margins. US print-on-demand (Printful, Printify) needs no inventory. The recommended default is **CJdropshipping or Zendrop US-warehouse SKUs for testing, a US marketplace as fast-shipping backup, and bulk inventory in a US 3PL for validated winners**. For automation, **CJ's API 2.0 is the only well-documented supplier API** covering search, freight quote, order, payment, tracking and proof of delivery, with a sandbox; AliExpress requires an approved developer app; Zendrop, Spocket, AutoDS and DSers are app-only.

**Owner:** Supplier Analysis Agent. **Labels:** **[sourced]**, **[heuristic]**, **[conflict]** ([README](README.md#how-to-use-this-knowledge-base-confidence-and-verification)).

## Key takeaways for the agent

- **Score each product–supplier pair, not each platform.** Zendrop and CJ are suppliers (one point of accountability); DSers/AutoDS are order-routing software over third-party sellers.
- **DDP only.** Sanity-check every DDP quote: its duty portion should be at least (MFN + 12.5% + Section 301 list rate) × declared value for China goods. A too-cheap "DDP" quote signals under-declaration.
- **Shipping SLA tiers [heuristic]:** **A** = US warehouse ≤5 days (required for TikTok Shop; lowest chargeback risk) · **B** = China DDP 7–12 days (Shopify + Meta only, with a clear delivery estimate) · **C** = >12 days (testing only).
- **TikTok Shop needs US inventory** and dispatch within **2 business days** (see [05](05-tiktok-ads-and-shop.md)).
- **Re-quote all China-origin shipping in January 2027** (Jan 5 foreign-IOR rule, Jan 9 exclusion lapse, Jan 20 mail formal entry, Jan 25 hearings) and before July 1, 2027.
- **Money-moving calls need human approval:** create CJ orders without auto-pay; gate `payBalance` behind approval and a daily cap.
- **Scale path:** test (dropship) → validated (≥10–20 orders/day for 2+ weeks, refund ≤3%) → bulk into supplier's US warehouse → private label into a 3PL at ≥250–500 orders/month **[heuristic]**.
- **Monitor monthly:** defect/"not as described" refunds ≤2% (warn 3%, delist 5%), late shipment ≤4%, valid tracking ≥95%.
- **Screen every supplier against the UFLPA Entity List** ([DHS](https://www.dhs.gov/uflpa-entity-list)).

---

## 1. Supplier and fulfillment platforms compared

Prices change frequently; each carries the date the source checked it.

| Platform | Type | Pricing (USD) | Notes | Source |
|---|---|---|---|---|
| **CJdropshipping** | Supplier + US warehouses + API | Free platform; pay product + shipping | US warehouse same-day processing, 2–5 day delivery vs 12–20 days ePacket **[older blog]**; US stock per SKU can be thin (one user: 40–50 units, 2023) | [CJ blog](https://blog.cjdropshipping.com/detail/hot-selling-drop-shipping-items-available-in-us-warehouse); [Reddit](https://www.reddit.com/r/dropship/comments/15dlh5q/reduce_delivery_time_cjdropshipping/) |
| **Zendrop** | Supplier with app; 1M+ catalog, custom packaging, POD, 3PL, sourcing | Checked Nov 24, 2026: Free (browse only), **Pro $49/mo ($399/yr)**, **Plus $79/mo ($549/yr)**. **[conflict]** Other sources: $29/$49/$79 by linked-product tiers; free plan capped at 50 orders/mo | Shopify rating 4.5 (1,310 reviews); channels Shopify, Wix, TikTok Shop | [dotcomengine](https://dotcomengine.com/zendrop-vs-autods/); [zobaer.me](https://zobaer.me/dsers-vs-autods/); [Dropified](https://www.dropified.com/blog/dropshipping-app-pricing-compared/) |
| **AutoDS** | Order-routing software; 800M+ products, 1,000+ suppliers | Checked Nov 24, 2026: Import $26.90 (200 products), Starter $39.90 (500), Advanced $66.90 (1,000); annual $19.90 / $29.90 / $49.90; auto-ordering add-on $9.90/mo; $0.99 3-day trial | Reported full-year charge after trial; the "$19.90 entry price" seen elsewhere is the annual-billed Import tier **[reconciled]** | [dotcomengine](https://dotcomengine.com/zendrop-vs-autods/); [hackceleration](https://hackceleration.com/labs/best/dropshipping) |
| **DSers** | Official AliExpress partner app | Free Basic (3 stores, 3,000 products); Advanced $19.90; Pro $49.90; Enterprise $499.90 | Bulk ordering, tracking sync | [zobaer.me](https://zobaer.me/dsers-vs-autods/); [DSers](https://www.dsers.com/pricing) |
| **AliExpress DS Center** | Official channel; "100M items, 300k suppliers"; DS API | Free | AliExpress Choice US-warehouse items 3–8 business days, free, no buyer duties | [ds.aliexpress.com](https://ds.aliexpress.com/); [alibestfinds](https://alibestfinds.com/best-aliexpress-shipping-method-us/) |
| **Spocket** | US/EU supplier marketplace | Dec 2026: $39.99 / $59.99 / $99.99 / $299.99 (annual ~$24 / $57 / $79); 7-day trial; 0% transaction fee | Catalog claim conflicts on same page (100M+ vs 20M+) | [Spocket pricing](https://www.spocket.co/pricing) |
| **Syncee** | Supplier marketplace | Free ≤25 products; ~$40–100/mo (secondary) | Official page not verified | [letstalkshop](https://www.letstalkshop.com/blog/best-shopify-dropshipping-suppliers) |
| DropCommerce / TopDawg / Modalyst / Wholesale2B | US marketplaces | From $49 / per-order fees / free plan / from ~$29 | Not verified on official pages | [letstalkshop](https://www.letstalkshop.com/blog/best-shopify-dropshipping-suppliers); [dropshipsolutionspro](https://dropshipsolutionspro.com/best-dropshipping-suppliers-usa-2026/) |
| **Printify** | US POD | Free; Premium $39/mo ($24.99 yearly), up to 20% off; breaks even ~$195/mo product cost | 2,000+ products, 70+ providers | [Printify](https://printify.com/pricing/) |
| **Printful** | US POD, in-house | Free; Growth $24.99/mo (free at $12K/yr sales) | **$0.40 surcharge on every US order Oct 15, 2026 – Jan 17, 2027** | [Printful pricing](https://www.printful.com/pricing); [shipping](https://www.printful.com/shipping) |
| Temu / Shein | — | Not a supply channel for Shopify stores | US demand fell after de minimis; prices rose Apr 25, 2025 | [NBC DFW/CNBC](https://www.nbcdfw.com/news/business/money-report/shein-and-temu-see-u-s-demand-plunge-on-de-minimis-trade-loophole-closure/3856371/) |

Illustrative economics from an affiliate site: DSers/AliExpress ~60–80% gross margin but 5–15% refund rates from delays; Spocket US suppliers ~30–50% margin with 2–7 day shipping ([dropshipping.io](https://dropshipping.io/guides/dsers-vs-spocket/)).

**Default stack [heuristic]:** DSers Free/Advanced (AliExpress breadth) + CJ (free, API, US warehouses) + one US marketplace for winners needing 2–5 day delivery. Fixed cost ~$0–60/mo. Shopify Collective is an alternative for US-brand products with no inventory ([Shopify](https://www.shopify.com/blog/trending-products)).

---

## 2. Duties, DDP and the landed-cost formula

Canonical tariff tables live in [07 §3](07-legal-tax-and-unit-economics.md#3-import-duties-and-the-end-of-de-minimis). Operational points for the Supplier Agent:

- **Mail duty is no longer collected from the addressee on delivery**; a party with right of entry (owner/purchaser or licensed broker) files and pays under a bond. From **Jan 20, 2027**, formal entry or Entry Type 13 is required for mail goods subject to Section 301/232 duties ([mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/)).
- Express/air/ocean parcels ≤$800 use formal or informal entry (informal up to $2,500) (same).
- A rule effective **Jan 5, 2027** sets new requirements for **foreign importers of record** — relevant to China-based DDP shippers (same).
- Sellers are unsure whether Zendrop/Spocket/AutoDS China quotes include duty; replies say duty is bundled into the shipping line with carrier and fuel costs ([Reddit](https://www.reddit.com/r/dropshipping/comments/1rs3m52/dropshippers_using_zendrop_spocket_or_autods_when/)). Query per-SKU calculators (CJ's API supports this).
- 62% of US shoppers abandon over unexpected customs/tax charges ([AJOT](https://www.ajot.com/news/u.s-shoppers-speed-trust-and-transparency-now-decide-online-purchase)) — DDP is the only customer-acceptable model.

```
landed = product + DDP_shipping (incl. duty, broker, entry fees)
DDP sanity check (China): duty_portion ≥ (MFN + 12.5% + Section301_list_rate) × declared_value
   List 1–3 → ≥ (MFN + 37.5%) × value;  List 4A → ≥ (MFN + 20%) × value;  Section 232 goods → 232 rate replaces 12.5%
If quote fails check → flag "under-declaration risk", do not list
```

Low-COGS ($2–10) products see small absolute duty increases, but per-parcel entry overhead weighs on them proportionally more — favor bundles, higher AOV and US stock **[heuristic]**.

---

## 3. Supplier vetting scorecard

No authoritative, data-backed vetting standard exists. Guides agree on criteria — reviews, order volume, tenure, communication, samples, policies ([funnelish](https://funnelish.com/blog/dropshipping-suppliers); [getdropradar](https://www.getdropradar.com/blog/aliexpress-dropshipping-guide)) — not thresholds. Alibaba's response/on-time metrics are self-reported, not background verification. The thresholds below are **heuristic defaults**, anchored where possible to TikTok Shop's performance limits.

| Criterion | Weight | Pass / strong | Auto-reject |
|---|---|---|---|
| Store positive feedback / rating | 15 | ≥95% / ≥97%; product ≥4.6 | <92% or product <4.3 |
| Order volume / photo reviews | 10 | ≥500 orders & ≥50 reviews / ≥2,000 orders | <100 orders |
| Store age | 10 | ≥2 yrs / ≥4 yrs | <1 yr |
| Pre-sale response time | 10 | <24h / <6h, coherent English | No reply in 48h |
| Processing (order → carrier scan) | 15 | ≤2 business days / same day (TikTok 2-day dispatch clock) | >3 days |
| Delivery to US (quoted and tested) | 15 | ≤10 days China DDP / ≤5 days US warehouse | >15 days |
| Tracking quality | 10 | Updates on USPS/UPS/FedEx within 48h; ≥95% valid | Untrackable |
| Sample order | 10 | Matches listing; packaging survives; no supplier branding | Defect or mismatch |
| Written policies | 5 | Free reship/refund on loss/damage; photo defect claims | None |
| **Compliance gate** | — | UFLPA screen pass; CPC/GCC/FCC ID/MSDS as applicable; true declared value for DDP | Any fail |

**Ongoing monitoring:** defect refunds ≤2% (warn 3%, delist 5%) **[heuristic]**; late shipment ≤4% and valid tracking ≥95% (TikTok targets) ([cruva.com](https://cruva.com/blog/tiktok-shop-holiday-shipping-deadlines)). Re-score monthly. Data routes: AliExpress DS API, or providers `aliexpress-com/products/product|reviews`, `alibaba/retail/supplier` in the Firecrawl catalog.

---

## 4. Delivery expectations and platform standards

| Benchmark | Figure | Source |
|---|---|---|
| Abandon when delivery offer misses expectations | **66%** | [AJOT](https://www.ajot.com/news/u.s-shoppers-speed-trust-and-transparency-now-decide-online-purchase) |
| Abandon over unexpected customs/tax | **62%** | same |
| Abandon over slow delivery (Baymard, Oct 2026) | 20% | [Baymard](https://baymard.com/lists/cart-abandonment-rate) |
| Average cart abandonment | 70.22% | same |
| Where an estimate was shown and cart abandoned, estimate was ≥5 days | 64% **[older]** | [Tyche](https://www.tychesoftwares.com/42-of-online-shoppers-abandon-shopping-carts-due-to-delivery-dates/) |
| Anecdotal China shipping vs US | 28 days avg vs 2–7 days | [Reddit](https://www.reddit.com/r/onlineprofitkeys/comments/1qzc2rz/cj_dropshipping_vs_doba_2026_which_one_has_faster/) |

**TikTok Shop US standards (Dec 2026)** ([cruva.com](https://cruva.com/blog/tiktok-shop-holiday-shipping-deadlines); [Dropified](https://www.dropified.com/tiktok-shop-dropshipping/)): dispatch within **2 business days**; late-dispatch ≤4% target, >10% triggers Account Health deductions, volume limits and longer settlement; on-time delivery ≥80% weekly; valid tracking ≥95%; seller-fault cancellation ≤2.5%; delivered within 6 business days of Awaiting Shipment; no tracking within 5 business days = auto-cancel. TikTok's plan to force all sellers onto its logistics by Mar 31, 2026 was **reversed in Feb 2026**, though USPS labels must be bought through TikTok Shipping since Jan 1, 2026 ([Digiday](https://digiday.com/marketing/tiktok-halts-plan-to-end-independent-shipping-for-u-s-sellers-after-backlash/); [fbmfulfillment](https://fbmfulfillment.com/2026-tiktok-shop-fulfillment/)).

**Store-side rules:** show a delivery-date estimate and "duties included" on the PDP and at checkout; upload tracking to Shopify promptly. Long transit raises "item not received" disputes and Shopify reserve risk ([07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds)); Meta's customer feedback score can throttle ads for slow shipping ([04 §5](04-meta-ads-facebook-instagram.md)).

---

## 5. When to move to bulk, private label or a US 3PL

| Stage | Trigger [heuristic] | Action |
|---|---|---|
| Test | 0–~10 orders/day | Dropship; prefer US-warehouse SKUs or China DDP ≤12 days |
| Validated | ≥10–20 orders/day for 2+ weeks at target ROAS, refund ≤3% | Ask CJ/Zendrop for bulk quote into their US warehouse; custom packaging/inserts; samples for private-label tweaks |
| Scale | ≥250–500 orders/month on one SKU family, stable creative | Private label via sourcing agent or 1688/Alibaba factory; sea/air DDP or own IOR with a broker into a US 3PL; price at full duty stack + ~7.5 points headroom for the pending excess-capacity duty |

**Sourced inputs:**
- ShipBob 2026: **$975 setup, $275/mo minimum**, poor fit below ~500 units/mo ([deliverygroupinc](https://deliverygroupinc.com/blog/shipbob-pricing-2026), competitor-authored); fits ~250–50,000 DTC orders/mo, pick fee ~$0.35 merchant-reported ([3PL Insider](https://3plinsider.com/compare/shipbob-vs-stord)).
- Bulk duty: $10,000 List 3 ocean shipment ≈ **$4,197** duty and fees; List 4A ~$1,750 less ([Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026)).
- Ocean freight: Shanghai→LA ~$6,437/40ft (Drewry, Nov 26, 2026); Asia→USWC ~$7,500/FEU (Freightos, Dec 1, 2026); ~3–4× pre-crisis. **Chinese New Year Feb 6, 2027**; factories slow from mid-January (same).
- Branding anecdote: a $15 product rebranded at $50 made $3,000+ in month one ([dotcomengine](https://dotcomengine.com/zendrop-vs-autods/)).

Check HTS list membership (List 3 at 25% vs 4A at 7.5%) before choosing a product to private-label. A US 3PL warehouse may create sales-tax nexus and affect foreign-owner income tax ([07 §1–2](07-legal-tax-and-unit-economics.md)).

---

## 6. Supplier APIs the agent can call

| Supplier | API status | Key facts | Source |
|---|---|---|---|
| **CJdropshipping API 2.0** | Public, documented, sandbox | Auth: API key → `POST /authentication/getAccessToken` → header `CJ-Access-Token`; access and refresh tokens valid **180 days**; error 1600001 = expired, 1600003 = refresh invalid. **Success = HTTP 200 AND `code` 200/0** (ignore `message`). Sandbox via `isSandbox=1`. Order flow: `createOrderV2`/`V3` → confirm → parent order → `POST /pay/payBalanceV2` → `getOrderDetail` → `logistic/trackInfo` or `getOrderTrackHistory`. Proof of Delivery up to 100 orders/request. Product/stock and order/logistics webhooks; dispute API; freight calculation. Rate-limited with "points" rules | [CJ dev docs](https://developers.cjdropshipping.cn/en/api/start/development.html); [Orders sync](https://developers.cjdropshipping.com/en/api/start/Orders-Synchronization-Processing.html); [Shopping](https://developers.cjdropshipping.com/en/api/api2/api/shopping.html); [Logistics](https://developers.cjdropshipping.com/en/api/api2/api/logistic.html) |
| CJ recent additions | — | Nov 2025: storage info, inventory by product with sub-warehouse list. **Oct 26, 2026:** shipping methods by SKU, reachable countries per method, replaced-tracking lookup, API call logs. CJ tells AI/MCP-client developers to refresh docs and "MCP tool list" monthly (official MCP server unconfirmed) | [CJ API intro](https://developers.cjdropshipping.com/en/api/introduction.html) |
| CJ payment safety | — | CJ recommends creating orders **without auto-pay** (`payType` unset or 3) to see intercept reasons before paying | [CJ Shopping](https://developers.cjdropshipping.com/en/api/api2/api/shopping.html) |
| **AliExpress Open Platform (DS API)** | Requires approved developer app | Apply → choose services → pass simulation test; families: product, image, category, freight, order lookup (e.g., `aliexpress.trade.new.redefining.findorderbyid`). Third-party MCP connectors (PopMCP) need an app key | [AliExpress Open Platform](https://openservice.aliexpress.com/doc/doc.htm); [DS API](https://ds.aliexpress.com/dropshipping-api); [PopMCP](https://www.docs.popmcp.com/docs/integrations/aliexpress/) |
| Printful / Printify | Public REST APIs (well known) | Not detailed in notes | — |
| Zendrop, Spocket, AutoDS, DSers, Syncee | **No public order API found** | App-based; AutoDS links TikTok Shop by OAuth | [AutoDS Help](https://help.autods.com/en/articles/12699963-tiktok-shop-how-to-add-set-up-and-operate-your-store) |
| Read-only data | Providers | `aliexpress-com/products/*`, `www-1688-com/retail/*` (MOQ, price ladder), `alibaba/retail/*`, `hts-usitc-gov/tariff-schedule/search`, `dhs-gov/sanctions/search` (UFLPA) via Firecrawl catalog | [JustOneAPI](https://docs.justoneapi.com/en/api/aliexpress/) |

**Integration order [heuristic]:** (1) CJ API (sandbox first) for search, quote, order, pay, track, POD. (2) AliExpress DS API once approved. (3) Printful/Printify for POD. (4) App-only suppliers via human-approved workflows, with fulfillment/tracking written back through the Shopify Admin API ([06 §6](06-shopify-store.md)). Pair with HTS lookup and UFLPA screening. Keep keys in a secrets manager ([08 §4](08-ai-agent-architecture.md)).

---

## Open questions / gaps to verify

- Official pricing for Syncee, Doba, Wholesale2B, Modalyst, Faire (Faire generally does not support blind dropshipping).
- Number and location of CJ/Zendrop US warehouses in 2026.
- How CJ, Zendrop and AliExpress price DDP to the US after the July 2026 postal-entry change; 2026 transit times for ePacket/AliExpress Standard/CJPacket.
- CJ per-endpoint QPS/points quotas; whether CJ publishes an official MCP server.
- AliExpress DS API approval criteria, rate limits, and whether `aliexpress.ds.order.create` is open to new developers.
- ShipMonk pricing; sourcing-agent and 1688 agent commissions.
- Shopify Payments / Visa thresholds are covered in [07 §7](07-legal-tax-and-unit-economics.md#7-payments-reserves-and-chargeback-thresholds); Meta feedback-score thresholds remain unpublished.
- No data linking supplier rating/tenure to defect or chargeback outcomes.

## Sources

- dotcomengine Zendrop vs AutoDS — https://dotcomengine.com/zendrop-vs-autods/
- zobaer.me DSers vs AutoDS — https://zobaer.me/dsers-vs-autods/
- Spocket pricing — https://www.spocket.co/pricing
- Printify pricing — https://printify.com/pricing/ ; Printful pricing/shipping — https://www.printful.com/pricing ; https://www.printful.com/shipping
- CJdropshipping docs — https://developers.cjdropshipping.com/en/api/introduction.html ; https://developers.cjdropshipping.cn/en/api/start/development.html
- AliExpress DS Center / Open Platform — https://ds.aliexpress.com/ ; https://openservice.aliexpress.com/doc/doc.htm
- mfcova.com de minimis tracker — https://mfcova.com/resources/tariffs/de-minimis/
- Mavi International — https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026
- CRS R49481 — https://www.everycrsreport.com/reports/R49481.html
- AJOT — https://www.ajot.com/news/u.s-shoppers-speed-trust-and-transparency-now-decide-online-purchase
- cruva.com TikTok Shop deadlines — https://cruva.com/blog/tiktok-shop-holiday-shipping-deadlines
- Digiday TikTok shipping reversal — https://digiday.com/marketing/tiktok-halts-plan-to-end-independent-shipping-for-u-s-sellers-after-backlash/
- Baymard — https://baymard.com/lists/cart-abandonment-rate
- deliverygroupinc ShipBob — https://deliverygroupinc.com/blog/shipbob-pricing-2026 ; 3PL Insider — https://3plinsider.com/compare/shipbob-vs-stord
- DHS UFLPA Entity List — https://www.dhs.gov/uflpa-entity-list
- letstalkshop; dropshipping.io; alibestfinds; hackceleration; Reddit threads cited inline
