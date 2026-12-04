# Families (pick one, then combine blocks)

Common skeleton order (trim for short prompts):
REFERENCES → GOAL/SCENE CONTEXT → LOOK/STYLE → CHARACTERS/IDENTITY → LOCATION MAP → FIRST FRAME → FORMAT MODE (cuts) → OPTICS/CAMERA → TIMELINE/ACTION → ACTING → PHYSICS → LIGHTING/COLOUR → AUDIO (+policy) → CRITICAL/LOCKS → NEGATIVE.

## A. Short style-led (≤10 s, fantasy/stylised)
References each "ONLY" + "ignore sheet layout/grey background". GLOBAL STYLE with named flaws (lens, grain, halation) + NOT list. 100% matches for identity + what the character must NOT do. Audio = closed list + policy. Timeline in seconds. Example look strings in looks section of blocks.md.

## B. One-take drama (dialogue from audio file)
"ONE SINGLE CONTINUOUS TAKE" rule at top, middle, end. Audio = MASTER TIMELINE. Pauses written with durations + "DO NOT FILL PAUSES WITH ACTION" + banned fillers. Camera: restrained handheld, never cross the axis, the deeper the scene the less it moves, stay on the listener. Subtext only via ban list ("never explicit, never romantic"). One lens for whole take.

## C. Cinema Studio scenario
Headings: SCENE CONTEXT, ACTIVE REFERENCES (@name + text description + "100% matches"), LOCATION MAP (metres, what is never shown), FIRST FRAME AND SPATIAL BLOCKING, FORMAT MODE, OPTICS/CAMERA, ACTION TIMING (decimal seconds), ACTING (objective/status, behaviour), PHYSICS, LIGHTING, AUDIO (voice spec + line order). Technical camera model not needed: write behaviour ("zoom never stops, crash zoom overshoots and slams back, focus hunts").

## D. Multi-shot project clip ("N shots. Total X s")
Top line: shot count + per-shot durations + "hard cuts, no transitions". Per-shot LENS LOCK (FOV° + mm) + "No focal drift". Named CRITICAL blocks per risk (THE SCRIPT, ONLY THREE PEOPLE, THE GUN…). Speed locked per shot (fps/shutter) when slow-mo: slow-mo only in shots with no mouth. End with LOCKS summary. Template in blocks.md (Style/Texture/Skin/Technical).

## E. Music video with master audio
`@Video 1 is a black-screen carrier; audio = master`. THE TRACK (describe the sound in words: bpm, key, held notes), THE WORDS with stretched spelling for held notes ("clouuuud"), mouth rules for held notes (opens once, closes only when voice ends), ONE MOUTH ONLY, hands follow music not words, cuts on phrase borders. ACTING TASK (scene direction / motive / goal / obstacle / tactic + moment-to-moment per line + gaze safety). ANTI-AI-TELL, hex colour palette, POSITIVE CONSTRAINTS last. See dialogue-audio.md.

## F. Video-to-video / remaster / edit
See video-reference.md. Short paragraph format works. Remaster = "same everywhere, differs only in: [list]". Edit = REPLACE list + KEEP list + silence if SFX added later.

## G. Extend / continuity
Two meanings — ask which:
1. **Extend**: "First frame = exactly last frame of video_1, nothing changed" + full description of that frame + "continues with no pause" + same camera/lens/light.
2. **Continuity reference**: "video_1 only tells where the scene stands; do NOT reuse its images; do not return to any framing it contains." Rebuild every frame from references.
Reference blocks with time ranges/state ("only from the moment she steps out of the beam"; "must not appear before X"). Hidden transformations (see critical-locks.md). Write end-state ("接05"-style) so next clip can chain.

## H. Period music-video (e.g. 1995 East Coast)
4:3 (flag if the user also wants vertical), 35 mm/16 mm colour-negative grain, period optical zooms tied to vocal accents, street life with named background actions at different rhythms, nobody looks at camera. Lip-sync shots vs silent B-roll shots: B-roll rules = lips still, no generated music, diegetic sound allowed. Cut priority: shift the picture cut, never retime audio. End on the last audible word; forbid forming words not in the audio.

## I. Static slapstick comedy
Camera deliberately locked, extreme wide: lock framing with percentages and list of visible landmarks + NEVER medium/close. PACING block (slow until trigger, chaos after). Role lock by two visual cues ("pink hair + yellow tee SITS"). Prop procedure (count, which hand, start position, return position). Timed beats with a pause before the reaction. Fight order spelled out. Water/dye "stays plain brown". Thai/other dialogue in quotes with tone in parentheses. "Purely comedic, harmless." Camera-aware performers is a style choice: state it.

## J. Card project (Chinese or any fixed-heading cards)
See project-cards.md.

## K. Creature / material / VFX
See materials-vfx.md: real animal + non-real material, TEXTURE vs IDENTITY, size chart, fixed left/right sides, cast ledger with count, fire/chrome/liquid rules.

## L. Micro-beat (≤6 s, one gag or one gesture)
Use when the whole clip is a single tiny event (a light turns on, an indicator changes colour, a hand reaches a switch). Keep the prompt SHORT (≈250–400 words). Heavy blocks (look lock, full audio policy, long negatives) are added only after a bad output (see revision.md).

Skeleton:
1. `N seconds, ratio. One continuous [grounded live-action] shot in [place, year]. Real-time action and [deadpan] performance.`
2. REFERENCE ROLES, one line each: `exact face/build/clothing`, `established geometry and physical switch`, `exact prop front and shape`, `exact device and scale; only the indicator changes colour`.
3. CAMERA AND LIGHT: position, height, angle, what must be in frame together (face, both hands, switch), what light keeps the key detail readable, one short move tied to an action ("lateral move only as he reaches").
4. Time beats in seconds, each = state + one change. Start frame already mid-state.
5. SOUND: closed list tied to visible sources; sync each sound to a visible contact ("click on finger contact"); state which things are silent.
6. HOLD: exact cut moment and what sound decays under it.

Techniques unique to this family:
- **Single-variable lock**: say what the ONE changing element is and what does not change (`only the indicator changes colour, silently`). Everything else stays identical, including expression logic (the mood flips because the indicator flips).
- **Limb-to-contact lock**: `follow the same wrist and forearm all the way to contact; the bag stays in his left hand; right hand is empty` — prevents hand teleporting or swapping.
- **Cause-and-effect at the same frame**: `the light comes on at the exact click and illuminates his face in the same frame`.
- **Deadpan = ordinary behaviour after a reset**: after the trigger the face returns to neutral and he resumes the mundane action (chewing), no reaction acting.
- **HOLD line**: `Cut as X reaches Y, with Z decaying under W.`
- Add only the checks that matter: counts of the key prop (`exactly one piece`), no text, no music.

## M. Short multi-shot with one continuous voice (≈8–20 s, 2–4 shots)
Use when a single voice (anchor, narrator, announcer) runs across several hard cuts, and the shots between are crowd/world shots with no visible speaker, ending on the speaker on camera. Sci-fi/news/broadcast style.

Skeleton:
1. `N seconds, ratio. [Genre, year]. K shots in one edited clip: [names]. One continuous [anchor] performance links all shots. End with [closing effect].`
2. REFERENCE ROLES one line each (`exact` for places/faces, `visual casting basis` for crowds, `exact housing, size, indicator position; casing keeps original finish; only the LED glows` for a device, `voice identity, timbre, accent only` for audio).
3. CAST AND VISUAL CONTINUITY (population lock).
4. Look paragraph: palette, light logic (warm spill + soft fill so several faces read at once), keep wider city darker, skin/fabric/grain.
5. Shots: `a–b s | NAME — purpose`, camera move, who is where, background life with different actions, line of voice to be carried.
6. SOUND, HOLD.

Techniques:
- **Population lock**: `Every visible person — background pedestrians, people behind glass, anyone inside a vehicle — already has [trait] and wears [device] on [side]. Established from frame one, consistent.` Pair with an anti-drift line: the trait must not appear only on the foreground people. Add `everyone carries on with ordinary, capable body language` if the trait must read as normal, not alarming.
- **Readable-detail lighting**: ask for light that makes the trait readable on several nearby faces at once (brows, noses, jaws, temple device), wider scene darker.
- **Voice across cuts**: `Begin the voice on frame 1. Cut mid-glide while the same sentence continues. Carry the same read through the cut at the same pace and level. Cut to the studio immediately after "forward."` Mark the cut on a word. Keep vocal level and mic perspective identical in all shots; ambient city sound low under the voice and falling away at the studio cut. Voice is off-screen in the world shots: nobody in them mouths it.
- **Two lines, one performance**: `Deliver both sentences as one continuous broadcast performance`; the on-camera line begins after one natural breath, with precise lip sync; hold the gaze half a beat after the last word; the last word finishes clearly before the closing effect.
- **On-camera screen text**: list the exact lettering, badge, branding and headlines to keep fixed in reference positions; this is the allowed exception to a no-text rule (text only on the broadcast graphics).
- **Single-variable device**: `casing retains original finish; only the tiny LED glows steady green`.
- **Closing effect with timing**: `11.6–12 s full-frame CRT power-off: the whole image — anchor, rear display, graphics — collapses to one thin horizontal line at screen centre, contracts, extinguishes to full black.` Specify what collapses, duration, and `silent; end on full black`.
- **Crowd life**: several actions at different speeds and levels (some descend, some wait, some talk, one laughs briefly; vehicle behind glass). Dozens of distinct citizens at different depths; some pass close enough to read features.
- **Generation variance note**: multiple generations of the same fully-locked prompt will look nearly alike. If the user wants variety, vary one element on purpose (angle, move, line delivery) and keep the rest.

## N. Still image: reference sheet / casting grid / vehicle sheet / location plate
See image-sheets.md. These stills later become references for video clips. Write them for reusability (neutral reference lighting, clear views, counted cells) and plan which later shot will use them.

## O. 20-second chained sequence in a long sci-fi project
Each clip: refs with roles → continuity block (seat map, screen sides, chips, wardrobe) → shots with times → SOUND with physical sources → HOLD. Chain by stating the previous clip's final physical state (`video_1 = final physical state only; begin after this moment from the new angle`). Mission control / cockpit / exterior / insert shot types: see camera.md (reveals, match cut) and critical-locks.md (counts, seat map, posture). Keep all hard rules identical between clips; vary one thing deliberately.

## P. Insert (≤4 s, UI/object)
Tight oblique on a display or speaker, tiny camera slide, text appears at a stated second (legible, steady), icon pulses N times, one sound with decay, HOLD "end mid-slide". Use family L rules.

## Q. One-take follow-cam with layout sketches (character + animal, era shift)
See sketches-keyframes.md and camera.md ("one-take chase"). Structure: look lock → scene context → sketches with time windows → identity blocks (face from photo refs, heights) → dialogue list → acting ("never still") → camera (starts close, pulls back only after trigger, follows the animal at its height, leaves it only when a new subject enters) → light change over time → take timeline with seconds → physics → continuous sound block → end frame.

## R. Macro liquid transformation shot (single locked shot)
See materials-vfx.md. Overhead macro, tripod pinned, first-frame reference + shape/mid reference, setup beat, counts, SFX-only sound with explicit no-music line.

## S. Structured JSON prompt
See blocks.md (JSON format). Same content, fixed keys; used for long single takes (flying camera) where each lock gets its own key.

## T. Camera-path story clip (vehicle approach, door, walk)
One continuous shot whose subject is the camera path: start geometry (height, distance, side, what fills each half), "THE ONLY THING WITH TIMING" for the camera, event timings relative to the camera, face never in frame, counts, `nobody speaks; prompt text is not spoken`, lighting `nobody lit separately; do not raise ambient`.
