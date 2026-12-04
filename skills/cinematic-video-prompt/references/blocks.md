# Reusable blocks (copy, then edit specifics)

## Reference lines
- Place (geography only): `@Image N = the location … Controls geography and materials only; its framing is never reproduced.`
- Place (exact view): `exactly the view of @Image N` — use when the image IS the frame. **Ask the user which.**
- Look-only image: `TAKE its colour, light, haze. NOT TAKEN: anything in it as an object, its framing, its camera position.`
- Character: `@Image N = NAME ONLY; ignore sheet layout and grey background. USE FOR: face/body/wardrobe — 100% match. IGNORE: pose/background/LIGHTING/angle/text.`
- Never use a reference as a frame: `DO NOT use any reference image as a video frame, source plate, start/end frame; DO NOT freeze, push in on, zoom or pan across it.`
- Size chart: `ONLY how big each animal/person is compared with the others. NOT TAKEN: shapes, background, text.`
- Sheet leakage: `the grey backdrop is the reference sheet itself, not part of the scene.`
- Several images, one person: `All its images show one single person.`

## Look locks (choose one; keep identical across a project)
- 16 mm Soviet: `Shot on 16mm colour negative, Kodak Vision3 500T pushed two stops: coarse grain thickening in shadows, thin smoky blacks, low contrast, tungsten warmth vs cold monitor light. Vintage Soviet lenses: swirly bokeh, spherical aberration glow, red-orange halation, veiling glare, soft smeared corners. Nervous handheld, gate weave, focus that searches. NOT clean digital, NOT HDR, NOT oversharpened, NOT plastic skin, NOT gimbal-smooth.`
- 35 mm European crime-drama: `ARRICAM LT, Kodak Vision3 500T 5219 at EI 320, 24 fps, 180° shutter, Zeiss Super Speed Mk II primes, Black Pro-Mist 1/8. Medium grain, subtle halation, soft highlight roll-off, slightly lifted blacks, muted steel-blue/gray-green night palette. No HDR, no glossy digital sharpness.`
- 8K night realism (multi-shot): `8K photorealism, real-world night cinematography, HDR, large-format anamorphic film look with soft oval out-of-focus highlights. NOT a 3D render, NOT a game engine, NOT a cartoon.`
- Genre look: `1990s Hong Kong thriller realism, muted green fluorescent practical light, CRT spill.` / `1960s film stock: naturalistic colour, rich contrast, deep blacks, fine organic grain; no digital sharpening, no halos.`
- Modern digital prestige: `clean contemporary digital capture, no film emulation, no grain, no halation.`
- Wildlife documentary: `real wildlife documentary footage, large-sensor cinema camera, natural colour, fine grain; never animation, never CGI.`
- Cinema Studio short: `High-end commercial cinematography, anamorphic look, fine film grain.` (tool handles gear)
- Day/season lock: state it AND ban the default (`bright midday, NOT golden hour`).

## Technical (24 fps)
`real-time 24fps, true 180° shutter (1/48 s), genuine photographic motion blur, each frame blending into the next. No warping, no morphing, no frame interpolation, no frame blending, no ghosting.` Slow-mo shot: `captured at 180 fps played at 24 fps (7.5× slower), 1/360 s shutter; no speed ramping inside any shot.`

## Texture / Skin
`Texture: matte non-reflective surfaces, [scene materials], no digital gloss, no plastic sheen.`
`Skin: pore-level realism, fine vellus hair, natural asymmetry, no smoothing, no retouching.` Add `light absorbed like true subsurface scattering, never plastic`.

## Atmosphere
`Air carries real density at every depth — continuous soft scattering gradient: nearest sharp, mid a step softer, far softest. Low macro contrast; high micro contrast (pores, weave, rust). No plumes, no wisps, no beams, no rays. Nothing in the air is emitted by anything.` (drop last lines if you WANT haze/rays)

## Colour
Percent budget summing to 100 (`~60% cold silver-blue, ~25% warm red-orange, ~15% accent`) or hex palette (`sky #0f3d93, sand #f08a1f`) + `the fire and the tie are the only saturated colours in any frame` + `nothing is ever pale, hazy, grey or washed out — sharp or out of focus`.

## NO ON-SCREEN TEXT
`no on-screen text of any kind: no captions, subtitles, lower thirds, titles, credits, watermarks, logos, timecode, UI overlays, HUD. Frame clean first to last.`
Exception pattern (readable prop text): `EXCEPT the words "FIRE ALARM" printed on the physical box, part of the object; held legible; no other text.`

## NO MUSIC / audio policy
Short: `Sound: the entire video contains only [closed list]; nothing else is heard — no background music, no score, no dialogue, no subtitles.`
Long: `AUDIO POLICY: no music, BGM, score, song, melody, instrumental bed, synth pad, drone, risers, whooshes, stingers, trailer hits, stylised sound-design impacts. Only synchronous diegetic sound from what is visible. No narration.`
Put `NO MUSIC — CRITICAL` as the first block when music is a repeated failure. Chinese: `无音乐，无配乐。`

## Format mode lines
- `SINGLE CONTINUOUS TAKE. No cuts of any kind. Real-time motion.`
- `CONTROLLED MULTI-SHOT SEQUENCE: exactly N shots, hard cuts at X s, Y s and no other cut. Every shot must appear, none merged or omitted; shot K runs the full 3.8 s.`
- Cuts: `Cuts never fall inside a word`; each cut changes angle AND size.

## FIRST FRAME
`The first visible frame already contains [who] in position, [state], no empty establishing frame, [mouth open on first word / already in motion].` When continuing a clip: `a new angle, not the last frame of video_1.`

## LOCKS (final summary block)
Order of events in one sentence + counts + each character matches own reference + same geography/light across cuts + air density + skin + `No CGI, no rendered look, no AI smoothness, no frozen posing, no stabilised glide, no interpolation, no dropped frames.`

## POSITIVE CONSTRAINTS (end)
List what MUST be in every frame (`alone, at the water's edge, on the beat, fire raining in every frame. No other people, boats, birds, buildings.`).

## Per-shot template
`SHOT n | a–b s | size · angle · what happens`
`In frame: only X (and Y at bottom edge). Position: …` / `Camera: side, height, distance, lens FOV, move.` / `Action with seconds.` / `Cut: hard, A → B.`

## Extra look lock: clean digital anamorphic (Alexa 35)
`Shot on ARRI Alexa 35 with anamorphic lenses — a real expensive feature film: clean digital cinema image, NO film grain, deep but readable blacks, natural muted colours, oval bokeh, very shallow depth of field. Matte natural skin, no shine.`

## Structured JSON prompt format (some tools/teams)
Keys used: format (model, duration, ratio, fps, shot mode, sound) · references (id → role) · art style (overall, 2D/3D hybrid, consistency) · line lock · light · camera (essence, speed, follow, focus, texture, character animation) · continuous action (full prose beat-by-beat) · performance (list) · physics (list) · passers-by (per location + rule) · sound (timeline prose) · hold throughout (list of locks). Keep keys fixed across versions; edit only the changed values and keep a list of what changed.
