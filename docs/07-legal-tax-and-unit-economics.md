# Price for the full tariff stack or lose money

**Summary.** A US-facing dropshipping business in December 2026 runs under four constraints that did not all exist two years ago. First, **no parcel enters the US duty-free on value grounds**: the $800 de minimis exemption has been suspended for every country since **Aug 29, 2025**, CBP codified that suspension in June 2026, and a statute repeals it outright on **July 1, 2027**. Second, the Supreme Court struck down the IEEPA tariffs on **Feb 20, 2026**, but China-origin goods still carry Section 301 duties (25% on Lists 1–3, 7.5% on List 4A) plus a **12.5% "forced-labor" Section 301 duty in force since July 24, 2026**, and USTR proposed on Nov 25, 2026 to raise that layer further. Third, payment processors treat long delivery times as a risk signal, so new dropshipping stores should expect reserves of up to ~20% held for up to 120 days, and Visa's US excessive-dispute threshold fell to **1.5% on April 1, 2026**. Fourth, FTC rules make shipping-time promises legally binding and impose penalties of about **$53k per fake review**. The economic consequence is a simple rule: price each product at **≥3× fully landed cost (product + DDP shipping + duties)**, keep pre-ad contribution margin **≥40% (hard floor)**, and compute break-even ROAS per SKU. This file is the **canonical reference for tariffs, de minimis, payments thresholds and the unit-economics model**; other docs link here.

> **Not legal, tax, customs or accounting advice.** Research dated 2026-12-19. Get sign-off from a US CPA, a licensed customs broker and counsel before forming an entity, registering for sales tax, importing regulated goods, or running SMS programs. Items marked **[primary, not re-fetched]** cite an official page that the research session did not re-read; verify before acting.

**Labels used:** **[sourced]** = figure stated by the cited source · **[heuristic]** = researcher synthesis or practitioner rule of thumb, not validated · **[conflict]** = sources disagree, both shown.

## Key takeaways for the agent

- **Landed cost must include duties.** For a China-origin List 1–3 good the duty stack is **MFN + 25% + 12.5% ≈ 37.5% + MFN**; with 4% MFN plus customs fees that is about **42% of declared value** ([Mavi International](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026)). List 4A goods carry about **20% + MFN**.
- **Re-price all China-origin SKUs in January 2027** (exclusion lapse, US–China truce expiry, mail formal-entry requirement, Section 301 hearings) and again before **July 1, 2027**. Store every tariff figure with an "as-of" date.
- **Use DDP shipping only.** Customer-pays-duty (DDU) shipments drive refusals and chargebacks; 62% of US shoppers abandon purchases over unexpected customs or tax charges ([AJOT](https://www.ajot.com/news/u.s-shoppers-speed-trust-and-transparency-now-decide-online-purchase)).
- **Never under-declare value** to cut duty; that is customs fraud under 19 USC 1592 and the exposure falls on the importer of record.
- **Hard pricing gates:** retail ≥2.5× landed cost (minimum), ≥3× (target); pre-ad CM% ≥40% (reject below), ≥50% (target). Break-even ROAS = 1 ÷ CM%.
- **Dispute budget:** keep chargebacks **<0.5%** of transactions; Visa's acquirer "above standard" tier starts at 0.5% and Shopify says it holds merchants to a stricter standard than Visa/Mastercard.
- **Cash buffer:** hold roughly 20–30% of 120 days of revenue against a possible reserve **[heuristic]**.
- **Hard blocklist:** children's products (≤12 yrs), supplements/ingestibles, cosmetics with claims, medical/therapeutic devices, RF electronics without a verifiable FCC ID, loose batteries, e-cigarettes, weapons, CBD, and anything with a third-party brand/logo/character.
- **Foreign-owned LLC?** Calendar **Form 5472 every April 15**; missing it costs **$25,000 per form per year**.
- **Sales tax:** set an alert at ~80% of each state's economic-nexus threshold; Shopify Tax calculates but **does not file or remit**.

---

## 1. Business setup for US and non-US founders

A single-member LLC plus an EIN and a US business bank account is the standard setup. Non-resident founders commonly use Wyoming or Delaware; US residents usually form in their home state **[heuristic]**. The single most expensive item for a foreign owner is the annual **Form 5472 attached to a pro forma Form 1120**, due April 15, required whenever the LLC had any "reportable transaction" with its foreign owner — and funding the LLC's bank account with the owner's money counts ([CPA Practice Advisor, Aug 2026](https://www.cpapracticeadvisor.com/2026/08/05/protecting-non-resident-clients-from-the-25000-irs-form-5472-trap/188016/); [TaxesForExpats](https://www.taxesforexpats.com/articles/foreign-business/foreign-owned-single-member-llc.html)). The penalty is **$25,000 per form per year**, and in 2026 the form is still paper/fax-filed ([TaxesForExpats](https://www.taxesforexpats.com/articles/foreign-business/form-5472-penalty.html); confirm against [IRS Form 5472](https://www.irs.gov/forms-pubs/about-form-5472) **[primary, not re-fetched]**).

| Item | Rule / figure | Source |
|---|---|---|
| EIN without SSN/ITIN | File Form SS-4 by fax/mail, or by phone for international applicants; online application needs SSN/ITIN | [IRS](https://www.irs.gov/businesses/small-businesses-self-employed/employer-id-numbers) **[primary, not re-fetched]** |
| BOI reporting | FinCEN's March 2025 interim final rule exempts US-formed entities; only foreign-formed entities registered in a state still report | [FinCEN](https://www.fincen.gov/boi) **[primary, not re-fetched]** |
| Wyoming LLC | $100 filing + annual report from $60 | [Wyoming SOS](https://sos.wyo.gov/Business/Default.aspx) **[primary, not re-fetched]** |
| Delaware LLC | $110 filing + $300 annual LLC tax due June 1 | [Delaware](https://corp.delaware.gov/alt-entitytaxinstructions/) **[primary, not re-fetched]** |
| Banking | Mercury reportedly onboards eligible non-US founders | [TaxesForExpats](https://www.taxesforexpats.com/articles/foreign-business/business-bank-account-for-non-us-residents.html) |
| Resale certificates | Give the dropship supplier an SST or MTC certificate to avoid tax on the wholesale purchase; some states reject certificates from unregistered out-of-state retailers | [SST](https://www.streamlinedsalestax.org/Certificate-of-Exemption); [MTC](https://www.mtc.gov/uniform-sales-use-tax-exemption-resale-certificate/) **[primary, not re-fetched]** |

Whether a foreign-owned LLC owes federal income tax turns on effectively connected income (US office, staff, dependent agents, possibly US inventory) and treaty status; pure dropshipping with no US staff or inventory often has none, but this is fact-specific and a CPA question **[heuristic]**. Note that moving winners into a US 3PL (see [02-suppliers-and-fulfillment.md](02-suppliers-and-fulfillment.md)) may change this analysis.

**Setup checklist (human-executed; agents must not create accounts):** form LLC → registered agent → EIN → US bank account → home-state seller's permit if it has sales tax → local business license if required → product liability insurance (often $1–2M coverage **[heuristic]**) → Form 5472 reminder if foreign-owned.

---

## 2. Sales tax nexus and filing

After *South Dakota v. Wayfair* (2018), every sales-tax state applies an economic-nexus threshold, typically **$100k in sales** ([Supreme Court](https://www.supremecourt.gov/opinions/17pdf/17-494_j4el.pdf) **[primary, not re-fetched]**). The "or 200 transactions" alternative is disappearing: Illinois dropped it Jan 1, 2026, Kentucky Aug 1, 2026, Utah July 1, 2025 and Alaska Jan 1, 2025 ([Avalara](https://www.avalara.com/us/en/blog/2025/06/states-eliminating-economic-nexus-transaction-thresholds); [TaxCloud](https://taxcloud.com/sales-tax-radar/kentucky-economic-nexus-threshold-change-2026/); [VATCalc](https://www.vatcalc.com/united-states/us-illinois-end-transaction-nexus-threshold-sales-tax-2026/)). Counts of states still using the transaction test differ (about 15 jurisdictions per Avalara Apr 2026 and TaxCloud Oct 2026) **[conflict]** ([VATupdate](https://www.vatupdate.com/2026/10/02/states-drop-200-transaction-sales-tax-nexus-thresholds/)). California and Texas use $500k; New York uses $500k **and** 100 transactions; AK (local only), DE, MT, NH and OR have no statewide sales tax ([Sales Tax Institute](https://salestaxinstitute.com/resources/economic-nexus-state-guide)).

| Tool / channel | What it does | Cost | Source |
|---|---|---|---|
| Shopify Tax | Calculates tax and monitors nexus; **does not register, file or remit** | Free on first $100k US sales/yr, then 0.35% (0.25% Plus), reported caps $0.99/order and $5,000/yr | [Shopify Help](https://help.shopify.com/en/manual/taxes/shopify-tax/pricing) |
| Filing partners | Avalara, TaxJar, Kintsugi | ~$50–$300+/mo once multi-state **[heuristic]** | [Shopify Help](https://help.shopify.com/en/manual/taxes/shopify-tax) **[primary, not re-fetched]** |
| Shop app / shop.com | Shopify is marketplace facilitator since Jan 1, 2025 (not Online Store orders) | — | [Taxually](https://www.taxually.com/blog/does-shopify-collect-sales-tax) |
| TikTok Shop, Amazon, etc. | Marketplace collects/remits; ~27 of 46 facilitator jurisdictions still count marketplace sales toward your nexus | — | [TaxCloud](https://taxcloud.com/blog/sales-tax-nexus-by-state/); [Stripe](https://stripe.com/resources/more/marketplace-facilitator-laws) |

**Decision rules [heuristic]:** register in the home state (or any state with physical presence, including a 3PL warehouse) from day one; register elsewhere when trailing or current-year sales reach ~80% of the threshold; never collect tax without a permit; use Shopify Tax defaults for shipping taxability rather than hand-coding rules.

---

## 3. Import duties and the end of de minimis

This is the **canonical tariff section** for the knowledge base. [01-product-research.md](01-product-research.md) and [02-suppliers-and-fulfillment.md](02-suppliers-and-fulfillment.md) summarize it and link here. All figures are as of mid-December 2026; trade policy has changed roughly every 1–3 months since 2025, so the agent must refresh monthly from [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) or a broker page.

### De minimis is gone for every parcel, by order now and by statute from July 2027

| Date | Event | Source |
|---|---|---|
| May 2, 2025 | De minimis suspended for China/HK (E.O. 14256) | [Federal Register](https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other) |
| **Aug 29, 2025** | Suspended for **all countries**, commercial and postal (E.O. 14324); CBP ended Entry Type 86 | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/); [Bleckmann](https://www.bleckmann.com/resources/shipping-goods-to-the-us-heres-how-the-end-of-the-de-minimis-exemption-is-impacting-european-fashion-brands) |
| Feb 20, 2026 | SCOTUS strikes IEEPA tariffs; **de minimis suspension continues** (government argues it is removal of a privilege, not a tariff; contested in *Axle of Dearborn*) | [LACBA](https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959) |
| Feb 24, 2026 / Apr 9, 2026 | Suspension continued by executive order — E.O. 14388 (Feb 24) per mfcova; CRS lists the active action as 91 FR 17839 (Apr 9, 2026) **[reconciled: same continuation, cited by signing date vs. FR citation; verify]** | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/); [CRS R49481](https://www.everycrsreport.com/reports/R49481.html); [Ballotpedia](https://ballotpedia.org/Executive_Order:_Continuing_the_Suspension_of_Duty-free_De_Minimis_Treatment_for_All_Countries_(Donald_Trump,_2026)) |
| June 24, 2026 | CBP publishes rules codifying indefinite suspension (postal and non-postal), effective July 24, 2026 | [Federal Register 2026-12670](https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other); [2026-12669](https://www.federalregister.gov/documents/2026/06/24/2026-12669/indefinite-suspension-of-the-de-minimis-exemption-for-mail-shipments-and-new-postal-informal-entry) |
| July 24, 2026 | New postal informal-entry process; duty no longer collected from addressee on delivery | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| Sept 22, 2026 | Entry Type 13 (ACE informal mail entry) test begins | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| Oct 8, 2026 | CBP proposes "Low-Value Shipments" rule (comments closed Dec 7, 2026; not final) | [Federal Register 2026-20650](https://www.federalregister.gov/documents/2026/10/08/2026-20650/low-value-shipments) |
| **Jan 5, 2027** | New requirements for **foreign importers of record** (matters for China-based DDP shippers) | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| **Jan 20, 2027** | Formal entry or Entry Type 13 required for mail goods subject to chapter 99 (Section 301/232) duties | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/) |
| **July 1, 2027** | Statutory repeal of de minimis (Pub. L. 119-21 §70531(b), "One Big Beautiful Bill Act") | [mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/); [SupplyChain247](https://www.supplychain247.com/article/de-minimis-exemption-to-officially-end-in-2027-under-trumps-trade-bill) |

Entry mechanics: non-postal former de minimis shipments use informal entry (under $2,500, Type 11) or formal entry (≥$2,500) with all duties and fees applied ([LACBA](https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959); [ImportCostCalculator](https://www.importcostcalculator.com/de-minimis-800-rule.html)). The $100 bona fide gift exemption does not cover business parcels ([mfcova.com](https://mfcova.com/resources/tariffs/de-minimis/)). Scale of the change: about 1.4 billion packages entered under de minimis in 2024 ([Reuters](https://www.reuters.com/world/cbp-has-processed-nearly-24-mln-parcels-that-would-have-been-duty-free-since-us-2025-10-21/)). Assume the *Axle* litigation will **not** restore de minimis before July 2027 **[heuristic]**.

### The China duty stack after the IEEPA ruling

| Layer | Rate (as of Dec 1, 2026) | Status | Source |
|---|---|---|---|
| MFN (HTS base rate) | From 0%, per HTS code | In force | [USITC HTS](https://hts.usitc.gov/) |
| Section 301 Lists 1–3 | **25%** | In force | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026) |
| Section 301 List 4A | **7.5%** | In force | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026) |
| Section 301 strategic increases | 25–100% (EVs 100%, semiconductors/solar 50%, batteries, medical gloves); fully in force Jan 1, 2026 | In force | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026); [HSRates](https://hsrates.com/en/guides/us-tariffs-on-china-2026/) |
| Section 301 "forced labor" | **12.5%** for China (also Brazil, Vietnam); 10% for others among 60 economies; effective **July 24, 2026** (reported 91 FR 47318); exempt where Section 232 applies or for 471 annex products; no exclusion process; under CIT challenge but payable | In force | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026); [CRS R49481](https://www.everycrsreport.com/reports/R49481.html); [Portless](https://www.portless.com/blogs/section-301-tariffs-china) |
| Section 232 | 50%/25% on steel, aluminum, copper derivatives (10–50% range for derivatives); 25% upholstered furniture/cabinets; drones ≤25 kg 10–25%; drone components 10–25% from **Feb 9, 2027**; pharmaceuticals 10–100% | In force / scheduled | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026); [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) |
| Section 232 batteries investigation | Opened **Nov 2026**; rates TBD | Pending | [CRS R49481](https://www.everycrsreport.com/reports/R49481.html) |
| Section 301 "structural excess capacity" | Proposed **Nov 25, 2026**: 15–35% on 14 economies (China, Vietnam, India, Indonesia, Malaysia, Thailand, Cambodia, Bangladesh, Taiwan, Korea, Japan, EU; Mexico none). For China, up to **20%** on most goods, **replacing** the 12.5% forced-labor layer, with an alternative of up to 40%. Hearings from **Jan 25, 2027** | **Proposed, not in force** | [CRS R49481](https://www.everycrsreport.com/reports/R49481.html); [Troutman](https://www.troutman.com/insights/section-301-overcapacity-tariffs-ustr-puts-numbers-on-proposed-duties-for-14-economies/); [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026) |
| Section 122 10% global surcharge | Ran Feb 24 – **July 24, 2026**, then expired (some older sources say 15% **[conflict]**) | Expired | [Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026); [Landedcost](https://landedcost.co/blog/section-301-tariffs-china-2026-lists-rates) |
| IEEPA "fentanyl" and "reciprocal" | Struck down Feb 20, 2026 | Void; refunds under way | [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/02/supreme-court-strikes-down-ieepa-tariffs) |

**Worked stack [sourced]:** a List 3 good with 4% MFN pays about **42% of value** in total duty and fees (4% + 25% + 12.5% + MPF 0.3464% + HMF 0.125% on ocean); a $10,000 List 3 ocean shipment pays about **$4,197**, and the same goods on List 4A about $1,750 less ([Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026)). Penn Wharton estimated the effective US tariff rate on Chinese imports at **23.2%** in mid-2026 ([Customs-lookup](https://www.customs-lookup.com/tariff-changes/china-import-duty-stack/)), lower than the headline stack because product mix includes List 4A and exempt goods.

**Reconciliation note.** Note 01 described the forced-labor layer as "10–12.5% on 60 economies" and notes 02/07 as "12.5% on China"; both are correct — China's rate is 12.5%. Note 01 dated the excess-capacity hearings "January 2027"; notes 02 and CRS give **Jan 25, 2027**. Southeast Asia is named in the proposal, so shifting sourcing to Vietnam or Thailand is **not** a clean tariff escape.

**Open conflict — Section 301 exclusions.** Mavi/CRS (Dec 2026) say **178 Section 301 exclusions lapse Jan 9, 2027**, alongside the US–China truce expiring **Jan 10, 2027** unless renewed ([Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026); [CRS R49481](https://www.everycrsreport.com/reports/R49481.html)); earlier trade-advisory pages said China exclusions were set to expire **Nov 9, 2026** ([Argents](https://argents.com/section-301-tariffs-2026-guide/)). Treat Jan 9, 2027 (the newer source) as operative and verify.

### IEEPA refunds go only to the importer of record

The CIT ordered CBP on Mar 4, 2026 to reliquidate without IEEPA duties; refunds with interest flow through CBP's **CAPE** process in ACE (phase 1 opened Apr 20, 2026; phase 3 for finally liquidated entries Oct 6, 2026); a class was certified in *Freestyle World v. CBP* on Oct 8, 2026, and the government's appeal was pending at the Federal Circuit as of December ([Lawfold](https://lawfold.com/supreme-court-tariff-case-ruling-date/); [LACBA](https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959)). Running totals conflict **[conflict]**: $25.46B calculated by May 11, 2026 (LACBA), ~$122B certified by Sept 17 ([Mavi](https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026)), $128.4B certified by November ([UnbiasedHeadlines](https://unbiasedheadlines.com/fact-finders/tariff-refunds)), or ">75% of ~$166B" by early October (Lawfold). **Only the importer of record or its broker can claim**, and the 2-year CIT limitation period (28 USC 1581(i)) puts the earliest cutoffs around **Feb 2027**. In typical DDP dropshipping the supplier or its consolidator is the IOR, so the store **cannot** claim; if the operator ever paid duties as IOR, check CAPE before the deadline **[heuristic]**.

### Importer of record, DDP and fraud exposure

The IOR is legally responsible for classification, valuation and paying duties; a foreign IOR needs a US customs broker or agent and generally a continuous bond for formal entries ([CBP](https://www.cbp.gov/trade/basic-import-export/importer-exporter-tips) **[primary, not re-fetched]**). In DDP dropshipping the supplier bears that role, which limits the store's customs liability. Under-declaring value is customs fraud (19 USC 1592). A "DDP" quote too cheap to contain the duty implied by the stack above signals under-declaration risk — seizure, delay, or liability as foreign-IOR rules tighten on Jan 5, 2027 (see the DDP sanity check in [02-suppliers-and-fulfillment.md](02-suppliers-and-fulfillment.md)).

**Agent duty procedure [heuristic]:**
1. Look up the HTS code on [USITC HTS](https://hts.usitc.gov/) (a programmatic `hts-usitc-gov/tariff-schedule` provider exists in the Firecrawl catalog; verify before use).
2. Add MFN + applicable Section 301 list rate + 12.5% forced-labor (unless Section 232 applies) + any 232 rate.
3. Add broker/carrier entry fees (not well documented for parcels in 2026 — use the supplier's DDP quote).
4. Add a **tariff buffer of 10–20% of COGS** (note 01) or ~7.5 points of headroom for the pending excess-capacity rate (note 02) **[heuristic; use the larger for China-origin SKUs]**.
5. Record the as-of date; re-run monthly and on every policy event.

---

## 4. FTC rules that bind every listing and ad

| Rule | What it requires | Penalty / status | Source |
|---|---|---|---|
| Mail, Internet, or Telephone Order Merchandise Rule (16 CFR 435) | Reasonable basis for any stated ship time; ship within 30 days if none stated; delay-option notice and consent or refund if late; card refunds within one billing cycle (7 working days otherwise). The FTC enforces it against owners whose drop shippers fail to deliver | Civil penalties | [FTC](https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule) **[primary, not re-fetched]**; [FindLaw](https://www.findlaw.com/legalblogs/small-business/the-30-day-rule-holiday-shipping-to-customers/) |
| Consumer Reviews and Testimonials Rule (16 CFR 465), effective Oct 21, 2024 | Bans fake reviews (incl. AI-generated or from non-users), bought reviews, undisclosed insider reviews, review suppression, fake social indicators, sentiment-conditioned incentives | Up to **$53,088 per violation** (2025 inflation figure; sources range ~$51,744–$53,088). Warning letters to 10 companies Dec 22, 2025; first litigated case at motion-to-dismiss July 2026 | [Crowell](https://www.crowell.com/en/insights/client-alerts/keeping-it-real-ftc-targets-fake-reviews-in-first-consumer-review-rule); [Arnold & Porter](https://www.arnoldporter.com/en/perspectives/blogs/consumer-products-and-retail-navigator/2026/01/ftc-warning-letters-over-consumer-review-rule); [DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/07/ftcs-2026-enforcement-approach-to-fake-reviews-takes-shape-takeaways-for-companies) |
| Endorsement Guides (16 CFR 255, 2023) | Disclose material connections ("#ad", "Paid partnership") clearly in video/caption; advertiser liable for influencer claims and must monitor | — | [FTC](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) **[primary, not re-fetched]** |
| Made in USA (16 CFR 323) | Unqualified claim needs "all or virtually all" US content — effectively never allowed for China-sourced goods | Civil penalties | [FTC](https://www.ftc.gov/business-guidance/resources/complying-made-usa-standard) **[primary, not re-fetched]** |
| Deceptive Pricing Guides (16 CFR 233) | "Was $99, now $39" needs a genuine prior offer at $99 for a substantial period; fake timers and false scarcity are deceptive | — | [eCFR](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-233) **[primary, not re-fetched]** |
| Negative option / click-to-cancel | 2024 rule vacated by 8th Cir. July 8, 2025; FTC ANPRM March 2026; ROSCA and state auto-renewal laws still enforced | Rulemaking reopened | [Gibson Dunn](https://gibsondunn.com/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues/); [Jones Day](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses) |
| Junk fees | FTC rule covers only tickets and lodging, but California SB 478 and others require all-in pricing across sectors | — | [FTC](https://www.ftc.gov/news-events/news/press-releases/2024/12/federal-trade-commission-announces-bipartisan-rule-banning-junk-ticket-hotel-fees) **[primary, not re-fetched]** |

AI-specific advertising rules (FTC avatar Q&A, New York GBL §396-b synthetic-performer disclosure, California SB 1050) are covered canonically in [03-ai-video-creation.md](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules).

**Guardrails [heuristic]:** show delivery windows based on the supplier's actual 90th-percentile delivery time; auto-send Mail Order Rule delay notices when tracking slips; never generate customer reviews; disclose paid or AI UGC creators as endorsements; no fake strike-through prices or timers.

---

## 5. Product safety, regulated categories and IP

Dropshippers selling in the US are distributors/retailers and share liability.

| Regime | Trigger | Requirement | Source |
|---|---|---|---|
| CPSC / CPSIA | Children's products (ages ≤12) | CPSC-accepted third-party lab testing, Children's Product Certificate, tracking labels, lead (100 ppm) and phthalate limits; GCC for general-use products under a CPSC rule; **eFiling** of certificate data at entry (most products due July 2026 — confirm) | [CPSC](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Childrens-Product-Certificate); [CPSC eFiling](https://www.cpsc.gov/eFiling) **[primary, not re-fetched]** |
| FCC | Bluetooth/Wi-Fi/RF devices | Equipment authorization; intentional radiators need FCC ID | [FCC](https://www.fcc.gov/engineering-technology/laboratory-division/general/equipment-authorization) **[primary, not re-fetched]** |
| FDA / MoCRA | Cosmetics; supplements; devices with medical claims | Facility registration/listing (small businesses <~$1M exempt from that, not from safety/adverse-event duties); DSHEA labeling; LED masks, posture correctors, "pain relief" devices with therapeutic claims may be regulated devices | [FDA MoCRA](https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra) **[primary, not re-fetched]** |
| California Prop 65 | Listed chemicals (lead, BPA in cheap electronics/jewelry) | Clear and reasonable warning; <10 employees exempt but suppliers/retailers still sued; short-form rule transition from Jan 1, 2025 | [OEHHA](https://www.p65warnings.ca.gov/) **[primary, not re-fetched]** |
| Lithium batteries | Battery-powered goods | 49 CFR/IATA; USPS restricts loose cells — installed or packed-with-equipment only, labeled | [USPS Pub 52](https://pe.usps.com/text/pub52/pub52c3_026.htm) **[primary, not re-fetched]** |
| IP / counterfeits | Brand, logo, character, "inspired" goods | Lanham Act statutory damages up to $2M per mark per good (willful); Schedule-A asset freezes; CBP seizure; platform takedowns | [15 USC 1117(c)](https://www.law.cornell.edu/uscode/text/15/1117); [CBP IPR](https://www.cbp.gov/trade/priority-issues/ipr) **[primary, not re-fetched]** |
| Forced labor | Supplier on UFLPA Entity List | Import ban; screen supplier names | [DHS UFLPA list](https://www.dhs.gov/uflpa-entity-list) |

**Before launch, request from the supplier:** CPC/GCC (where applicable), FCC ID, MSDS and UN38.3 for batteries. The merged product blocklist used by the product-research agent is in [01-product-research.md](01-product-research.md).

---

## 6. Privacy, email and SMS

| Law | Applies when | Key duty | Source |
|---|---|---|---|
| CCPA/CPRA | ~$26.6M+ revenue, **or** buys/sells/shares PI of 100k+ CA consumers (pixel "sharing" counts), or 50%+ revenue from selling/sharing PI | "Do Not Sell or Share" link, honor Global Privacy Control | [CPPA](https://cppa.ca.gov/); [CA AG](https://oag.ca.gov/privacy/ccpa) **[primary, not re-fetched]** |
| Other state privacy laws | ~20 states (count not verified) | Opt-out of sale/share/targeted ads; universal opt-out signals | [IAPP tracker](https://iapp.org/resources/article/us-state-privacy-legislation-tracker/) **[primary, not re-fetched]** |
| TCPA (SMS) | Marketing texts via a platform | Prior express written consent; quiet hours; revoke "by any reasonable means" (April 2025); one-to-one consent rule vacated Jan 2025. **$500–$1,500 per text** | [FCC](https://www.fcc.gov/general/telemarketing-and-robocalls) **[primary, not re-fetched]** |
| CAN-SPAM | Commercial email | Honest headers/subjects, postal address, opt-out honored within 10 business days; up to $53,088 per email | [FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) **[primary, not re-fetched]** |

**Defaults [heuristic]:** use Shopify's Customer Privacy API or a US opt-out banner and configure pixels to respect GPC; SMS only through Klaviyo/Postscript/Attentive with double opt-in and stored consent logs; get counsel before SMS at scale (state mini-TCPAs such as Florida FTSA add risk).

---

## 7. Payments reserves and chargeback thresholds

This is the **canonical payments-risk section**; [06-shopify-store.md](06-shopify-store.md) covers Shopify plan fees.

Shopify applies **fixed reserves** (example: $1,000 for 120 days) or **percentage reserves** (example: 10% of each transaction for 120 days), triggered by unfulfilled orders, elevated chargebacks, high refund rates, **extended delivery timelines** and sudden volume surges ([Shopify Help – Reserves](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/reserves)). Shopify's risk reviews compare promised against actual delivery and state that chargeback rate is one of many signals, with Shopify holding merchants to a **higher standard than Visa and Mastercard's published thresholds** ([Shopify Help – Acceptable business practices](https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/acceptable-business-practices)). Merchants report **20% reserves attributed to dropshipping** and 120-day holds on new stores (anecdotal) ([Shopify Community](https://community.shopify.com/t/20-reserve-on-payouts-because-of-dropshipping/347340); [Shopify Community](https://community.shopify.com/t/why-is-shopify-holding-my-funds-for-120-days/246036/12)). During a payout hold customers can usually still check out, but payouts stop until resolved ([Shopify Help – Account holds](https://help.Shopify.com/en/manual/payments/shopify-payments/account-holds)).

| Threshold | Value | Source |
|---|---|---|
| Visa VAMP ratio | (TC40 fraud reports + TC15 disputes) ÷ settled transactions | [Visa fact sheet](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf) |
| Visa US "excessive" merchant | **1.5% from April 1, 2026** (was 2.2%), min. 1,500 counted events/month; Sift cites **0.9%** and ~$10/event fees **[conflict]** | [Merchant Risk Council](https://merchantriskcouncil.org/learning/resource-center/member-news/blog/2026/stricter-vamp-ratio-thresholds-are-now-in-effect-heres-how-to-stay-compliant); [Checkout.com](https://support.checkout.com/hc/en-us/articles/26990138066450-Update-to-the-Visa-Acquirer-Monitoring-Program-VAMP); [Sift](https://sift.com/blog/visas-vamp-dispute-threshold-changes-and-what-you-can-do-to-prepare/) |
| Visa acquirer "above standard" | From 0.5%; RDR-resolved disputes excluded | [Merchant Risk Council](https://merchantriskcouncil.org/learning/resource-center/member-news/blog/2026/stricter-vamp-ratio-thresholds-are-now-in-effect-heres-how-to-stay-compliant) |
| Mastercard ECM / High ECM | 100+ chargebacks and 1.5% / 300+ and 3% per month | [Mastercard rules](https://www.mastercard.us/content/dam/public/mastercardcom/na/global-site/documents/SPME-Manual.pdf) **[primary, not re-fetched]** |
| Shopify Payments chargeback fee | $15 | [Shopify Pricing](https://www.shopify.com/pricing) **[verify]** |
| Stripe / PayPal standard | 2.9% + 30¢ / ~3.49% + 49¢ | [Stripe](https://stripe.com/pricing); [PayPal](https://www.paypal.com/us/business/paypal-business-fees) **[primary, not re-fetched]** |

**Operating thresholds for the agent [heuristic]:** chargeback rate target <0.5% (alert at 0.4%); refund rate modeled at 3–10%; tracking uploaded within 48 hours; refund fast rather than fight weak disputes; add alerts (Visa RDR, Ethoca/Verifi via apps such as Chargeflow) and 3DS for high-risk orders; ramp ad spend gradually to avoid "volume surge" reviews; pay suppliers from a separate float, not same-day payouts; keep a reserve buffer of ~20–30% of 120 days of revenue.

---

## 8. Unit economics model and pricing rules

This is the **canonical economics model** used by every agent. Break-even ROAS = 1 ÷ contribution margin before ads; break-even CPA = contribution per order ([Copyfy](https://www.copyfy.io/en/blog/calculate-break-even-roas); [Market Correct](https://mrktcorrect.com/blog/break-even-roas-calculator); [Dropified calculator](https://www.dropified.com/break-even-roas-calculator/)). A 40% margin breaks even at 2.5×, 25% at 4×, 60% at 1.67×.

```
P   = retail price (incl. shipping charged to customer)
C   = supplier product cost
S   = supplier DDP shipping to US customer (should already contain duty)
D   = duties = declared value × tariff stack (only if NOT already in S)
F   = payment fee = P × 2.9% + $0.30        (Shopify Payments, Basic plan)
T   = Shopify Tax fee = P × 0.35%           (only after $100k US sales/yr)
A   = apps/tools per order = monthly SaaS ÷ monthly orders
R   = refund/chargeback allowance = P × refund_rate + $15 × chargeback_rate
X   = marketplace fees (TikTok Shop: referral 6–8% + affiliate 10–20%)  — 0 for Shopify web orders
CM  = P − (C + S + D + F + T + A + R + X)   # contribution before ads
CM% = CM / P
Break-even ROAS = 1 / CM%            Break-even CPA = CM
Target ROAS for net margin m:  ROAS_t = 1 / (CM% − m)
Min. daily Meta budget to exit learning ≈ target CPA × 50 / 7
Blended MER = Shopify revenue / total ad spend (source of truth for TikTok & multi-channel)
Net profit/month = orders × (CM − actual CPA) − fixed costs
```

**Worked example (inputs are assumptions, from note 07):**

| Item | Value |
|---|---|
| Retail price P | $39.99 |
| Product cost C | $8.00 |
| DDP shipping S | $6.00 |
| Duties D (~37.5% on $8, if not in S) | $3.00 |
| Payment fee F | $1.46 |
| Apps A | $1.00 |
| Refund/chargeback allowance R (5%) | $2.00 |
| **Contribution CM** | **$18.53 (46.3%)** |
| Break-even ROAS / CPA | 2.16× / $18.53 |
| ROAS for 15% net margin | ≈3.2× |

Landed cost here is $17, so price = 2.35× landed. At 2× landed ($34) CM% falls to about 37% and break-even ROAS rises to ~2.7×.

### Reconciled pricing rule

The notes gave three overlapping rules — "≥3× landed, CM ≥50%" (note 01), "2.5–3.5× landed for 40–50% CM" (note 07) and "2.5–3× markup, BE-ROAS 1.3–1.6" (note 04, which used product + shipping without duties). Normalized to a **duty-inclusive landed cost**, they collapse into one rule:

| Metric | Reject | Watch | Target |
|---|---|---|---|
| Retail ÷ landed cost (C+S+D) | <2.5× | 2.5–3× | **≥3×** (≥4× ideal) |
| CM% before ads | **<40%** | 40–50% | **≥50%** |
| Break-even ROAS | >2.5 | 2.0–2.5 | **≤2.0** |
| Retail price | <$20 unless bundled | $20–25 | $25–80 sweet spot |
| AOV | — | $35–50 | ≥$50–60 via bundles **[heuristic]** |

Why the bar is high: the Triple Whale Meta panel (36.5k brands, Dec 2025–Nov 2026) shows a **median ROAS of 1.89** and median CPA of $40.10 ([Triple Whale](https://www.triplewhale.com/blog/facebook-ads-benchmarks)). Other vendor panels put median Meta DTC ROAS at 2.55–2.70 ([TopGrowth](https://topgrowthmarketing.com/dtc-ecommerce-benchmarks/roas-benchmarks/); [EightX](https://eightx.co/blog/average-ecommerce-roas-by-vertical-2026)) **[conflict — use 1.89 as the conservative prior; it is the larger, more recent panel]**. A product with break-even ROAS above ~2 is fighting the median. Dropshipping margins are typically 15–35% vs 30–60% for owned inventory ([ROIChecker](https://www.roichecker.com/en/guides/cpa/dropshipping)); one guide claims an average dropshipping break-even ROAS of 3.2× without methodology ([EarnifyHub](https://earnifyhub.com/blog/dropshipping/dropshipping-roas-benchmarks)). TikTok revenue is under-captured by the site pixel, so judge it on blended MER or holdouts ([TrendTrack](https://www.trendtrack.io/blog-post/what-is-the-average-roas-for-tiktok-ads)).

### Starting budget [heuristic]

| Line | Monthly / per-test |
|---|---|
| Shopify Basic | $29–39/mo ([Shopify Pricing](https://www.shopify.com/pricing)) |
| Domain | ~$15/yr |
| Apps | $50–200/mo |
| Product research tools | $70–200/mo (see [01](01-product-research.md)) |
| AI video/creative tools | $30–150/mo (see [03](03-ai-video-creation.md)) |
| Ad tests | $30–100/day per product for 3–7 days (see [04](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules)) |
| **Test 3–5 products** | **~$1,000–3,000** |
| **Robust run incl. reserve buffer** | **~$5,000–10,000** |

The oft-quoted "90% of dropshipping stores fail" has no rigorous primary source; treat it as anecdotal.

---

## Open questions / gaps to verify

- Federal Register text of the July 2026 12.5% Section 301 action (91 FR 47318) and CBP CSMS guidance were not read directly.
- Section 301 exclusion expiry: Nov 9, 2026 vs Jan 9, 2027 (above).
- Outcome of Jan 25, 2027 excess-capacity hearings; renewal of the US–China truce (Jan 10, 2027); Section 232 battery rates.
- Exact duty methodology for interim postal entries and typical per-parcel broker/carrier fees in 2026.
- Visa VAMP merchant threshold (1.5% vs 0.9%) — check the acquirer agreement.
- 2026 inflation-adjusted FTC civil penalty figure; current FinCEN BOI status; Form 5472 penalty changes.
- PayPal 2026 hold policy for new sellers; Shopify Payments US eligibility and payout timing.
- Whether TikTok Shop orders synced to Shopify count toward the Shopify Tax $100k threshold.
- CPSC eFiling effective date and any delay; current list of state privacy laws.
- No verified 2026 data on dropshipping CPA by platform or refund rates by category.

## Sources

- CRS R49481 (Dec 18, 2026) — https://www.everycrsreport.com/reports/R49481.html
- Mavi International, US tariffs on China Dec 2026 — https://www.imavi.co/industry-updates/us-tariffs-on-china-december-2026
- Marine Forwarding de minimis tracker — https://mfcova.com/resources/tariffs/de-minimis/
- Federal Register 2026-12670, 2026-12669, 2026-20650 — https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other ; https://www.federalregister.gov/documents/2026/06/24/2026-12669/indefinite-suspension-of-the-de-minimis-exemption-for-mail-shipments-and-new-postal-informal-entry ; https://www.federalregister.gov/documents/2026/10/08/2026-20650/low-value-shipments
- LACBA / Los Angeles Lawyer — https://lacba.org/?pg=LosAngelesLawyerMagazine&pubAction=viewIssue&pubIssueID=69892&pubIssueItemID=465959
- Troutman on excess-capacity proposal — https://www.troutman.com/insights/section-301-overcapacity-tariffs-ustr-puts-numbers-on-proposed-duties-for-14-economies/
- Holland & Knight; McDermott; Lawfold; Flexport; Norton Rose Fulbright (IEEPA ruling and refunds)
- Portless; Landedcost; Argents; HSRates; Customs-lookup; Tariffstool (Section 301 summaries)
- Shopify Help: Reserves; Acceptable business practices; Account holds; Shopify Tax pricing
- Visa VAMP fact sheet; Merchant Risk Council; Checkout.com; Sift; Mastercard SPME manual
- FTC: Mail Order Rule guide; 16 CFR 465; Endorsement Guides; Made in USA; 16 CFR 233; CAN-SPAM guide
- Crowell; Benesch; Arnold & Porter; DLA Piper; Gibson Dunn; Jones Day
- CPSC; FCC; FDA MoCRA; OEHHA Prop 65; USPS Pub 52; 15 USC 1117; CBP IPR; DHS UFLPA
- CPPA; CA AG CCPA; IAPP; FCC TCPA
- Avalara; TaxCloud; VATCalc; VATupdate; Sales Tax Institute; Taxually; Stripe marketplace facilitator
- CPA Practice Advisor; TaxesForExpats; IRS; FinCEN; Wyoming SOS; Delaware
- Triple Whale Facebook benchmarks; TopGrowth; EightX; ROIChecker; Copyfy; Market Correct; Dropified; EarnifyHub; TrendTrack
- AJOT consumer survey — https://www.ajot.com/news/u.s-shoppers-speed-trust-and-transparency-now-decide-online-purchase
