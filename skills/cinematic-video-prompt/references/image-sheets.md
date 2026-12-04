# Still images: reference sheets, casting grids, plates, establishing stills

Stills are production assets that later feed video prompts as references. Write them so a video model can match them. Landscape 16:9 unless told otherwise.

## Common rules
- `ONE character/vehicle shown in N views` or `exactly N cells`; no props, extra figures, captions, letters, numbers, borders, watermark unless needed.
- Lighting for reference, not drama: `broad soft frontal light, gentle bilateral fill, both eyes/temples/sides readable, no dark half-face, no heavy brow shadow`. Plain seamless background (off-white / grey / white with faint contact shadows).
- Make the sheet easy to reuse: complete shoes visible, margins around figures, same scale and baseline for full-body views.
- Declare what the sheet is NOT for: `identity only, not pose`, `chip design only, not the person who wears it`.

## Character sheet (3 views)
LEFT large straight-on face close-up (whole head, both ears/temples, shoulders) · CENTRE full-body front (arms slightly away from torso, relaxed hands) · RIGHT full-body back (same hair/costume/proportions; head and body fully facing away). Same identity, age, hair, body, costume, equipment in all views. Costume described by construction (offset concealed closure, bonded seams, flat pockets) and colour; ban what it must not read as (armour, lab coat, spacesuit, glowing trim, logos, badges, jewellery).
Face design: shape, eye colour, brow thickness, nose, hair texture, asymmetry; expression neutral/closed-mouth with "room for X later".

## State variants
- **Before/after sheets**: customer BEFORE a device: `NO NEURAL CHIP: both temples bare, no socket, port, scar, indicator, jewellery.` AFTER sheet: device present.
- When a later video must use a sheet that contradicts the scene state, **override explicitly in the video prompt**: `his already-attached chipset remains present despite the bare temples in his original sheet.`

## Wearable device placement (left/right trap)
`Exactly ONE chip on the anatomical RIGHT temple, forward of the right ear. In the frontal portrait it appears on the viewer's LEFT.` Add: horizontal orientation, notch/recess side, icon, status LED; `do not mirror or duplicate; do not show it through the back of the head; sits directly on intact skin, no dock/socket/wires/adhesive border; hair clear of it; green indicator readable without casting green light on the face`. Use the object reference for design and an anatomical example for scale ("not the enlarged product views"). In grids: turn each face to show the right temple on the image-left.

## Casting grid (4×2 etc.)
List each cell: number, row/column order, garment shape (shoulder, neckline, layers), colour. Naming each cell separately is what stops a model repeating one collar/silhouette eight times. Add the family-wide ban list (conventional lapels, familiar shirt collars, exposed zippers, drawstrings, armour, spacesuits, glowing trim, logos, wrap collars/robes if they recurred). Consistent head size and eye-level framing, vary angle slightly, vary ages/genders/backgrounds/hair/expressions, plain grey background, small crop margin. Garments: `opaque matte, realistic weight, natural folds`.
When the sheet is "visual casting basis for a crowd" in video, say so in the video prompt (`use the sheet as basis for dozens of distinct adults`); to cast named operators say `once each, one distinct operator per seat; exactly N people visible`.

## Vehicle sheet (grid)
`Exactly six distinct vehicles in 3×2 grid, one complete vehicle per cell`, each cell with: colour, role, silhouette, wheelbase/stance, glazing, lamp pattern, wheel exposure. Top-left reproduces the user's image exactly and sets the material standard. Same low front three-quarter angle, near-side wheels/arches/lower panels readable, generous space, neutral grey floor, realistic tyre contact, no brand marks/people/street. Single-vehicle still: one vehicle, one angle, camera at wheel-hub height, plain dark pavement, soft neutral light, "easy to match in later night shots".

## Location plates and establishing stills
- Interior location still: architecture list (frames, modules, ceiling, floor, far door), materials, lighting, camera (eye-level wide down the aisle), **operating state** (panels closed, indicators lit), then `empty architectural photograph: no people, hands, feet, loose props, captions, dates or watermarks`.
- Ban the genre clichés the model adds: wire-mesh racks, exposed cable bundles, fluorescent tubes, holograms, floating interfaces, smoke, excess neon.
- **Plant-and-payoff detail**: describe a small feature a later shot will use (`low rectangular maintenance cover at the base of the nearest right module, flush, narrow recessed seam, one tiny green indicator; it belongs to the module, not a freestanding cabinet`). Later video: `a dark vent at the base comes into view only after that turn`.
- **Stage-the-next-shot**: `leave space beside the doorway for a customer to step out and turn along the sidewalk in the next shot`; `empty entrance before the customer arrives`; camera position, height and what stays in frame (emblem, threshold, sidewalk).
- Brand emblem: `match the exact emblem outline, linework, proportions, orientation; mount above the entrance`.
- Plaza/stadium still: camera on elevated side terrace, near railing/empty seats, blocks of seats, aisles leading to stage, scale cues (lectern, handrail beside the drum), empty state before the event; light budget (warm-white practicals + cool blue spill).

## Layout sketches
See sketches-keyframes.md (camera-position-only references; moments not shots; file names are not timing; add a sketch when a word-described section keeps failing).
