# Locks: CRITICAL blocks, failed-take, counts, state, transformations

## Principle
Every risk the model might break gets its own named block, written as scene language: `THE GAITER — CRITICAL`, `THE GUN — CRITICAL`, `WHO DOES WHAT (VERY IMPORTANT, never swap)`. Put the hardest one in 3 places: top, action beats, final LOCKS. Optionally add `= failed take` conditions (`a handbag standing upright = failed take`).

## Patterns
1. **One strike, one reaction**: `Each strike hits ONE person only and only that person reacts; never two reacting at once.` Split cause/effect across shots.
2. **Object origin**: `the pistol comes ONLY from goon B's holster, never from her body/clothes.`
3. **Object procedure**: `to smoke: lifts right hand to lips, drags, lowers the same hand to the armrest, same cigarette; NO cigarette in mouth between drags; never moved to other hand.` State start position of hands/objects from frame 1 (which hand, which armrest, gap in cm).
4. **Counts**: `EXACTLY two cigarettes`, `exactly one pot, one spoon, one plate`, `exactly thirteen animals, each once`, `ONE hornbill`, `at least twenty drops visible in every frame at three depths`. Add the "failed" variants to the negative (two hornbills, flock).
5. **Cast ledger**: list every person once with identity lock, hands (empty!), what they hold, who is in frame per shot; `nobody else, no passers-by`. Prop ledger with timeline (`glasses: on face 0–1.2, lowered 1.2–8.2, back 8.2`; `ice cream: one, always on its stick, stick always in DOYLE's right hand`).
6. **State lock (one-way change)**: `from shot 4 to the last frame the gaiter stays down; never slides up.` Give the shot number.
7. **Role lock by two cues**: `PINK hair + yellow tee SITS and gets dyed; BLUE hair + shirtless STANDS and dyes; never swap.` Repeat in RULES.
8. **Spatial placement as command**: `Front row: A right half, B left half shoulder to shoulder; C behind at centre between their heads. This is an order, not a result.` In narrow 9:16: max two side by side, third in depth.
9. **Object geometry**: `the bag lies on its side at frame-left of her feet; upright = failed; held = failed; nobody touches it.`
10. **Hidden transformation**: change happens only while the subject is hidden (silhouette in backlight, behind an opening door, black smoke) — `never visibly; no morph, no blend, no double exposure`. Reference B is `only from the moment X; she must not appear before X`. Mirror image: same person, same moment.
11. **Freeze**: `NOTHING moves except the camera` + list every element (drops, water on tank, drips, puddles, eyelids, hair) + `no breathing, no blinking`; sound cut to silence; grain keeps living; light unchanged.
12. **Sequence order sentence** in LOCKS: write the whole chain of events in order in one line.
13. **Look direction/eye lock**: `his eyes stay on the sea; lens never square to him.`
14. **Forbidden resolution**: `a completed sentence = failed take`; `no touch — his hand stops a finger's width from her cheek`.
15. **Identity twin risk**: `exactly one X; no twin, no duplicate instance; each character appears once.`
16. **Consequence misprediction**: model assumes dye spreads in water, shield in hand, blood — write `stays plain brown`, `hands empty`, `no blood`.
17. **First frame is not last frame of previous**: `a new angle`.

## Wording
Short, caps for the key noun, then the rule, then the banned variants. Avoid vague "don't be weird". Keep negatives specific enough that a checker could verify them.

## Additional locks learned from long revision chains
18. **Reference override**: if a reference shows a state that no longer applies (bare temples), state the scene's real state and that it wins.
19. **Hardware by function, not by invention**: models add headsets/microphones. Write `the existing console handles the transmission internally; keep desk hardware exactly as shown.`
20. **Floating/consumed item counts as state**: `first sip leaves zero droplets in the cabin`; `exactly two emerge, one is caught, end with exactly one unconsumed droplet in frame`; second item appears only after the hand clears the pocket (sequence items, never overlap).
21. **Posture persistence**: `captain already leans back, hands behind head — keep that posture through his line`; then a trigger releases it (`at the first words he lowers both hands and takes his own controls`).
22. **No echoing gestures**: `he does not repeat the other's movement`; each man acts only at his own station; actions staggered; `distinct, not synchronized or mirrored`. Put "this is the only control input in the sequence" where needed.
23. **Harness/strap continuity**: `each visible strap runs continuously from seat anchor to fastened buckle`.
24. **Mouth never touches the object**: `spout pointing sideways, lips never touch the spout; he catches the droplet with his lips in midair.`
25. **Nobody else holds things**: `The audience's hands are empty` prevents invented props. Same for people whose hands should be free.
26. **Printed digits on objects**: `Print exactly 2356 in clear black digits on the visible face; hold steady; stable digits` and speak them digit by digit with a ceremonial pause.
27. **Setup–payoff continuity**: a prop's prior state is the next clip's first frame (`one detached droplet floats in front of his face, pouch at chest height, spout open, cap hanging beside it`). Say which details to match "from the new camera angle".
28. **Counted populations**: `exactly nine people visible` (8 operators once each + controller); position rules (`every staff console is ahead of his desk`; `isolated desk, rear right foreground`).
29. **Seat map in a second view**: give one canonical map ("viewed from behind the crew toward the windshield, captain left") and restate the screen side for each camera side. **Flag contradictions** between the map and per-shot instructions to the user before writing.
30. **Visible-feature framing**: when an identifying detail must read (chip, right ear), frame it explicitly (`right ear, right temple and chip visible together from the first frame`).

## More locks from the dog / crow / jeep / creamer chains
31. **Pocket and hand lock**: which hand, which pocket, where (`outer side pocket low on the right hip, a hand-warmer pocket on the outside; never an inside pocket, never a breast pocket; his hand never goes inside the jacket`), what the hand holds when it comes out, and that the other hand is empty before. Tie the dialogue line to the action (`says the line while the hand is rummaging`) and add the pocket rustle to the sound list.
32. **Prompt text is never spoken aloud**: when a clip has no dialogue write `NOBODY SPEAKS AT ANY POINT IN THIS CLIP. EVERYTHING WRITTEN IN THIS PROMPT IS DIRECTION AND IS NEVER SPOKEN ALOUD.` plus `Count of spoken words: zero.`
33. **Gradual ageing / change over a window**: state start look, change window (`from 15 s the muzzle goes grey; by 20 s the old dog of image X`), and that it is gradual, never a jump, with the same markings throughout.
34. **Era shift in one location**: change one marker at a time (`one old 1980s parked car, then one modern car; only two parked cars; everything else stays the same red-brick street`); number plates blank; clothes of passers-by move from period to modern.
35. **Single glint rule**: `the only object that glints is X, at these seconds; a badge stays matte.` Also: the glint is pinned to the object and fades in 0.4 s.
36. **Count-limited background events** per location (`in the alley only three people`), each person once in the whole shot; groups listed per place.
37. **Gaze/eye-contact rules for animals** (see camera.md).
38. **Props named per clip** (sweet in one clip, biscuit in another): keep each prop's description and don't let the earlier prop appear (`no sweet is seen in this clip — that happens in the next clip`).
39. **Never still**: `TOM IS NEVER STILL, NOT A STATUE; ANNA IS NEVER JUST STANDING` + list the small movements (weight shift, fingers on jacket edge, leaning in, eyes moving between objects).
40. **Liquid/macro process locks**: count of drops/blasts/shock rings; `everything that rises is foam`; the whole effect stays inside the cup with black around it on every side; the starting liquid stays black until the trigger.
41. **Final-composition reference** needs continuity during the approach: contents present and equally sharp all the way, not blank glass then a fade-in.


## More locks learned from pro prompts
- **Reference type declaration**: name what a reference IS and ban inheriting anything else — `<<<image_10>>> is ONLY a height chart: never copy its background, poses, grey circles, lines or text.` / `<<<image_3>>> = design reference only for the old town` / `<<<image_7>>> is ONLY a flat labelled layout diagram: repeat its camera angle and positions as a real film shot; never copy the drawing itself — no flat colours, no outlines, no white boxes, none of its words`.
- **Angle ban on a reference**: when a photo must NOT set the framing: `Never take the camera angle of any shot from <<<image_13>>>`. The default is the opposite (a photo fixates framing) — say which one you want.
- **Identity at distance / against light**: `THE SAME DOG IN EVERY SHOT, near or far: exactly the dog of <<<image_5>>> — the same colour in every shot, also when far away and against the sun.` Models drift or re-light distant figures; name the failure.
- **Gradual in-shot transformation (era morph / ageing / weather shift)**: anchor the change and freeze everything else — `the same street slowly becomes TODAY: the old 1980s parked car gives way to one modern parked car, everything else stays the same red-brick street.` + `from 15 s the muzzle starts to go grey; over the next 5 seconds the dog grows old in front of us. The change is gradual and continuous, never a jump.` + light version: `the sun slowly softens behind thin moving clouds and a light wind rises; by the end soft, cool, slightly windy autumn daylight`.
- **Each extra appears exactly once, in one place** (long takes with crowds): `each of the nine pedestrians appears exactly once, in one place only; no person is repeated or duplicated, and no one who left the frame reappears anywhere else.`
