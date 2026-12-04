# Film Crew — AI Short-Film Production Crew (v2.1)

An AI-agent plugin that runs a complete short-film / music-video production pipeline: a **director plus eight role agents** (screenwriting, cinematography & lighting, production & character design, editing, sound, QC, prompt writing, rhythm) that turn a brief into Scene Cards and locked Shot Cards, then deliver production-grade prompts for AI video tools (Seedance 2.5, Cinema Studio Video and similar) — written with the bundled `cinematic-video-prompt` skill.

Built for festival-grade storytelling: the crew's highest role is the **screenwriter**, because festivals are won by story, not visuals. Every pattern is confidence-tagged and matched to the declared production style and genre.

## What's inside

| Path | Purpose |
|------|---------|
| `agents/` | The nine role definitions (00 director … 08 rhythm), each with fixed rules + corpus-derived VERIFIED / SUMMARY-ONLY patterns |
| `skills/film-crew/` | The orchestration skill: mandatory workflow, handoff protocol, golden rule |
| `skills/cinematic-video-prompt/` | The full prompt-craft skill: 13 reference manuals, 20+ prompt families, lint script |
| `crew/craft-rules.md` | 12 transferable craft rules (V/S confidence-tagged) |
| `crew/narrative-patterns.md` | 34 narrative patterns from the analyzed corpus (V/S tagged) |
| `crew/styles/style-registry.md` | Production styles, genres, matching rules |
| `crew/schemas/` | Scene Card / Shot Card / handoff formats |
| `crew/project-bible/` | Per-project data (references, tokens, locked counts); filled orchestra example |
| `crew/tests/` | Reference benchmark, sample prompt, lint results |
| `crew/logs/` + `crew/kimi/` | Learning loop: analysis log, revision log, re-analysis prompts |

## How the pipeline works

```
brief → 01 Scene Card → 00 work split → 02/03/04/05/08 in parallel
      → 00 locks Shot Cards → 07 prompts → 06 QC + lint → delivery
```

- A Scene Card cannot be locked without a one-sentence visual idea and an audio mode.
- Music/stingers are banned in prompts by default (`NO MUSIC — CRITICAL`) unless the card explicitly asks for sound.
- QC returns only pass/fail with an error list; every failed prompt becomes one new rule in the revision log.
- `SUMMARY-ONLY` patterns are used only as ADAPTED inspiration with QC approval.

## Version history (see `crew/README.md` for the full Persian changelog)

- **v2.1** — post-audit fixes: round-1 Kimi output rejected as law (7 candidate lessons marked unverified), confidence tags cleaned from narrative patterns, re-analysis prompt hardened for round 2.
- **v2.0** — agent 08 (rhythm/music) added for external-track music videos, Scene/Shot Card schema, project bible split, craft rules + pattern confidence tags, benchmark + lint.

## License

MIT — see [LICENSE](LICENSE).

---

Created by Rezkino
