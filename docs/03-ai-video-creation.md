# Generate many distinct hooks, disclose every avatar

**Summary.** A fully API-driven ad-video pipeline is feasible in December 2026. The stack has three layers: **avatar/UGC tools** (HeyGen, Creatify, Arcads, and TikTok's free Symphony) that turn a script or product URL into a talking-presenter ad; **generative video models** (Google Veo 3.1, Kling, Hailuo, Runway, Gemini Omni) billed per second for b-roll and product shots; and **platform-native generators** (Meta Advantage+ creative and Ads Creative Studio, TikTok Symphony) that animate catalog images for free. HeyGen and Creatify have self-serve pay-as-you-go APIs and MCP servers and are the easiest to automate; OpenAI's Sora API was reportedly **shut down Sept 24, 2026**, so it should not be in the plan. Creative quality is decided in the first 3 seconds: practitioners converge on **15–25 s native, problem-led UGC** built as hook → problem → demo → proof → CTA, tested as a matrix of many hooks on one body. Under Meta's Andromeda retrieval system, distinct concepts — not copy tweaks — earn delivery (see [04](04-meta-ads-facebook-instagram.md)). Compliance is now concrete: TikTok requires an AI-content toggle, **New York requires a conspicuous synthetic-performer disclosure (in force June 9, 2026)**, California SB 1050 requires similar wording, and the FTC bans fake testimonials including AI reviewers who never used the product.

**Owner:** Creative/Video Agent. **Labels:** **[sourced]**, **[heuristic]**, **[conflict]**, **(secondary)** = third-party blog; `facebook.com/fb-answers` pages are AI-generated, low confidence.

## Key takeaways for the agent

- **Use free tools first:** TikTok Symphony Creative Studio (free, auto-labels "AI-generated") and Meta's image-to-video in Advantage+ creative (GA Oct 2026).
- **Default paid path:** HeyGen API (Avatar 6 Turbo ~$0.05/s ≈ $0.75 per 15 s talking head) or Creatify URL-to-Video, plus Veo 3.1 Lite/Fast or Hailuo/Kling for 3–8 s b-roll. Expect **~$1–10 per finished 15–30 s variant** before retries; budget **2–4×** for rejects **[heuristic]**.
- **Veo clips max 8 s** — chain and stitch for longer ads.
- **Script template (35–60 words, 15–25 s):** 0–3 s hook · 3–8 s problem · 8–15 s demo · 15–20 s proof · 20–25 s CTA/offer.
- **Volume:** 3–5 distinct concepts × 3–5 hooks = 10–25 variants per product **[heuristic]**; vary the hook most.
- **Judge in order:** hook rate (3 s views ÷ impressions; <20% Meta / <25% TikTok = rewrite first 3 s) → hold rate → CTR → CPA/ROAS.
- **Render one 1080×1920 master**, text/faces inside the universal safe zone (top 288, bottom 672, left 120, right 192 px), then 4:5 and 1:1 cuts.
- **Compliance defaults:** tick TikTok's AI box; keep C2PA metadata; burn in an "AI-generated"/"synthetic performer" disclosure on avatar ads; never script an avatar as a customer who bought the product; no face/voice clone without written consent; commercial-library music only; log every AI asset.

---

## 1. Tool landscape, pricing and automation readiness

### Avatar and UGC tools

| Tool | What it does | Pricing | API / MCP | Source |
|---|---|---|---|---|
| **HeyGen** (plans) | Avatars, digital twins, translation; Pro includes Seedance 2.5, Veo 3.1, Nano Banana | Free (3 videos/mo, watermark); Creator $29/mo ($24 annual, 600 credits, 1080p); Pro $49/mo (1,000 credits, 4K, Avatar 6 Pro); Business $149/mo + $20/seat | — | [HeyGen pricing](https://www.heygen.com/pricing) |
| **HeyGen API** | Avatar video, text/image-to-video, TTS, lipsync, translation, clipping, background removal, brand kits, social publishing | Prepaid from **$5**, no subscription. Help-center table: Avatar 6 Turbo 1080p **$3.00/min**, Avatar 6 $6.00/min, Photo Avatar $2.31/min, text/image-to-video $0.075/s, images $0.28, TTS $15/1M chars, AI Clipping $0.70/min, filler-word removal $0.30/min; Enterprise from $24,000/yr | **MCP + API** | [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained) |
| HeyGen rate conflict | Blog (Dec 7, 2026): Avatar III twin $0.0167/s, Avatar 6 Turbo $0.05/s, Avatar 6 $0.10/s; G2 lists other engines (Avatar V $0.0667/s; Cinematic $7 per 4–15 s) | **[conflict] — use the help-center table as authority** | | [HeyGen blog](https://www.heygen.com/blog/ai-video-generator-pricing); [G2](https://www.g2.com/articles/heygen-api-pricing) |
| **Creatify** | URL-to-Video, Ad Clone, AdFlow | Free 10 credits; API: URL-to-Video 5 credits/30 s, Product Video 10 credits/30 s | **MCP on every plan + API** | [Creatify docs](https://docs.creatify.ai/billing); [Creatify API](https://creatify.ai/api); [AvaStudio](https://avastudio.com/blog/creatify-pricing) (secondary) |
| **Arcads** | AI-actor UGC | ~$110/mo for 8,000 credits (discounts seen to $77–88); Trustpilot ~2.6 | UI-first; API unconfirmed | [Luma](https://lumalabs.ai/news/arcads-pricing); [Advibly](https://advibly.com/blog/arcads-pricing) (secondary) |
| **TikTok Symphony Creative Studio** | Product URL → TikTok ad; stock and custom avatars (30+ languages); scripts; dubbing; daily auto-videos; Symphony Automation in Ads Manager | **Free** for TikTok for Business users | Symphony API exists (access unconfirmed); output auto-labeled "AI-generated", downloads watermarked | [TikTok blog](https://ads.tiktok.com/business/en-US/blog/symphony-creative-studio); [Symphony suite](https://ads.tiktok.com/business/en-US/blog/tiktok-symphony-ai-creative-suite) |

TikTok's case study: Meoky reported **1.8× purchases and +13% ROAS** with product-link videos (same).

### Generative video models (b-roll, product shots)

| Model | Price | Notes | Source |
|---|---|---|---|
| **Google Veo 3.1** (Gemini API, GA Nov 17, 2025; Lite tier Mar 2026) | Lite $0.05/s (720p) / $0.08 (1080p); Fast $0.10 / $0.12 / $0.30 (4K); Standard $0.40 / $0.40 / $0.60 (4K); audio included; only successful generations billed | **Max 8 s per generation**; ≈ **$0.64–3.20 per 8 s 1080p clip** | [CloudZero](https://www.cloudzero.com/blog/veo-3-pricing/); [CloudPrice](https://cloudprice.net/models/google-veo-3-1) |
| Gemini Omni 1.2 Flash | ~$0.07/s 720p, $0.104/s 1080p, $0.209/s 4K | On Google's pricing page | [Google AI pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| Veo 3 / Veo 2 on Vertex | Retired June 30, 2026 | Don't build on them | [Finout](https://www.finout.io/blog/gemini-pricing-in-2026) |
| Kling 4.0 / 3.0 | 4.0: ~$0.157/s 720p, $0.235/s 1080p (~$7.05 per 30 s); 3.0: 6–12 credits/s; own API units $0.14 (packages from $700); resold pay-as-you-go by fal, WaveSpeedAI | (secondary) | [FreakyJolly](https://freakyjolly.com/kling-ai-guide/) |
| Hailuo (MiniMax) | ~$0.30 per 10 s 1080p clip — cheapest per clip | (secondary) | [TwinAI Labs](https://twinailabs.com/en/compare/hailuo-vs-kling) |
| Runway | Plans from $12/mo annual; Gen-4 Turbo API rates not confirmed | (secondary) | [DIY AI](https://diyai.io/ai-tools/video-generation/kling-ai-pricing/); [Renderful](https://renderful.ai/blog/runway-api-pricing) |
| **OpenAI Sora 2** | Was ~$0.10/s (sora-2), $0.70/s (sora-2-pro) | **Treat as unavailable.** Two Sept 2026 sources report the consumer app discontinued April 2026 and the **API shut down Sept 24, 2026**; LLM Gateway lists it "Deactivated". Only an older May 2026 guide shows it available **[conflict resolved toward newer sources; verify on OpenAI's pricing page]** | [CloudZero](https://www.cloudzero.com/blog/veo-3-pricing/); [GenMagic](https://genmagic.co/video-api/pay-as-you-go-vs-sora-subscription); [LLM Gateway](https://llmgateway.io/models/sora-2); [Crazyrouter](https://crazyrouter.com/en/blog/ai-video-generation-api-pricing-may-2026-comparison) |

### Voice

ElevenLabs 2026 plans: Free; Starter $6; Creator $22; Pro $99; Scale $299; Business $990/mo; API 0.5–1 credit per character (secondary: [AISaaSToolkit](https://aisaastoolkit.com/blog/elevenlabs-pricing-2026)). ElevenLabs has an MCP — a restricted connector (speech/transcription) and a full connector (image/video/music) at `https://api.elevenlabs.io/v1/mcp` (observed first-hand in the research session). HeyGen TTS is $15/1M characters.

### Platform-native generators

| Feature | Status | Source |
|---|---|---|
| Meta Advantage+ creative: generate video from static assets | **GA** (Advertising Week NY, Oct 6, 2026) | [Meta](https://business.meta.com/news/advertising-week-new-york-2026/) |
| Meta Muse Image 2 / Muse Video 2 powering Advantage+ creative and **Ads Creative Studio** | Announced Dec 2026 | [Meta newsroom](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/) |
| Image Animation, Video Expansion, Catalog-to-Video (Nov 2, 2026); advertisers solely liable for AI-modified content under terms effective **Nov 20, 2026** | Secondary, unverified against Meta's terms | [Common Thread Co.](https://commonthreadco.com/blogs/coachs-corner/meta-just-launched-ai-video-ads-from-static-images-and-your-legal-liability-deadline-is-november-20) |
| Advantage+ Creative enhancements on by default: music on Reels, 3D animation of statics, text bars, "Expand Video" (AI fills 9:16), AI product backgrounds with no approval step | Secondary | [LeapBuzz](https://leapbuzz.com/blog/meta-advantage-plus-creative-ai/); [Admove](https://admove.ai/blog/meta-advantage-creative-best-practices-for-2026) |
| TikTok Smart+ Creative Selection (Q4 2026 preview) auto-adds AI-generated assets | No rollout date | [TikTok Q4 preview](https://ads.tiktok.com/business/en-US/blog/tiktok-product-preview-4q26) |

**Rule:** review or disable Meta's default AI enhancements per ad, since the advertiser carries liability for what they generate.

---

## 2. Formats, hooks and scripts that convert on cold traffic

All format guidance comes from practitioners and vendors (several sell AI UGC tools) — directional, not platform data.

- **Native beats produced on Meta in 2026:** a real face, a real claim, a real demonstration; format archetype is "the biggest creative decision" ([Kompozy](https://kompozy.io/guides/high-performing-meta-paid-social-creative)).
- **AI UGC rules:** write the angle before picking an avatar; open on the problem or payoff, never the brand; a line a real person would say; most arresting visual in frame 1; ~10 opening lines per body; AI for testing, human creators for scaling ([Kompozy](https://kompozy.io/guides/ai-ugc-ads-best-practices)).
- **Length:** 15–25 s (35–60 words) for cold TikTok/Reels ([Adminting](https://www.adminting.com/blogs/high-converting-ugc-hook-formulas-script-frameworks)); other guides say 21–34 s ([Ecomdy](https://ecomdymedia.com/blog/tiktok-ad-formats-specifications-guide)) or 15–30 s with a 3 s hook and subtitles ([Medialeto](https://medialeto.com/en/knowledge/tiktok-ads-video-format-requirements/)) **[conflict — default 15–25 s, test 30 s]**.
- **Hook categories:** curiosity, pain point, news/discovery, dream/goal, social proof; test ≥3 per concept ([UGCDrop](https://ugcdrop.com/blog/ugc-ad-hooks)). Frameworks: pattern interrupt, question, trend-jacking (3–7 day window), before/after contrast, FOMO, demonstration ([Sovran](https://sovran.ai/blog/best-hooks-for-video-ads)).
- **Winning traits:** specificity beats generality; honesty/skepticism is the best hook; one product, one message (e.g., "I ordered eight things, here are the three I'm actually keeping") ([CineRads](https://www.cinerads.com/blog/ugc-ad-examples-that-convert)).

**Script template [heuristic]:**

| Time | Beat | Content |
|---|---|---|
| 0–3 s | Hook | On-screen text + spoken line + strongest visual |
| 3–8 s | Problem | Agitate the pain |
| 8–15 s | Demo | Product solving it (use real product footage or image-to-video from real photos) |
| 15–20 s | Proof | Real reviews, results, "X sold" — only if true |
| 20–25 s | CTA | Offer + action |

**Formats to rotate:** demo, problem/solution, unboxing, before/after (check Meta/TikTok rules — weight-loss before/after is restricted), "TikTok made me buy it", green-screen over product page, listicle ("3 reasons…"), founder story, opinion-style UGC (**not** a fake customer review). Burn in captions (muted viewing). Use music only from TikTok's Commercial Music Library or Meta's licensed audio ([TikTok CML](https://ads.tiktok.com/resources/help/article/commercial-music-library)); strip TikTok music before cross-posting ([05 §5](05-tiktok-ads-and-shop.md)).

---

## 3. Export specs and safe zones

Safe zones on a 1080×1920 frame, compiled from platform templates, checked Dec 14, 2026 ([Chipscat](https://www.chipscat.com/en/blog/safe-zone-tiktok-reels-shorts/), secondary):

| Placement | Top | Bottom | Left | Right | Extra |
|---|---|---|---|---|---|
| TikTok In-Feed | 240 | 660 | 120 | 120 | Button column 180×420 at x 780–960, y 840–1260 |
| IG/FB Reels & Stories | 269 | 672 | 65 | 65 | Meta: 14% top, 35% bottom, 6% sides |
| YouTube Shorts | 288 | 672 | 48 | 192 | — |
| **Universal (use this)** | **288** | **672** | **120** | **192** | — |

| Output | Spec | Source |
|---|---|---|
| Master | 1080×1920 (9:16), MP4/H.264; 1440×2560 recommended by some | [PodVector](https://podvector.ai/articles/paid-marketing/ad-creative-copy-and-ugc/facebook-ad-video-pixel-size-2026) |
| Meta Feed | 1080×1350 (4:5) and 1080×1080 (1:1); <4 GB | [fb-answers](https://www.facebook.com/fb-answers/meta-ads-video-specs/) (low confidence) |
| TikTok | 9:16; min 540×960, ≥720×1280 recommended; one guide says 60 s max | [Ecomdy](https://ecomdymedia.com/blog/tiktok-ad-formats-specifications-guide); [Reach Influencers](https://reach-influencers.com/tiktok-ad-specs/) |

Placement: hook titles upper-middle of clear area; captions above bottom margin; logos left; faces centered with eyes at upper third. Feeds may center-crop 9:16 to 4:5/3:4/1:1. Meta's "Expand Video" auto-fills ratios but adds AI pixels.

---

## 4. Creative testing metrics and benchmarks

| Metric | Formula | Benchmarks | Source |
|---|---|---|---|
| Hook rate | 3 s views ÷ impressions | Meta avg **25.44%** (88k+ ads, 2026); ~20% floor, 30%+ strong, 35%+ scales. Another: 25–30% good, >40% top decile. TikTok: 30–40% competitive, 40%+ elite | [Kompozy](https://kompozy.io/guides/high-performing-meta-paid-social-creative); [Auroscale](https://auroscale.com/blog/good-hook-rate-meta-video-ads); [Adminting](https://www.adminting.com/blogs/high-converting-ugc-hook-formulas-script-frameworks) |
| Hold rate | ThruPlays ÷ 3 s views | <10% weak | [Conversion Design](https://www.conversion-design.com/blog/meta-ad-creative-best-practices-2026); [Segwise](https://segwise.ai/blog/when-to-kill-a-creative) |
| Outbound CTR | clicks ÷ impressions | Meta median ~1.62–2.19% (top 10% ≥3.10%); TikTok median ~0.84% (top 10% ≥1.80%) | [Adminting](https://www.adminting.com/blogs/high-converting-ugc-hook-formulas-script-frameworks) |

**Diagnostic rules [sourced, practitioner]:** hook <20% (Meta) / <25% (TikTok) → rewrite only the first 3 s; strong hook and hold but CTR <1% → fix offer/CTA. A controlled hook test changes only the first line and holds every later frame, speaker, offer and audience constant ([Wittelsbach](https://www.wittelsbach.ai/blog/meta-ads-creative-hook-test/)). Fatigue = rising frequency + rising CPM + falling CTR → ship the next batch ([Kompozy](https://kompozy.io/guides/ai-ugc-ads-best-practices)). Top brands also treat Meta's own spend allocation as a creative signal ([Foxwell](https://www.foxwelldigital.com/blog/the-meta-creative-testing-frameworks-top-brands-use-in-2026)). One vendor reports fatigue windows shrinking to 2–3 weeks under Andromeda ([TheOptimizer](https://theoptimizer.io/blog/how-to-test-ad-creatives-on-meta-after-the-andromeda-update-2026-playbook), unverified).

**Cadence [heuristic]:** 3–5 concepts × 3–5 hooks per product; kill variants with hook rate <20% after enough impressions; iterate bodies on hook winners; refresh winners weekly or bi-weekly. Spend-based kill/scale rules are in [04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules).

---

## 5. AI labels, FTC and likeness rules

This is the **canonical AI-disclosure section**.

| Rule | Requirement | Status / penalty | Source |
|---|---|---|---|
| **TikTok ads** | Tick "This ad contains AI-generated content" for fully/significantly AI media, altered footage, voice clones (not needed for lighting, background removal, denoise). "Label if unsure." Not available for Spark Ads (organic rules apply). **Duplicating a campaign resets the toggle.** TikTok auto-labels via detection and C2PA (Nov 2025); auto labels can't be removed | Undisclosed AI → rejection/restriction | [TikTok policy](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content); [Ads & Assets](https://adsandassets.com/articles/ai-disclosure-rules-for-ads); [TikTok Support](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content) |
| **Meta ads** | "AI info" auto-applied when Meta's tools generate/edit media or third-party AI is detected (C2PA etc.), from **June 1, 2026**; photorealistic AI humans may be labeled next to "Sponsored". Advertiser disclosure **mandatory only for political/social-issue ads**; self-disclosure available in CA, NY, EU and others. CTC claims undisclosed AI is a rejection reason — **conflicts with Meta's own pages** | Label is not a penalty; misleading claims are | [Meta Help](https://www.facebook.com/business/help/1010479435004531); [Meta newsroom](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/); [CTC](https://commonthreadco.com/blogs/coachs-corner/meta-ai-ad-labels-mandatory-disclosure-ecommerce-2026) |
| **New York GBL §396-b** | Conspicuous disclosure when an ad knowingly contains a "synthetic performer" (AI human likeness not recognizable as a real person); audio-only and AI translation exempt | **In force June 9, 2026**; $1,000 first, $5,000 each after | [NY Senate](https://www.nysenate.gov/legislation/laws/GBS/396-B) |
| **California SB 1050** | Clear and conspicuous disclosure for ads prominently featuring a synthetic performer ("this performance features a synthetic performer") | Signed Sept 16, 2026; **start date not stated** | [CA Legislature](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB1050) |
| Amazon Ads (reference) | Synthetic-performer disclosure for NY-served ads from June 9, 2026 | — | [Amazon Ads](https://advertising.amazon.com/help/GZZX6RJVMWBVBB6W) |
| **FTC 16 CFR 465** | Bans testimonials misrepresenting that the reviewer exists or used the product (incl. AI). **No blanket ban on avatars**, but an avatar delivering a fake testimonial is prohibited; unauthorized celebrity avatar violates the rule | Up to ~$51,744–53,088 per violation | [eCFR](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465); [FTC Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) |
| Likeness / consent | HeyGen digital-twin creation requires a consent step (avatar-consent API); TikTok custom avatars are built from real people | — | [HeyGen Help](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained) |
| Music | TikTok business accounts must use the Commercial Music Library even for organic posts | — | [TikTok CML](https://ads.tiktok.com/resources/help/article/commercial-music-library) |

**Compliance checklist (run on every asset before upload):**
1. TikTok AI toggle on (re-check after duplicating campaigns).
2. C2PA metadata intact.
3. Avatar ads carry on-screen "AI-generated" / "synthetic performer" text — national ads reach NY and CA.
4. No first-person purchase claims ("I bought this and it changed my life") unless reproducing a real, documented, consented review; prefer "Here's how this works…".
5. No face or voice clone of a real person without written consent.
6. Licensed/commercial-library music only.
7. No health, weight-loss, "guaranteed" or personal-attribute ("you" + condition) claims (see [04 §5](04-meta-ads-facebook-instagram.md), [05 §6](05-tiktok-ads-and-shop.md)).
8. Asset log row written: generator, model, cost, AI flag, policy-check result.

---

## 6. End-to-end pipeline

| Step | Action | Tool (API = automatable) |
|---|---|---|
| 1 Ingest | Product title, images, real reviews, price; competitor ads | Shopify Admin GraphQL; Meta Ads MCP `ads_library_search`; TikTok Creative Center / Commercial Content API |
| 2 Angles & scripts | 3–5 angles × 3–5 hooks, 35–60 words; compliance lint | LLM |
| 3 Visuals | Hero shots (HeyGen image $0.28, Gemini/Nano Banana, GPT image); 3–8 s b-roll via **image-to-video from real product photos** to keep the product accurate | Veo 3.1, Kling, Hailuo (vendor API or fal/WaveSpeed) |
| 4 Presenter | Stock avatar or consented twin | HeyGen Avatar 6 Turbo; Creatify |
| 5 Voice | Skip if avatar tool voices script | ElevenLabs; HeyGen TTS |
| 6 Edit | Assemble, captions, commercial music, disclosure overlay, safe-zone check | ffmpeg; HeyGen HyperFrames/sandbox render ($0.15/min 1080p30 per note 03) |
| 7 Variants | Swap first 3 s × N; render 9:16, 4:5, 1:1 | — |
| 8 Policy review | Separate evaluator agent checks claims/disclosures | LLM evaluator ([08 §4](08-ai-agent-architecture.md)) |
| 9 Upload | Paused; AI toggle on | Meta Ads MCP (`ads_creative_upload_media`, `ads_create_creative`); TikTok MCP/Marketing API |
| 10 Measure | Hook, hold, CTR, CPA → feed winners to step 2 | Ad MCPs |

**One-call shortcuts:** Creatify URL-to-Video API (5 credits/30 s); TikTok Symphony product-URL → video (free); Meta catalog-to-video inside Ads Manager.

---

## Open questions / gaps to verify

- Whether the TikTok Marketing API/MCP can set the AI-content disclaimer programmatically; Symphony API access requirements.
- Official Sora status on OpenAI's page; Runway Gen-4 API rates.
- Primary-source pricing and commercial-use terms for MakeUGC, Captions/Mirage, Synthesia, Argil, Luma, Pika; Arcads API availability; ToS commercial-rights clauses for each vendor.
- Image/editing tools (Photoroom, Pebblely, Midjourney, Flux, CapCut, Descript, Opus Clip, Submagic) not researched.
- Official Meta and TikTok spec pages (max size, duration, bitrate) not fetched.
- Text of Meta's Nov 20, 2026 terms change; California SB 1050 effective date; other state likeness/voice laws (e.g., Tennessee ELVIS Act).
- No sourced end-to-end cost per finished ad; no official guidance on creatives per ad set.

## Sources

- HeyGen pricing / Help / blog — https://www.heygen.com/pricing ; https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained ; https://www.heygen.com/blog/ai-video-generator-pricing
- Creatify API docs — https://docs.creatify.ai/billing ; https://creatify.ai/api
- TikTok Symphony — https://ads.tiktok.com/business/en-US/blog/symphony-creative-studio ; https://ads.tiktok.com/business/en-US/blog/tiktok-symphony-ai-creative-suite
- CloudZero Veo 3.1 pricing — https://www.cloudzero.com/blog/veo-3-pricing/
- Google Gemini API pricing — https://ai.google.dev/gemini-api/docs/pricing
- Finout — https://www.finout.io/blog/gemini-pricing-in-2026
- LLM Gateway Sora 2 — https://llmgateway.io/models/sora-2 ; GenMagic — https://genmagic.co/video-api/pay-as-you-go-vs-sora-subscription
- FreakyJolly (Kling); TwinAI Labs (Hailuo); DIY AI / Renderful (Runway); AISaaSToolkit (ElevenLabs)
- Meta Advertising Week NY 2026 — https://business.meta.com/news/advertising-week-new-york-2026/ ; Muse Video 2 — https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/
- Kompozy; Adminting; UGCDrop; Sovran; CineRads; Wittelsbach; Foxwell; Auroscale; Conversion Design; Segwise (creative practice)
- Chipscat safe zones — https://www.chipscat.com/en/blog/safe-zone-tiktok-reels-shorts/
- Ads & Assets AI disclosure — https://adsandassets.com/articles/ai-disclosure-rules-for-ads
- NY GBS 396-B — https://www.nysenate.gov/legislation/laws/GBS/396-B ; CA SB 1050 — https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB1050
- FTC 16 CFR 465 and Q&A — https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465 ; https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers
- Meta Business Help AI info — https://www.facebook.com/business/help/1010479435004531
- TikTok Commercial Music Library — https://ads.tiktok.com/resources/help/article/commercial-music-library
