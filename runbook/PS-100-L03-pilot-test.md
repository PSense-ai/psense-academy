# Pilot test: our first video, PS-100-L03

**For:** Praneetha · **From:** Nikhil · **Date:** 14 November 2026

Before the three of us make 132 lessons, we want to see how the two video skills (`psense-academy-video`, `psense-quick-bytes`) work in practice, end to end, on one real lesson. This test answers four questions:

1. **Planning:** does Claude Code follow the skill correctly (session start, claim, lesson file, run record, script with sources)?
2. **Clarity:** is the script plain, accurate and easy to follow for a first-time user?
3. **Video:** how good is the render (UI readable, motion graphics, captions, voice, pacing, branding)?
4. **Effort:** how long each step takes, what breaks, and what we must change before we scale up.

The lesson is **PS-100-L03 · Your first flow: answer a shipment-status request**. It is the pilot lesson in our team plan (Phase 0, task 0.12). It needs only the PSense app and a terminal: no database, no mail server, no lab environment.

Please follow the sections in order. Write down times and problems as you go (section 7).

---

## 1. The idea for the video

**Who it is for:** a first-time PSense user who has installed the app (PS-100-L02).
**Length:** 7–8 minutes. **Kind:** lab (the viewer repeats every step).
**Story:** at Meridian Logistics (our fictional company), the carrier **Skyway Express** sends shipment status updates in its own JSON shape. Priya, Meridian's integration developer, builds a first flow that receives the update and answers in Meridian's own shape.

**What the viewer can do at the end (the lesson's 3 objectives):**
1. create an *Integration / API* project;
2. build HTTP Listener → Transformer → End marker (the listener replies with what reaches the end);
3. press F5, *Launch (all flows)*, and call the flow.

**The request** (Skyway Express sends this):

```json
{"shipment": {"id": "SHP-1001", "status": "IN_TRANSIT", "eta": "2026-11-20"}, "carrier": "Skyway Express"}
```

**The reply we expect** (Meridian's shape; confirm the exact shape in your run):

```json
{"result": {"shipment_id": "SHP-1001", "status": "IN_TRANSIT", "eta": "2026-11-20", "carrier": "Skyway Express"}}
```

**Scene outline** (the script will refine it):

| Time | Scene | Visual |
|---|---|---|
| 0:00–0:03 | Logo | title |
| 0:03–0:15 | **The finished result first:** a call in the Shell tab, and Meridian's clean reply comes back | capture |
| 0:15–0:35 | Who this is for, what you need, "Applies to PSense SCD 1.2.84" | title |
| 0:35–1:10 | The idea: a message comes in at the listener, the transformer changes its shape, the reply goes back | motion graphic that builds up piece by piece |
| 1:10–2:00 | File ▸ New Project… ▸ *Integration / API* ▸ name `MeridianTracking` ▸ *Save & Continue* | capture, zoom on the dialog |
| 2:00–2:40 | New flow `shipment_status` | capture |
| 2:40–3:40 | HTTP Listener: name `status_listener`, method POST, operation name `shipment_status` (port 8000 comes from the project) | capture, zoom on the node settings |
| 3:40–4:50 | Transformer `map_status`, Mapping Editor: `shipment_id ← shipment.id`, `status ← shipment.status`, `eta ← shipment.eta`, `carrier ← carrier` | capture, zoom |
| 4:50–5:20 | Connect start → listener → transformer → end; save with ⌘S (every save is a git checkpoint) | capture |
| 5:20–6:00 | F5 ▸ *Launch (all flows)*; *Server Logs* shows the listener started on port 8000 | capture, callout on the log line |
| 6:00–6:40 | Shell tab: send the request; read the reply; say what you should see | capture |
| 6:40–7:20 | **One real mistake:** a typo in a mapping path (`shipment.stauts`) gives an empty `status`, with no error. Fix it, save, stop (⇧F5) and launch again | capture |
| 7:20–7:50 | Recap in 3 sentences; try it yourself (add one more field to the reply); next lesson: PS-101-L01 | title |

The call for the Shell tab:

```bash
curl -s -X POST localhost:8000/shipment_status -H 'content-type: application/json' -d '{"shipment":{"id":"SHP-1001","status":"IN_TRANSIT","eta":"2026-11-20"},"carrier":"Skyway Express"}'
```

**Facts behind this outline, and their sources:**
- The listener's route is its operation name, and the project's listener port defaults to 8000. Source: the app's own template *HTTP API → PostgreSQL* (`http_listener_config.http_port: 8000`, `operation_name: orders`).
- In a mapping, a path that does not exist gives `""`. Source: `transformer_node.md`, section `mapping_path`, in the app's node docs.
- The default reply is wrapped as `{"result": …}`. Source: `http_listener.md`, change note 2.5.1 (`response_envelope`).
- F5, *Launch (all flows)*, ⇧F5, ⌘S. Source: the Developer guide in the app, sections 3–4.

**To confirm in your run** (the skill says the product wins; if the screen differs, write down what you see):
- whether a new flow already has its Start and End markers;
- where the port shows;
- the exact reply shape;
- the exact *Server Logs* line;
- whether you must stop and relaunch after an edit.

---

## 2. Set up your Mac (about 1 hour, once)

| # | What | How | Done when |
|---|---|---|---|
| 1 | Accept the GitHub invitation | email from GitHub, or https://github.com/PSense-ai/psense-academy/invitations | you can open the repo |
| 2 | Get the repo | `cd ~/Documents/GitHub && git clone https://github.com/PSense-ai/psense-academy.git` | the folder exists |
| 3 | PSense SCD **1.2.84** | install from the same DMG Nikhil uses (ask Nikhil for the DMG and an internal licence file) | the app opens past the licence screen; Help ▸ About shows 1.2.84 |
| 4 | Node.js 22 or later, FFmpeg | `brew install node ffmpeg` | `node -v` shows v22 or later; `ffmpeg -version` works |
| 5 | Claude Code | the version you already use | `claude` starts |
| 6 | **HyperFrames** (renders the video) | `claude plugin marketplace add heygen-com/hyperframes` then `claude plugin install hyperframes@hyperframes` | inside Claude Code, `/hyperframes` is listed |
| 7 | **digitalsamba video toolkit** (voice drafts, scene review) | `cd ~/Documents/GitHub && git clone https://github.com/digitalsamba/claude-code-video-toolkit.git`, then follow its README (`/setup` inside Claude Code) | note what it asks for: some voices need a paid key |
| 8 | The two skills | already in the academy repo under `.claude/skills/`, so `git pull` is enough | in Claude Code, opened in the academy folder, the skills `psense-academy-video` and `psense-quick-bytes` are listed |

**Skip for this test:** `/graphify`, because the product knowledge graph is not built yet (Nikhil is the graph owner). Also skip `/brag`, which we could not find anywhere; tell the manager.

**Name mismatch to watch:** the skill names `/motion-graphics` and `/embedded-captions`, but HyperFrames does not ship skills with those names. Its `/hyperframes` skill covers motion graphics (GSAP) and captions, and `/media-use` covers voice. Prompt 5 tells Claude to use these openly and record it. Seeing how the skill copes with this is part of the test.

---

## 3. Record the screen captures

You perform the lab yourself; Claude Code does not click in the app. Before you start:

- **Clean screen.** Preferably use a separate macOS user. Otherwise hide the Dock and desktop icons, close other apps, and turn on Do Not Disturb. No personal names, home-folder paths, emails or tokens may be visible.
- **Window size.** Maximise PSense SCD. Keep the window wider than 1024 px, or the app switches to Focus mode. Keep the default conversation layout. If the canvas is too small, switch to the classic layout (View ▸ *Use classic layout*) and note it.
- **AI setup.** If the *Set up AI* dialog appears, choose *Later*. This lesson uses no AI.
- **Recording.** Record with ⌘⇧5 ▸ *Record Entire Screen*, one clip per scene in section 1. Save the clips in `labs/PS-100-L03/captures/` with the scene number in the name (`03-new-project.mov`, …).
- **Large files.** Captures are big, so they stay on your Mac. They are not committed; `.gitignore` already excludes them.
- **Do it twice.** First do the steps once without recording, writing down what happens (prompt 2). Then record.

---

## 4. The prompts, in order

Open Terminal, then `cd ~/Documents/GitHub/psense-academy`, then `claude`. Paste one prompt at a time and wait until it finishes. Read what it says before you go on.

### Prompt 1: start the session and claim the lesson

```text
Use the psense-academy-video skill and do the session start.
This is our pilot lesson. The lessons/ folder is still empty, so create lessons/PS-100-L03.yaml from the PS-100-L03 row in runbook/PSense-Academy-Plan.md (section 5, course PS-100), using the lesson file template in the skill. applies_to must match brand/brand.md. Then claim it for Praneetha, commit and push. Do nothing else yet.
```

**Look for:**
- a short status report;
- a correct YAML file, with objectives copied from the plan and `duration_target_min: 8`;
- a push.

### Prompt 2: plan the lab run with me

```text
I will perform PS-100-L03 myself in PSense SCD 1.2.84. Read runbook/PS-100-L03-pilot-test.md (section 1) and the Developer guide that ships in the app (/Applications/PSense SCD.app/Contents/Resources/backend/dist/help/guides/DEVELOPER-GUIDE.md).
Write labs/PS-100-L03/run.md as a checklist: each step I will do and what I should see, with the source for each. Mark every step you cannot confirm from a source as "to confirm in the run".
Then give me the steps one at a time. After each step I will tell you what I saw, and you record it in run.md. If the screen differs from the plan, stop and tell me: that is a product finding.
```

**Then:** do each step in the app. Reply with what you saw, and add a screenshot when something differs. At the end, ask Claude to set `lab_verified_on: "PSense SCD 1.2.84"`, save the finished project as `labs/PS-100-L03/solution/`, and push.

### Prompt 3: write the script

```text
The lab run is done and recorded in labs/PS-100-L03/run.md. Write scripts/PS-100-L03.md following the skill's script layout: the header (code, title, applies_to, word count, estimated duration), then one row per scene with Time, Narration, Visual (title / motion / capture), On-screen text and Source.
Rules: open on the finished result within 15 seconds after the logo; 7–8 minutes at 150–160 words per minute; second person, present tense, short sentences, no idioms; use the words the app shows; include the one real mistake from my run and its fix; close with a 3-sentence recap, one try-it-yourself task and the next lesson (PS-101-L01).
Every row that says how PSense behaves needs a source. Put any claim you cannot source in product_claims_to_verify, not in the narration. Set the status to scripted, update the log and push.
```

**Look for:**
- every row has a source;
- the word count fits 7–8 minutes;
- the narration sounds natural read aloud (read 3 rows out loud).

### Prompt 4: plan the scenes for my captures

```text
My captures are in labs/PS-100-L03/captures/ (one clip per scene, named by scene number). For each script row, list which capture and which time range you will use, where to zoom, and what callout to show. Tell me which scenes have no usable capture yet, so I can record them again before you render.
```

### Prompt 5: render the lesson

```text
Before you start, read the HyperFrames skills you will use (/hyperframes, and /hyperframes-cli for preview and render).
Render PS-100-L03 from scripts/PS-100-L03.md and my captures:
- 1920×1080, 30 fps;
- logo intro of 3 seconds or less, from brand/assets/;
- a title card with "Applies to PSense SCD 1.2.84";
- brand colours from brand/brand.md;
- motion graphics for the concept scene;
- zooms and callouts on the captures; never squeeze the whole window when a region is the subject;
- captions and chapter markers;
- a transcript file;
- a draft TTS voice (internal only, voice: tts-draft).
The skill names /motion-graphics and /embedded-captions. In our set-up those jobs are covered by the /hyperframes skill (and /media-use for the voice). Say that you are using them for these jobs, and record it in tools_used and notes. If a tool fails, say which one and stop.
Write the output to out/PS-100-L03/ (not committed). Set the status to rendered and push the lesson file and the log.
```

### Prompt 6: check the render

```text
Run the skill's "Before setting review" checklist on the render and report each line as passed, failed or not checked.
Export the first frame, the last frame and one frame per scene change to out/PS-100-L03/frames/ so I can look at them.
Fill byte_candidates with up to 3 moments that would stand alone as a short clip, with timestamps.
If every line passes, set the status to review. Otherwise leave it at rendered and list what to fix. Then do the session end.
```

### Prompt 7 (optional): a first Quick Byte

```text
Use the psense-quick-bytes skill. Create bytes/QB-001.yaml as a teaser from PS-100-L03 with three hooks (result, pain, question), and write scripts/QB-001.md as a beat sheet.
For this test only, render one 1080×1920 draft of about 30 seconds with burned-in captions to out/QB-001/. Do not move it past rendered: the lesson is not approved yet. Report the safe-zone check and the muted test.
```

---

## 5. What not to do in this test

- Do not set `approved` or `published`. Those are set by a person, and this is a test.
- Do not upload anything to YouTube.
- Do not commit `out/` or the captures.
- Do not script around a screen that differs from the plan. Write it down as a finding.
- Do not use any real customer or company name. Meridian Logistics, Skyway Express and the people in the plan are fictional.

---

## 6. What to send back

Send these to Nikhil, or push them and post the paths in the team chat:

1. The rendered lesson `out/PS-100-L03/…mp4`. Share it by link; it is not in git.
2. The frames folder `out/PS-100-L03/frames/`.
3. `labs/PS-100-L03/run.md` and `scripts/PS-100-L03.md` (in git).
4. The checklist report from prompt 6.
5. The scorecard below, filled in.
6. Optional: the Quick Byte draft.

---

## 7. Scorecard (fill in as you go)

Score each line from 1 (poor) to 5 (ready to publish), and add a short note.

| Area | What to look at | Score | Notes |
|---|---|---|---|
| **Set-up** | how long the tools took to install; what failed; what needed a paid key | | |
| **Planning** | did Claude follow the skill: session start report, claim, lesson file, `run.md`, pushing after each step? | | |
| **Product accuracy** | how many steps differed from the plan, and which | | |
| **Script clarity** | plain words, short sentences, opens on the result, one idea per scene, natural when read aloud | | |
| **Sources** | every claim about PSense has a source; nothing invented | | |
| **Visual clarity** | UI text readable after zoom, callouts on the right place, no clipped text, no blank frames | | |
| **Motion graphics** | does the concept animation explain the idea, or only decorate it? | | |
| **Captions and voice** | captions match the voice at 3 points; draft voice clear; audio runs to the end | | |
| **Pacing and length** | inside 7–8 minutes; nothing rushed; nothing still for long | | |
| **Brand and rules** | logo ≤ 3 s, "Applies to 1.2.84" on the title card, colours, chapters, transcript, nothing personal on screen | | |
| **Quick Byte** (optional) | hook in the first 2 s, works muted, safe zones, one next step | | |
| **Overall** | would a new user learn from this? | | |

**Time log (minutes):**

| Step | Minutes |
|---|---|
| Set-up (section 2) | |
| Lab run with prompt 2 | |
| Recording the captures | |
| Script (prompt 3) | |
| Scene plan and re-takes (prompt 4) | |
| Render (prompt 5) | |
| Check (prompt 6) | |
| Quick Byte (prompt 7) | |
| **Total** | |

**Verdict** (tick one): ☐ ready to scale as is · ☐ scale after the changes below · ☐ not usable yet

**Changes needed** (skills, plan, tools or our process):

1.
2.
3.
