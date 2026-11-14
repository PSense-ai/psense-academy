---
title: "PSense Academy: who does what"
subtitle: "Work split for Nikhil, Samad and Praneetha"
version: "Version 1.0"
date: "14 November 2026"
---

# PSense Academy: who does what

**Version 1.0, 14 November 2026.** Prepared by Nikhil for Samad, Praneetha and our manager.
The route itself (every course and lesson) is in `PSense-Academy-Plan.md`. This file says who owns which part, how we hand work to each other, and how a normal day runs.

**Decided on 14 November:**
- The three of us have the same experience with PSense, so the work is split equally.
- We record on **PSense SCD 1.2.84**.
- The three of us review, approve and narrate.
- Videos go to **YouTube**.
- The academy lives in the private repo **PSense-ai/psense-academy**. Samad (`samad-psense`) and Praneetha (`psense-praneetha`) are invited with write access.

---

## 1. The split in one table

Each of us owns whole courses, so one person's voice, lab set-up and examples stay consistent through a course. Each of us also owns one capstone, one shared area for the whole team, and 15 of the 45 practice problems.

| | **Nikhil** | **Samad** | **Praneetha** |
|---|---|---|---|
| **Stream** | Workbench, resilience, people and channels | Data, connections and operations | First steps, AI, patterns and quality |
| **Shared job** | academy lead: brand file, glossary, lesson files, templates, YouTube set-up, weekly status, graph owner | lab keeper: the Meridian Logistics lab environment, starter projects, reset scripts | quality keeper: product check on each new build, known-issue list, the pilot lesson |
| **Phase 1 · Foundation** | PS-101, PS-102, PS-107 · **10** | PS-103, PS-104 · **9** | PS-100, PS-105, PS-106 · **10** |
| **Phase 2 · Practitioner** | PS-202, PS-204 · **11** | PS-205, PS-206, PS-207 · **14** | PS-201, PS-203, PS-208 · **12** |
| **Phase 3 · Expert + roles** | PS-301, PS-302, PS-305, PS-411 · **14** | PS-306, PS-307, PS-431 · **12** | PS-303, PS-304, PS-421 · **10** |
| **Phase 4 · Electives** | PS-256, PS-258, PS-259 · **9** | PS-253, PS-255, PS-257 · **9** | PS-251, PS-252, PS-254, PS-260 · **12** |
| **Total lessons** | **44** | **44** | **44** |
| **Video minutes (approx.)** | 287 | 297 | 300 |
| **Capstone** | PS-107 (Foundation) | PS-307 (Expert) | PS-208 (Practitioner) |
| **Practice problems (challenge sheets)** | 15 | 15 | 15 |
| **Reviews and approves the lessons of** | Praneetha | Nikhil | Samad |

**Exactly equal:** 132 lessons, 44 each. Samad's Phase 1 is one lesson lighter because the lab environment in Phase 0 is the biggest set-up job; Phase 2 makes up for it.

**Why the phases are not exactly equal:** we keep whole courses together, and course sizes do not always add up to the same number in a phase. Over the four phases the totals come out equal.

---

## 2. Phase 0: set-up before the first lesson

Nothing here is a video. Each task has one owner.

| # | Task | Owner | Done when |
|---|---|---|---|
| 0.1 | Academy repo **PSense-ai/psense-academy** (private) with the layout the skill expects: `runbook/ brand/ lessons/ labs/ logs/ scripts/ bytes/` (`out/` gitignored). Both plan files in `runbook/`. | Nikhil | **done 14 Nov**; Samad and Praneetha accept their invitations |
| 0.2 | Finish `brand/brand.md` (draft in the repo): palette, font, logo files. The version is fixed at 1.2.84. | Nikhil | the three of us agree on it |
| 0.3 | Finish `brand/glossary.md` (seed list in the repo): check each word on screen in 1.2.84, settle the name conflicts, add the Meridian cast. | Nikhil | Samad and Praneetha have read it |
| 0.4 | Product repos beside the academy repo on each machine: psense-ide at tag `v1.2.84`, psense-common, and psense-web for `TRUTH.md`. | each of us | all three on every machine (psense-web: access still to get) |
| 0.5 | Create the 29 Phase 1 lesson files (`lessons/PS-1xx-Lxx.yaml`, status `todo`) from the plan. | Nikhil | files pushed |
| 0.6 | **Meridian lab environment, core set** (Appendix C of the route file): one script that starts MongoDB, PostgreSQL, Redis, Mailpit, GreenMail and Ollama with the models; the Booking API, Skyway Express (REST), Coastline Freight (SOAP) and ERP (OData) stand-ins; synthetic seed data; a reset script; a README. Build on psense-runtime's `runtime/bin/dev-infra/`. Tested on a clean Mac. | Samad | another one of us starts it from the README alone, and reset works |
| 0.7 | Starter-project template for `labs/<CODE>-L<NN>/` (folder layout, `run.md` template, reset step), using the app's flow-gallery samples where one fits. | Samad | the pilot lesson uses it |
| 0.8 | **Product check on PSense SCD 1.2.84:** walk every surface the route uses and mark each works / broken / different. Re-check the known issues (I-62, I-64, I-96, I-97, I-102, I-103, I-106, I-118) and every ⚠ in the route. List the blocked lessons in `runbook/product-check-1.2.84.md`. | Praneetha | file pushed; blocked lessons marked in the plan |
| 0.9 | Templates: challenge sheet (problem, checks, starter, solution, hints), peer-review sheet, YouTube description and thumbnail. | Nikhil | all used in the pilot |
| 0.10 | Install the video tools named in the skills on each machine and do one test render each. | each of us | each of us has rendered a test clip, noted in our log |
| 0.11 | YouTube: channel access for all three, the playlists and the upload settings (section 9 of the route file). | Nikhil | each of us can upload as Unlisted |
| 0.12 | **Pilot lesson PS-100-L03** taken through the whole ladder to `approved`, timing each step, to learn our real pace. | Praneetha (Nikhil reviews) | pilot `approved`; time per step written in the log |

**Phase 0 is done when** the pilot is approved, the core lab environment resets cleanly on a second machine, and the product check is written.

**Before Phase 4:** each elective owner adds the stand-ins their course needs (Redpanda, RabbitMQ, Mosquitto, LocalStack, SFTP, Keycloak, Prometheus, Elasticsearch, a GraphQL mock, webhook receivers) to the shared lab script. Samad reviews each addition and keeps the reset script working.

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

### Phase 2 · Practitioner (37 lessons)

| Course | Lessons | Owner | Reviewer (approves) |
|---|---|---|---|
| PS-201 Control the flow | L01–L05 (5) | Praneetha | Nikhil |
| PS-202 Make flows resilient | L01–L05 (5) | Nikhil | Samad |
| PS-203 Integration patterns in PSense | L01–L05 (5) | Praneetha | Nikhil |
| PS-204 People in the process: Intelligent Workflows | L01–L06 (6) | Nikhil | Samad |
| PS-205 Data pipelines and ETL | L01–L04 (4) | Samad | Praneetha |
| PS-206 Documents, email and AI inside flows | L01–L05 (5) | Samad | Praneetha |
| PS-207 Connect the enterprise | L01–L05 (5) | Samad | Praneetha |
| PS-208 Practitioner capstone: order to invoice | L01–L02 (2) | Praneetha | Nikhil |

Phase 2: Nikhil 11, Samad 14, Praneetha 12.

### Phase 3 · Expert and role tracks (36 lessons)

| Course | Lessons | Owner | Reviewer (approves) |
|---|---|---|---|
| PS-301 Conversational processes: Ask the Org | L01–L05 (5) | Nikhil | Samad |
| PS-302 AI models, data and guard rails | L01–L03 (3) | Nikhil | Samad |
| PS-303 Agent patterns | L01–L04 (4) | Praneetha | Nikhil |
| PS-304 Build an app on your flows | L01–L02 (2) | Praneetha | Nikhil |
| PS-305 Bring work from other platforms | L01–L02 (2) | Nikhil | Samad |
| PS-306 Design for production | L01–L05 (5) | Samad | Praneetha |
| PS-307 Expert capstone: claims and finance desk | L01–L02 (2) | Samad | Praneetha |
| PS-411 Business users | L01–L04 (4) | Nikhil | Samad |
| PS-421 QA: test flows and certify builds | L01–L04 (4) | Praneetha | Nikhil |
| PS-431 DevOps: install, run and support | L01–L05 (5) | Samad | Praneetha |

Phase 3: Nikhil 14, Samad 12, Praneetha 10.

### Phase 4 · Electives (30 lessons)

| Course | Lessons | Owner | Reviewer (approves) |
|---|---|---|---|
| PS-251 Trading partners: EDI and file drops | L01–L03 (3) | Praneetha | Nikhil |
| PS-252 API styles beyond REST and SOAP | L01–L03 (3) | Praneetha | Nikhil |
| PS-253 Event streaming | L01–L03 (3) | Samad | Praneetha |
| PS-254 Devices and telemetry | L01–L03 (3) | Praneetha | Nikhil |
| PS-255 Cloud services on your laptop | L01–L03 (3) | Samad | Praneetha |
| PS-256 Chat and notification channels | L01–L03 (3) | Nikhil | Samad |
| PS-257 Change capture, cache and search | L01–L03 (3) | Samad | Praneetha |
| PS-258 Security, identity and privacy | L01–L03 (3) | Nikhil | Samad |
| PS-259 Observability and compliance operations | L01–L03 (3) | Nikhil | Samad |
| PS-260 Analytics, ML and vision | L01–L03 (3) | Praneetha | Nikhil |

Phase 4: Nikhil 9, Samad 9, Praneetha 12.

**Each course owner also:**
- writes that course's challenge;
- narrates their own lessons;
- makes the **Quick Bytes** (YouTube Shorts) for their own lessons once those lessons are approved.

The capstone owner also writes the capstone brief and the solution project.

---

## 4. Practice problems: who writes which challenge sheet

The route file's Appendix A has 45 problem statements. Each becomes a challenge sheet in `labs/` with checks, a starter project and a solution project. A sheet is written in the same phase as the course that prepares for it. The reviewer of that course checks the sheet too.

| Owner | Problems (15 each) |
|---|---|
| **Nikhil** | UC-B05, UC-B08, UC-B11, UC-B12, UC-B14 · UC-I03, UC-I06, UC-I13, UC-I14, UC-I15, UC-I17, UC-I18 · UC-A01, UC-A02, UC-A11 |
| **Samad** | UC-B01, UC-B02, UC-B03, UC-B04, UC-B09, UC-B10, UC-B13 · UC-I05, UC-I07, UC-I08, UC-I11, UC-I12, UC-I16 · UC-A03, UC-A06 |
| **Praneetha** | UC-B06, UC-B07, UC-B15 · UC-I01, UC-I02, UC-I04, UC-I09, UC-I10 · UC-A04, UC-A05, UC-A07, UC-A08, UC-A09, UC-A10, UC-A12 |

---

## 5. Who waits for whom

The route has hand-offs between us. Knowing them avoids idle days. A lesson can start once its prerequisites are at least `scripted`, so the chain moves step by step rather than course by course.

| Waiting work | Needs first | Way round it |
|---|---|---|
| Every lab lesson | Samad's core lab environment (0.6) and Praneetha's product check (0.8) | concept lessons and scripts that need no lab can start earlier |
| PS-101 (Nikhil) | PS-100 at least `scripted` (Praneetha, the pilot) | PS-101-L03 is a concept lesson; start there |
| PS-103 (Samad) | PS-102 at least `scripted` (Nikhil) | start with the concept lesson PS-103-L01 |
| PS-106 (Praneetha) | PS-102 (Nikhil) | start with the concept lesson PS-106-L01 |
| PS-105 (Praneetha) | PS-104 (Samad) | start with PS-105-L01 (concept) |
| PS-107 capstone (Nikhil) | PS-101 to PS-106 at least `scripted` | write the brief and the solution project while the others finish |
| PS-203 (Praneetha) | PS-202 (Nikhil) | PS-203-L01 is a concept lesson |
| PS-205 (Samad) | PS-201 (Praneetha) | PS-205-L01 is a concept lesson |
| PS-206 (Samad) | PS-104 (Samad) and PS-106 (Praneetha) | none needed by then |
| PS-207 (Samad) | PS-203 (Praneetha) | PS-207-L01 is a concept lesson |
| PS-303 (Praneetha) | PS-206 (Samad) and PS-301 (Nikhil) | start with PS-304 |
| PS-306 (Samad) | PS-202 (Nikhil) and PS-203 (Praneetha) | start with PS-431 |
| Every elective | its stand-ins in the lab script | each owner adds their own stand-ins before Phase 4 |
| Quick Bytes | the lesson is `approved` | — |

**The Phase 1 chain:** PS-100 (Praneetha) → PS-101 and PS-102 (Nikhil) → PS-103 (Samad) and PS-106 (Praneetha) → PS-104 (Samad) → PS-105 (Praneetha) → PS-107 (Nikhil). Each of us has something to start on from week 1.

---

## 6. How a lesson moves (and who touches it)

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
| 9. **Upload** to YouTube as Unlisted; the reviewer watches the upload once; then switch it to Public and add it to its playlist | `published` | owner |
| 10. Quick Bytes for the lesson: 3 hooks drafted, the reviewer picks one; upload as YouTube Shorts | byte files | owner |

The skill draws a hard line here: statuses up to `review` can be set during production; `approved` and `published` are set only by one of us, by hand.

---

## 7. A normal day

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
- Use only nodes that work on desktop in 1.2.84 (the route file says which do not).
- Never commit `out/`, credentials or any customer data.

---

## 8. Weekly rhythm

| When | What | Who | Length |
|---|---|---|---|
| Monday | what each of us will claim this week; blockers | all three | 15 min |
| Thursday | watch this week's `review` renders together; agree fixes | all three | 30 min |
| Friday | status note to the manager: lessons by status, uploads, blockers, product findings | Nikhil writes it, all three read it | 15 min |
| On a new PSense build | product check of the changed surfaces; list lessons needing `recheck` | Praneetha (Samad checks the lab environment) | as needed |

---

## 9. Pace

The skill's team target is **2 lessons reaching `review` per working day**, which means about 3–4 lessons per person per week. Quality comes before the number: if a lesson cannot meet the rules, we deliver fewer and say why.

A rough picture at that pace (an estimate to plan with, not a deadline; the pilot gives us our real number):

| Weeks | Phase | Nikhil | Samad | Praneetha |
|---|---|---|---|---|
| 1–2 | 0 · Set-up | brand, glossary, lesson files, templates, YouTube set-up | core lab environment, starter template | product check, pilot lesson |
| 3–5 | 1 · Foundation | PS-101, PS-102, PS-107 | PS-103, PS-104 | PS-100, PS-105, PS-106 |
| 6–9 | 2 · Practitioner | PS-202, PS-204 | PS-205, PS-206, PS-207 | PS-201, PS-203, PS-208 |
| 10–13 | 3 · Expert and roles | PS-301, PS-302, PS-305, PS-411 | PS-306, PS-307, PS-431 | PS-303, PS-304, PS-421 |
| 14–16 | 4 · Electives | PS-256, PS-258, PS-259 | PS-253, PS-255, PS-257 | PS-251, PS-252, PS-254, PS-260 |

Narration, approvals, challenge sheets and uploads run alongside and may stretch each phase. Foundation can go public on YouTube as soon as Phase 1 is approved; we do not wait for the whole academy.

---

## 10. What we need from the manager

1. **psense-web access** (or a copy of `site/TRUTH.md`). Product names and any number in a Short must come from it.
2. **Palette and font** for videos: `#4A2C97` (the skill) or `#7B49FB` (brand guidelines' primary accent); whether the Graphik licence covers video.
3. **YouTube channel:** which channel, and access for all three of us.
4. **How a viewer gets PSense SCD and a licence.** 1.2.84 has no public download and every build needs a licence; PS-100-L02 shows activation.
5. **A public home for the starter projects and challenge sheets** (the academy repo is private).
6. **Windows:** the newest published Windows build is 1.2.36. Decide whether the academy says "macOS" for now or waits for a Windows 1.2.84.
7. **Paid and gated features in public videos:** enterprise packs (EDI, SAP, ML, HL7), gated workflow features (SLA, DMN), Preview saga. Each lesson that needs one says so at the start.
8. **Import wording:** older docs call Import "Beta"; the 1.2.84 app shows no Beta label. What do we call it on screen?
9. **Product findings:** which of the 16 findings in the route file's Appendix D the product team will fix before we record.
