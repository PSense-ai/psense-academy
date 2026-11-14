---
title: "PSense Academy: who does what"
subtitle: "Work split for Nikhil, Samad and Praneetha"
version: "Draft 0.2"
date: "14 November 2026"
---

# PSense Academy: who does what

**Draft 0.2, 14 November 2026.** Prepared by Nikhil for Samad and Praneetha.
The route itself (every course and lesson) is in `PSense-Academy-Plan.md`. This file says who owns which part, how we hand work to each other, and how a normal day runs.

**Decided on 14 November:** the three of us have the same experience with PSense, so the work is split equally. We record on **PSense SCD 1.2.84**. The three of us review, approve and narrate. Videos go to **YouTube**. The academy lives in the new private repo **PSense-ai/psense-academy**.

---

## 1. The split in one table

Each of us owns whole courses, so one person's voice, lab set-up and examples stay consistent through a course. Each of us also owns one capstone and one shared area for the whole team.

| | **Nikhil** | **Samad** | **Praneetha** |
|---|---|---|---|
| **Stream** | Workbench, resilience and people | Data, connections and operations | First steps, AI, patterns and quality |
| **Shared job** | academy lead: brand file, glossary, lesson files, templates, YouTube set-up, weekly status, graph owner | lab keeper: the Meridian Logistics lab environment, starter projects, reset scripts | quality keeper: product check on each new build, known-issue list, the pilot lesson |
| **Phase 1 (Foundation)** | PS-101, PS-102, PS-107 · **10** | PS-103, PS-104 · **9** | PS-100, PS-105, PS-106 · **10** |
| **Phase 2 (Practitioner)** | PS-202, PS-204 · **11** | PS-205, PS-206, PS-207 · **13** | PS-201, PS-203, PS-208 · **12** |
| **Phase 3 (Expert + roles)** | PS-301, PS-302, PS-411 · **12** | PS-306, PS-307, PS-431 · **12** | PS-303, PS-304, PS-305, PS-421 · **12** |
| **Total lessons** | **33** | **34** | **34** |
| **Video minutes (approx.)** | 207 | 226 | 226 |
| **Capstone** | PS-107 (Foundation) | PS-307 (Expert) | PS-208 (Practitioner) |
| **Reviews and approves the lessons of** | Praneetha | Nikhil | Samad |

**Why 33 / 34 / 34:** 101 lessons cannot be split three ways exactly. The lead takes the one fewer, because the lead also carries the weekly status, the brand file and the YouTube set-up.

**Why the phases are not exactly equal:** we keep whole courses together, and course sizes do not always add up to the same number within a phase. Phase 2 cannot be split 12 / 12 / 12 with whole courses, so Samad takes 13 there and one fewer in Phase 1, where the lab environment is the bigger job.

---

## 2. Phase 0: set-up before the first lesson

Nothing here is a video. Each task has one owner.

| # | Task | Owner | Done when |
|---|---|---|---|
| 0.1 | Create the academy repo **PSense-ai/psense-academy** (private) with the layout the skill expects: `runbook/ brand/ lessons/ labs/ logs/ scripts/ bytes/` (`out/` gitignored). Both plan files in `runbook/`. | Nikhil | **done 14 Nov**; Samad and Praneetha still need access |
| 0.2 | Finish `brand/brand.md` (a draft is in the repo): palette, font, logo files, graph owner. The version is fixed at 1.2.84. | Nikhil | the three of us agree on it |
| 0.3 | Finish `brand/glossary.md` (a seed list is in the repo): check each word against 1.2.84, settle the name conflicts, add the Meridian cast. | Nikhil | Samad and Praneetha have read it |
| 0.4 | Product repos beside the academy repo on each machine: psense-ide at tag `v1.2.84`, psense-common, and psense-web for `TRUTH.md`. | each of us | all three on every machine (psense-web: location still to find) |
| 0.5 | Create the 29 Phase 1 lesson files (`lessons/PS-1xx-Lxx.yaml`, status `todo`) from the plan. | Nikhil | files pushed |
| 0.6 | **Meridian lab environment:** one script that starts MongoDB, PostgreSQL, Mailpit and Ollama (with `qwen2.5` and `bge-m3`); mock services for the Booking API, Skyway Express (REST), Coastline Freight (SOAP) and the ERP stand-in (OData); synthetic seed data; a reset script; a README. Tested on a clean Mac. | Samad | another one of us starts it from the README alone, and reset works |
| 0.7 | Starter-project template for `labs/<CODE>-L<NN>/`: folder layout, `run.md` template, reset step. | Samad | the pilot lesson uses it |
| 0.8 | **Product check on PSense SCD 1.2.84:** walk every surface the route uses; mark each works / broken / different; re-check the known issues (I-62, I-64, I-96, I-97, I-102, I-103, I-106, I-118); list which lessons are blocked. Written to `runbook/product-check-1.2.84.md`. | Praneetha | file pushed; blocked lessons marked in the plan |
| 0.9 | Templates: challenge sheet (problem, acceptance criteria, starter, solution, hints), peer-review sheet, YouTube description and thumbnail template. | Nikhil | all used in the pilot |
| 0.10 | Install the video tools named in the skills on each machine and do one test render each. | each of us | each of us has rendered a test clip; noted in our log |
| 0.11 | YouTube: channel access for all three, the playlists and the upload settings (section 9 of the route file). | Nikhil | each of us can upload as Unlisted |
| 0.12 | **Pilot lesson PS-100-L03** taken through the whole ladder to `approved`, timing each step, to learn our real pace. | Praneetha (Nikhil reviews) | pilot `approved`; time per step written in the log |

**Phase 0 is done when** the pilot is approved, the lab environment resets cleanly on a second machine, and the product check is written.

---

## 3. Every lesson, with its owner and reviewer

Codes, titles and objectives are in the route file. Within a phase, work in route order where you can.

### Phase 1 · Foundation (29 lessons)

| Course | Lessons | Owner | Reviewer (approves) |
|---|---|---|---|
| PS-100 Your first flow in 15 minutes | L01–L03 (3) | Praneetha | Nikhil |
| PS-101 Find your way around PSense SCD | L01–L04 (4) | Nikhil | Samad |
| PS-102 Build, run and test a flow | L01–L04 (4) | Nikhil | Samad |
| PS-103 Shape your data | L01–L04 (4) | Samad | Praneetha |
| PS-104 Connect to systems | L01–L05 (5) | Samad | Praneetha |
| PS-105 Debug and fix a flow | L01–L04 (4) | Praneetha | Nikhil |
| PS-106 Build with the AI panel | L01–L03 (3) | Praneetha | Nikhil |
| PS-107 Foundation capstone: order intake | L01–L02 (2) | Nikhil | Samad |

Phase 1: Nikhil 10, Samad 9, Praneetha 10.

### Phase 2 · Practitioner (36 lessons)

| Course | Lessons | Owner | Reviewer (approves) |
|---|---|---|---|
| PS-201 Control the flow | L01–L05 (5) | Praneetha | Nikhil |
| PS-202 Make flows resilient | L01–L05 (5) | Nikhil | Samad |
| PS-203 Integration patterns in PSense | L01–L05 (5) | Praneetha | Nikhil |
| PS-204 People in the process: Intelligent Workflows | L01–L06 (6) | Nikhil | Samad |
| PS-205 Data pipelines and ETL | L01–L04 (4) | Samad | Praneetha |
| PS-206 Documents, email and AI inside flows | L01–L04 (4) | Samad | Praneetha |
| PS-207 Connect the enterprise | L01–L05 (5) | Samad | Praneetha |
| PS-208 Practitioner capstone: order to invoice | L01–L02 (2) | Praneetha | Nikhil |

Phase 2: Nikhil 11, Samad 13, Praneetha 12.

### Phase 3 · Expert and role tracks (36 lessons)

| Course | Lessons | Owner | Reviewer (approves) |
|---|---|---|---|
| PS-301 Conversational processes: Ask the Org | L01–L05 (5) | Nikhil | Samad |
| PS-302 AI models, data and guard rails | L01–L03 (3) | Nikhil | Samad |
| PS-303 Agent patterns | L01–L04 (4) | Praneetha | Nikhil |
| PS-304 Build an app on your flows | L01–L02 (2) | Praneetha | Nikhil |
| PS-305 Bring work from other platforms (Beta) | L01–L02 (2) | Praneetha | Nikhil |
| PS-306 Design for production | L01–L05 (5) | Samad | Praneetha |
| PS-307 Expert capstone: claims and finance desk | L01–L02 (2) | Samad | Praneetha |
| PS-411 Business users | L01–L04 (4) | Nikhil | Samad |
| PS-421 QA: test flows and certify builds | L01–L04 (4) | Praneetha | Nikhil |
| PS-431 DevOps: install, run and support | L01–L05 (5) | Samad | Praneetha |

Phase 3: Nikhil 12, Samad 12, Praneetha 12.

Each course owner also writes that course's **challenge** (and the capstone owner the capstone brief and solution project), narrates their own lessons, and makes the **Quick Bytes** (YouTube Shorts) for their own lessons once those lessons are approved.

---

## 4. Who waits for whom

The route has hand-offs between us. Knowing them avoids idle days. A lesson can start once its prerequisites are at least `scripted`, so the chain moves step by step rather than course by course.

| Waiting work | Needs first | Way round it |
|---|---|---|
| Every lab lesson | Samad's lab environment (0.6) and Praneetha's product check (0.8) | concept lessons and scripts that need no lab can start earlier |
| PS-101 (Nikhil) | PS-100 at least `scripted` (Praneetha, the pilot) | PS-101-L03 is a concept lesson; start there |
| PS-103 (Samad) | PS-102 at least `scripted` (Nikhil) | start with the concept lesson PS-103-L01 |
| PS-106 (Praneetha) | PS-102 (Nikhil) | start with the concept lesson PS-106-L01 |
| PS-105 (Praneetha) | PS-104 (Samad) | start with PS-105-L01 (concept) |
| PS-107 capstone (Nikhil) | PS-101 to PS-106 at least `scripted` | write the brief and the solution project while the others finish |
| PS-203 (Praneetha) | PS-202 (Nikhil) | PS-203-L01 is a concept lesson |
| PS-205 (Samad) | PS-201 (Praneetha) | PS-205-L01 is a concept lesson |
| PS-206 (Samad) | PS-104 (Samad) and PS-106 (Praneetha) | none needed by then |
| PS-207 (Samad) | PS-203 (Praneetha) | PS-207-L01 is a concept lesson |
| PS-303 (Praneetha) | PS-206 (Samad) and PS-301 (Nikhil) | start with PS-304 or PS-305 |
| PS-306 (Samad) | PS-202 (Nikhil) and PS-203 (Praneetha) | start with PS-431 |
| Quick Bytes | the lesson is `approved` | — |

**The Phase 1 chain:** PS-100 (Praneetha) → PS-101, PS-102 (Nikhil) → PS-103 (Samad) and PS-106 (Praneetha) → PS-104 (Samad) → PS-105 (Praneetha) → PS-107 (Nikhil). Each of us has something to start on from week 1.

---

## 5. How a lesson moves (and who touches it)

| Step | Status after it | Who |
|---|---|---|
| 1. Claim the lesson (commit and push at once) | `claimed` | owner |
| 2. Perform the lab on PSense SCD 1.2.84 from the starter project; write `labs/<CODE>-L<NN>/run.md`; take the captures | `claimed` | owner |
| 3. Write the script with a source for every statement | `scripted` | owner |
| 4. Render with a TTS draft voice, captions and chapters | `rendered` | owner |
| 5. Run the skill's "before review" checklist; report each line passed / failed / not checked | `review` | owner |
| 6. **Peer review:** watch it end to end, follow the lab steps on your own machine, check names against the glossary, write findings in `notes` | `review`, or back to `scripted` with the reason | reviewer |
| 7. **Narration:** the owner records the voice-over; the reviewer checks the captions against it | `review` | owner, then reviewer |
| 8. **Approve.** The reviewer sets `approved` and writes their own name in `reviewer`. Nobody approves their own lesson. | `approved` | reviewer |
| 9. **Upload** to YouTube as Unlisted; the reviewer watches the upload once; then switch it to Public and add it to its playlists | `published` | owner |
| 10. Quick Bytes for the lesson: 3 hooks drafted, the reviewer picks one; upload as YouTube Shorts | byte files | owner |

The skill draws a hard line here: statuses up to `review` can be set during production; `approved` and `published` are set only by one of us, by hand.

---

## 6. A normal day

**Start of a session (every time, before any work):**

1. `git pull`. If it fails, or there are changes you did not make, stop and tell the team.
2. Read every lesson file's status and the 3 newest logs.
3. Note what is done, in progress (and by whom), blocked, and any stale claim.
4. Pick your next lesson from your own courses, in route order.
5. Claim it, commit and push straight away. If the push is rejected: pull, re-read, pick another.

**End of a session (every time):**

1. Update your lesson file: status, artifact paths, tools used, open questions.
2. Add to your own log `logs/<date>-<name>.md`: what you did, what is next, what is blocked.
3. Commit and push. Never leave work unpushed overnight.

**House rules:**

- Never edit someone else's log, claim or lesson file. Ask them.
- A claim with no log entry for 2 working days is stale. Say so in the team chat; only the owner or the lead releases it.
- If a step fails in the app, or the screen differs from the plan, stop. It is a product finding: write it in `notes`, add it to the product check file, tell the team. Do not script around it.
- Never commit `out/`, credentials or any customer data.

---

## 7. Weekly rhythm

| When | What | Who | Length |
|---|---|---|---|
| Monday | what each of us will claim this week; blockers | all three | 15 min |
| Thursday | watch this week's `review` renders together; agree fixes | all three | 30 min |
| Friday | status note: lessons by status, uploads, blockers, product findings | Nikhil writes it, all three read it | 15 min |
| On a new PSense build | product check of the changed surfaces; list lessons needing `recheck` | Praneetha (Samad checks the lab environment) | as needed |

---

## 8. Pace

The skill's team target is **2 lessons reaching `review` per working day**, which means about 3–4 lessons per person per week. Quality comes before the number: if a lesson cannot meet the rules, we deliver fewer and say why.

A rough picture at that pace (an estimate to plan with, not a deadline; the pilot gives us our real number):

| Weeks | Phase | Nikhil | Samad | Praneetha |
|---|---|---|---|---|
| 1–2 | 0 · Set-up | brand, glossary, lesson files, templates, YouTube set-up | lab environment, starter template | product check, pilot lesson |
| 3–5 | 1 · Foundation | PS-101, PS-102, PS-107 | PS-103, PS-104 | PS-100, PS-105, PS-106 |
| 6–9 | 2 · Practitioner | PS-202, PS-204 | PS-205, PS-206, PS-207 | PS-201, PS-203, PS-208 |
| 10–13 | 3 · Expert and roles | PS-301, PS-302, PS-411 | PS-306, PS-307, PS-431 | PS-303, PS-304, PS-305, PS-421 |

Narration, approvals and uploads run alongside and may stretch each phase.

---

## 9. Still to settle

1. **psense-web:** where the repo with `TRUTH.md` lives. Product names and any number in a Short must come from it.
2. **Palette and font** for videos: `#4A2C97` (the skill) or `#7B49FB` (brand guidelines' primary accent); Graphik licence for video.
3. **YouTube channel:** which channel, and access for all three.
4. **How a viewer gets PSense SCD and a licence:** where the download is, and whether viewers can get a trial licence. PS-100-L02 shows licence activation, so a public viewer needs a way to get one.
5. **Starter projects for viewers:** the academy repo is private, so the lab starter projects need a public home (a public labs repo, or a download per lesson).
6. **Paid and gated features in public videos:** enterprise packs (SAP, ML), `workflow_advanced` (SLA, DMN), Beta import. Each lesson that needs one says so at the start.
