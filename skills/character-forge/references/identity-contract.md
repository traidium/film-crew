# Identity contract — the locked layer

## The contract
Once a character exists, its identity items are locked forever: face shape and features, skin tone and texture, age, expression baseline, body proportions, signature marks (moles, freckles, scars, braces, glasses, painted marks), and the base hair colour and texture. Everything else — wardrobe, hair styling, makeup, accessories, props, age-shifts announced as flashbacks — is a variable.

## The feature inventory (write it before anything else)
Face shape · brows (shape, density) · eyes (shape, colour, lids) · nose · lips · skin (tone, texture: pores/freckles/blush, condition) · hair (base state: colour, texture, length, part) · age read · build and proportions · signature marks · signature objects (glasses, watch, plasters, clips).
Photoreal example anchor: "sallow pale skin, gaunt angular face, sunken cheeks, sharp cheekbones, slightly crooked nose, dark circles under tired hazel eyes, light ash-blond hair grown out and messy, thin patchy beard with bare gaps on the cheeks". Even a cheek mole is a contract item.

## The edit-chain grammar
KEEP EXACTLY: [identity items, marks, signature objects, rendering style, backdrop, light, grain]
CHANGE ONLY: [the variables — numbered, each with construction details]
NO [colour/object] anywhere: [what this version excludes — e.g. "no apron, no crimson anywhere"]
Cross-panel: match the changed item across all panels; each element appears only where it naturally falls within each panel's crop.

## The diptych (engine A presentation)
Two panels, one continuous reality: full body (or three-quarter) + extreme close-up of the face, same moment, same light. Standard light rig: cool light on the full view, warm side light on the close-up — kept identical across every iteration. "The frame feels found from where someone would sit."

## Temporal variants
Announced explicitly: "the same man a few years earlier, when he was happy" — identity held, condition changed (rested skin, groomed hair, posture). The time shift is a stated variable, never a silent drift.
