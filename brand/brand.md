# PSense Academy: brand and production settings

**Draft 0.1, 14 November 2026.** Owner: Nikhil (Phase 0 task 0.2). Lines marked **TO DECIDE** are still open; everything else is decided.

## Current PSense version

| Setting | Value |
|---|---|
| Recording build | **PSense SCD 1.2.84** (macOS, Apple silicon) |
| `applies_to` for every lesson | `"PSense SCD 1.2.84"` |
| Title-card text | "Applies to PSense SCD 1.2.84" |
| Product sources at this build | psense-ide tag `v1.2.84` (role guides in `ide/desktop/docs/guides/`); the same guides ship inside the app at `PSense SCD.app/Contents/Resources/backend/dist/help/guides/` |

When the version moves on, do not re-render on your own: mark older lessons `recheck: needed` with the reason (skill rule).

## Graph owner

**Nikhil** (proposed). Only the graph owner rebuilds `graphify-out/`; everyone else runs queries only.

## Colours

From the PSense brand guidelines (`psense-scd/docs/brand/brand-guidelines.md`).

| Role | Name | Hex |
|---|---|---|
| Primary accent | Violet | `#7B49FB` |
| Deep structural | Deep purple | `#4A2C97` |
| Secondary accent | Magenta | `#C24FC0` |
| Secondary on light | Deep magenta | `#9B359E` |
| Dark ground | Aubergine | `#1B1233` |
| Ink | Aubergine ink | `#241A40` |
| Paper | Lilac paper | `#F3F1FA` |
| Accents on dark | Violet / magenta | `#9B78FF` / `#D877D2` |
| Success (meaning only, not decoration) | Green | `#1E8E5A` |
| Caution (meaning only) | Amber | `#B4741A` |

**TO DECIDE:** the video skills call `#4A2C97` "PSense purple"; the brand guidelines make `#7B49FB` the primary accent and `#4A2C97` the structural colour. Proposal: `#4A2C97` for title cards, lower thirds and headers; `#7B49FB` for highlights and callouts.

Never convey information by colour alone (skill rule).

## Fonts

- **Graphik**, falling back to `"Segoe UI", system-ui, -apple-system, Roboto, sans-serif`.
- Eyebrow labels: uppercase, 0.16em letter spacing, magenta.
- **TO DECIDE:** whether our Graphik licence covers video. If not, pick one free font and use it everywhere.

## Logo

Files in `brand/assets/` (copied from the brand guidelines' asset pack):

| File | Use |
|---|---|
| `PSense-logo-white.png` | on dark grounds (aubergine) |
| `PSense-logo-color.png`, `PSense-logo.svg` | on light grounds |
| `PSense-icon-color.png`, `PSense-icon-white.png` | the small corner mark |
| `PSense-wave.png` | the wave motif: dark surfaces only, never behind text |

Never recolour or stretch the logo. Logo intro 3 s or less (lessons); end card 2 s or less (Shorts).

## Fictional company and people

**Meridian Logistics**, a mid-sized freight and warehousing company. The learner follows **Priya**, its integration developer. Other cast, customers and mock systems: see `runbook/PSense-Academy-Plan.md` section 4 and `brand/glossary.md`. Synthetic data only.

## Voice and tone

- Second person, present tense, short sentences. A global audience: no idioms, no local references, no humour that depends on culture.
- Lead with the problem; be honest about limits.
- Narration: TTS draft for internal review; the lesson owner records the final voice-over.

## Recording set-up (same on all three Macs)

See `runbook/PSense-Academy-Plan.md` Appendix C.3 for the full list. In short:

- PSense SCD 1.2.84 from the same DMG. **TO DECIDE:** record its SHA-256 here.
- **TO DECIDE:** the AI preset in Settings ▸ AI Models. Choose a preset whose models are installed, or pull the default preset's models, so no fallback notices appear on screen.
- Default conversation layout, window at 1920×1080; switch to the classic layout only when a lesson needs the full canvas, and say so.
- Not signed in to Cerebra; local `demo` org, so *Sandbox as* personas show.
- A separate macOS user for recording; no personal names, paths, tokens or account emails on screen.

## Formats

| | Lessons | Quick Bytes (YouTube Shorts) |
|---|---|---|
| Size | 1920×1080, 30 fps | 1080×1920, 30 fps |
| Length | concept ≤ 6 min, lab ≤ 8 min | 20–45 s |
| Captions | caption file, human-reviewed | burned in, 2 lines, ≥ 56 px |
| Channel | YouTube, level playlists | YouTube Shorts |
