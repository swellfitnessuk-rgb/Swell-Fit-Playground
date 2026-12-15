---
name: higgsfield-video-ads
description: How to plan, prompt, cost-check and generate AI video ads and explainers with Higgsfield (Happy Wan, Seedance, Marketing Studio, Ads Studio). Use whenever making or editing a video, image ad or voiceover visual for Swell Fit through the Higgsfield MCP tools.
---

# Higgsfield video ads (learned 2026-12-15)

Sources: Higgsfield blog "Why your AI videos don't look real" (@adilinthewildtempo) plus its "Stylized VFX + Camera" Claude skill; Higgsfield guides on small-business ads, product videos and AI UGC; Higgsfield MCP tool docs; YouTube Happy Wan tutorials (see bottom). Vendor and creator claims are theirs, not verified.

## Rules of this account
- Always `estimate_video_cost` and tell the owner the credits before any generation. Never repeat a generation call to retry (it charges again). Balance was 206.45 credits on the Ultimate plan; no free trial or unlimited allowance was visible via `show_usage_limits`/`balance`, so do not assume the "two free 45 second runs" until the owner confirms where they see them.
- Never generate fake customer testimonials or invented reviews. A narrated explainer with real product footage is fine. Disclose realistic AI content where platforms require it.
- Real product accuracy beats pretty: use real footage or photos of the actual bag as references. Don't show the bag doing things it can't (check swell-fit-icp-ads for facts).

## Why AI video looks fake: three mistakes (from the blog)
1. **Empty world.** Describe a lived-in, specific setting: a real kitchen with a tap, kettle, plant, morning light; props, other life in the background (max ~3 background stations).
2. **Dead camera.** Give the camera one purposeful move per shot (push-in, handheld with a reason, whip pan that follows an object), a lens look (24mm wide with deep focus, 85mm shallow), and move on the action beat.
3. **Random editing.** Plan shots with timings and hard cuts; 2-5 s per shot, no gaps/overlaps; each shot starts where the last ended.

## Prompt architecture (Happy Wan / Wan 3.0 style)
Block order, only the blocks needed:
1. **Overall** (one paragraph: who, where, feeling, format e.g. "vertical 9:16, 24 fps")
2. **References**: what to TAKE and DON'T TAKE from each (@Image 1 = the bag: exact shape, colours, logo; don't take background)
3. **World (single source of truth)**: describe the room, light and scale once; shots only describe action and framing
4. **Subject** details
5. **Camera**, **Light**
6. **The take / Shots** with timecodes: `Shot 1 [0-4s] ...` each ending with **END STATE** (positions, open/closed states, who is in frame)
7. **Consistency** rules (same face/outfit/bag in every frame)
8. **Dialogue** (`Name says: "line"`, or `No dialogue.`), **Sound** (own lines, timecoded), music (or `No background music.`)
9. **Style**, then **Negative list** (write negatives inside the prompt; things that must not appear only)
- Single take opener: `Generate single shot. One continuous N-second take, no cuts.` Multi-shot opener: `Generate multi-shot video. N seconds, K shots, hard cut between shots.`
- Prompt in English, under 20,000 characters. For long tight prompts turn prompt-extension off where the tool offers it.
- Avoid: real people's names, franchise/brand names, readable text or logos in frame, percentages or exact measurements, high-frequency actions, long choreography in one shot, segments under 2 s.
- Continuity: fix counts; keep a human-scale anchor in each shot; reverse angle flips left/right; light sources behind camera can't appear in frame.
- Symptom fixes: solid object turns to liquid -> say "solid opaque, dry edge" and add liquid words to negatives; character turns away -> "head and eyes locked forward"; blurry cuts -> segments under 2 s, regroup into 2-5 s; pan instead of travel -> "dolly right, real lateral travel".
- Compression: cut duplicated rules; keep geometry, END states, timings, light sources, asset tokens.
- Pre-flight: duration within model limit; shots 2-5 s; references numbered in upload order; negatives don't repeat positives; no names/logos/readable text.

## Models seen in Higgsfield MCP (check `models_explore` for current limits)
- **Happy Wan / Happy Wan Prime** (`happy_wan`, `happy_wan_prime`): 2-45 s, 480/720/1080p, native audio, up to 50 reference images, 10 reference videos (45 s total), 10 reference audio clips; modes generate / video_edit / video_extend. Best fit for a ~45-60 s explainer (a 60 s piece = one 45 s take + a short extension, or two takes cut together).
- **Seedance 2.5** (`auto`): 4-30 s, omni-reference, 480p draft mode, supports unlim in some plans.
- **Wan 3.0 / Prime**: 2-30 s.
- **Marketing Studio** (`marketing_studio_video`, 12-15 s) for templated UGC/product ads from a product link or photos; **Ads Studio** for ad creatives. `/faceless-video` is NOT for ads or product demos.
- Other tools: `generate_audio`, `list_voices`, `voice_change`, `dubbing`, `sync_so` lipsync, `upscale_video`, `get_presets`, `apps_search`.
- Volume tool flow: `estimate_video_cost` -> `generate_video` with the returned `quote_ref` -> `jobs_wait` -> `show_generation_by_ids`.

## Marketing guidance from Higgsfield's guides
- Before starting: product photos or link, defined audience, ONE main message, placement and CTA.
- Ad elements: hook, product, benefit, proof (genuine only), format (9:16 for Reels/TikTok/Shorts), CTA. Plan for sound-off viewing: on-screen captions carry the message.
- UGC formats that map to our needs: tutorial, before/after, POV demo, unboxing. Hook in the first 2 seconds.
- Test volume: variants of hook/creator/setting is the point, so keep one body video and swap the first 5 seconds per ICP.

## Workflow for the Swell Fit explainer
1. Script locked (see swell-fit-icp-ads + deep-core-training; owner approved a female voice and the core/hips/shoulders wording).
2. Voiceover first (ElevenLabs female voice), measure duration.
3. Shot list with timings matched to the voiceover; mark REAL footage vs AI b-roll.
4. Build reference images of the real bag; write the prompt with the architecture above.
5. Cost estimate -> owner OK -> generate -> review -> captions via /video-montage -> export 9:16 (and 1:1 if needed).

## Happy Wan tutorial notes (YouTube PI2SCwYrcP4, via Gemini, 2026-12-15)
- Tabs: References (images/videos/audio, native audio), Frames (start/end frame), Edit (same length), Extend. **Frames and References can't be mixed** in one generation.
- Every shot needs an explicit time range that fits the total duration. If shots end early the action stretches; if they overrun, actions blend and objects change shape.
- Tag references (`@hero`), put dialogue in quotation marks, name sound effects explicitly; audio is generated in sync.
- Limits: up to 45 s, 50 images, 10 videos, 10 audio clips; 21:9 available.
- Draft workflow: get timing and motion right at 480p, then render the final at 1080p.
- Costs the tutorial showed (older, higher than this account's quote): 45 s at 720p 157.5 credits, 1080p 303.75.
- **Our live quotes (2026-12-15, happy_wan, 45 s, 9:16, audio on): 720p = 90 credits, 480p = 45 credits.** Balance then: 206.45 credits. Always re-quote.
