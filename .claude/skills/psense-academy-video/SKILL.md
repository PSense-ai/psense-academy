---
name: psense-academy-video
description: Produce PSense Academy lesson videos (tutorials - concept lessons and lab walkthroughs) from the runbook, one lesson at a time, with shared team state. Use at the start of any session about PSense Academy videos, when asked "what's next" or "continue", or to script, render, review or revise a lesson. For short vertical clips (reels, shorts, teasers, cut-downs) run the session-start steps here, then use psense-quick-bytes.
---

# PSense Academy video pipeline

Team of 3-4 people, one repo, one lesson at a time. State lives in files in this repo. It never lives in chat memory or in this skill. Another person or another agent must be able to continue tomorrow from the files alone.

A lesson is finished when a learner can do its objective on their own machine. Covering the topic is not the goal. Every rule below serves that.

## Repo layout

```
runbook/PSense-Academy-Plan.pdf   source of truth for courses, lessons, durations, rules
brand/brand.md                    palette, fonts, persona, current PSense version, graph owner
brand/glossary.md                 the one word we use for each thing (see Names)
lessons/<CODE>-L<NN>.yaml         ONE file per lesson. This is the work state.
labs/<CODE>-L<NN>/                starter project + run record for a lab walkthrough
logs/<YYYY-MM-DD>-<person>.md     one file per person per day, append-only
scripts/<CODE>-L<NN>.md           narration script + scene plan
out/                              renders (gitignored)
graphify-out/                     product knowledge graph (read-only, see below)
```

## Session start (always, before any work)

1. `git pull`. If it fails, or the working tree has changes you did not make, stop and tell the person.
2. Read every `lessons/*.yaml` status line and the 3 newest files in `logs/`.
3. Report in under 10 lines: lessons done, in progress (with owner), blocked, stale claims, and the next 2 unclaimed lessons in runbook order (Phase 1 first).
4. Ask which lesson the person wants. Default to the first unclaimed one whose prerequisites are at least `scripted`, so it can refer back to them accurately.
5. Claim it: set `status: claimed`, `owner`, `claimed_at`, then commit and push immediately. If the push is rejected, pull, re-read, and pick another lesson. Never work on a lesson claimed by someone else.

A claim with no log entry for 2 working days is stale. Report it with the owner's name. Do not take it: only the owner or the team lead releases a claim.

## Session end (always)

1. Update the lesson YAML: status, paths of artifacts, tools used, open questions.
2. Append to `logs/<today>-<person>.md`: what was done, what is next, what is blocked.
3. Commit and push. Do not end the session with unpushed work.

## Status ladder

`todo > claimed > scripted > rendered > review > approved > published`

- The agent may set statuses up to `review`, and only after the checklist in "Before setting review" passes.
- Only a human may set `approved` or `published`. The agent never does this, even if asked casually in chat. Ask for the reviewer's name and write it into the YAML.
- Going backwards (for example `review` to `scripted` after feedback) is allowed. Record the reason in `notes`.

## Lesson file template (`lessons/<CODE>-L<NN>.yaml`)

```yaml
code: PS-101-L02
title: Build and run your first flow
kind: lab                       # concept | lab
phase: 1
audience: developer             # developer | qa | devops | business
prerequisites: [PS-101-L01]
duration_target_min: 8          # concept <= 6, lab walkthrough <= 8
applies_to: "PSense vX"         # must match brand/brand.md
objectives:                     # things the learner DOES, 3 at most
  - Create a project and add a flow
  - Connect two nodes, run the flow and read the result
status: todo
owner: null
claimed_at: null
voice: tts-draft                # tts-draft | human
script_path: null
render_path: null
lab_path: null                  # labs/<CODE>-L<NN>/ for kind: lab
lab_verified_on: null           # build the steps were performed on, or null
tools_used: []
product_claims_to_verify: []    # every claim not traced to code or runbook goes here
byte_candidates: []             # up to 3 moments worth a Quick Byte, with timestamps
recheck: null                   # set to "needed" when the product version moves on
reviewer: null
notes: ""
```

## Lesson design

The learner is busy and will stop watching the moment the lesson stops being useful to them. Design for that.

- **One lesson, one outcome.** Objectives are actions ("run a flow and read its trace"), never topics ("understand flows"). More than 3 objectives means two lessons: tell the person and propose the split.
- **Open on the finished result.** The first 10-15 seconds after the logo show the thing working. Then build it. No agenda slide and no "in this video we will".
- **Say who it is for and what they need** in one line: role, the lessons that come before, the PSense version, the starter project.
- **Concept lessons:** one mental model, one diagram that builds up piece by piece as the narration names each piece. Then show the same idea once in the real product so the learner can connect the picture to the screen.
- **Lab walkthroughs:** every step is an action and what the learner should then see. State the expected result before moving on, so they can check themselves. Include one mistake people really make and its fix. Take it from the product guides' troubleshooting sections or from what went wrong in your own run. Do not invent one.
- **Terms:** explain a new term in plain words the first time, then use that same word every time after.
- **Close:** recap in 3 sentences or fewer, one try-it-yourself task that changes a single thing from the lesson, and the name of the next lesson.
- **Language:** second person, present tense, short sentences. The audience is global: no idioms, no local references, no humour that depends on culture.

## Script layout (`scripts/<CODE>-L<NN>.md`)

Header: lesson code, title, `applies_to`, word count, estimated duration. Then one row per scene:

| # | Time | Narration | Visual | On-screen text | Source |
|---|---|---|---|---|---|
| 3 | 0:42-1:05 | "Drag the HTTP listener onto the canvas. A node appears with one output port." | capture, zoom on palette | "1 Add a listener" | labs run step 3; `ide/...` path |

`Visual` is one of `title`, `motion`, `capture`. `Source` is never empty for a row that says how PSense behaves.

## Names

- Product names come from the locked naming matrix in psense-web `site/TRUTH.md` section 2.1 (Integ, Pipelines, Intelligent Workflows, Cortex Companion, Synapse, Cerebra). Do not invent variants.
- For things on screen, use the word the app itself shows. People build projects and flows in the desktop app. "Capsule" is part of the IDE's full name (Synapse Capsule Designer, SCD). It is not an object a learner creates.
- `brand/glossary.md` records each term once. Add a term there before using it in a second lesson.
- If the runbook and the product disagree on a name or a step, the product wins. Write the difference in `notes` and tell the person, so the runbook gets corrected.

## Tool routing

Before first use in a session, read that tool's own SKILL.md and follow it. Do not restate its rules here, and do not install a second video renderer.

| Job | Tool |
|---|---|
| Lesson videos (up to 6-8 min): scenes, motion graphics, captions | HyperFrames skills (`/hyperframes`, `/motion-graphics`, `/embedded-captions`) |
| Reels, shorts, teasers, trailers, cut-downs | the `psense-quick-bytes` skill |
| Project scaffolding, scene review, voiceover drafts | digitalsamba `claude-code-video-toolkit` (`/video`, `/scene-review`, TTS tools). Use its Remotion parts only if told to. |
| Understanding the product code | `/graphify` queries (read-only) |

If a required tool is missing or fails, say which one and stop. Do not substitute another tool silently.

## Product truth rules

- Every statement about how PSense behaves must trace to a file path in the product code, a section of the runbook, or a step you performed in the product. Put the source in the script's `Source` column.
- **Lab steps must be performed, not only traced.** Code can say a button exists while the packaged app hides it. Before scripting a lab, do every step in the packaged desktop app of the version in `brand/brand.md`, starting from the starter project in `labs/<CODE>-L<NN>/`. Write `run.md` there: build, each step, what appeared. Captures come from that run. Set `lab_verified_on` to the build.
- If you cannot run the app in this session, leave `lab_verified_on: null`, say so, and do not move the lesson past `scripted`. A person performs the steps first.
- If a step fails or the screen differs from the runbook, stop scripting. That is a product finding. Record it in `notes` and tell the person. Never script around it.
- The shipped role guides (psense-ide `ide/desktop/docs/guides/`: Developer, QA, DevOps) are the best starting point for steps. They still have to be performed on the current build.
- A feature the product marks as preview is called preview on screen and in narration. A feature that is not in the stated version is not in the lesson.
- The graphify graph is a map, not evidence. Its inferred edges can be wrong. Use it to find where to look, then read the actual file.
- If a claim cannot be traced, do not put it in the narration. Add it to `product_claims_to_verify` instead.
- Only the graph owner (named in `brand/brand.md`) rebuilds the graph. Everyone else runs queries only.
- Use synthetic data only (Meridian Logistics, Priya). Never use customer data, credentials or real tenant names in any scene or screenshot.

## Production rules (from the runbook, Sections 6.3 and 7.3)

- Script first (`scripts/`), 150-160 words per minute, then scenes.
- Concept video 6 minutes or less, lab walkthrough 8 minutes or less. Logo intro 3 seconds or less.
- 1920x1080, 30 fps. PSense purple #4A2C97. Light theme unless the product defaults to dark.
- Use motion graphics for concepts (data flow, architecture, how pieces connect). Use short real UI captures only when the UI itself is the subject, with zoom and callouts. Never redraw the product UI from code.
- Captures: hide or crop anything that names the machine or its user (home-folder paths, account email, terminal prompts, window titles), and any token or key.
- Every video: "Applies to PSense vX" in the title card, chapter markers, captions, and a transcript file.
- Narration: `tts-draft` is allowed for internal review only. Public releases use a human narrator, so `voice` must be `human` before `approved`.
- Captions must be human-reviewed before `approved`. No information conveyed by colour alone.
- Do not invent music or SFX licences. Use only assets bundled with the tools, and flag them for a licence check before `published`.

## Before setting `review`

A render that finished is not a render that works. Check the output itself, and report each line as passed, failed or not checked.

1. Look at the render: one frame per scene change plus the first and last frame. No blank frames, clipped text, or callouts pointing at the wrong place.
2. Audio runs to the end, is not cut off, and captions match the narration at 3 sampled points.
3. Duration is inside the target. If it is over, cut content. Do not speed up the narration.
4. Every script row that describes PSense has a source. `product_claims_to_verify` is empty, or each entry names who will check it.
5. For a lab: `lab_verified_on` matches `applies_to`, and the starter project opens.
6. Title card version, chapter markers, captions file and transcript all exist.
7. Names match `brand/glossary.md`.
8. No frame shows customer data, a credential, or the machine user's name.
9. `byte_candidates` lists up to 3 moments that would stand alone as a short clip.

## When the PSense version changes

Do not re-render anything on your own. List every lesson whose `applies_to` is older, check whether the screens and steps it shows changed in the new version, and set `recheck: needed` with the reason in `notes`. A person decides which lessons get redone.

## Daily target

The team goal is 2 lessons reaching `review` per working day. If a session cannot meet the quality rules, deliver fewer lessons and say why. Do not cut quality to hit the number.

## Never

- Edit or delete another person's log, claim or lesson file.
- Mark `approved` or `published`.
- Commit `out/`, credentials, or customer data.
- Rebuild the graph unless you are the graph owner.
