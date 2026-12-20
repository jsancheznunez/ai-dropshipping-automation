---
name: video-editing-and-specs
description: "Edit and export ad videos to TikTok, Reels, Stories and Feed specs with safe zones, captions and licensed music. Use when finishing, resizing or checking a video before upload."
---

# Video editing and platform specs

Use this skill to finish videos correctly (source: `docs/03-ai-video-creation.md` §3).

## Specs
- Master: 1080×1920 (9:16), MP4/H.264.
- Meta Feed cuts: 1080×1350 (4:5) and 1080×1080 (1:1); <4 GB.
- TikTok: 9:16; ≥720×1280 recommended.

## Safe zones (pixels on 1080×1920)
| Placement | Top | Bottom | Left | Right |
|---|---|---|---|---|
| TikTok In-Feed | 240 | 660 | 120 | 120 (plus button column at x 780–960, y 840–1260) |
| IG/FB Reels & Stories | 269 | 672 | 65 | 65 |
| YouTube Shorts | 288 | 672 | 48 | 192 |
| **Universal (use this)** | **288** | **672** | **120** | **192** |

## Rules
- Hook title upper-middle of the clear area; captions above the bottom margin; logos left; faces centered, eyes at the upper third.
- Burn in captions. Use music only from TikTok's Commercial Music Library or Meta's licensed audio; strip TikTok music before cross-posting.
- Add the AI/synthetic-performer disclosure overlay where required (`ai-disclosure-and-likeness`).
- Feeds may center-crop 9:16; check 4:5 and 1:1 crops by eye.

## Output
Export list (file, ratio, resolution, duration) and a pass/fail safe-zone check.

---
Skill M5 in `docs/expert-roster.md`. Lead: `ai-video-producer`. Used by: `ai-video-producer`, `creative-strategist`, `meta-ads-specialist`, `tiktok-specialist`.
