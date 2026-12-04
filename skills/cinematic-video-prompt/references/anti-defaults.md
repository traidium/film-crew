# What models add by default → how to block (use selectively)

| Default behaviour | Block with |
|---|---|
| Music/score/whooshes | audio policy + closed list; `NO MUSIC — CRITICAL` |
| Subtitles/text/logos/vest letters | NO ON-SCREEN TEXT block; `no letters, numbers, FBI` on costume |
| Clean digital / HDR / plastic skin | `NOT clean digital, NOT HDR, NOT oversharpened, NOT plastic`; named stock/lens flaws; skin block |
| Glossy gimbal glide | `never stabilised, no gimbal, real camera mass` |
| Wide-eyed surprise, flinch | specify eyes same size, relaxed lids, no reaction |
| Frozen glassy stare / doll eyes | `gaze always engaged, natural blinks`; ANTI-AI-TELL |
| Characters look into lens | `nobody looks into the lens` (unless comedy) |
| Camera moves closer in action | locked frame %, `NEVER medium or close`, `no zoom` |
| Morph dissolves in transformation | `tissue jumping under skin, no morph`; or hide behind occluder |
| Symmetric stiff pose | per-limb description + DO NOT list |
| Fingers curl/merge | `ALL FIVE fingers separated, never curl` repeated; hide hands if unnecessary |
| Face/body drift, twins | 100% match + exactly one + identity per shot |
| Reference sheet layout/grey backdrop leaks | `ignore sheet layout/background` |
| Reference image used as a frame | DO NOT use as frame / freeze / zoom |
| Depth-map greyness leaking | `video is a depth map supplying motion only; picture in full natural colour; no grey, none of its texture` |
| Reflection as flat overlay (chrome) | physical analogy + `no outline/oval/frame; never a picture laid on the skin` |
| Fog, light rays, sparkly rain | `no plumes/wisps/beams/rays`; `rain dull grey streaks, never glittering` |
| Golden hour/sunset | `bright midday, NOT golden hour` |
| All-orange fire grade | `never an all-orange frame; flames bright only where they burn` |
| Everyone reacts at once / in sync | desync block; one reaction per strike |
| Extra people/crowd/cars | ONLY N PEOPLE block; `no passers-by` |
| Extra props (second plate/cigarette/glasses) | prop ledger counts |
| Objects appear from nowhere | origin rule; `no object appearing out of thin air` |
| Object lifted wrongly (baby on shoulder) | specify hold: under arm, hand gripping, `never on top` |
| Mouth moves on others' lines | others closed; absent voice rule |
| Model completes unfinished words / continues song | `cut off dead; no trailing sound`; `final audible word` |
| Lip-sync on language mix | language ban list + accent ban list |
| Slow-motion creeping in | `real-time, never slow motion` per shot |
| Shot merged/shortened | `exactly N shots, none merged, shot 2 full 3.8 s` |
| Cut inside a word | `cuts on phrase borders`; shift picture not audio |
| Hands holding guns/props idly | `hands empty, open, not in firing posture` |
| Facial reveal when turned away | `never reveals frontal face`; define direction via camera–subject–wall relation |
| Blood in violence/comedy | `no blood, bloodless, harmless` |
| Creature rendered as real fur/toy | real animal build + material surface only; `never real fur, never toys`; dirty vs clean specified |
| Bear/animal wrong size or species | size in cm + `never brown/never big` + species name + reference |
| Machines/screens warp when camera approaches | rigid-geometry block |
| Light source invented (moon, flare) | `no moonlight`, `lens flare only from X at Y` |

Negative prompt structure: (1) banned behaviours, (2) banned counts/duplicates, (3) banned languages/accents/audio, (4) look killers (CGI, waxy, HDR). Keep it on separate lines in tool UIs that have a negative field.
| Random sparkles/glints on props, jewellery, chrome | glint monopoly: `the ONLY object that glints is X: exactly N times, at these seconds, a small [shape] ~2% of frame width, fading in 0.4 s; everything else (badges, chrome, glass) stays matte` |
| Lens dirt, smears, heavy flare packs | `the lens glass stays clean; the image stays clear and transparent; flare only at the listed sun moments` |
| Hand-drawn outline strokes vanish mid-shot (painterly 3D / 2D-3D hybrid) | line-art persistence lock (see materials-vfx.md, hybrid hand-painted 3D) |
| Phantom cut at a stated no-cut moment | cut budget line + `AT X s THERE IS NO CUT` (see camera.md) |
| Reference photo fixes the framing | `never take the camera angle of any shot from <image>`; say which one you want (photo fixates framing by default) |
| Distant/backlit figures drift in look | `the same dog in every shot, near or far, also far away and against the sun` |
