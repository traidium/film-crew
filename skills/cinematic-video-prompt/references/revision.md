# Revision: fixing a prompt after a bad output

Principle: **each rule is a scar.** Do not rewrite the prompt; add the smallest rule that names the wrong behaviour and the correct procedure. Keep earlier rules that were working.

## Procedure
1. Ask (or infer) the exact failure: what appeared / vanished / swapped / moved / was heard.
2. Classify using the table, apply the fix, place it in 3 spots if it is the hardest constraint.
3. Tell the user which block changed and what to watch for next.
4. If the same failure persists twice → change strategy (hide it behind an occluder, remove it from frame, count-lock, split into separate shot) rather than adding more adjectives.

## Fix table
| Observed failure | Fix |
|---|---|
| Music appeared | add `NO MUSIC — CRITICAL` at top + closed audio list + Chinese line if relevant |
| Wrong accent / language | accent ban list + `never translated` + language ban |
| Voices swapped/blended | `two different people, never mixed`; voice spec each; per-line voice tag |
| Lip movement during other's line | `others' lips closed; listening = performance` |
| Extra person/prop | ledger count + `none else`; add the failed variant to negative |
| Characters swapped roles | role lock with two visual cues + repeat in RULES |
| Wrong hand/object position | start-position block (which hand/armrest/gap) + return procedure |
| Hand deformities | repeat finger rule; hide the hands; pose open hands |
| Reaction by two people at once | one-strike-one-reaction + split across shots |
| Reference sheet leaked | USE FOR/IGNORE; `ignore layout & background` |
| Reference frame copied | `DO NOT use as frame`; new angle statement |
| Depth-map grey leaked | add depth-map sentence + full-colour requirement |
| Camera zooms in | lock framing with %, NEVER medium/close, landmarks list |
| Turned head showed face | define direction via camera–subject–wall; forbid frontal reveal; use rear-side shots |
| Fire/rain wrong look | rain dull streaks; no all-orange; palette hex |
| Transformation visible morph | hide behind occluder; time-ranged reference swap |
| Freeze not total | enumerate each element frozen; `nothing moves except camera` |
| Drops vanish when camera climbs | count + depth layers in every frame + failed-take line |
| Same framing reappears | `do not return to any framing`; end-state description |
| Cut inside word / wrong place | list cut times 3×; shift picture cut for audio; `no other cut` |
| Shot too short/merged | `exactly N shots; shot K full X s` |
| Sound from other clip generated | `not generated here; added in post` |
| Mask shows lips | solid knit, no opening, cloth bulges |
| Object count changes (toilet breaks early, bar halves) | timestamped state + physics ("exactly two big pieces + chips, never dust") |
| Look too clean/plastic | name flaws + skin block + NOT list |
| Model ignores long prompt | shorten; move hard rule to top; remove soft prose; keep numbers |

## Record
Offer to append the learned rules to the project sheet so later clips inherit them.

## Lessons from real revision chains (what changed between attempts)
- **Negation → positive procedure**: "captain doesn't repeat the navigator's move" became "hands rest on his own controls; this is the only control input."
- **Layout vs. cast confusion** in casting sheets: models repeated one collar; fix = enumerate each cell with its own garment shape and add the repeated item to the ban list.
- **Tinted overlay text** (lettering took the screen's colour) → add a text colour lock block: `lettering stays white; badge red with white letters`.
- **Droplet drift/count problems** → count states (zero / two / one) and who catches what; second item only after the first is cleared; add the physics (`drifts toward the sensor with faint airflow; a visible air gap remains`).
- **Planet grew or appeared too early** → distant, small, constant apparent size, enters from the frame edge only as the arc turns.
- **Harness glitch** → strap continuity line.
- **Invented headset/mic** → state how the function is performed by existing hardware.
- **Chip not visible / on wrong side** → frame the right temple, right ear and chip together; viewer's-left note.
- **Posture drift** (hands leave head early) → posture persistence + explicit trigger.
- **Camera in wrong side** → define the axis, which person is near/left and far/right, and repeat in each shot's coverage line.
- **Duplicated final composition** → `begin from a different camera setup; do not repeat the preceding clip's final composition.`
- **Reference state contradiction** → override sentence.
- **Cut felt like a dissolve/portal** → hidden match cut wording.
- Always scan the user's chain for **self-contradictions** (seat sides, screen directions, the ship's heading) and ask which is canonical before writing.

## More revision lessons (dog/biscuit, crow, coffee, jeep)
- Model cut inside a take at a camera move → add `NO CUT at 8 s: the camera only comes closer`, `a new sketch never means a cut`.
- First cut felt like a push-in → define the cut as a real angle/direction/background change.
- Model reached into the wrong pocket → pocket location lock, never-list, other hand empty.
- Dog stared into lens → `a little past the lens, not into it`.
- Door opened too early/late, camera stopped → camera never stops; door timing relative to the camera approach.
- Nest and window merged → thirds placement + clean wall between + focus pull finishes before the drop.
- Window interior vanished during push-in → contents continuously present, same brightness/clarity.
- Crow looked at the camera on a front orbit → never looks at camera.
- Glints everywhere → only one glinting object, with seconds.
- Shape-reference image copied as the final frame → mark it MID reference and say the motion continues past it.
- Model produced a still ending on the shape → "nothing stops it; motion continues to the last frame."
- Piano/music appeared under silent SFX → repeated explicit ban + "SFX are the only sound".
- Prompt words were spoken → "nothing is spoken; the text is direction."
- Image numbers shifted between versions → re-check every label.
