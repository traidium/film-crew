# Blockout pipeline — the grey layout contract

Use this when the user has NO sketch/blockout yet: text brief → blockout sheet → family G sheet prompt → finished stills. The blockout is the cheapest possible image that still locks layout, proportions and object placement.

## What the blockout is
A flat, untextured 3D-block render of the space: matte grey architecture (light grey walls, mid-grey floor, dark grey ceiling), with each hero object as a simple solid block in its own flat accent colour. No materials, no textures, no decorations, no text, no people. Precision lives in geometry only.

## Why it works
The final sheet prompt will say "take the layout exactly; never the style". The blockout therefore carries ONLY what must be obeyed (camera positions, proportions, object places, colour coding) and nothing the model might wrongly copy (no brushwork, no shading style, no materials to imitate). Openings/doorways in the blockout become real rooms in the final — declare them in the sheet prompt.

## The blockout prompt template (copy, fill, generate)
```
A flat 3D blockout layout render of [SPACE], for a location reference sheet.
The world is untextured matte grey: light grey walls, mid grey floor, dark grey ceiling. No materials, no textures, no decorations, no text, no people.
[KEY OBJECTS] are simple solid blocks, each in its own flat accent colour: [one accent colour per hero object, e.g. red crates, a yellow bucket, a tall dark spire].
Four panels in a 2x2 grid with thin white gutters. Each panel shows the same space from a different side: front view, back view, left view, right view [or: two opposing views, each at two distances]. Identical eye-level camera height in every panel. Flat even lighting, soft ambient shading only, no cast shadows.
No people, no labels, no captions. Clean precise geometry only. 16:9 per panel.
```

## Rules
1. One accent colour per hero object — the colour is its ID in the contract, not a design choice. Grey everything else.
2. Geometry is the only precision required: ceiling height vs door vs furniture ratios, and each object's exact place.
3. Four panels = the four (or two × two distances) camera positions the final sheet must cover. Declare them in the same order in the sheet prompt.
4. No cast shadows, no texture, no gloss — anything you render is anything the model may copy.
5. Fill the template from the space ledger BEFORE generating: walls, openings (which become rooms), hero objects with their accent colours, counts.
6. After generating, verify the blockout against the ledger (object counts, places, ratios) BEFORE writing the sheet prompt. Fix the blockout, not the prose.

## Then
Go to `framing.md` (family G) and bind it: "<<<image_1>>> = this blockout. Keep EXACTLY the camera positions, perspective and horizon line, the position and size of every wall, object and opening in every panel, and the colour coding of every hero object. Every block becomes the real object described below, in exactly that place, the same place in all panels. Do not move, add or remove objects; do not copy the blockout's flat style or materials."

## After the sheet is finished
Slice it into separate panel files before any video use — see framing.md, 'Consuming the sheet'.
