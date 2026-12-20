---
name: ai-video-generation
description: "Choose and use AI tools for ad video, avatars, b-roll, product images and voice (HeyGen, Veo, Kling, Creatify, ElevenLabs, TikTok Symphony) with cost control. Use when producing or costing AI creative."
---

# AI video and image generation

Use this skill to produce AI creative at a known cost (source: `docs/03-ai-video-creation.md` §1, §6). Prices change often; verify before quoting.

## Tool landscape (Dec 2026)
- **Avatars/UGC:** HeyGen — prepaid API from $5, Avatar 6 Turbo ~$3/min at 1080p; consumer plans $29/$49/$149. Creatify — URL-to-Video API (5 credits per 30 s). Arcads ~$110/mo, no API found.
- **Generative video (per second):** Veo 3.1 ~$0.05–0.60 tiered, 8 s max clip; Kling ~$0.16–0.24; Hailuo ~$0.30 per 10 s clip; Gemini Omni Flash ~$0.07. **Sora's API reportedly shut down Sept 24, 2026** — treat as unavailable.
- **Voice:** ElevenLabs; HeyGen TTS.
- **Platform-native:** TikTok Symphony (free, product URL → video, auto-labeled); Meta image-to-video in Advantage+ creative (GA Oct 2026).
- Rough cost per finished variant: $1–10 (estimate).

## Pipeline
1. Ingest product title, images, real reviews, competitor ads.
2. Scripts: 3–5 angles × 3–5 hooks (from the creative strategist).
3. Visuals: hero shots; 3–8 s b-roll via **image-to-video from real product photos** so the product stays accurate.
4. Presenter: stock avatar or consented twin.
5. Voice (skip if the avatar tool voices the script).
6. Edit, captions, licensed music, disclosure overlay (`video-editing-and-specs`).
7. Variants: swap the first 3 s × N; render 9:16, 4:5, 1:1.
8. Policy review, then upload paused.

## Rules
Never show the product doing something it can't; no real person's likeness without written consent; log generator, model, cost and AI flag per asset.

## Output
Production plan with tool per shot, cost estimate, and the asset log.

---
Skill M4 in `docs/expert-roster.md`. Lead: `ai-video-producer`. Used by: `ai-video-producer`, `creative-strategist`, `creator-partnerships-specialist`, `integrations-engineer`.
