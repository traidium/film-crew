# Failure modes → fixes (the scar library)

Each rule here is a scar from a real failed output. Add one line per new failure; never rewrite the whole prompt.

| Observed failure | Fix to add |
|---|---|
| Stylized world reads as a toy miniature | Never-miniature clause inside the world law; scale anchors with human-sized comparisons |
| Flat 2D painting / matte backdrop look | "real 3D geometry and depth, NOT a flat 2D painting" + volumetric light + AO; keep volume in every panel |
| Grey, lifeless shadows | "shadows are coloured, never grey" + cool/warm shadow map |
| Unmotivated beauty light on faces/surfaces | "no automatic face brightening or unmotivated beauty lighting" inside the look block |
| Camera drifted / reframed on an edit | PRESERVE list: exact camera angle, crop, composition; "do not change the framing" |
| People, hands, reflections snuck in | Empty-of-people clause + "no human reflections" (mirrors, lacquer, screens) |
| Text, logos, plates appeared | "no readable lettering, no logos" + specify the ONLY allowed text as an exception |
| Hero colour drifted to a look-alike | Hex the hero + ban impostors ("never olive, mint or emerald") |
| Glossy CGI plastic surfaces | Material names + matte/weight language; "clean glossy CG" into MUST NOT |
| Object wandered between panels | "the same object is in the same place in all panels; identical materials, colours, lighting" |
| Extra objects added to a blockout layout | "do not move, add or remove objects; every block becomes the object described, in exactly that place" |
| Daylight leaked around curtains | Seal edges: "the rail and outer edges tight against the wall; no light escapes onto the ceiling or around the sides" |
| Added object floats (no grounding) | Contact shadows beneath + behind; "let the existing light cast natural contact shadows" |
| Sheet panels labelled or captioned | "no panel labels or captions; thin clean white gutters" |
| New light spilled everywhere | Spill limit sentence per light: what it must NOT touch |
| Slow, dreamy look on a storm scene | Named motion state: "fast shutter: spray frozen as separate droplets" |

## Record
After each fix, log it in the project sheet: behaviour (wrong) → procedure (right) → where in the prompt the rule now lives.
