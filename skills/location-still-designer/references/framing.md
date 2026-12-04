# Framing — camera as body, landmark as anchor

## Landmark rule
One landmark per frame, declared in one sentence ("The landmark is the sofa against the far wall"). Then: composition percentages, thirds, foreground/midground/background layers all follow it.

## Camera as a body stance
Write camera placement as a standing position: "stands on the cliff top at eye level, two steps back from the edge, looking out and slightly down". Natural proportions; level camera unless the story tilts it. The found frame: "feels found from where someone would sit, not composed" — declare it when the frame should feel discovered.

## The empty-location wrapper (family A)
Fixed opener: "A photorealistic live-action film still of an empty location: ..." Fixed closer: "The [place] is unoccupied ... No people, no animals, no readable lettering. One continuous image." The wrapper is a contract — keep it verbatim across a project's stills.

## Grids and coverage (family G)
A reference sheet covers the whole place: 4 panels = four sides of a room (2×2 grid, 21:9 each) or 2 panels = telephoto close + wide context. Every panel: identical camera, identical world. The binding rule set: same object, same place, same material, same light values in every panel; every panel sharp front to back (no shallow depth of field — it is a reference, not a shot); thin white gutters; no panel labels.

## Edits (families D/E/F)
Structure: numbered CHANGE list (each: what, exactly where, at what scale) → PRESERVE EXACTLY list (walls, framing, exposure, grade, light direction) → physics (contact shadows, perspective match) → empty-of-people reaffirmed.
Window views: replace only what is seen through the glass; the interior stays untouched.
Reverse angle: the camera moves to the opposite side; the same light now comes from behind the camera; a NOT list guards the unseen wall ("no window on this wall, no lamps on"); reversed-view logic for hardware (hinges, handles mirror with viewing direction).

## Percentage composition
Give the frame as numbers when precision matters ("complex fills the left 75 percent, forest the right 25"; "horizon in the lower third"). Declare the reference frame for left/right once per frame.
## Consuming the sheet (before video)
A finished sheet is a middle asset, never a video reference as-is. The video model cannot read quadrants — it sees one busy image.
1. Slice the sheet into separate panel files BEFORE upload (one file per panel).
2. Give each sliced panel ONE exclusive role in the video prompt (channel split from the cinematic-video-prompt skill): geography/materials/fixed object positions. Its framing and camera position are NEVER taken — the video prompt defines the camera.
3. Never point the model at the whole sheet ("use the bottom-left quadrant" is unreadable). Use the user's own labels in upload order and keep prompt labels identical.
