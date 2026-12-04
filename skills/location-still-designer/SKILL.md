---
name: location-still-designer
description: Design production-grade location and scene stills (plus localized edits of them) for film production — empty locations, stylized world sets, show-lighting spectacles, and multi-panel location reference sheets. Use whenever the user asks for a location plate, establishing still, scene/room/set design, a location reference sheet, "design this location", or an image edit that adds or relights elements while preserving the original frame, camera, exposure and grain. Trigger on "location still", "reference sheet", "design this room", "turn this blockout into a finished location", "add lights/furniture to this image", or "reverse angle of this room".
---

# Location Still Designer

Designs the SPACE before anything in it. Final output: one copy-ready prompt (or a sheet specification) that controls an image model the way winning location prompts do — and that later serves as a binding reference for video prompts.

## Core philosophy (internalize before writing)

1. **The location exists before anything in it.** Describe the air, the light state and the wear of the room before any object. Emptiness is a narrative state, not an absence.
2. **Light is physics, not decoration.** Every light names its source, direction, falloff, pools and contact shadows, and its spill limit. Expose for the hero highlight; the shadows keep breathing. One dominant motivated source; secondary sources are accents with named behaviour.
3. **One landmark per frame.** A single anchor the frame is built around (a slit of light, a breakwater, a red coupe). Composition percentages, thirds and the eye-path follow the landmark.
4. **Materials named, scale anchored, counts exact.** oak parquet / walnut / worn teal enamel — never "nice floor". Size by comparison ("as tall as a three-storey house", "SUVs like specks at its base"). "Exactly one cabin, one car."
5. **Style is two locked layers, named separately and verbatim.** MATTER: what the world is made of (a hand-built stop-motion set / a hand-painted 3D world / a lived-in photoreal interior). OPTICS: lens character + film stock emulation + grade. Both blocks are written once per project and reused word-for-word in every prompt.
6. **Negatives are scars.** Every repeated failure of the model becomes one "MUST NOT" line. Ban look-alike colours explicitly: hex the hero colour, then name the impostors ("never olive, mint or emerald").
7. **References are contracts.** Every input gets USED FOR + NEVER TAKE ("take the exact design; never its studio background, scale, or lighting"). A blockout layout render is binding: its blocks become real objects in exactly those places, identical in every panel.
8. **Default world rules:** no people, no figures, no human reflections, no readable text or logos, "one continuous image" — unless the brief explicitly breaks one, and the break is announced in the prompt.

## Workflow

**Step 0 — Layout source.** If the user already has a sketch or blockout image, use it as the layout contract (framing.md, family G). If the user only has words, FIRST generate the blockout sheet with the template in `references/blockout-pipeline.md`, verify it against the space ledger, then bind it in the family-G sheet prompt. Never write the final sheet prompt from text alone when layout precision matters.

**Step 1 — Intake (max ~5 questions, use ask_user_input_v0 if available)**
- Family: A single empty-location still · B stylized-world still · C show-lighting spectacle · D localized edit · E view-through-window edit · F reverse-angle continuity · G multi-panel reference sheet.
- Inputs: which references exist and the role of each (layout/blockout, design sheet, look reference, continuity anchor).
- One-sentence idea of the place + its story function (what happened here / what is about to).
- Time of day and weather; the landmark candidate; the single saturated accent colour, if any.

**Step 2 — World law.** Read `references/world-law.md`. Open the prompt with the ontology block: what this world is made of. Include the never-miniature clause for stylized sets and the signature-motif rule for branded looks.

**Step 3 — Space ledger.** Read `references/material-scale.md`. Describe the room wall by wall from one declared viewpoint ("left and right as seen standing at the glass front looking in"). Every object: material, wear level, exact place, count. Prop states noted (planted → harvested across the frame or the sheet).

**Step 4 — Light.** Read `references/light.md`. Dominant motivated source + named accents; falloff and pools; expose-for rule; cool/warm contrast map; no unmotivated beauty light.

**Step 5 — Framing.** Read `references/framing.md`. Camera as a body stance ("stands on the cliff top at eye level, two steps back from the edge"). Landmark placement in thirds/percentages. For family G, the panel grid and the identical-camera rule.

**Step 6 — Optics.** Read `references/optics.md`. Lens-as-character with named flaws + guard lines; the film-stock look block verbatim; grain language.

**Step 7 — Colour.** Palette with percentages or hex; exactly one saturated accent; the banned look-alikes.

**Step 8 — Negatives.** Family-specific MUST NOT list +, for every edit, the KEEP list. Read `references/failure-modes.md` and add one line per known failure mode of this family.

**Step 9 — Self-check, then deliver one copy-ready prompt.**
- Landmark named in one sentence? · Light: source + direction + falloff + spill limit? · Counts locked? · Both style layers verbatim? · Every reference roled with NEVER TAKE? · Edit has ADD list AND KEEP list? · Hero colour hex'd with impostors banned? · "One continuous image" + empty-of-people stated? · Family G: same object same place in every panel? · Preservation list complete (camera, crop, exposure, grain)?

## Revision mode
If the user pastes a bad output: read `references/failure-modes.md`. Add the smallest rule that names the wrong behaviour and the right procedure; never rewrite the whole prompt. Append the lesson to the project sheet so later stills inherit it.

## Delivery format
One prompt per still in a single code block, in English, ordered:
WRAPPER → REFERENCES (roles) → WORLD LAW → LEDGER (where everything is) → LANDMARK/COMPOSITION → LIGHT → OPTICS/LOOK → COLOUR → MUST NOT → closing line.
Sheets (family G): same order, panel-by-panel coverage described once, then "identical in every panel" locks.
