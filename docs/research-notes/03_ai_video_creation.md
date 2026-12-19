# AI Video Creation for E-commerce / Dropshipping Ads (US market, as of December 2026)

> Research date: 2026-12-19. Prices change often; every price below should be re-checked on the vendor page before budgeting. Sources marked **(secondary)** are third-party blogs/aggregators, not the vendor or platform. Pages at `facebook.com/fb-answers/...` are AI-generated answer pages hosted by Facebook, not official Meta Business Help Center documentation. Treat them as low-confidence.

## 1. Tool landscape: capabilities, pricing, API availability, commercial-use rights

### Takeaway
By late 2026 the stack has settled into three layers. (a) **Avatar/UGC tools** (HeyGen, Creatify, Arcads, plus TikTok's free Symphony) turn a script or a product URL into a talking-presenter ad. (b) **Generative video models** (Veo 3.1, Sora 2, Kling 3/4, Seedance 2.5, Hailuo, Runway) make b-roll and product shots, billed per second through APIs. (c) **Platform-native generators** (Meta Advantage+ creative and Ads Creative Studio, TikTok Symphony) animate catalog images for free inside the ad managers. HeyGen and Creatify publish self-serve pay-as-you-go APIs and are the easiest to automate. Arcads appears to be UI- and subscription-first.

### Cited Findings

**AI avatar / UGC tools**
- HeyGen consumer plans: Free (3 videos/mo, watermark); Creator $29/mo ($24 annual), 600 credits, 1080p, 1 voice clone, custom video avatar; Pro $49/mo, 1,000 credits, 4K, Avatar 6 Pro, "Cinematic Avatars", and access to Seedance 2.5, Veo 3.1 and Nano Banana inside HeyGen; Business $149/mo + $20/seat — [HeyGen pricing](https://www.heygen.com/pricing); [HeyGen FAQ](https://www.heygen.com/faq)
- HeyGen API is prepaid pay-as-you-go from a **$5 minimum** with no subscription. Avatar 6 Turbo at 1080p costs $3.00/min (60 credits/min); Avatar 6 at 1080p costs $6.00/min; Photo Avatar $2.31/min; HeyGen's text-to-video and image-to-video at 1080p cost $0.075 per second of output (per the help-center table); generated images $0.28 each; Enterprise starts at $24,000/yr for 30,000 API credits — [HeyGen Help: API Pricing & Credits](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained)
- HeyGen's own blog (updated Dec 7, 2026) gives API rates of $0.0167/s for an Avatar III Digital Twin, $0.05/s for Avatar 6 Turbo and $0.10/s for Avatar 6. On the Creator plan, a finished minute costs about $0.97 with Avatar 6 Turbo (20 credits/min) — [HeyGen blog: AI video generator pricing](https://www.heygen.com/blog/ai-video-generator-pricing). G2 lists different engine names and rates (Avatar V $0.0667/s, Cinematic Avatar $7 flat per 4–15 s video) — [G2 (secondary)](https://www.g2.com/articles/heygen-api-pricing). **Conflict:** engine names and rates differ between sources. Use the help-center table as the authority.
- HeyGen also has an MCP server and API endpoints for lipsync, translation and dubbing, AI clipping, background removal, brand kits, and publishing to social platforms. (These were observed in the toolset available to this research session and match the help-center price list: lipsync, AI Clipping $0.70/min of input, filler-word removal $0.30/min) — [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained)
- Creatify offers URL-to-Video (turns a product page into video ads), Ad Clone, AdFlow, and an MCP on every plan. Its free plan gives 10 credits (up to 2 watermarked ads) — [AvaStudio review (secondary)](https://avastudio.com/blog/creatify-pricing); [Creatify URL to Video](https://creatify.ai/features/url-to-video)
- Creatify API billing: URL to Video costs 5 credits per 30 s; Product Video costs 10 credits per 30 s, billed in 30-second increments — [Creatify API docs: Billing](https://docs.creatify.ai/billing); [Creatify API](https://creatify.ai/api)
- Arcads sells AI-actor UGC ads on credits, with talking actors billed per minute. Starter is reported at about **$110/mo for 8,000 credits** (20% off annually), with five tiers plus Enterprise. One tracker shows Starter discounted to $77–$88. Arcads' Trustpilot score is reported as 2.6 — [Luma AI blog (secondary, competitor)](https://lumalabs.ai/news/arcads-pricing); [Advibly (secondary)](https://advibly.com/blog/arcads-pricing); [Hokai (secondary)](https://hokai.io/hub/tools/arcads)
- TikTok Symphony Creative Studio is **free** for all logged-in TikTok for Business users. It generates TikTok ads from product details or a URL, makes avatar videos (stock and custom "Symphony Digital Avatars" based on real people), generates scripts, translates and dubs, refreshes existing ads, and offers daily auto-generated videos. The Symphony suite also includes **Symphony Automation** (inside Ads Manager) and a **Symphony API**. TikTok's case study: Meoky reported 1.8x purchases and +13% ROAS using product-link generated videos — [TikTok Business blog: Symphony Creative Studio](https://ads.tiktok.com/business/en-US/blog/symphony-creative-studio); [TikTok Symphony suite](https://ads.tiktok.com/business/en-US/blog/tiktok-symphony-ai-creative-suite)
- Videos made in Symphony Creative Studio are **automatically labeled "AI-generated"** — [TikTok Symphony suite](https://ads.tiktok.com/business/en-US/blog/tiktok-symphony-ai-creative-suite)

**Generative video models (b-roll, product shots)**
- Veo 3 on the Gemini API launched at $0.75/s (720p, with audio). Google later cut prices by roughly half (up to 60%) and added 1080p and 9:16 output. **This is older 2025 information** — [The Decoder](https://the-decoder.com/google-veo-3-adds-1080p-916-video-and-drops-prices-by-half/); [Reddit r/Bard](https://www.reddit.com/r/Bard/comments/1nbxxi1/google_cuts_api_prices_for_veo_3_by_up_to_60/)
- Veo 3.1 (`veo-3.1-generate-001`) is listed at **$0.40 per second** on the Gemini API by a price tracker — [CloudPrice (secondary)](https://cloudprice.net/models/google-veo-3-1). On consumer credit plans it works out to about $0.25/s (about $2.50 per 10 s clip) — [Templix (secondary)](https://templix.app/blogs/google-veo-3-1-pricing)
- Google's Gemini API pricing page now also lists newer video models. Gemini Omni 1.2 Flash is about $0.07/s at 720p, $0.104/s at 1080p (upsampled) and $0.209/s at 4K — [Google AI: Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- OpenAI Sora 2 API: about $0.10/s for `sora-2` — [Economize (secondary)](https://www.economize.cloud/resources/open-ai/pricing/sora-2/). `sora-2-pro` added 1080p at **$0.70/s** — [PricingSaaS on LinkedIn (secondary)](https://www.linkedin.com/posts/pricingsaas_saaspricing-pricingsaas-openai-activity-7440778847219781632-UI8t). Official range reported as $0.10–$0.50/s — [Reddit (secondary)](https://www.reddit.com/r/Text2Video/comments/1p4tfqv/alternate_sora2_api_pricing_for_texttovideo/). Reseller APIXO lists Sora 2 Pro as "discontinued/retired" on its platform — [APIXO](https://apixo.ai/models/sora-2-pro). **Unverified:** whether OpenAI itself retired Sora 2 Pro. Check OpenAI's pricing page.
- Kling API: Kling 4.0 is about **$0.157/s at 720p and $0.235/s at 1080p** (about $7.05 for a 30 s 1080p clip). Kling 3.0 costs 6–12 credits/s depending on resolution and native audio (120 credits for a 10 s 1080p clip with audio). Kling's own API sells units at $0.14 each, with packages from $700. fal and WaveSpeedAI resell it pay-as-you-go — [FreakyJolly (secondary)](https://freakyjolly.com/kling-ai-guide/)
- Hailuo (MiniMax) is the cheapest option per clip, at about $0.30 per 10 s 1080p clip, which that source calls 3–5x cheaper than Sora or Runway — [TwinAI Labs (secondary)](https://twinailabs.com/en/compare/hailuo-vs-kling)
- Runway plans start at $12/mo billed annually, and its premium models are credit-heavy — [DIY AI (secondary)](https://diyai.io/ai-tools/video-generation/kling-ai-pricing/). A Runway API (Gen-4 Turbo) pricing guide exists, updated Oct 2026 — [Renderful (secondary)](https://renderful.ai/blog/runway-api-pricing). The exact rates could not be read from the snippet.
- Seedance 2.5 is bundled into HeyGen Pro with "no second subscription" — [HeyGen pricing](https://www.heygen.com/pricing)

**Voice**
- ElevenLabs plans (2026): Free $0; Starter $6/mo; Creator $22/mo ($11 first month); Pro $99/mo; Scale $299/mo; Business $990/mo. API usage costs 0.5–1 credit per character depending on model — [AISaaSToolkit (secondary)](https://aisaastoolkit.com/blog/elevenlabs-pricing-2026); [Aiacent (secondary)](https://www.aiacent.com/articles/elevenlabs-pricing); [Vuela (secondary)](https://vuela.ai/alternative/elevenlabs/pricing)
- HeyGen's built-in instant-voice TTS costs $15 per 1M characters through its API — [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained)

**Platform-native generators**
- Meta (Advertising Week NY, Oct 6, 2026): in Advantage+ creative, advertisers can **generate video from existing static assets**, now generally available — [Meta Ads newsroom: Advertising Week New York 2026](https://business.meta.com/news/advertising-week-new-york-2026/)
- Meta (Dec 2026): the **Muse Image 2 / Muse Video 2** models will power image generation in Advantage+ creative and video generation in **Ads Creative Studio** — [Meta newsroom](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/)
- A secondary report says that on Nov 2, 2026 Meta expanded Advantage+ Creative with "Image Animation" (still image to video), "Video Expansion" (fills the frame to other aspect ratios) and "Catalog-to-Video". The same report says Meta's updated ad terms, effective **Nov 20, 2026**, make advertisers solely liable for AI-modified content, and that enhancements can be switched off per ad — [Common Thread Co. (secondary, unverified against Meta's terms)](https://commonthreadco.com/blogs/coachs-corner/meta-just-launched-ai-video-ads-from-static-images-and-your-legal-liability-deadline-is-november-20)
- Advantage+ Creative enhancements are on by default. They include adding music to Reels ads, 3D animation of statics, text-overlay bars, and "Expand Video", which AI-generates content above and below landscape video to fill 9:16. Product images may get AI-generated backgrounds with no approval step — [LeapBuzz (secondary)](https://leapbuzz.com/blog/meta-advantage-plus-creative-ai/)

### Inferences
- **Cheapest automatable path:** use the HeyGen API (Avatar 6 Turbo at about $0.05/s, so about $0.75 for a 15 s talking-head) or Creatify URL-to-Video for the presenter. Use Hailuo, Kling or Gemini-family models at $0.03–$0.40/s for 3–5 s b-roll inserts. Typical generation cost per finished 15–30 s variant is probably $1–$10 before retries. This is an estimate from the per-second rates above; budget 2–4x for rejected generations.
- **Free tools to use first:** TikTok Symphony and Meta's image-to-video. Both auto-apply AI labels, which avoids disclosure mistakes.
- For an agent stack, prefer vendors with self-serve APIs or MCPs (HeyGen, Creatify, ElevenLabs, Gemini/Veo, OpenAI, Kling via fal or WaveSpeed). Arcads and similar UI-first tools need a human or browser automation.

### Gaps
- No primary-source API pricing or commercial-use terms were retrieved for MakeUGC, Captions/Mirage, Synthesia, Argil, Luma, or Pika. Arcads' API availability is unconfirmed.
- Image tools (Nano Banana/Gemini image, GPT image, Midjourney, Flux, Photoroom, Pebblely) and editing tools (CapCut, Descript, Opus Clip, Submagic) were not researched in detail within the tool-call budget. The only data points: HeyGen offers Nano Banana in Pro and a $0.28/image API rate, and a Black Forest Labs (Flux) pricing capability exists.
- Commercial-use rights clauses were not read from each vendor's terms of service. Paid tiers are generally assumed to grant commercial rights, but this is unverified.
- The official Runway API rate and the current official OpenAI Sora rates were not confirmed from primary pages.

## 2. Short-form ad formats, hooks, scripts, length, captions, sound

### Takeaway
In 2026, native, unpolished, problem-led creative beats polished production. The first 3 seconds (the "hook") decide delivery. Practitioner consensus puts cold-traffic UGC at 15–25 s (about 35–60 spoken words), built as hook → problem → solution/demo → proof → CTA, and run as a modular matrix where many hooks share one body.

### Cited Findings
- Format archetype is "the biggest creative decision", and on Meta in 2026 "native and unpolished beats produced": a real face, a real claim, a real demonstration — [Kompozy (secondary)](https://kompozy.io/guides/high-performing-meta-paid-social-creative)
- AI UGC guidance: write the angle before picking an avatar; open on the problem or the payoff, not the product or brand name; use a line a real person would say; put the most arresting visual in frame 1. Vary the hook most aggressively (same body, about 10 opening lines). The two-layer model is AI for testing, human creators for scaling — [Kompozy: AI UGC best practices (secondary)](https://kompozy.io/guides/ai-ugc-ads-best-practices)
- Best-performing UGC length for cold TikTok/Reels traffic is **15–25 s (about 35–60 spoken words)**. A "Modular Hook-Body-CTA testing matrix" uses cuts of 12–20 s (25–45 words) — [Adminting (secondary)](https://www.adminting.com/blogs/high-converting-ugc-hook-formulas-script-frameworks). One TikTok spec guide recommends 21–34 s — [Ecomdy (secondary)](https://ecomdymedia.com/blog/tiktok-ad-formats-specifications-guide). Another recommends 15–30 s with a 3 s hook and subtitles — [Medialeto (secondary)](https://medialeto.com/en/knowledge/tiktok-ads-video-format-requirements/)
- Hook categories: curiosity, pain point, news/discovery, dream/goal, social proof. Test at least 3 hooks per concept — [UGCDrop (secondary)](https://ugcdrop.com/blog/ugc-ad-hooks)
- Hook frameworks: pattern interrupt, question, trend-jacking (trend window about 3–7 days), contrast (before/after), FOMO, social proof, storytelling, demonstration — [Sovran (secondary)](https://sovran.ai/blog/best-hooks-for-video-ads)
- Example e-commerce UGC hooks by funnel stage. Unboxing/first impression: "This $30 gadget has a 4.8-star rating and 50,000 reviews, let's see if it holds up"; "I ordered eight things, here are the three I'm actually keeping". Before/after: "If your desk looks like this, you need to see this". Common traits of winners: specificity beats generality, honesty or skepticism is the best hook, one product with one message — [CineRads (secondary)](https://www.cinerads.com/blog/ugc-ad-examples-that-convert)
- TikTok Ads Manager has a **Commercial Music Library** for licensed ad music — [TikTok Ads Help (nav link)](https://ads.tiktok.com/resources/help/article/how-to-create-avatar-videos-with-symphony-creative-studio). Meta's Advantage+ can auto-add music to Reels ads — [LeapBuzz (secondary)](https://leapbuzz.com/blog/meta-advantage-plus-creative-ai/)

### Inferences
- Recommended default script template for the agent (synthesized from the sources above):
  - 0–3 s: hook (on-screen text + spoken line + strongest visual)
  - 3–8 s: problem or agitation
  - 8–15 s: product demo or solution
  - 15–20 s: proof (reviews, results, "X sold")
  - 20–25 s: CTA plus offer
- Formats to rotate: UGC testimonial (scripted as an *opinion or demo*, not a fake customer review; see section 5), problem/solution, demo, unboxing, before/after, "TikTok made me buy it", green-screen reaction over a product page, listicle ("3 reasons…"), founder story.
- Burned-in captions are standard because many viewers watch muted. Use trending sounds only from the platforms' commercial libraries.

### Gaps
- No primary TikTok Creative Center or Meta data on format-level performance by vertical was retrieved. All format and length guidance comes from practitioners or vendors (several of whom sell AI UGC tools) and should be treated as directional.
- Founder-story and green-screen performance specifically was not found with sourced data.

## 3. Technical specs per platform

### Takeaway
Produce a 1080×1920 (9:16) master, MP4/H.264, and keep all text and faces inside the cross-platform safe zone: top 288 px, bottom 672 px, left 120 px, right 192 px, plus TikTok's right-side button column. Export 4:5 (1080×1350) and 1:1 (1080×1080) cuts for Facebook and Instagram feed.

### Cited Findings
- Safe zones on a 1080×1920 frame, taken from each platform's published ad guidance and checked Dec 14, 2026:
  - **TikTok In-Feed:** top 240 / bottom 660 / sides 120 px, plus a button column 180×420 at x 780–960, y 840–1260.
  - **Instagram and Facebook Reels and Stories:** top 269 / bottom 672 / sides 65 px (Meta: 14% top, 35% bottom, 6% sides).
  - **YouTube Shorts:** top 288 / bottom 672 / left 48 / right 192 px.
  - **Universal (TikTok + Reels + Shorts):** top 288, bottom 672, left 120, right 192.
  - Feeds may crop vertical video to 4:5, 3:4 or 1:1 from the center.
  - Source: [Chipscat (secondary, compiled from platform templates)](https://www.chipscat.com/en/blog/safe-zone-tiktok-reels-shorts/)
- TikTok: 9:16, minimum 540×960, 720×1280 or higher recommended (1080×1920 standard). Maximum video length is 60 s in one guide — [Ecomdy (secondary)](https://ecomdymedia.com/blog/tiktok-ad-formats-specifications-guide); [Reach Influencers (secondary)](https://reach-influencers.com/tiktok-ad-specs/)
- Meta: 1080×1920 for 9:16 Reels and Stories, 1080×1350 (4:5) for Feed, 1080×1080 (1:1) square; MP4/H.264, under 4 GB — [facebook.com fb-answers (AI-generated answer page, low confidence)](https://www.facebook.com/fb-answers/meta-ads-video-specs/); [Instagram ad dimensions (fb-answers, low confidence)](https://www.facebook.com/fb-answers/instagram-ad-dimensions-2026/). Higher-resolution masters such as 1440×2560 (9:16) and 1440×1800 (4:5) are also recommended — [PodVector (secondary)](https://podvector.ai/articles/paid-marketing/ad-creative-copy-and-ugc/facebook-ad-video-pixel-size-2026)
- Placement for text: hook titles go in the upper-middle of the clear area; captions go above the bottom margin; logos go on the left; faces are centered with eyes around the upper third — [Chipscat](https://www.chipscat.com/en/blog/safe-zone-tiktok-reels-shorts/)

### Inferences
- The agent should render one 9:16 master with a safe-zone overlay check, then reframe it for 4:5 and 1:1 with the subject centered. Meta's "Expand Video" can auto-fill other aspect ratios, but it adds AI-generated pixels.

### Gaps
- The official Meta Business Help Center spec pages and TikTok Ads Help spec pages (exact max file size, max duration per placement, bitrate) were not fetched directly. Confirm before export presets are hard-coded.

## 4. Creative testing methodology

### Takeaway
Judge creatives in this order: hook rate (3 s views ÷ impressions), then hold rate (ThruPlays ÷ 3 s views), then CTR, then CPA/ROAS. Test by changing one variable at a time, usually the hook. Replace winners when frequency and CPM rise while CTR falls.

### Cited Findings
- **Hook-rate benchmarks:** a 2026 analysis of more than 88,000 Meta video ads put the average hook rate at **25.44%**. About 20% is the floor, 30%+ is strong and 35%+ tends to scale. Thumb-stop rate uses a 2 s threshold and runs higher on Reels than Feed — [Kompozy (secondary)](https://kompozy.io/guides/high-performing-meta-paid-social-creative). Another source says a "good" Meta hook rate is about 25–30% and above 40% is the top tenth (Dec 2026) — [Auroscale (secondary)](https://auroscale.com/blog/good-hook-rate-meta-video-ads)
- **TikTok:** hook rate is competitive at 30–40% and elite at 40%+. Outbound CTR median is about 0.84% (top 10%: 1.80%+). Meta outbound CTR median is about 1.62–2.19% (top 10%: 3.10%+). If the hook rate is below 20% on Meta or 25% on TikTok, rewrite only the first 3 s. If hook and hold are strong but CTR is under 1%, fix the offer or CTA — [Adminting (secondary)](https://www.adminting.com/blogs/high-converting-ugc-hook-formulas-script-frameworks)
- Hold rate = ThruPlay ÷ 3 s views; hook rate = 3 s views ÷ impressions — [Conversion Design (secondary)](https://www.conversion-design.com/blog/meta-ad-creative-best-practices-2026)
- **Controlled hook test:** change only the first spoken or on-screen line, and hold every later frame, the speaker, the offer and the audience constant — [Wittelsbach (secondary)](https://www.wittelsbach.ai/blog/meta-ads-creative-hook-test/)
- Top brands now treat **spend allocation by Meta's algorithm** as a creative metric, alongside ROAS, CPA, CPM, CTR, thumbstop, hook and hold — [Foxwell Digital (secondary)](https://www.foxwelldigital.com/blog/the-meta-creative-testing-frameworks-top-brands-use-in-2026)
- **Fatigue signals:** rising frequency, climbing CPM and falling CTR on a previously strong creative mean it is time to ship the next batch — [Kompozy (secondary)](https://kompozy.io/guides/ai-ugc-ads-best-practices)
- Meta's delivery change means "the creative is now the targeting", so creative diversity is how to beat fatigue — [Kompozy (secondary)](https://kompozy.io/guides/high-performing-meta-paid-social-creative)

### Inferences
- Practical cadence for a dropshipping test, synthesized from the sources:
  - Test 3–5 distinct concepts (angles) per product, each with 3–5 hooks, so 10–25 variants.
  - Kill variants with a hook rate below 20% after enough impressions.
  - Iterate bodies on the hook winners.
  - Scale winners and refresh weekly or bi-weekly as fatigue appears.

### Gaps
- No official Meta or TikTok guidance on the number of creatives per ad set, or on statistically adequate spend per test, was retrieved. Benchmark numbers come from vendors and practitioners.

## 5. Rules and risks: AI labels, FTC, likeness/voice, music

### Takeaway
For US commercial (non-political) ads:
- **TikTok** requires advertisers to tick "This ad contains AI-generated content" for fully or significantly AI-generated media.
- **Meta** auto-labels ("AI info") when its own tools are used or when it detects C2PA or other signals. Advertiser self-disclosure is mandatory only for political/social-issue ads, but is available in places like California and New York.
- **New York** (in force June 9, 2026) requires a conspicuous disclosure for ads with synthetic performers.
- **California SB 1050** (signed Sept 16, 2026; start date not stated in the bill text) requires similar wording.
- The **FTC** rule (in force Oct 21, 2024) bans fake testimonials, including AI-generated reviewers who don't exist or didn't use the product. AI avatars are allowed only if what they say isn't a fake testimonial.

### Cited Findings
- **TikTok ad policy:** AI-generated or significantly edited media is allowed if the advertiser labels it. This covers fully AI-generated images, video or audio; altered footage that makes the subject do things they didn't; and voice clones. Lighting and saturation changes, background removal and denoising don't count. TikTok says "label if unsure" and rejects or restricts ads with undisclosed AI. The label is the checkbox "This ad contains AI-generated content" (not available for Spark Ads, which follow organic rules) and shows as text at the bottom of the ad. Duplicating a campaign resets it. TikTok also auto-labels using detection and C2PA Content Credentials (Nov 2025) — [Ads & Assets (secondary, cites TikTok policy pages)](https://adsandassets.com/articles/ai-disclosure-rules-for-ads); [TikTok ad policy: misleading and false content](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content); [TikTok: add disclaimers to ads](https://ads.tiktok.com/resources/help/article/add-disclaimers-to-ads)
- **Meta:** the "AI info" label is applied automatically when Meta's generative features (background generation, image generation, add animation) create or significantly edit media, and when third-party AI is detected (e.g. via C2PA). Detection of third-party AI ads began per a newsroom post updated June 1, 2026. Mandatory advertiser disclosure ("Includes media created or edited with AI") applies to social-issue, election and political ads (since Jan 11, 2024). Self-disclosure is available in the EU, California, New York, India, Taiwan and South Korea — [Ads & Assets (secondary)](https://adsandassets.com/articles/ai-disclosure-rules-for-ads); [Meta Business Help: AI info](https://www.facebook.com/business/help/1010479435004531); [Meta Business Help: political AI disclosure](https://www.facebook.com/business/help/1486382031937045)
- **New York GBL §396-b:** in effect June 9, 2026. Anyone creating a commercial ad who has actual knowledge it contains a "synthetic performer" (an AI-made human likeness not recognizable as a real person) must disclose this conspicuously. Penalties are $1,000 for the first violation and $5,000 for each one after. Audio-only ads and AI translation are exempt — [NY Senate: GBS 396-B](https://www.nysenate.gov/legislation/laws/GBS/396-B); summary via [Ads & Assets](https://adsandassets.com/articles/ai-disclosure-rules-for-ads)
- **California SB 1050** (signed Sept 16, 2026): an ad that prominently includes a synthetic performer must carry a clear and conspicuous disclosure, worded like "this performance features a synthetic performer". The bill text states no start date — [CA Legislature SB 1050](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB1050)
- **Amazon Ads:** from June 9, 2026, ads with synthetic performers served in New York need a disclosure — [Amazon Ads help](https://advertising.amazon.com/help/GZZX6RJVMWBVBB6W)
- **FTC Rule on Consumer Reviews and Testimonials (16 CFR Part 465):** effective Oct 21, 2024. It bans fake or false reviews and testimonials, including those that misrepresent that the reviewer exists (e.g. AI-generated) or actually used the product. Civil penalties reach up to about $51,744–$53,088 per violation (inflation-adjusted figures differ by source) — [eCFR 16 CFR 465](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465); [Wiggin (secondary)](https://www.wiggin.com/publication/beware-the-ftc-has-adopted-a-new-rule-regarding-fake-consumer-reviews-and-testimonials/); [ICPEN](https://www.icpen.org/news/1379)
- **FTC Q&A:** there is no blanket ban on AI avatars. Using one as a testimonial is prohibited if the underlying testimonial is fake or false. A celebrity avatar used without permission violates the rule. Avatar use can also be deceptive under the FTC Act generally — [FTC: Consumer Reviews & Testimonials Rule Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)
- **Liability for Meta's AI enhancements:** advertisers are reportedly solely liable for content Meta's AI generates or modifies (per updated terms effective Nov 20, 2026) — [Common Thread Co. (secondary, unverified)](https://commonthreadco.com/blogs/coachs-corner/meta-just-launched-ai-video-ads-from-static-images-and-your-legal-liability-deadline-is-november-20)
- **HeyGen's custom digital-twin avatar** creation requires a consent step (an avatar-consent API) — [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained) (the price list includes "Digital Twin" creation per call). TikTok's Symphony custom avatars are built from real people, with stock avatars available — [TikTok blog](https://ads.tiktok.com/business/en-US/blog/symphony-creative-studio)

### Inferences
- **Compliance defaults for the agent:**
  1. Always tick TikTok's AI-content box when using avatars or generated footage.
  2. Leave C2PA metadata intact.
  3. Add an on-screen "AI-generated" or "synthetic performer" disclosure on avatar ads, since ads served nationally will reach NY and CA viewers.
  4. Never script an avatar as "I bought this and it changed my life" unless it reproduces a real, documented customer review (with consent). Prefer demo or explainer framing ("Here's how this works…").
  5. Never clone a real person's face or voice without written consent.
  6. Use only licensed or commercial-library music.
  7. Keep an asset log recording which assets used AI.

### Gaps
- The state right-of-publicity and voice-cloning laws beyond NY and CA (e.g. Tennessee's ELVIS Act) were not researched here.
- The text of Meta's Nov 2026 terms change was not verified at the primary source.
- Music copyright specifics (e.g. TikTok Commercial Music Library terms, Meta Sound Collection) were not fetched.

## 6. End-to-end automatable pipeline

### Takeaway
A fully API-driven pipeline is feasible in late 2026. Two shortcuts exist: Creatify (URL-to-Video API) and TikTok Symphony (URL to video, free; API exists) collapse several steps. HeyGen's API and MCP cover avatar, b-roll (text- and image-to-video), TTS, lipsync, clipping, and even social publishing. Meta's own tools convert catalog images to video inside Ads Manager.

### Cited Findings
- **Product page to video in one call:** Creatify URL to Video API, 5 credits per 30 s — [Creatify docs](https://docs.creatify.ai/billing); [Creatify API](https://creatify.ai/api)
- **Product URL to TikTok video (free):** Symphony Creative Studio. The Symphony API connects to an existing tech stack — [TikTok blog](https://ads.tiktok.com/business/en-US/blog/tiktok-symphony-ai-creative-suite)
- **Avatar + b-roll + voice + lipsync + clipping via one prepaid API** (from $5): HeyGen — [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained)
- **Generative b-roll per second:** Veo 3.1 at about $0.40/s ([CloudPrice](https://cloudprice.net/models/google-veo-3-1)); Gemini Omni Flash at about $0.07/s ([Google](https://ai.google.dev/gemini-api/docs/pricing)); Sora 2 at about $0.10/s ([Economize](https://www.economize.cloud/resources/open-ai/pricing/sora-2/)); Kling 4.0 at about $0.157–$0.235/s ([FreakyJolly](https://freakyjolly.com/kling-ai-guide/))
- **Catalog to video inside Meta:** generate video from static assets in Advantage+ creative (GA Oct 2026) — [Meta](https://business.meta.com/news/advertising-week-new-york-2026/); Muse Video 2 in Ads Creative Studio — [Meta](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/)

### Inferences
Reference pipeline (each step marked API = automatable):
1. **Ingest** (API): pull the Shopify product (title, images, reviews, price) via the Shopify Admin API, plus competitor ads from the TikTok Creative Center and Meta Ad Library.
2. **Angle and script generation** (LLM API): produce 3–5 angles × 3–5 hooks using the hook → problem → demo → proof → CTA template, at 35–60 words. Run a compliance lint (no fake first-person purchase claims, no unsubstantiated health claims).
3. **Visual assets** (API):
   - Product hero shots: Gemini/Nano Banana or GPT image, or HeyGen image at $0.28/image.
   - B-roll clips of 3–5 s: Veo, Kling, Hailuo or Sora via the vendor API or a reseller (fal, WaveSpeed), using image-to-video from the real product photos to keep the product accurate.
4. **Presenter** (API): HeyGen Avatar 6 Turbo or Creatify avatar. Use stock avatars or consented digital twins only.
5. **Voiceover** (API): ElevenLabs or HeyGen TTS. Skip this if the avatar tool already voices the script.
6. **Edit and captions** (API): assemble with ffmpeg or HeyGen's HyperFrames/sandbox render ($0.15/min at 1080p30). Burn in captions, add music from a commercial library, and add an "AI-generated" disclosure overlay. Check the safe-zone overlay.
7. **Variants:** swap the first 3 s (hook) across N versions, and render 9:16 plus 4:5 and 1:1 cuts.
8. **Upload:** Meta Marketing API (ad video upload + creative) and TikTok Marketing API. Tick the AI-content disclosure.
9. **Measure and iterate:** pull hook rate, hold rate, CTR and CPA. Feed the winners back into step 2.

### Gaps
- TikTok Marketing API support for programmatically setting the "AI-generated content" disclaimer was not verified.
- Symphony API access requirements (open or partner-only) were not confirmed.
- No sourced end-to-end cost per finished ad was found. The $1–$10 per variant figure in section 1 is an inference.
