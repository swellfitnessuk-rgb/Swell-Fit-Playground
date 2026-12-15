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

## Director workflow notes from two tutorials (YouTube ktGkJfxNN9M and vUYq38wC_xI, Adil; via Gemini, 2026-12-15)
Treat as one creator's workflow; Gemini's reading, not verified frame by frame.

**Ktg: "3-hero commercial" (assets, scenes, editing)**
- Three stages: **Assets -> Scenes -> Editing.** Director mindset: plan like a real shoot, split the story into blocks (one block = one prompt, can hold several scenes) before generating.
- **4-beat structure: Setup, Problem, Choice, Resolution.** Maps neatly onto our hook -> pain -> solution -> CTA. When intercutting stories, match beats to beats (setup to setup, etc.) and give every cut a reason.
- **Asset sheets before scenes:** clean character sheet (grey background, body views, big face close-up), outfit sheets, prop sheets, a flat-graphic logo made separately so the model doesn't invent a logo each time. Upload sheets for background people too or the model invents random inconsistent ones.
  -> For Swell: build a **Swell Fitbag sheet from real photos** (front, side, filled, folded, logo close-up) and a mannequin/character sheet; use them as references in every shot.
- **Draft cheap, finalise once:** 480p drafts to judge movement and framing, then render the final at 1080p. Combine the best parts of different takes in the edit.
- **Use physical reference for complex motion:** if text can't describe a movement (squat, knee lift, warm-up), film yourself or a friend doing it and feed that video as a reference. -> For exercise accuracy (split squat, carry) film Martin/a coach with the real bag first.
- Common mistakes: plastic skin from over-smoothing image models; colour/lighting presets that shift every shot (pick one preset up front); missing sheets for background characters; relying on words alone for complex motion (wastes credits).
- Quality checks: compare faces, logos, kit details to the sheets; check intercut beats make narrative sense.

**vUY: 3D blocking before generation**
- Plan camera paths and character/object movement in a rough 3D scene (Blender with the Higgsfield plugin, or the browser tool "3D Jutsu"), export the blocking as a **motion/video reference**, add character sheets and location reference images, then generate (Cinema-style model, 15-30 s, one continuous shot). Text alone for complex multi-location shots "falls apart"; blocking locks in the camera and saves re-rolls and credits.
- Higgsfield MCP has `scene_builder_3d_*` tools and a `/3d-jutsu` preset (load with `get_preset_instructions {preset:"/3d-jutsu"}`) for this. Useful later for a controlled product-demo camera move; not needed for a simple explainer.
- Prompting pattern he uses: give the agent the story, ask for separate editable paths for camera and characters, then refine one change at a time (e.g. keep the opening, replace the ending).

## More tutorial notes (YouTube sCukTWZEt7Q short film; kFKpcCHkuPI 30-second delivery-app commercial; same creator, via Gemini, 2026-12-15)
- **Keep assets separate and reusable:** project folders for characters, props, locations, scenes; character sheet (face left, full body right, plain grey background); outfits generated separately from the character so wardrobe can change without redoing the character; locations separate too. Save them as reusable named elements.
- **Give the model a colour palette** (hex codes) so all locations/shots share one look; use an editing pass (via Claude + an image editor model) to fix small things like sign text or an overcrowded table without regenerating everything.
- **Direct the performance first, choose the voice after:** draft at 480p to test acting, angles and action, then try voice presets (voice-change tool, cheap/free iterations) to match the performance. For us the voice is the approved female ElevenLabs voice, so write the VO first and time shots to it.
- **Continuity fixes:** add background landmarks, layout maps (colour-coded seat/position maps) and establishing shots when the model puts people or objects in the wrong place; mask cuts with a character's back or a close-up detail; match camera motion across cuts for seamless match cuts.
- **Interview-style A-roll rule (symmetrical, centred, key light, dark background)** is one way to keep a talking-head consistent.
- **Cost warning:** the creator estimated roughly 200 to 2,100 credits for a full multi-scene 30-second commercial with retakes. Our balance (about 206 credits) is only enough for simple, mostly drafted pieces, so keep Swell videos short, shot-limited and mostly real footage plus a few AI inserts.
- Tools he names (names as transcribed by Gemini, may be imperfect): Cinema Studio, Soul Cinema (about 8 images per credit), a "Dream 5.0 Pro" image editor, and a Seedance-style video model; always confirm current model names with `models_explore`.
