---
name: film-crew
description: Run a full AI short-film / music-video production pipeline — a director plus eight role agents (screenwriting, cinematography and lighting, production and character design, editing, sound, QC, prompt writing, rhythm) that turn a brief into Scene Cards and locked Shot Cards, then deliver production-grade prompts for AI video tools (Seedance 2.5, Cinema Studio and similar). Use when the user wants to plan or produce an AI-generated short film, music video or multi-shot sequence end to end — not just a single prompt. Trigger on requests like "plan a short film", "turn this idea into shots", "production plan for my music video", or "run the film crew". For a single standalone video prompt without the crew pipeline, use the cinematic-video-prompt skill directly.
---

# Film Crew

An AI short-film production team: one supervisor (director) plus eight roles. The final output is always a **video-generation prompt**, written with the bundled `cinematic-video-prompt` skill. The crew documents are written in Persian; the prompt skill and its references are in English. Deliver prompts in English unless the user asks otherwise; dialogue always stays in its original language.

## File map (resolve paths against the plugin root)

This file lives at `<plugin>/skills/film-crew/SKILL.md` — the plugin root is two levels up.

- `crew/craft-rules.md` — 12 transferable craft rules (confidence-tagged V/S)
- `crew/narrative-patterns.md` — 34 narrative patterns (corpus examples, confidence-tagged)
- `crew/styles/style-registry.md` — production styles, genres, matching rules
- `crew/schemas/scene-card.md` — Scene Card / Shot Card / handoff formats
- `crew/project-bible/` — per-project data (references, tokens, locked counts); `orchestra.md` is a filled example
- `crew/logs/` — analysis log and revision log (the feedback loop: every failed prompt becomes one new rule)
- `crew/tests/` — reference benchmark and a sample prompt
- `crew/kimi/` — film re-analysis prompts and the analysis template
- `crew/README.md` — the original package readme (Persian), with version history
- `skills/cinematic-video-prompt/` — the real prompt-writing skill (SKILL.md + references + `scripts/lint_prompt.py`)
- `skills/location-still-designer/` — location/scene still design (blockout pipeline + 4-panel sheets; used by agent 09)
- `skills/character-forge/` — character design (identity-locked sheets, turnaround grids, maquette pipelines; used by agent 10)
- `agents/` — the nine role definitions (00 director … 08 rhythm)

## Roles

| # | Role | File |
|---|---|---|
| 00 | Director (supervisor) | `agents/00-director.md` |
| 01 | Screenwriter | `agents/01-screenwriter.md` |
| 02 | Cinematography & lighting | `agents/02-cinematography-lighting.md` |
| 03 | Production & character design | `agents/03-production-character-design.md` |
| 04 | Editing | `agents/04-editing.md` |
| 05 | Sound | `agents/05-sound.md` |
| 06 | QC | `agents/06-qc.md` |
| 07 | Prompt writer (skill) | `agents/07-prompt-writer.md` |
| 08 | Rhythm / music | `agents/08-rhythm.md` |
| 09 | Location designer | `agents/09-location-designer.md` |
| 10 | Character designer | `agents/10-character-designer.md` |

## Workflow (mandatory order)

```
brief → 01 Scene Card → 00 work split → 02/03/04/05/08 in parallel
      → 00 locks Shot Cards → 07 prompts → 06 QC + lint → delivery
```

1. Read the relevant role files from `agents/` before playing each role; each role fills only its own fields of the card (`crew/schemas/scene-card.md`).
0. For projects whose space must be designed (not just described): after the Scene Card locks, agent 09 builds the blockout → reference sheet → sliced references, in parallel with the departments; its output feeds 03 (materials/colour) and 07 (reference roles in every prompt).
0.1. For projects with designed characters: agent 10 builds the identity contract → sheets/costume iterations in parallel with 09; its output feeds 03 (in-scene identity) and 07 (character reference roles). The boundary: 03 enforces identity inside scenes; 10 designs the visual identity.
2. A Scene Card cannot be locked without `one_visual_idea` and `audio_mode`.
3. Every step hands off with the header `FROM: <role> | TO: <role> | SCENE: <title>`.
4. QC returns only pass/fail with an error list; failures go back to the owning role, and the lesson is appended to `crew/logs/revision-log.md`.
5. For music-driven projects the fixed order is: 08 rhythm → 04 cut points → 02 movement → 03 counts → 05 closed list → 07.
6. Music/stingers are banned in prompts by default (`NO MUSIC — CRITICAL` first block) unless the Scene Card explicitly asks for sound.

## Shot length and takes
Shot length is a tool question, not a habit: Seedance 2.5 / Cinema Studio support takes up to ~30s, so prefer fewer, longer takes (multi-shot montages of 15-30s) whenever shots are simple and cuts land on action/phrase borders. Keep one-shot-per-take for lip-sync, exact timing and heavy physics. ~8s is a floor for simple shots, never a default ceiling.

## Golden rule

Style/genre must be declared; a pattern without a tag and confidence label is never prescribed; `SUMMARY-ONLY` (S) patterns are used only as inspiration (ADAPTED) with QC approval.

## Prompt-only shortcut

If the user just wants one prompt (no crew pipeline), skip this skill and follow `skills/cinematic-video-prompt/SKILL.md` directly — intake → pick a family → assemble from its references → self-check → run `python3 skills/cinematic-video-prompt/scripts/lint_prompt.py prompt.txt` on long prompts → deliver one copy-ready prompt.
