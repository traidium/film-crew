---
name: cinematic-video-prompt
description: Write production-grade prompts for AI video generation tools (Seedance 2.5, Cinema Studio Video and similar) in the structured, lock-everything style of winning contest entries. Use whenever the user wants a video-generation prompt, shot list, multi-shot sequence, lip-sync/music-video prompt, video extension, continuity clip, remaster, video-to-video edit, slapstick/comedy shot, creature or VFX shot, or asks to fix/improve a prompt whose output went wrong (wrong cut, swapped characters, extra props, music added, face drift). Trigger even if they only say "make a prompt for this scene", mention @Image/@Video/@Audio references, "Seedance", "Cinema Studio", "hard cut", "lip sync", or paste an old prompt.
---

# Cinematic Video Prompt

Turns a scene idea into a prompt that controls an AI video model the way the best contest entries do: every reference has one job, every risk gets its own lock, timing is explicit, and the model's default mistakes are named and blocked.

## Core philosophy (internalize before writing)
1. **One visual idea.** State it in one sentence first (e.g. "body frozen, only the head moves"). If you can't, ask.
2. **Channel split.** Each input does one job: video = motion/framing/timing only; images = identity or place; audio = voice/timeline; text = glue + exceptions. Say what each is USED FOR and NOT TAKEN.
3. **Describe behaviour, not mood.** "Eyes stay the same size, no flinch" beats "stays calm". Emotion = something that stops (breath, blink, fingers).
4. **Name the model's default mistake and block it.** Every rule in a good prompt is a scar from a failed output.
5. **Cause and effect with physics.** Speed changes, transformations and entries are tied to physical events (gap, door, smoke), never abstract effects.
6. **Layer repetition only where it's hard.** Repeat the single hardest constraint 3 times (top, action, locks). Don't repeat everything.

## Workflow

### Step 1 — Intake (ask only what's missing, max ~5 short questions; use ask_user_input_v0 if available)
- Target tool (Seedance 2.5 / Cinema Studio / other) and duration, aspect ratio (16:9, 4:3, 2.39:1, 9:16)
- One-sentence visual idea; single take or N shots (durations per shot?)
- Inputs: which @Image/@Video/@Audio exist, and the role of each (character / place / "exact view" vs "geography only" / motion-only video / voice sample / master audio). Keep the user's label format as-is.
- Dialogue? (language, speaker, order, tone per line, accent, what is silent)
- Continuity: standalone, **extend** (first frame = last frame of video_1), **continuity-reference** (video only tells state), part of a **project** (reuse look/sound blocks)?
- Output language of prompt body: English default; Chinese card format if the user works in it. Dialogue always stays in its original language.
- **Hardest thing for the model in this scene?** (hands, swapped twins, prop count, cut placement, mouth sync, direction of head turn…) → this becomes a CRITICAL block.

If the user gave a full description already, skip questions and state assumptions in one line.

### Step 2 — Pick a family → read `references/families.md`
Q follow-cam one take with layout sketches · R macro liquid transformation · S JSON structured prompt · T camera-path story clip · N still-image sheets/plates (see image-sheets.md) · O chained 20 s sequence · P ≤4 s insert · M short multi-shot with one continuous voice (2–4 shots, anchor/narrator) · L micro-beat (≤6 s, single gag/gesture; keep prompt short) · A short-style · B one-take drama · C Cinema Studio scenario · D multi-shot project · E music-video/lip-sync · F video-to-video/remaster · G extend/continuity · H period music-video · I static slapstick comedy · J card project (Chinese cards) · K creature/material VFX.
For clips ≤6 s with one tiny event, default to family L and add heavy blocks only after a failed output.

### Step 3 — Assemble
Read as needed:
- `references/blocks.md` — reusable blocks (look locks, audio policy, no-text, atmosphere, skin, technical, locks, positive constraints)
- `references/camera.md` — lens/FOV/axis/zoom/handheld/speed rules
- `references/dialogue-audio.md` — lip-sync, language, accents, absent voices, master-audio timing, cut-vs-audio priority
- `references/performance.md` — acting, physics, comedic timing, desync of background people
- `references/critical-locks.md` — "X — CRITICAL" and "= failed take" patterns, counting, prop ledger, state locks, hidden transformations, freeze
- `references/video-reference.md` — video as motion-only, depth maps, remaster, edit (replace/keep), extension
- `references/materials-vfx.md` — chrome, fire, jelly, woven creatures, rigid geometry, hex palettes
- `references/sketches-keyframes.md` — layout sketches, first/mid/last-frame references, bridge shot, renumbering hazard
- `references/image-sheets.md` — stills: character/vehicle/casting sheets, location plates, chip left/right trap, plant-and-payoff
- `references/anti-defaults.md` — what models add by default and the exact wording to block it
- `references/project-cards.md` — multi-clip projects: fixed card headings, shared blocks, chain of start/end states

### Step 4 — Self-check before delivering
- Every @ reference has USE FOR / NOT TAKEN.
- Times add up to total; cuts listed once in FORMAT and again in shot flow; "no other cut".
- Each shot: lens/FOV, camera side, first frame, action with seconds, who is in frame (and who is NOT).
- Dialogue: exact quoted text, speaker, tone, timing, "each spoken exactly once", others' mouths closed.
- Audio is a closed list; music explicitly banned (unless user wants it).
- Counts locked (people, props, animals) and the hardest constraint is in 3 places.
- Contradictions flagged to the user (e.g. 4:3 vs vertical; "no zoom" vs period zoom look; cut on a downbeat when there's no music; text allowed on a prop vs "no text").
- Ends with a "likely failure → which block to strengthen" note (see `references/revision.md`).

### Step 5 — Deliver
Default: one copy-ready prompt in a code block. If the user works in a JSON/structured format (or asks), deliver the same content under fixed keys (see blocks.md, structured JSON format).
Give one copy-ready prompt in a code block, then 3–5 lines: assumptions, flagged contradictions, and the 2–3 rules most likely to need tightening after a bad output. Don't pad with theory.

## Revision mode
If the user pastes a bad result or says "it did X wrong": read `references/revision.md`. Add one rule per observed failure (name the wrong behaviour + state the right procedure); don't rewrite the whole prompt.

## Style rules for the prompts you write
- Concrete nouns, numbers (metres, degrees FOV, percent of frame, seconds to 0.1 s), hex colours when colour matters.
- Left/right always "from the camera" unless stated; define each character's side.
- Positive procedure + negation ("lifts right hand, drags, lowers same hand" + "no cigarette in mouth").
- Ban unwanted languages/accents when mixing languages.
- Never invent names/IDs for references: use the labels the user supplies.

## Self-check script
`python scripts/lint_prompt.py prompt.txt` flags common structural problems (time ranges that overlap/leave gaps, no music ban, refs without a role, cut-count mismatch, spoken-aloud risk). Run it on any long prompt before delivering and fix what it reports.
