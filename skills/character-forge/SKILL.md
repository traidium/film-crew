---
name: character-forge
description: Design production-grade characters for film — identity-locked reference sheets, turnaround sheets, costume iteration chains, creature design, grey-maquette pipelines, multi-reference compositing and style transfers. Use whenever the user asks for a character design, character sheet, turnaround, consistent wardrobe/hair change on an existing character, creature or anonymous-character design, or a style transfer of a character sheet (flat cartoon, painted 3D, photoreal, stop-motion puppet).
---

# Character Forge

Designs characters the way winning character prompts do: **identity is the contract, everything else is a variable**; form is designed before surface; the silhouette is the signature.

## Core philosophy

1. **Identity is the contract.** Face, skin texture, age, expression baseline, body proportions and signature marks (moles, freckles, scars, braces, glasses) are locked the moment they exist. Wardrobe, hair styling, makeup and accessories are variables. Every prompt declares which is which: "Keep EXACTLY... / Change ONLY...".
2. **Form before surface.** When designing from scratch, shape the character in pure form first — proportions, silhouette, gear — before any material or colour. A grey clay maquette with no colour and no texture is the strongest version of this.
3. **The silhouette is the signature.** A character must be recognizable as a black shape. Validate every design against its silhouette before adding a single detail.
4. **Proportions are numbers.** "A caricature built on a realistic adult body: about 8 heads tall, small head on a long body" — never "tall and thin".
5. **Two layers, locked separately.** FORM (shape, proportion, pose) and SURFACE (material, rendering style, colour). A style change never touches form; a proportion change never touches surface.
6. **References are body-part or style contracts.** In a composite, each input donates exactly one organ or material ("his face is exactly the man from image_2; his skin from image_4; his hair from image_3"). In a style lock, the reference donates style only — never its characters.
7. **Colour discipline.** Name the one bright accent and ban its impostors ("the only bright colour is..."; "tomato red appears only on the cap and the collar trim").
8. **Anti-glamour test convention.** Character sheets are photographed boring on purpose: neutral seamless backdrop, one hard direct flash, a sharp shadow on the paper, full figure sharp head to toe. The test photo, not the beauty shot.
9. **One continuous reality across panels.** Every panel of a sheet shows the same character at the same moment: wardrobe, hair, marks and light match across panels; each new element appears only where it naturally falls within each panel's crop.
10. **Negatives are scars.** Every repeated failure becomes one "CRITICAL" or "NOT" line. Empty states are designed out loud: "empty hands, an empty holster platform, no weapons anywhere".

## The three engines (pick one per task)

- **A — Identity edit-chain.** An existing character gets successive localized changes (wardrobe, hair, makeup, age, props). Structure: KEEP EXACTLY list (identity) → CHANGE ONLY list → cross-panel match → colour discipline → preservation of light/backdrop/grain. Standard presentation: the **diptych** (full body + extreme close-up, same moment, same light).
- **B — Turnaround sheets.** A character shown in 3 views (front / back / close-up) or 5 views (front / three-quarter / profile / back / face close-up) in one row, same scale, neutral backdrop. For style-locked projects the sheet inherits the style from a reference and never its characters.
- **C — Maquette pipeline.** Design as a matte grey clay sculpt (form only: one grey, no colour, no texture, no painted detail) → then (C2) paint it with a word-described technique, or (C3) turn it into a real photograph, compositing organ/material references.

Auxiliary operations: **D** multi-reference composite (one input = one organ/material) · **E** style transfer of a finished sheet (PROPORTIONS + RENDERING + NOT blocks) · **F** creature/anonymous design (anatomy choices = personality; identity without a face via silhouette and gear).

## Workflow

**Step 1 — Intake.** Engine (A/B/C + aux) · references and their roles · medium (photoreal / stop-motion puppet / animated film / flat cartoon) · the character in one line (who they are, what they want) · the one bright accent colour.

**Step 2 — Identity inventory** (`references/identity-contract.md`). Feature list: face shape, brows, nose, eyes, skin (tone + texture + marks), hair (base state), age, build, signature objects. This list is the contract for every later prompt.

**Step 3 — Form.** Proportions as numbers · silhouette rule · pose · gear as biography (job, status, habits told by objects) · caricature targets if any.

**Step 4 — Wardrobe, hair, accessories** (`references/wardrobe-hair-makeup.md`). Garment = construction details (fabric, cut, fit, wear); hair = style + part + behaviour; accessories placed by anatomy.

**Step 5 — Surface.** Style reference (style-only contract) or word-described technique (`references/composite-and-transfer.md`). For engine C, shape first in grey clay (`references/maquette-pipeline.md`).

**Step 6 — Sheet structure** (`references/turnaround-sheets.md`). Panel plan, scale rule, backdrop, the test-photo light block, cross-panel match lines.

**Step 7 — Colour & negatives.** One accent, banned look-alikes, empty states, the NOT list.

**Step 8 — Self-check → deliver one copy-ready prompt.**
- Identity contract items all listed and locked? · Proportions as numbers? · Silhouette signature present? · Every reference roled (organ/material/style — never character)? · Cross-panel match lines written? · Accent colour named with impostors banned? · Empty states declared? · Photo convention block verbatim? · NOT list scar-based?

## Revision mode
Read `references/failure-modes.md`. Add one rule per observed failure; never rewrite the whole prompt. Log the scar in the project sheet.
