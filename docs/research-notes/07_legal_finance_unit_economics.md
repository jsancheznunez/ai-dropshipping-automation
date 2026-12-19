# Legal, Regulatory, Tax, Financial & Unit Economics for a US-Facing Dropshipping Business (as of Dec 2026)

> **Not legal, tax, or accounting advice.** These notes are meant for an AI "finance & compliance agent". Before forming an entity, registering for tax, importing regulated goods, or running SMS/email programs, the operator should get sign-off from a US CPA, a customs broker, and counsel.
> **Source-quality legend:** Most rapidly changing items (tariffs, de minimis, VAMP, nexus) were checked in this session (Dec 2026) and are cited inline. Items tagged **[primary, not re-fetched]** cite the official page from background knowledge. The URL is the authoritative page, but this session did not re-read its text, so the agent should verify those figures before acting on them. Several trade/tariff pages found carry dates that disagree with each other. Those cases are flagged.

---

## 1. Business setup: LLC formation, non-US founders, EIN/ITIN, banking, licenses, resale certificates

### Takeaway
A single-member LLC (commonly Wyoming or Delaware for non-residents, or the home state for US residents) plus an EIN and a US business bank account is the standard setup. Foreign owners carry an extra annual compliance burden: Form 5472 plus a pro forma 1120, with a $25,000 penalty for missing it. Since March 2025, FinCEN BOI reporting no longer applies to US-formed LLCs.

### Cited Findings
- A foreign-owned single-member LLC must attach Form 5472 to a pro forma Form 1120 by April 15 each year if it had any "reportable transaction" with its foreign owner. Funding the LLC's bank account with the owner's own money counts as one. — [CPA Practice Advisor, Aug 2026](https://www.cpapracticeadvisor.com/2026/08/05/protecting-non-resident-clients-from-the-25000-irs-form-5472-trap/188016/); [TaxesForExpats](https://www.taxesforexpats.com/articles/foreign-business/foreign-owned-single-member-llc.html)
- The penalty for failing to file Form 5472 is $25,000 per form per year. Secondary sources say it has no statutory maximum for continued failure. In 2026 the form is still paper/fax-filed rather than e-filed. — [TaxesForExpats – Form 5472 penalty](https://www.taxesforexpats.com/articles/foreign-business/form-5472-penalty.html); [GlobalSolo](https://www.globalsolo.global/blog/what-happens-if-you-miss-form-5472-non-resident-llc) (secondary; confirm against [IRS Form 5472 instructions](https://www.irs.gov/forms-pubs/about-form-5472) **[primary, not re-fetched]**)
- Mercury reportedly supports eligible non-US founders without requiring US citizenship or residence. US banks report account-holder information to the IRS. — [TaxesForExpats – bank accounts for non-residents (2026)](https://www.taxesforexpats.com/articles/foreign-business/business-bank-account-for-non-us-residents.html)
- A non-US person without an SSN or ITIN can get an EIN by filing Form SS-4 (by fax or mail, or by phone for international applicants). The online EIN application requires an SSN or ITIN. — [IRS – Employer ID Numbers](https://www.irs.gov/businesses/small-businesses-self-employed/employer-id-numbers) **[primary, not re-fetched]**
- BOI reporting: FinCEN's March 2025 interim final rule exempts entities created in the US ("domestic reporting companies") and their beneficial owners from BOI reporting. Only foreign-formed entities registered to do business in a US state must still report. — [FinCEN BOI page](https://www.fincen.gov/boi) **[primary, not re-fetched; no 2026 update was confirmed this session]**
- Typical state fees: a Wyoming LLC costs $100 to file plus an annual report of at least $60. A Delaware LLC costs $110 to file plus a $300 annual LLC tax due June 1. — [Wyoming SOS](https://sos.wyo.gov/Business/Default.aspx); [Delaware Division of Corporations – LLC tax](https://corp.delaware.gov/alt-entitytaxinstructions/) **[primary, not re-fetched]**
- Resale/exemption certificates: when a supplier ships direct to a customer, the retailer can give the supplier a resale certificate to avoid being charged tax on the wholesale purchase. Multistate forms are the SST Certificate of Exemption and the MTC Uniform Sales & Use Tax Certificate, though not every state accepts the MTC form. In some states an unregistered out-of-state retailer cannot issue a valid certificate, so the drop-shipper may charge sales tax. — [Streamlined Sales Tax – exemption certificate](https://www.streamlinedsalestax.org/Certificate-of-Exemption) ; [MTC Uniform Certificate](https://www.mtc.gov/uniform-sales-use-tax-exemption-resale-certificate/) **[primary, not re-fetched]**

### Inferences
- Default recommendation for a non-US founder is a Wyoming or New Mexico/Delaware SMLLC, a registered agent, an EIN via SS-4, Mercury or Wise Business, and a calendar reminder for Form 5472 every April 15. That reminder is the single most expensive item to miss.
- Whether a foreign-owned LLC owes US federal income tax depends on effectively connected income: a US office, staff, dependent agents, or possibly US inventory or warehouses. It also depends on treaty status. This is a CPA question. Pure dropshipping from abroad, with no US staff or inventory, often has no ECI, but this is fact-specific.
- Local business licenses vary by city and county. Many home-based online sellers need a general business license or a seller's permit in their home state if it has a sales tax.

### Gaps
- No 2026 primary confirmation of the FinCEN BOI status or of any change to the Form 5472 penalty amount.
- Mercury's and Wise's current onboarding rules for specific countries were not verified. Both change frequently.

---

## 2. Sales tax: Wayfair nexus, thresholds, Shopify Tax, marketplace facilitators

### Takeaway
After *South Dakota v. Wayfair* (2018), every state with a sales tax uses an economic nexus threshold, typically $100k in sales. The "or 200 transactions" test is disappearing: Illinois dropped it effective Jan 1, 2026, Kentucky effective Aug 1, 2026, and Utah and Alaska in 2025. Shopify Tax calculates tax for free on the first $100k of US sales each year, then charges 0.35%. It does **not** file or remit returns. Marketplaces such as TikTok Shop collect and remit tax on their own orders.

### Cited Findings
- *South Dakota v. Wayfair, Inc.*, 585 U.S. 162 (2018), allows states to require remote sellers with no physical presence to collect sales tax. — [Supreme Court opinion](https://www.supremecourt.gov/opinions/17pdf/17-494_j4el.pdf) **[primary, not re-fetched]**
- Illinois removed the 200-transaction test effective Jan 1, 2026, leaving a $100k-only threshold. Kentucky did the same effective Aug 1, 2026 (HB 757), with $100k in gross sales in the current or prior year. Utah did so effective July 1, 2025, and Alaska (ARSSTC) on Jan 1, 2025. — [Avalara](https://www.avalara.com/us/en/blog/2025/06/states-eliminating-economic-nexus-transaction-thresholds); [TaxCloud – Kentucky](https://taxcloud.com/sales-tax-radar/kentucky-economic-nexus-threshold-change-2026/); [VATCalc – Illinois](https://www.vatcalc.com/united-states/us-illinois-end-transaction-nexus-threshold-sales-tax-2026/)
- Counts of states that still use a 200-transaction alternative disagree. Avalara (Apr 2026) says 15 states plus PR and DC still use "$100k or 200 transactions". TaxCloud (Oct 2026) says 15 jurisdictions. Kentucky's August change lowers either count. — [Avalara](https://www.avalara.com/us/en/blog/2025/06/states-eliminating-economic-nexus-transaction-thresholds); [VATupdate Oct 2026](https://www.vatupdate.com/2026/10/02/states-drop-200-transaction-sales-tax-nexus-thresholds/); [Sales Tax Institute chart](https://salestaxinstitute.com/resources/economic-nexus-state-guide)
- Higher thresholds exist: California and Texas use $500k, and New York uses $500k **and** 100 transactions. Five states have no statewide sales tax: AK (local only, via ARSSTC), DE, MT, NH, and OR. — [Sales Tax Institute chart](https://salestaxinstitute.com/resources/economic-nexus-state-guide)
- Shopify Tax pricing: calculation is free on the first $100,000 of US sales per calendar year. After that, a 0.35% fee applies to orders where tax is calculated (0.25% on Plus), with reported caps of $0.99 per order and $5,000 per year. Sales from connected channels count toward the $100k; imported orders do not. — [Shopify Help – Shopify Tax pricing](https://help.shopify.com/en/manual/taxes/shopify-tax/pricing); [Shopify Community](https://community.shopify.com/t/clarification-on-automatic-tax-application-and-100-000-threshold-for-shopify-tax/283178)
- Shopify Tax monitors nexus and alerts the merchant, but the merchant must register with each state and file. Filing is done through partners such as Avalara, TaxJar, or Kintsugi, or manually. — [Shopify Help – Shopify Tax](https://help.shopify.com/en/manual/taxes/shopify-tax) **[primary, not re-fetched]**
- Since Jan 1, 2025, Shopify itself collects, remits, and files tax as the marketplace facilitator on **Shop app/shop.com** orders. This does not apply to Online Store orders. — [Taxually](https://www.taxually.com/blog/does-shopify-collect-sales-tax)
- Marketplace facilitators (Amazon, Etsy, eBay, Walmart, TikTok Shop) collect and remit tax on marketplace orders. About 27 of 46 facilitator-law jurisdictions still count marketplace sales toward the seller's own nexus threshold. — [TaxCloud](https://taxcloud.com/blog/sales-tax-nexus-by-state/) (vendor; verify state by state); [Stripe – marketplace facilitator laws](https://stripe.com/resources/more/marketplace-facilitator-laws)

### Inferences
- When to register: register in the home state, or any state with physical presence, from day one. Register in other states when trailing or current-year sales approach the threshold. Shopify's nexus dashboard is the trigger, so the agent should set an alert at around 80% of each threshold. Collecting tax without a permit is illegal in most states.
- Tax treatment of shipping charges varies by state. Use Shopify Tax's defaults and do not hand-code rules.
- Budget: Shopify Tax is roughly 0.35% of revenue above $100k, plus about $50–$300+ per month for a filing service once registered in multiple states.

### Gaps
- No authoritative statement on whether TikTok Shop orders synced into Shopify count toward the Shopify Tax $100k fee threshold.
- No single primary list of all 2026 state thresholds was verified. Use each state's DOR site.

---

## 3. Import/customs: de minimis end, China tariffs, IEEPA ruling, importer of record

### Takeaway
The $800 de minimis exemption **is suspended for all countries**: China and HK since May 2, 2025, and globally since Aug 29, 2025. CBP codified the indefinite suspension in June 2026, and the statutory repeal takes effect July 1, 2027. In *Learning Resources v. Trump* (Feb 20, 2026), the Supreme Court struck down the IEEPA tariffs 6-3, and IEEPA duties are being refunded to **importers of record**. China-origin goods still face Section 301 duties of 25% on Lists 1–3 and 7.5% on List 4A, plus a new 12.5% Section 301 "forced labor" duty from July 24, 2026, Section 232 duties, and MFN duties. A typical stack for consumer goods is about 37.5% plus MFN. Every parcel now needs formal or informal entry with duties paid, so DDP shipping from the supplier is essential.

### Cited Findings
**De minimis**
- E.O. 14256 suspended duty-free de minimis for China and HK from May 2, 2025. E.O. 14324 suspended it for all countries from Aug 29, 2025. On June 24, 2026, CBP published rules codifying the indefinite suspension, one for postal and one for non-postal shipments. — [Federal Register – non-postal suspension (2026-12670)](https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other); [Federal Register – mail/postal informal entry (2026-12669)](https://www.federalregister.gov/documents/2026/06/24/2026-12669/indefinite-suspension-of-the-de-minimis-exemption-for-mail-shipments-and-new-postal-informal-entry)
- Statutory termination of de minimis takes effect July 1, 2027 under the 2025 budget reconciliation law ("One Big Beautiful Bill Act"). — [Forceget](https://forceget.com/blog/de-minimis-exemption/) (secondary); legislation text not re-fetched
- Non-postal low-value shipments generally enter as informal entry Type 11, with all duties, taxes, and fees applied. Postal shipments use an interim postal process. — [ImportCostCalculator](https://www.importcostcalculator.com/de-minimis-800-rule.html); [Tariffstool](https://www.tariffstool.com/guides/de-minimis-exemption-ended-2026) (secondary)
- CBP proposed a "Low-Value Shipments" rule on Oct 8, 2026, with comments due Dec 7, 2026. It was not final as of this research. — [Federal Register 2026-20650](https://www.federalregister.gov/documents/2026/10/08/2026-20650/low-value-shipments); [CBP Customs Bulletin Vol 60 No 33](https://www.cbp.gov/sites/default/files/2026-10/26_1021_vol_60_no_33_complete.pdf)

**IEEPA Supreme Court ruling & refunds**
- On Feb 20, 2026, in *Learning Resources, Inc. v. Trump*, the Court held 6-3 that "IEEPA does not authorize the president to impose tariffs". This struck down the "reciprocal" and fentanyl/immigration tariffs, and the case was remanded to the CIT. — [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/02/supreme-court-strikes-down-ieepa-tariffs); [McDermott](https://www.mcdermottlaw.com/insights/the-supreme-courts-decision-on-ieepa-tariffs-what-the-court-decided-and-what-it-means-for-importers/); [Penn Wharton Budget Model](https://budgetmodel.wharton.upenn.edu/p/2026-02-20-supreme-court-tariff-ruling/)
- On Mar 4, 2026 the CIT ordered CBP to liquidate or reliquidate entries without IEEPA duties. CBP's "CAPE" refund process opened Phase 3 for finally liquidated entries on Oct 6, 2026. On Oct 8, 2026 a class was certified in *Freestyle World v. CBP* covering duties paid Feb 1, 2025 to Feb 19, 2026. The government's appeal of the broad refund order was pending at the Federal Circuit as of Dec 2026. — [Lawfold (updated Dec 2026)](https://lawfold.com/supreme-court-tariff-case-ruling-date/); [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/20f2de87/potential-refunds-us-supreme-court-overturns-ieepa-tariffs); [Flexport](https://www.flexport.com/blog/the-supreme-courts-ieepa-tariff-ruling-next-steps-potential-refunds-and/)
- **Refunds go to the importer of record, not to parties who reimbursed the IOR or to consumers.** The CIT statute of limitations (28 USC 1581(i)) is 2 years, so the earliest cutoffs fall around Feb 2027. — [Lawfold](https://lawfold.com/supreme-court-tariff-case-ruling-date/)
- Refund totals conflict between sources. One reports ">75% of about $166B refunded with interest by early Oct 2026". Another reports "$128.4B certified incl. interest as of Nov". — [Lawfold](https://lawfold.com/supreme-court-tariff-case-ruling-date/); [UnbiasedHeadlines](https://unbiasedheadlines.com/fact-finders/tariff-refunds) (secondary; figures conflict)

**Current China tariff stack (post-IEEPA)**
- A Section 122 balance-of-payments surcharge, reported at 10% (some older sources say 15%), ran roughly Feb 24 to July 24, 2026, when its 150-day statutory limit expired. — [Landedcost](https://landedcost.co/blog/section-301-tariffs-china-2026-lists-rates); [Customs-lookup](https://www.customs-lookup.com/tariff-changes/china-import-duty-stack/) (secondary; rate conflict noted)
- USTR imposed a new **12.5% Section 301 duty on Chinese goods**, citing China's failure to prohibit imports of forced-labor goods. It was announced July 23 and effective July 24, 2026, reportedly at 91 FR 47318, and it stacks on top of the 2018–19 Section 301 duties. Goods covered by Section 232 are generally exempt from it. — [Portless](https://www.portless.com/blogs/section-301-tariffs-china); [Landedcost](https://landedcost.co/blog/section-301-tariffs-china-2026-lists-rates); [Argents](https://argents.com/section-301-tariffs-2026-guide/) (secondary; verify the FR notice)
- Legacy Section 301 rates remain: 25% on Lists 1–3, 7.5% on List 4A, and higher strategic rates (100% on EVs, 50% on semiconductors and solar). Section 232 steel and aluminum duties are 50%. Existing China exclusions were set to expire Nov 9, 2026. — [HSRates](https://hsrates.com/en/guides/us-tariffs-on-china-2026/); [Customs Broker USA](https://customsbrokerusa.com/section-301-tariffs-china-2026-rate-guide/); [Argents](https://argents.com/section-301-tariffs-2026-guide/)
- Illustrative stack: about 37.5% for List 1–3 goods (MFN + 12.5% + 25%), or about 20% plus MFN for List 4A goods (12.5% + 7.5%). Penn Wharton estimated the effective US tariff rate on Chinese imports at 23.2% in mid-2026. — [Tariffstool](https://www.tariffstool.com/guides/china-tariff-rate); [Customs-lookup](https://www.customs-lookup.com/tariff-changes/china-import-duty-stack/)

**Importer of record**
- The IOR is legally responsible for correct classification and valuation and for paying duties. A non-resident (foreign) IOR is allowed but needs a US customs broker or agent, and a continuous bond is generally required for formal entries. — [CBP – Importing into the US guide](https://www.cbp.gov/trade/basic-import-export/importer-exporter-tips) **[primary, not re-fetched]**

### Inferences
- In a typical dropshipping DDP setup (AliExpress Choice, CJ, Zendrop, and similar), the supplier or its consolidator/forwarder is the IOR and builds duties into the shipping price. The Shopify store is then not the IOR. That limits the store's customs liability, but it also means **the store cannot claim IEEPA refunds** paid by that supplier. If the store paid DDU duties as IOR, it may be eligible.
- Avoid DDU/DAP shipping, where the customer pays duties on delivery. It drives refusals, chargebacks ("not as described / unexpected fee"), and refund costs.
- Agent rule of thumb: landed cost = product + shipping + (declared value × tariff stack) + broker/handling fees. Recheck HTS-specific rates on the [USITC HTS](https://hts.usitc.gov/) before each product launch. Under-declaring value to reduce duty is customs fraud (19 USC 1592), and the penalty exposure falls on the IOR.
- The policy remains volatile: the Federal Circuit appeal, new Section 301 or 232 actions, and the expiry of exclusions. The agent should re-verify rates monthly.

### Gaps
- The USTR/Federal Register text for the July 2026 12.5% Section 301 action, and the CBP CSMS guidance on it, was not read directly. The rates come from trade-advisory sites, some with inconsistent dates.
- The exact duty methodology for the interim postal process was unclear in sources (a flat 10% ad valorem in one secondary source). It was not verified.

---

## 4. FTC rules: Mail Order Rule, fake reviews, endorsements, Made in USA, negative option, pricing

### Takeaway
Shipping-time claims are legally binding under the Mail Order Rule, which bites hard for dropshippers with 7–20 day China shipping. Fake or AI-generated reviews are now subject to civil penalties of about $53k per violation. Influencer content needs clear disclosure. The 2024 click-to-cancel rule was **vacated (8th Cir., July 2025)**, but the FTC reopened rulemaking (ANPRM, March 2026) and ROSCA/state auto-renewal laws still apply.

### Cited Findings
- **Mail, Internet, or Telephone Order Merchandise Rule (16 CFR Part 435):** a seller must have a reasonable basis for any stated shipping time. If no time is stated, it must ship within 30 days. If it cannot ship on time, it must send a delay notice offering the buyer the choice to consent to the delay or cancel for a prompt refund, and it must refund unshipped orders promptly. Refunds for card purchases are due within one billing cycle, and within 7 working days for other payment methods. — [FTC Business Guide to the Mail Order Rule](https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule) **[primary, not re-fetched]**
- **Consumer Reviews and Testimonials Rule (16 CFR Part 465):** effective Oct 21, 2024. It bans fake reviews (including AI-generated ones and reviews from people who never used the product), buying or selling reviews, undisclosed insider reviews, suppressing negative reviews, fake social-media indicators, and review incentives conditioned on sentiment. Civil penalties are up to $53,088 per violation, inflation-adjusted. — [Crowell](https://www.crowell.com/en/insights/client-alerts/keeping-it-real-ftc-targets-fake-reviews-in-first-consumer-review-rule); [Benesch](https://www.beneschlaw.com/insight/five-stars-zero-tolerance-ftc-turns-up-enforcement-under-consumer-review-rule/)
- Enforcement to date: on Dec 22, 2025 the FTC sent warning letters to 10 companies. The first litigated case under the rule was at the motion-to-dismiss stage in July 2026. — [Arnold & Porter, Jan 2026](https://www.arnoldporter.com/en/perspectives/blogs/consumer-products-and-retail-navigator/2026/01/ftc-warning-letters-over-consumer-review-rule); [DLA Piper, July 2026](https://www.dlapiper.com/en/insights/publications/2026/07/ftcs-2026-enforcement-approach-to-fake-reviews-takes-shape-takeaways-for-companies)
- **Endorsement Guides (16 CFR Part 255, revised 2023):** any material connection (payment, free product, affiliate commission) must be disclosed clearly and conspicuously, for example "#ad" or "Paid partnership" placed in the video or caption, not buried. Advertisers are liable for influencers' deceptive claims and missing disclosures, and they must monitor them. — [FTC – Endorsement Guides FAQ](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) **[primary, not re-fetched]**
- **Made in USA Labeling Rule (16 CFR Part 323, 2021):** an unqualified "Made in USA" claim requires that "all or virtually all" of the product be made in the US. Violations carry civil penalties. For China-sourced dropship products this claim is effectively never allowed. — [FTC – Complying with the Made in USA Standard](https://www.ftc.gov/business-guidance/resources/complying-made-usa-standard) **[primary, not re-fetched]**
- **Negative option / click-to-cancel:** the 8th Circuit vacated the 2024 rule on July 8, 2025 on procedural grounds. The FTC issued an ANPRM in March 2026, and no new proposed or final rule was found as of this research. Enforcement continues under ROSCA and FTC Act §5, for example against NextMed, and under state auto-renewal laws such as California's. — [Gibson Dunn](https://gibsondunn.com/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues/); [Jones Day, May 2026](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses); [Arnold & Porter](https://arnoldporter.com/en/perspectives/advisories/2026/02/ftc-and-state-ags-continue-to-scrutinize-subscription-practices)
- **Price/discount claims:** the FTC Guides Against Deceptive Pricing (16 CFR Part 233) prohibit fictitious "former price" comparisons. A "was $99, now $39" claim requires that the item was actually offered at $99 in good faith for a reasonably substantial period. Fake countdown timers and false scarcity are also treated as deceptive. — [16 CFR Part 233 (eCFR)](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-233) **[primary, not re-fetched]**
- The FTC's final "junk fees" rule (Rule on Unfair or Deceptive Fees, effective May 2025) covers only live-event tickets and short-term lodging, but several states, including California under SB 478, require all-in pricing across sectors. — [FTC press release](https://www.ftc.gov/news-events/news/press-releases/2024/12/federal-trade-commission-announces-bipartisan-rule-banning-junk-ticket-hotel-fees) **[primary, not re-fetched]**

### Inferences
- Agent guardrails: show realistic delivery windows based on the supplier's actual 90th-percentile delivery time, and auto-send Mail Order Rule delay notices when tracking slips. Never generate AI "customer reviews". Show only real, verifiable reviews and imported reviews from actual buyers. Disclose AI-generated or paid UGC creators as endorsements. Do not use fake strike-through prices or fake timers.

### Gaps
- The 2026 inflation-adjusted civil penalty figure was not confirmed. $53,088 is the 2025 figure cited by law firms.

---

## 5. Product safety, regulated categories, batteries, IP/counterfeit risk

### Takeaway
Dropshippers selling in the US are legally "distributors/retailers" and share liability. Avoid children's products (CPSIA testing and certificates), anything needing FDA clearance, wireless electronics without an FCC ID, and branded or "inspired" goods. Prop 65 warnings apply to California sales. Lithium batteries are shippable with restrictions.

### Cited Findings
- **CPSC/CPSIA:** children's products (designed mainly for ages 12 and under) require third-party testing by a CPSC-accepted lab, a Children's Product Certificate (CPC), and permanent tracking labels, and they must meet lead (100 ppm substrate) and phthalate limits. General-use products subject to a CPSC rule need a General Certificate of Conformity (GCC). — [CPSC – Children's Product Certificate](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Childrens-Product-Certificate) **[primary, not re-fetched]**
- CPSC's eFiling rule requires certificate data to be filed electronically with CBP at entry. It was finalized in Jan 2025, and most products were due July 2026. — [CPSC eFiling](https://www.cpsc.gov/eFiling) **[primary, not re-fetched; confirm the effective date and any delay]**
- **FCC:** radio-frequency devices (Bluetooth, Wi-Fi, and so on) require FCC equipment authorization. Intentional radiators need certification with an FCC ID, and unintentional radiators can use a Supplier's Declaration of Conformity. Marketing unauthorized devices is a violation. — [FCC Equipment Authorization](https://www.fcc.gov/engineering-technology/laboratory-division/general/equipment-authorization) **[primary, not re-fetched]**
- **FDA – cosmetics (MoCRA 2022):** requires facility registration and product listing (enforced from July 1, 2024), a responsible person on the label, adverse-event reporting, and safety substantiation. Small businesses under about $1M in average annual sales are exempt from registration and listing but not from safety and adverse-event duties. Supplements must follow DSHEA labeling, cannot make disease claims, and have their own adverse-event rules. Products with medical claims (posture correctors, "pain relief" devices, LED masks with therapeutic claims) may be FDA-regulated devices. — [FDA – MoCRA](https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra) **[primary, not re-fetched]**
- **California Prop 65:** requires a "clear and reasonable" warning for products exposing consumers to listed chemicals, such as lead or BPA in cheap electronics and jewelry. Businesses with fewer than 10 employees are exempt, but upstream suppliers and retailers can still be sued. Amended short-form warning rules took effect Jan 1, 2025 with a 3-year transition. — [OEHHA Prop 65 warnings](https://www.p65warnings.ca.gov/) **[primary, not re-fetched]**
- **Lithium batteries:** shipping is governed by 49 CFR/IATA rules. USPS restricts international inbound and air shipments of loose lithium batteries, so batteries installed in or packed with equipment are generally the only allowed option, with labeling. — [USPS Publication 52 – lithium batteries](https://pe.usps.com/text/pub52/pub52c3_026.htm) **[primary, not re-fetched]**
- **IP/counterfeits:** selling counterfeit or trademark-infringing goods exposes sellers to Lanham Act statutory damages of up to $2M per counterfeit mark per type of good for willful infringement, to Schedule-A asset-freeze lawsuits, and to Shopify/Meta/TikTok takedowns. CBP seizes counterfeit goods at entry. — [15 USC 1117(c)](https://www.law.cornell.edu/uscode/text/15/1117) **[primary, not re-fetched]**; [CBP IPR](https://www.cbp.gov/trade/priority-issues/ipr) **[primary, not re-fetched]**

### Inferences
- Product-selection agent blocklist: children's toys and products for ages 12 and under, baby sleep products, supplements and ingestibles, cosmetics with claims, medical or therapeutic devices, unbranded Bluetooth/Wi-Fi gear with no verifiable FCC ID, loose batteries and e-cigarettes, knives and weapons, CBD, and anything with a third-party brand, logo, or character. Ask suppliers for test reports (CPC/GCC, FCC ID, MSDS/UN38.3 for batteries) before launch.
- Get product liability insurance (often $1–2M coverage). Many US marketplaces and some payment providers expect it.

### Gaps
- 2025–2026 CPSC enforcement statistics against e-commerce dropshippers were not researched.

---

## 6. Privacy & marketing communications: CCPA/CPRA and state laws, cookies, TCPA, CAN-SPAM

### Takeaway
Most small stores fall below CCPA thresholds but may still hit the "100,000 consumers" test through pixel data sharing. About 20 states now have comprehensive privacy laws, several with low thresholds. SMS is the highest-risk channel: TCPA statutory damages run $500–$1,500 per text. Email under CAN-SPAM is opt-out based but heavily penalized.

### Cited Findings
- CCPA/CPRA applies to for-profit businesses doing business in California that meet any of these: about $26.6M+ in annual gross revenue (inflation-adjusted from $25M), buying, selling, or sharing personal information of 100,000+ California consumers or households, or deriving 50%+ of revenue from selling or sharing personal information. "Sharing" includes cross-context behavioral advertising, such as the Meta Pixel or TikTok Pixel. Businesses must honor Global Privacy Control opt-out signals. — [California Privacy Protection Agency](https://cppa.ca.gov/) ; [CA AG CCPA page](https://oag.ca.gov/privacy/ccpa) **[primary, not re-fetched]**
- The US has no federal cookie-consent law. Several states (CA, CO, CT, and others) require opt-out of "sale/share" and targeted advertising, including through a "Do Not Sell or Share" link, and recognition of universal opt-out signals. — [IAPP US State Privacy Legislation Tracker](https://iapp.org/resources/article/us-state-privacy-legislation-tracker/) **[primary, not re-fetched]**
- TCPA: marketing texts sent with an autodialer or text platform require prior express written consent, and quiet hours apply. Statutory damages are $500 per violation, trebled to $1,500 if willful, which drives class actions. The FCC's "one-to-one consent" rule was vacated by the 11th Circuit in Jan 2025, and the FCC's consent-revocation rule ("revoke by any reasonable means") took effect April 2025. — [FCC – Telemarketing & Robocalls](https://www.fcc.gov/general/telemarketing-and-robocalls) **[primary, not re-fetched]**
- CAN-SPAM: commercial email needs non-deceptive headers and subject lines, a physical postal address, and a working opt-out honored within 10 business days. Penalties are up to $53,088 per email (2025 figure). — [FTC CAN-SPAM Compliance Guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) **[primary, not re-fetched]**

### Inferences
- Use Shopify's Customer Privacy API or a cookie banner with US opt-out mode, configure the pixels to respect GPC, and post a privacy policy and terms. For SMS, use Klaviyo, Postscript, or Attentive with a double-opt-in, TCPA-compliant consent checkbox, and store the consent logs.
- State "mini-TCPA" laws (Florida FTSA, Oklahoma) add risk. Consult counsel before running SMS at scale.

### Gaps
- No exact count or list of 2026 state comprehensive privacy laws in effect was verified this session.

---

## 7. Payments: Shopify Payments/Stripe/PayPal reserves, chargeback thresholds, dispute prevention

### Takeaway
Processors explicitly treat long delivery windows as reserve-triggering risk. Expect possible rolling reserves, for example a percentage held for 90–120 days, on new dropshipping stores. Visa's VAMP excessive-merchant threshold in the US fell to **1.5% on April 1, 2026** (from 2.2%), counting fraud reports plus disputes. Mastercard's Excessive Chargeback Merchant program starts at 1.5% with 100+ chargebacks. Operators should keep disputes under about 0.5–0.65%, because acquirers enforce tighter limits.

### Cited Findings
- Shopify Payments reserves can be triggered by elevated chargeback activity and by "industries with extended delivery timelines" (pre-orders, custom orders). Reserved funds are released into later payouts. — [Shopify Help – reserves](https://help.shopify.com/en/manual/payments/shopify-payments/reserves)
- Merchants report Shopify notices saying dropshipping's "extended fulfillment times increase risk for chargebacks", along with 20% reserves and 120-day holds. These reports are anecdotal. Shopify may request tracking numbers, supplier invoices, and delivery confirmations during reviews. — [Shopify Community – 20% reserve because of dropshipping](https://community.shopify.com/t/20-reserve-on-payouts-because-of-dropshipping/347340); [Shopify Community – 120-day hold](https://community.shopify.com/t/why-is-shopify-holding-my-funds-for-120-days/246036/12); [Taxomate](https://taxomate.com/fees/shopify-payments-reserve-hold)
- **Visa VAMP:** the ratio is (TC40 fraud reports + TC15 disputes) / settled transactions. The US "excessive" merchant threshold is 1.5% from April 1, 2026 (previously 2.2%), with a minimum of 1,500 counted events per month. Some sources cite 0.9% and fees of about $10 per counted event, so the sources conflict. Acquirer-level "above standard" starts at 0.5%. Disputes resolved via Rapid Dispute Resolution are excluded. — [Visa VAMP fact sheet 2025](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf); [Merchant Risk Council 2026](https://merchantriskcouncil.org/learning/resource-center/member-news/blog/2026/stricter-vamp-ratio-thresholds-are-now-in-effect-heres-how-to-stay-compliant); [Checkout.com](https://support.checkout.com/hc/en-us/articles/26990138066450-Update-to-the-Visa-Acquirer-Monitoring-Program-VAMP); [Sift (0.9% figure)](https://sift.com/blog/visas-vamp-dispute-threshold-changes-and-what-you-can-do-to-prepare/)
- **Mastercard Excessive Chargeback Program:** the "Excessive Chargeback Merchant" level is 100+ chargebacks and a 1.5% chargeback-to-transaction ratio in a month. The "High ECM" level is 300+ chargebacks and 3%. — [Mastercard Security Rules and Procedures](https://www.mastercard.us/content/dam/public/mastercardcom/na/global-site/documents/SPME-Manual.pdf) **[primary, not re-fetched]**
- Standard online card pricing: Shopify Payments is about 2.9% + 30¢ on Basic, about 2.7% + 30¢ on Grow, and lower on Advanced. Shopify charges an extra transaction fee (about 2% on Basic) when a third-party gateway is used instead of Shopify Payments. Stripe's standard rate is 2.9% + 30¢. PayPal Checkout is about 3.49% + 49¢. Shopify Payments charges $15 per chargeback. — [Shopify Pricing](https://www.shopify.com/pricing); [Stripe Pricing](https://stripe.com/pricing); [PayPal merchant fees](https://www.paypal.com/us/business/paypal-business-fees) **[primary, not re-fetched; verify current]**

### Inferences
- Dispute-prevention playbook: realistic shipping estimates, tracking uploaded within 48 hours and pushed to the customer, a clear billing descriptor, fast refunds rather than fighting disputes, Shopify's chargeback-protection or Visa RDR/Ethoca/Verifi alerts through apps such as Chargeflow, and a 3DS/fraud filter for high-risk orders.
- Keep a cash buffer of about 20–30% of 120 days of revenue to survive a reserve, and pay suppliers from a separate float, not from same-day payouts.

### Gaps
- No primary 2026 statement from Visa confirming the 1.5% vs 0.9% merchant threshold conflict. Check the acquirer agreement.
- PayPal's 2026 hold policies for new sellers (typically 21-day holds) were not verified.

---

## 8. Unit economics: model, formulas, realistic numbers, budgets, success rates

### Takeaway
Break-even ROAS = 1 / contribution margin before ads. Since de minimis ended, landed cost (product + shipping + duties) for China-sourced goods often rises 20–40%. Dropshippers therefore need retail prices of roughly 2.5–3.5× landed cost to reach about a 40–50% pre-ad margin, which means a break-even ROAS of about 2.0–2.5. Meta's median DTC ROAS sits around 2.5–2.7 per vendor benchmarks, so many products are marginal unless AOV and margin are high.

### Cited Findings
- Break-even ROAS = 1 / contribution margin. A 40% margin gives 2.5×, a 25% margin gives 4×, and a 60% margin gives 1.67×. Break-even CPA = contribution per order before ads. Contribution margin should subtract COGS, payment fees, shipping/fulfillment, and return costs, not just gross margin. — [Copyfy](https://www.copyfy.io/en/blog/calculate-break-even-roas); [Doba](https://www.doba.com/blog/marketing-and-sales-growth/conversion-strategies/how-to-calculate-break-even-roas-for-dropshipping-campaigns-in-2025-38921); [Dropified calculator](https://www.dropified.com/break-even-roas-calculator/)
- Vendor benchmarks put median Meta ROAS for DTC at about 2.55–2.70 and Google at about 4.1–4.3. The sources conflict and are vendor-produced. — [TopGrowth Marketing](https://topgrowthmarketing.com/dtc-ecommerce-benchmarks/roas-benchmarks/); [EightX 2026](https://eightx.co/blog/average-ecommerce-roas-by-vertical-2026)
- One 2026 guide claims an average dropshipping break-even ROAS of 3.2× without stating its methodology. — [EarnifyHub](https://earnifyhub.com/blog/dropshipping/dropshipping-roas-benchmarks)
- Much TikTok-driven revenue is not captured by the site pixel. Judge TikTok on blended MER (total revenue / total ad spend) or holdout tests rather than in-platform ROAS. — [TrendTrack](https://www.trendtrack.io/blog-post/what-is-the-average-roas-for-tiktok-ads)
- Shopify Tax adds 0.35% above $100k in US sales. — [Shopify Help](https://help.shopify.com/en/manual/taxes/shopify-tax/pricing)

### Model (formulas for the agent)
```
P   = retail price (incl. shipping charged to customer)
C   = supplier product cost
S   = supplier shipping to US customer (DDP)
D   = duties/tariffs = declared value × tariff stack (if not already in S)
F   = payment fee = P × 2.9% + $0.30   (Shopify Payments Basic)
T   = Shopify Tax fee = P × 0.35% (only after $100k US sales/yr)
A   = apps/tools per order = monthly SaaS ÷ monthly orders
R   = refund/return/chargeback allowance = P × refund_rate (+ $15 per chargeback × CB rate)
CM  = P − (C + S + D + F + T + A + R)          # contribution before ads
CM% = CM / P
Break-even ROAS  = P / CM = 1 / CM%
Break-even CPA   = CM
Target ROAS for net margin m:  ROAS_t = 1 / (CM% − m)
Blended MER = total revenue / total ad spend (use for TikTok & multi-channel)
Net profit/month = orders × (CM − CPA) − fixed costs (Shopify plan, apps not per-order, salaries)
```

### Worked example (illustrative; inputs are assumptions, not sourced benchmarks)
| Item | Value |
|---|---|
| Retail price P | $39.99 |
| Product cost C | $8.00 |
| DDP shipping S | $6.00 |
| Duties D (≈37.5% on $8 declared, if not included in S) | $3.00 |
| Payment fee F (2.9% + $0.30) | $1.46 |
| Apps A | $1.00 |
| Refund/chargeback allowance R (5%) | $2.00 |
| **Contribution before ads CM** | **$18.53 (46.3%)** |
| Break-even ROAS | 2.16× |
| Break-even CPA | $18.53 |
| ROAS needed for 15% net margin | 1 / (0.463 − 0.15) ≈ 3.2× |

Landed cost here is $17, so the price is 2.35× landed cost. At 2× landed cost ($34), CM% falls to about 37% and break-even ROAS rises to about 2.7×, which is above the Meta median.

### Inferences
- Pricing rule of thumb: price at ≥2.5–3× landed cost (product + shipping + duties) or ≥3–4× bare product cost. Target AOV ≥ $35–50 through bundles and upsells so that a fixed CPA of $15–30 is absorbable. Low-ticket items under $20 rarely survive paid social once duties apply.
- Testing budget (inference): Shopify plan ($29–39/mo), domain (about $15/yr), apps ($50–200/mo), AI video and creative tools ($30–150/mo), and ads at about $30–100/day per product test for 3–7 days. That suggests about $1,000–$3,000 to test 3–5 products, and $5,000–$10,000 for a more robust run including a cash buffer for reserves. Kill a test when spend exceeds about 1.5–2× break-even CPA without a sale.
- Track refund rates (commonly modeled at 3–10% for dropshipping) and chargeback rates (keep below 0.5%) as first-class KPIs, because both feed CM and processor risk.
- Tariff refunds: if the operator was IOR for any 2025–early 2026 entries with IEEPA duties, those refunds are a potential cash windfall. Check the CAPE process before the ~Feb 2027 deadlines.

### Gaps
- **Success/failure rates:** the commonly quoted claim that "only 10–20% of dropshipping stores succeed / 90% fail" is widely repeated, but no rigorous primary source was found. Treat it as anecdotal.
- No reliable 2026 benchmark was found for dropshipping CPA by platform (Meta vs TikTok) or for average dropshipping refund rates. The figures above are labelled as assumptions.
- No verified 2026 per-parcel DDP shipping costs from China post-de minimis. Suppliers' current DDP quotes should be used as the input.
