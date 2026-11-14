---
name: psense-quick-bytes
description: Produce PSense Quick Bytes - 20 to 45 second vertical videos (reels, shorts, teasers, trailers, social cut-downs) that land one idea fast and send the viewer to a lesson or the trial. Use when asked for a reel, short, quick byte, teaser, trailer, social clip, or a cut-down of an Academy lesson. Not for lessons - those use psense-academy-video.
---

# PSense Quick Bytes

A Quick Byte is one idea in under 45 seconds, built for a phone held upright with the sound off. The viewer decides in about 2 seconds whether to keep watching. Its job is to earn attention and point somewhere: a full lesson, the trial, a page. It does not teach a procedure. If the idea needs steps, it is a lesson.

The format is called a Quick Byte, never a "capsule": that word is part of the IDE's name (Synapse Capsule Designer).

## Shared rules

Quick Bytes live in the same repo as the lessons and follow the same rules. Read `psense-academy-video` first and apply these sections unchanged: Session start, Session end, Status ladder, Names, Product truth rules, Never. Only the differences are written here.

## State

One file per byte, claimed and pushed the same way as a lesson.

```
bytes/QB-<NNN>.yaml       work state
scripts/QB-<NNN>.md       beat sheet + narration
```

```yaml
code: QB-014
title: A failed step tells you why
type: teaser                    # teaser | tip | before-after | term
source_lesson: PS-101-L05       # null for a standalone byte
audience: developer
applies_to: "PSense vX"
duration_target_s: 30           # 20-45; never over 60
hooks:                          # 3 options, a person picks one
  - {angle: result, line: ""}
  - {angle: pain, line: ""}
  - {angle: question, line: ""}
hook_chosen: null
next_step: "Watch PS-101-L05"   # the ONE thing the viewer is sent to
status: todo
owner: null
claimed_at: null
voice: tts-draft
script_path: null
render_path: null
tools_used: []
product_claims_to_verify: []
reviewer: null
published_urls: []
results: null                   # filled by a person after publishing
notes: ""
```

## Types

| Type | What it is | Comes from |
|---|---|---|
| `teaser` | The single most striking moment of a lesson, plus where to watch the rest | a lesson's `byte_candidates` |
| `tip` | One thing the viewer can do in the product in one move | a lab run or the role guides |
| `before-after` | The slow way, then the PSense way, side by side or back to back | a lesson or a measured proof point |
| `term` | One PSense word explained with one picture | `brand/glossary.md` |

A teaser cannot reach `review` before its source lesson is `approved`. The lesson's review is what checked the claims and the captures. A byte that gets ahead of it publishes unchecked material.

## Shape

Write the beat sheet before anything else. Timings are for a 30-second byte.

| Beat | Time | What happens |
|---|---|---|
| Hook | 0-2 s | The result or the pain, already in motion. Frame 1 is never a logo, a title card or a fade from black. |
| Stake | 2-8 s | Why this matters to this viewer, in one sentence. |
| Proof | 8-24 s | The thing happening on screen. One continuous action, not a tour. |
| Payoff | 24-28 s | The result, held long enough to read. |
| Next step | 28-30 s | One next step, logo, psense.ai. |

## Hooks

- Write 3 hooks from different angles: the result ("This flow fixed itself"), the pain ("Still reading logs to find the failed step?"), a question the clip answers. Put all 3 in the YAML and ask the person to pick. Hooks are a taste call, and the 3 options make that call quick.
- The clip must pay off the hook. A hook the next 25 seconds do not deliver costs trust, and it costs more than a slow start.
- A hook is a product claim like any other. It needs a source.

## Format

- 1080x1920, 30 fps, 20-45 seconds. Make a 1:1 or 16:9 version only when asked.
- Platform buttons and captions cover the edges. Keep text and the key action out of the top 250 px, the bottom 450 px and the right 120 px. These are starting numbers: check the target platform's current safe-zone guide before `review`.
- It must work muted. Burn the captions in: 2 lines at most, about 7 words per screen, high contrast, no smaller than 56 px. Nothing is said only in audio.
- Something changes on screen every 2-3 seconds: a cut, a zoom, a callout. No scene sits still for 5 seconds.
- Narration is about 2.5 words per second, so 30 seconds is 70-80 words. If the script is longer, cut an idea. Do not speed up the voice.
- Product UI is landscape. Never squeeze a full window into the vertical frame. Zoom to the region that matters and let the rest fall outside.
- Do not centre-crop a 16:9 lesson render: text gets cut off. Rebuild the scene at 9:16 from the same source and the same capture.
- No logo intro. A small PSense mark may sit in a corner throughout. The end card has the logo and psense.ai and lasts 2 seconds or less.
- One next step. Two calls to action get neither.
- PSense purple #4A2C97 and the fonts in `brand/brand.md`, as for lessons.

## Claims in public clips

A byte is marketing and travels without context, so it is held to a tighter standard than a lesson.

- Only what ships in the stated version. Preview features are labelled preview on screen.
- A number appears only if it is a measured proof point in psense-web `site/TRUTH.md` section 4.7, with its conditions on screen or in the post text. Nothing from the "metrics we do not use" list in section 4.4, and none of the words in section 6.3. If that repo is not checked out beside this one, ask for it. Do not work from memory.
- No competitor names or logos and no customer names or logos, unless a person supplies the approved line and says who approved it. Record both in `notes`.
- Synthetic data only, as for lessons.

## Tool routing

Read the tool's own SKILL.md before first use in a session.

| Job | Tool |
|---|---|
| Rendering the byte | `/brag` (on Opus 5.5 it switches to `/brag-slim`; use `--full` for the full workflow) |
| Captions | `/embedded-captions` |
| Voiceover draft, scene review | digitalsamba `claude-code-video-toolkit` |

If the tool cannot produce 1080x1920 with burned-in captions, say so and stop. Do not deliver a letterboxed landscape video as a byte.

## Before setting `review`

Report each line as passed, failed or not checked.

1. First-frame test: export frame 1 as an image. A stranger can tell from it what the clip is about.
2. Two-second test: by 0:02 the viewer has seen the result or the pain.
3. Muted test: read only the frames and the captions. The idea still lands.
4. Safe-zone test: no text or key action in the covered edges, checked on frames from the hook, the proof and the end card.
5. Duration is inside the target, and the word count fits it.
6. Every claim has a source. For a teaser, the source lesson is `approved`.
7. No frame shows customer data, a credential, or the machine user's name.
8. The end card has the logo, psense.ai, and exactly one next step.

## After publishing

A person records `published_urls` and, a week later, `results`: the platform's own numbers for how many viewers stayed past 3 seconds, average watch time, and completions. Read these at session start and say which hook angles held attention before proposing new hooks. Never estimate or fill in these numbers yourself.

## Batch

When a lesson reaches `approved`, create a `todo` byte file for each of its `byte_candidates`, with the three hooks drafted. One approved lesson should yield 2-3 bytes.
