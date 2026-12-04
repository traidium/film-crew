# Multi-clip projects: cards and shared blocks

When the user is making several clips of one project (same characters, rooms, look, voices), set up **project blocks once**, save them in the conversation, and generate each clip as a **card**.

## Step 0 — Project sheet (ask once)
- Shared Look/colour block, shared Technical, shared Sound blocks, shared Exclude list
- Locations (one card each; "every office card identical")
- Characters (identity lock per character) and voices (voice spec per voice)
- Standing bans (music, text, hands, languages/accents)
- Body language of cards: English or Chinese (see headings below). Dialogue stays in original language.

## Card headings (Chinese example → English)
「格式」format/duration/cut policy · 「素材绑定」reference binding in upload order (`<<<video_1>>>＝…`) · 「开场连续性」start state/link to previous (`接05：…`) · 「身份锁定」identity lock + exactly N people + no twins · 「视觉基调」one-line tone · 「空间」geography (identical across cards) · 「静止锁定」what never moves · 「光线」light by time range · 「镜头列表」shots with seconds · 「双手与解剖」hands/anatomy lock + exclude list · 「摄影机」camera + lip rules + optics (mm) + flare · 「地点与参考锁定」plate fidelity, no add/remove · 「对白」dialogue, language rule, voice reference, line table, voice specs · 「声音」sound design · 「调色与质感」shared grade · 「结尾连续性」end state · 「排除」exclude list.
English equivalents: FORMAT, REFERENCE BINDING, OPENING CONTINUITY, IDENTITY LOCK, VISUAL TONE, SPACE, STILL LOCK, LIGHT, SHOT LIST, HANDS & ANATOMY, CAMERA, LOCATION & REFERENCE LOCK, DIALOGUE, SOUND, GRADE & TEXTURE, ENDING CONTINUITY, EXCLUDE.

## What stays verbatim between cards
Grade & texture, hands/anatomy, voice specs, exclude list, geography, "no music" lines, plate-fidelity line. Only these change per card: bindings, opening/ending continuity, tone, light times, shot list, camera numbers, dialogue lines, still-lock extras.

## Chaining
End each card with the exact state the next card starts from (`end: leaning toward the terminal, panting, waiting`). Next card opens `接NN：…`. Camera-path videos are numbered and trimmed (`MTC_08_arc-left_5.5-10s`).

## Fixed geography rules
- Everyone faces the same side in every shot (`he always faces frame-left, gaze leaves frame-left`).
- Device/terminal location on the desk fixed; back wall elements fixed.
- Place states per time: corridor light 4000 K flat → at 4 s half-brightness + red rotating beacon (one pass per second); `only the beacon's core rotates`.

## Hands rule
If hands aren't needed: `hands rest on the keyboard below frame, never enter frame`. If needed: five fingers each, proportions correct, left/right actions per time range, exclude list: extra, missing, fused fingers, deformed hands, extra limbs.

## Dialogue duty
Every line gets: speaker, time range, on/off-screen, lip-sync yes/no, tone. The rule `his lips move only for his own lines; while the computer speaks or in silence he listens with mouth closed`. Voice of the machine: flat, metronomic.

## Per-card self-check
Counts of people (zero where required, no reflections), counts of fixed objects, lens equivalent, no flare unless listed, sound belongs only to this clip, chain states match the neighbours.
