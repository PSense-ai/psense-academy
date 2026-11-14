---
title: "PSense Academy: learning path and video plan"
subtitle: "Every course and lesson, from a first-time user to an expert"
version: "Version 1.0"
date: "14 November 2026"
---

# PSense Academy: learning path and video plan

**Version 1.0, 14 November 2026.** Prepared by Nikhil for Samad, Praneetha and our manager.
The team split is in the companion file `PSense-Academy-Team-Plan.md`.

## Summary for the manager

| | |
|---|---|
| **What** | A free PSense video academy on YouTube, from a first-time user to an expert, plus YouTube Shorts that point to it |
| **Size** | 36 courses · 132 lessons (concept ≤ 6 min, lab ≤ 8 min) · about 15 hours of video · 45 graded practice problems · 3 capstones |
| **Route** | Quickstart (a first flow in 15 minutes) → Foundation → Practitioner → Expert; tracks for business users, QA and DevOps; 10 electives that spotlight node families |
| **Coverage** | all 13 node categories of PSense SCD 1.2.84 (552 nodes, 531 of them run on desktop). Every lesson was checked against the 1.2.84 screens and source code |
| **One company** | every lab, problem and capstone happens at **Meridian Logistics**, a fictional freight company, with synthetic data only |
| **How we make it** | the two video skills: perform the lab on 1.2.84, script with a source for every claim, render, peer review, our own narration, approval, YouTube |
| **Team** | Nikhil, Samad and Praneetha: 44 lessons, one capstone and 15 practice problems each; each reviews and approves another's lessons |
| **Time** | about 16 weeks at the skills' target pace (2 lessons a day reaching review), after 1–2 weeks of set-up; the Foundation level can go public after about 5 weeks. A pilot lesson tells us our real pace first |
| **Decided** | record on 1.2.84 · the three of us review, approve and narrate · YouTube · repo PSense-ai/psense-academy |
| **We need from you** | (1) psense-web access for `TRUTH.md`; (2) how viewers get the app and a licence; (3) a public home for starter projects; (4) a Windows build, or "macOS only" for now; (5) which paid or gated features may appear; (6) palette and font; (7) YouTube channel access |
| **Found in the review** | 16 product findings in 1.2.84 that affect lessons (Appendix D), for the product team |

This file is the **route**: what a learner studies, in what order, and which videos we make. It is written so the `psense-academy-video` skill can use it as its runbook (`runbook/PSense-Academy-Plan`): every lesson has its code, kind, target length, audience and objectives, ready to become a `lessons/<CODE>-L<NN>.yaml` file.

---

## 1. What the academy is for

A lesson is finished when a learner can **do** its objective on their own machine. Covering the topic is not the goal.

By the end of the route a learner can:

| Level | Name | After this level the learner can… |
|---|---|---|
| 0 | **Quickstart** | install PSense SCD and run a first flow in about 15 minutes |
| 1 | **Foundation** | build, run, test and debug flows that receive data, shape it, store it and send it on; use the AI panel to draft a flow |
| 2 | **Practitioner** | build production-style integrations: branching, loops, schedules, error handling, integration patterns, human approvals with SLAs, ETL, documents and enterprise connectors |
| 3 | **Expert** | make a process conversational (Ask the Org), apply agent patterns, migrate work from other platforms, and design for production |
| Role tracks | **Business, QA, DevOps** | do the job of their role around PSense without learning everything a developer learns |
| Electives | **Node family spotlights** | use the node families their work needs: EDI, GraphQL and gRPC, event streaming, devices, cloud, chat channels, change capture, security, observability, analytics and vision |

---

## 2. How the academy is organised

### 2.1 Structure

```
Level (0 Quickstart · 1 Foundation · 2 Practitioner · 3 Expert · role tracks · electives)
  └─ Course            PS-101, PS-102 …            one topic, 2–6 lessons, ends in a challenge
       └─ Lesson       PS-101-L01 …                one video, one outcome, 3 objectives at most
            └─ Quick Byte   QB-001 …               20–45 s vertical clip cut from an approved lesson
```

| Item | What it is | Length |
|---|---|---|
| **Concept lesson** | one mental model, one diagram that builds up as the narration names each piece, then the same idea shown once in the real app | 6 min or less |
| **Lab lesson** | a walkthrough the learner repeats on their own machine: each step, then what they should see; one real mistake and its fix | 8 min or less |
| **Challenge** (written, not a video) | a problem statement with acceptance criteria and a starter project in `labs/`, from the use-case library (Appendix A). No step-by-step help. The solution project sits beside it | 15–40 min of learner work |
| **Capstone** (one per level) | a larger Meridian Logistics brief, plus a solution walkthrough video | 1–2 h of learner work |
| **Quick Byte** | a teaser, tip, before/after or term clip for social media, made only after its lesson is approved | 20–45 s |

Every lesson says **"Applies to PSense SCD 1.2.84"** on its title card. Every lab names its starter project.

### 2.2 Codes

| Range | Level | Production phase |
|---|---|---|
| PS-100 | Quickstart | Phase 1 |
| PS-101 … PS-107 | Foundation | Phase 1 |
| PS-201 … PS-208 | Practitioner | Phase 2 |
| PS-301 … PS-307 | Expert | Phase 3 |
| PS-411 | Business-user track | Phase 3 |
| PS-421 | QA track | Phase 3 |
| PS-431 | DevOps track | Phase 3 |
| PS-251 … PS-260 | Electives (node family spotlights) | Phase 4 |
| UC-B01 … UC-A12 | Practice problems (Appendix A) | with the course that prepares for them |
| QB-001 … | Quick Bytes | after each lesson is approved |

### 2.3 How the route rises in difficulty

Each level withdraws help step by step, the way the strongest academies do it:

1. **Watch** the concept lesson.
2. **Follow** the lab lesson on your own machine.
3. **Solve** the course challenge alone.
4. **Build** the level capstone: one larger Meridian Logistics problem that reuses everything from the level.

---

## 3. Who it is for: four routes through the same catalogue

The catalogue is one set of lessons. Each role follows its own route through it.

| Role | Route | Approx. video time |
|---|---|---|
| **Developer / integration builder** (main audience) | PS-100 → all of Foundation → all of Practitioner → all of Expert → electives that match their work | ~10 h of core video, plus electives and challenges |
| **Business user / business analyst** | PS-100-L01, PS-100-L02, PS-101-L01, PS-102-L01, PS-106, PS-204-L01, PS-204-L03, **PS-411**, PS-301-L01, PS-301-L03 | ~1.5 h |
| **QA engineer** | PS-100 → Foundation → PS-202, PS-204-L03, PS-204-L04 → **PS-421** → PS-301-L05 | ~4.5 h |
| **DevOps / administrator** | PS-100-L01, PS-100-L02, PS-101-L03, PS-105-L04 → **PS-431** → PS-302-L01, PS-306-L05 | ~1 h |

Badges and certification come later (section 11). The first job is the videos.

---

## 4. Meridian Logistics: one company through every lab

Every lab, challenge and capstone happens at the same fictional company, so learners meet realistic, slightly messy systems and see one solution grow. The `psense-academy-video` skill already fixes the company and the main persona (Meridian Logistics, Priya). The rest below is a proposal: once agreed, it goes into `brand/glossary.md`.

**The company.** Meridian Logistics is a mid-sized freight and warehousing company. Customers book shipments, Meridian picks a carrier, moves the goods, proves delivery and sends the invoice. Today much of this is manual: emails, spreadsheets, copy-paste between systems.

**The people (all fictional).**

| Name | Role at Meridian | Appears in |
|---|---|---|
| **Priya** | integration developer; the learner follows Priya's work | every lab |
| **Marcus** | operations manager; approves high-value shipments | workflows, Ask the Org |
| **Aisha** | finance analyst; invoices and claims | ETL, documents, capstones |
| **Leo** | QA engineer | QA track |
| **Sam** | IT operations | DevOps track |
| Customers *Kestrel Foods*, *Brightpath Retail*, *Northgate Pharma* | book shipments | data only |

**The systems (all run locally, all mock or synthetic).**

| System | What it stands for | Used from |
|---|---|---|
| Booking API (HTTP, JSON) | customers booking shipments | PS-100 |
| Meridian Ops database (MongoDB) | bookings, shipments, tickets | PS-104 |
| Finance database (PostgreSQL) | invoices, manifests | PS-205 |
| Mailbox (Mailpit for outgoing mail, GreenMail for incoming) | customer emails, confirmations, proof-of-delivery PDFs | PS-104 |
| Warehouse drop folder | daily CSV manifests | PS-104, PS-205 |
| **Skyway Express** carrier (REST, JSON) | modern carrier API: rates, tracking | PS-104, PS-203 |
| **Coastline Freight** carrier (SOAP, XML) | legacy carrier service | PS-203, PS-207 |
| ERP stand-in (OData) | the finance system: sales orders, invoices | PS-207, PS-208 |
| Local AI (Ollama: `qwen2.5`, `bge-m3`) | the AI builder and AI nodes | PS-106 |

**Rules for all lab data:** synthetic only. No customer names, no real credentials, no machine user names or home-folder paths on screen. The real demo work we did (SAP finance, Beyond Boomi, OCR claims, filings) gives us scenarios and lessons learned, but none of its customer or prospect names may appear.

**Starter projects** live in `labs/<CODE>-L<NN>/`, one per lab, with a reset script so a learner (and we) can start again cleanly. Where one fits, a starter begins from one of the 10 templates that ship with the app (Welcome ▸ *Start from a Template*). The full list of local stand-ins, and what a learner's Mac needs, is in Appendix C.

---

## 5. The route

Legend for the **Check** column:

- **✓** the screens and nodes are confirmed in the 1.2.84 app and its source, and most were seen working in our field tests. Still performed again on 1.2.84 before scripting, as the skill requires.
- **⚠** present in 1.2.84 but never run end to end by us, or a known limit is noted. Perform it on 1.2.84 first. If it fails, it is a product finding, not a lesson.
- **Beta** / **Preview**: shown with that label on screen and in narration.
- **Pack**: needs an enterprise pack or a gated feature; the lesson says so at the start.

Sources are abbreviated: **DG** Developer guide, **QG** QA guide, **OG** DevOps guide (the three ship inside the app: `PSense SCD.app/Contents/Resources/backend/dist/help/guides/`), **NS** node docs (`…/runtime/shared/node-sot/docs/`), **WE** workflow-engine user guide (`psense-runtime/docs/workflow-engine/user-guide/`), **FA** flow-author docs (`psense-scd/docs/for-flow-authors/`), **HO** our field-test reports (`psense-scd/docs/handover/`).

---

### LEVEL 0 · QUICKSTART

#### PS-100 · Your first flow in 15 minutes
**Goal:** a new user goes from download to a working flow. **Audience:** everyone. **Prerequisites:** none.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-100-L01 | What PSense does: one morning at Meridian Logistics | concept | 4 | name what PSense does for Meridian (connect systems, bring people in, ask in plain language); recognise the product names | product names (TRUTH.md §2.1, not on this Mac yet); sales playbook five verbs | names to confirm |
| PS-100-L02 | Install PSense SCD and get it ready | lab | 7 | install the DMG and open it past macOS Gatekeeper (right-click ▸ Open, because the app is unsigned); finish the setup wizard and the *Set up AI* step (Ollama, `qwen2.5`, `bge-m3`); install the licence file on the licence screen | OG §1, §6.2; `help/ai-setup.html`; desktop `AISetupService`, `LicenseGate` | ✓ (licence for viewers: open item) |
| PS-100-L03 | Your first flow: answer a shipment-status request | lab | 8 | create an *Integration / API* project; build HTTP Listener → Transformer → End marker (the listener replies with what reaches the end); press F5, *Launch (all flows)*, and call it | DG §2–4; `psense-runtime/runtime/projects/hello_world_http` | ✓ (pilot lesson) |

**Challenge:** add an estimated delivery date to the reply.

**More practice (Appendix A):** UC-B13.

**Quick Byte ideas:** "A working API in 8 minutes" (teaser, L03).

---

### LEVEL 1 · FOUNDATION (Phase 1)

#### PS-101 · Find your way around PSense SCD
**Goal:** the learner knows where everything is and what runs on their machine. **Prerequisites:** PS-100.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-101-L01 | A tour of the workbench | lab | 6 | move between the default conversation layout and the classic layout (View ▸ *Use classic layout*); open the main surfaces from the left rail; use the bottom-panel tabs (Server Logs, Shell, Problems, Debug, Servers…) and the in-app menu | 1.2.84 `ConversationLayout`, `Sidebar`, `BottomPanel` | ✓ |
| PS-101-L02 | Projects: templates, types, files and history | lab | 6 | create a project empty or from a template (Welcome ▸ *Start from a Template*), choosing the right type (Integration / API, Workflow, ETL, Enterprise AI Hub, App); find its files in `~/psense_projects`; read its history with the *History* button (every save is a git checkpoint) | DG §2; flow gallery (10 templates) | ✓ |
| PS-101-L03 | What runs on your machine | concept | 5 | name the services as the Servers tab shows them (Config API, AI flow builder, AI hub service, Workflow API, flow runtime); say what each does; start the Workflow API with ▶ | DG §1; OG §7 | ✓ |
| PS-101-L04 | Find nodes and get help | lab | 6 | search the palette and read its badges (*Preview*, *Needs …*); open a node's documentation and its Error codes; use the command palette (⌘K), the shortcut sheet (?) and the in-app Help menu | NS (552 nodes, 13 categories); `node-availability.json` | ✓ |

**Challenge:** find the node you would use for five Meridian needs (read a CSV, call a SOAP service, send a Teams message, wait for a person, read a PDF) and note one error code for each.

#### PS-102 · Build, run and test a flow
**Goal:** the daily loop: build, validate, run, test. **Prerequisites:** PS-101.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-102-L01 | How a flow works: one path from start to end | concept | 5 | describe start marker → listener → steps → end marker; explain why branches live inside containers; avoid conditions on plain connections | NS flow topology; FA pitfalls §1 | ✓ |
| PS-102-L02 | Configure nodes with the wizard or JSON | lab | 7 | configure a node with the wizard; switch to the JSON view; read why a save is refused and fix it | DG §3.1 | ✓ |
| PS-102-L03 | Run flows and save run configurations | lab | 7 | run with F5 and Launch (all flows); run one flow only; save a run configuration with environment variables | DG §4 | ✓ |
| PS-102-L04 | Test a flow with Simulate | lab | 6 | open Debug ▸ 🧪 Simulate; use 💡 Suggest input (needs the AI flow builder running); 🧪 Fire and read the events | DG §5.2 | ⚠ Fire calls `/<flow name>`: give the listener the flow's name as its route |

**Challenge:** the Meridian booking API: accept a booking, return a booking id, return a clear error when a field is missing.

**More practice (Appendix A):** UC-B14.

**Quick Byte ideas:** "Launch (all flows): start a whole project in one click" (tip, L03); "Let PSense suggest a test message" (tip, L04).

#### PS-103 · Shape your data
**Goal:** understand a message and change its shape. **Prerequisites:** PS-102.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-103-L01 | Inside a message: payload, header and IDs | concept | 5 | tell payload from header; find the message id and run id; know what a database step does to the payload | NS `transformer_node`; engine concepts (proto_data / proto_header) | ✓ |
| PS-103-L02 | Map fields with a mapping | lab | 8 | rename and compute fields in the Mapping Editor; add a timestamp or id; keep postcodes as text, not numbers | NS `transformer_node` ("When to use what"); FA transformer rules | ✓ |
| PS-103-L03 | When a mapping is not enough: a short script | lab | 8 | write a transformer script that follows the rules (imports inside `transform()`, no database or HTTP calls, short); test it | FA `transformer-rules.md` R1–R6 | ✓ |
| PS-103-L04 | Settings, variables and .env | lab | 6 | use `${VAR:-default}` and the project's `.env`; override a value in a run configuration; carry a value between steps with Variable Setter and Getter | DG §4.2; NS `variable_node` | ✓ |

**Challenge:** Kestrel Foods sends bookings as JSON, Brightpath Retail as CSV rows. Turn both into one Meridian booking shape.

**Quick Byte ideas:** "Why your postcode became a number" (tip, L02).

#### PS-104 · Connect to systems
**Goal:** read from and write to the systems Meridian already has. **Prerequisites:** PS-103.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-104-L01 | Connections and secrets | lab | 6 | add a named connection in Settings ▸ Connections; refer to it from a node; use Test Connection | DG §3.1, §9.4; ADR-022 | ✓ |
| PS-104-L02 | Save and read data in a database | lab | 8 | write a booking to MongoDB; read it back; keep values you still need before a database step replaces the payload | NS MongoDB nodes; FA pitfalls §11.4 | ✓ |
| PS-104-L03 | Call another API | lab | 7 | call the Skyway Express rate API with HTTP Outbound; send authentication; handle an error reply | NS `http_outbound` | ✓ |
| PS-104-L04 | Send and receive email | lab | 7 | send a confirmation with SMTP Outbound to the local mailbox; start a flow from an incoming email | NS SMTP Outbound, `email_listener` (IMAP over SSL only, so the lab uses GreenMail; Mailpit has no IMAP) | ✓ send · ⚠ receive |
| PS-104-L05 | Pick up files from a folder | lab | 7 | start a flow when a manifest lands with File Listener; read its rows with Unified Parser; store them | NS `file_listener`, `unified_parser`; gallery sample *file-pickup-to-mongodb* | ✓ (sample) |

**Challenge:** Meridian order intake, first version: booking arrives → validated → saved → confirmation email.

**More practice (Appendix A):** UC-B01 ★, UC-B02 ★, UC-B12, UC-B14.

#### PS-105 · Debug and fix a flow
**Goal:** find why something failed and fix it safely. **Prerequisites:** PS-104.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-105-L01 | How PSense reports an error | concept | 5 | read an error code, the failed node and the fix hint; tell a save problem (Problems tab) from a run problem; open "How to fix" | DG §5.1; `error_taxonomy.yaml` | ✓ |
| PS-105-L02 | Find the failed step in the Debug tab | lab | 7 | follow a message through Events and Timeline; find the failed node; pause at a breakpoint (right-click ▸ *Add Breakpoint* during a debug session) and step with the on-screen buttons | DG §5.1, §5.3 | ⚠ Step Out fails; F10/F11 not bound |
| PS-105-L03 | Replay a message safely | lab | 8 | replay a failed message from Debug ▸ Timeline with ↻ Replay (quarantined: nothing leaves the system); use ↻ Replay live after the fix; know why outbound steps must be safe to repeat | DG §5.4; HO Beyond Boomi | ✓ |
| PS-105-L04 | Read the logs | lab | 5 | read the runtime output in *Server Logs* and the service logs in the Servers tab; open the log folder (macOS menu bar ▸ Help ▸ *Open Logs Directory*); add a Logger node where you need a trace | DG §5.6; OG §7.3; NS `logger_node` | ✓ |

**Challenge:** a Meridian flow with three planted faults (wrong port, bad mapping, missing connection). Find and fix all three.

**More practice (Appendix A):** UC-B08 ★.

**Quick Byte ideas:** "Replay vs Replay live" (term, L03); "Stop reading logs: the error tells you the fix" (before/after, L01–L02).

#### PS-106 · Build with the AI panel
**Goal:** describe a flow in plain words, let PSense draft it, and check the result. **Prerequisites:** PS-102.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-106-L01 | How the AI builder works, and where it runs | concept | 5 | explain plan → cards → save and the Chat / Build / Edit modes; choose a model preset in Settings ▸ AI Models that matches the models you installed; know that Chat mode does not read your flows | DG §3.2; `help/ai-setup.html`; `model_routing.yaml` | ✓ (default preset expects models the first run does not pull) |
| PS-106-L02 | Describe a flow and let PSense build it | lab | 8 | describe a Meridian need in Build mode; review and accept the plan; answer the cards and use Save to project & Run | DG §3.2; HO AI-panel prompts and gold flows | ✓ |
| PS-106-L03 | Review and correct what the AI built | lab | 7 | validate the generated flow (⌘⇧V); spot a wrong branch or an empty step; fix it on the canvas or with the AI panel's Edit mode | HO AI-panel field tests; DG §3.1 | ✓ |

**Challenge:** use the AI panel to build the PS-104 order intake from a written requirement, then compare it with your hand-built one.

**More practice (Appendix A):** UC-B04 ★.

**Quick Byte ideas:** "Describe a flow, get a flow" (teaser, L02).

#### PS-107 · Foundation capstone: Meridian order intake
**Prerequisites:** PS-101 to PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-107-L01 | The brief: Meridian order intake | concept | 4 | read the problem statement and acceptance criteria; plan the flows | this plan §4 | — |
| PS-107-L02 | One way to build it | lab | 8 | compare their solution with ours: intake by API and email, validate, store, confirm, handle a bad booking, replay a failure | all Foundation sources | — |

**The brief:** bookings arrive by API (JSON) and by email (CSV attachment). Validate each, store it, send a confirmation, route bad bookings to an error mailbox, and show that a failed booking can be replayed after the fix.

**Foundation total: 29 lessons (about 3 hours of video).**

---

### LEVEL 2 · PRACTITIONER (Phase 2)

#### PS-201 · Control the flow
**Goal:** branch, loop, repeat, schedule and decide. **Prerequisites:** Foundation.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-201-L01 | Branch with Gate and OR Gate | lab | 7 | route bookings by weight or region; write a condition (numbers in backticks); use OR Gate when exactly one lane must run (a Gate runs every lane whose condition is true) | NS `GATE.md`, `OR_GATE.md` | ✓ |
| PS-201-L02 | Handle each record with For Each | lab | 7 | split a manifest into records; process each one; keep one failed record from stopping the rest | NS `FOR_EACH.md` | ✓ |
| PS-201-L03 | Repeat until done with While | lab | 6 | poll a carrier until a shipment is picked up; stop safely | NS While container | ⚠ |
| PS-201-L04 | Run a flow on a schedule | lab | 6 | trigger a flow every hour and every night with the Scheduler; put the schedule settings in the right place | NS `scheduler_node`; FA pitfalls §2 | ⚠ (I-64 cron) |
| PS-201-L05 | Decide with rules: the Decision node | lab | 8 | write a rule table (DMN) for carrier choice; route on its result | NS `decision_node` | ⚠ (check licence gating of DMN) |

**Challenge:** an hourly sweep that finds late shipments and routes them by customer priority.

**More practice (Appendix A):** UC-B07 ★, UC-B11, UC-I01, UC-I02, UC-I06.

#### PS-202 · Make flows resilient
**Goal:** a flow that fails safely, retries sensibly and never does the same thing twice. **Prerequisites:** PS-201.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-202-L01 | Plan for failure | concept | 5 | list what fails in an integration (down, slow, bad data, duplicates); match each to a PSense tool | NS `CONTAINER_NODE.md` outcome block; HO Beyond Boomi | ✓ |
| PS-202-L02 | Catch errors with Try/Catch | lab | 7 | wrap risky steps in Try/Catch; force a failure with Throw Exception and read it in the catch path; send an alert | NS `TryCatch.md`, `throw_exception_node`; gallery sample *try-catch-dead-letter* | ✓ (check I-96) |
| PS-202-L03 | Retry, back off and stop calling a broken system | lab | 7 | add retry with backoff; add a circuit breaker; set the path timeout these need | NS `CONTAINER_NODE.md` | ✓ |
| PS-202-L04 | Park failures in a dead-letter store | lab | 7 | send what still fails to a dead-letter store (the container's DLQ, or a dead-letter folder or collection); find the parked message; replay it from Debug ▸ Timeline once fixed | NS `CONTAINER_NODE.md` outcome; gallery *try-catch-dead-letter*; DG §5.4 | ⚠ (no general DLQ screen in 1.2.84) |
| PS-202-L05 | Make writes safe to repeat | lab | 7 | use a business key so a replay or retry does not book twice; see "Already posted ✓" | durable replay and idempotency doc (psense-runtime) | ✓ |

**Challenge:** "The booking that fails at 2 a.m.": the carrier API goes down overnight. Retry, park, alert a person in the morning, replay without duplicates.

**More practice (Appendix A):** UC-B08 ★, UC-I02, UC-I15, UC-A01.

**Quick Byte ideas:** "Dead-letter queue in 30 seconds" (term, L04); "Idempotency: why a replay must not book twice" (term, L05).

#### PS-203 · Integration patterns in PSense
**Goal:** use proven enterprise integration patterns instead of inventing them. **Prerequisites:** PS-202.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-203-L01 | Why patterns: the PSense pattern library | concept | 5 | find a pattern in the node documentation (83 pattern pages); match a Meridian problem to a pattern | NS `patterns/eip-catalog.md` | ✓ |
| PS-203-L02 | Split, gather and compare: carrier rate shopping | lab | 8 | ask two carriers for a rate in one flow; gather the answers; pick the cheapest | NS `scatter-gather.md`, `aggregator.md`, Parallel Gate, Correlation Aggregator | ⚠ |
| PS-203-L03 | One shipment shape: enrich and normalise | lab | 7 | turn SOAP and JSON carrier replies into one canonical shipment; add customer details from the database | NS `normalizer.md`, `content-enricher.md`, `canonical-data-model.md` | ✓ |
| PS-203-L04 | Wait for a reply: request-reply and correlation | lab | 7 | send a pickup request and wait for the carrier's confirmation with a Correlation Receive node | NS `request-reply.md`, `correlation-identifier.md`; WE §2.4 | ⚠ |
| PS-203-L05 | Event-driven flows: queues and flow-to-flow events | lab | 7 | publish a "booking created" event; start a second flow from it | NS Event Bus Listener/Outbound, Kafka / RabbitMQ nodes | ⚠ |

**Challenge:** rate shopping across Skyway Express (REST) and Coastline Freight (SOAP), choose the carrier, record why.

**More practice (Appendix A):** UC-B06 ★, UC-I04, UC-I12.

#### PS-204 · People in the process: Intelligent Workflows
**Goal:** add human decisions, roles and deadlines to a running flow. **Prerequisites:** PS-202.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-204-L01 | Flows and workflows: tickets, tasks and deadlines | concept | 6 | explain how a flow waits for a person; describe a ticket's life (pending, claimed, approved, rejected, escalated) | WE §1–2; DG §6 | ✓ |
| PS-204-L02 | Add a human approval to a flow | lab | 8 | start the Workflow API (it needs MongoDB) **before** launching; add Task and Human nodes with a decision ticket type such as `SHIPMENT_APPROVAL` (only then does the app show Approve / Reject); see the flow wait | WE §2; DG §6, §7.2; gallery *approval-human-task* | ✓ (I-118) |
| PS-204-L03 | Work the queue in My Tasks | lab | 7 | open Workflow ▸ *My Tasks*; act as Marcus with *Sandbox as* ▸ Manager; claim a task and Approve or Reject it (never Resolve an approval) | DG §6 | ✓ (personas only in the local `demo` org, not signed in) |
| PS-204-L04 | Who may approve: roles and maker-checker | lab | 7 | give a ticket type role rules; see a requester refused; see the manager succeed | WE §1.5; transition YAML | ✓ |
| PS-204-L05 | Deadlines: SLAs and escalation | lab | 7 | set an SLA on a ticket type; watch it escalate; send the escalation message yourself (the SLA engine sends none) | WE §4–5 | ✓ Pack (`workflow_advanced`) |
| PS-204-L06 | Send work to the right person | lab | 6 | assign tickets round-robin or to the least-loaded person | FA `ASSIGNMENT_LAYERING.md` | ⚠ |

**Challenge:** shipments above a value limit wait for Marcus's approval; if Marcus does not act in time, it escalates.

**More practice (Appendix A):** UC-B05 ★, UC-I01, UC-I03, UC-I17, UC-I18.

**Quick Byte ideas:** "Maker-checker in one picture" (term, L04); "Never press Resolve on an approval" (tip, L03).

#### PS-205 · Data pipelines and ETL
**Goal:** move and clean data in bulk. **Prerequisites:** PS-201.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-205-L01 | ETL projects: thinking in batches | concept | 5 | tell a message flow from a batch job; choose an ETL project | ETL nodes (`psense-runtime/runtime/integ/psense/etl/`) | ✓ |
| PS-205-L02 | Load a CSV manifest into a database in chunks | lab | 8 | read a large CSV in chunks; bulk-load it into PostgreSQL; check the counts | NS chunk listener, bulk loader | ⚠ |
| PS-205-L03 | Validate and quarantine bad rows | lab | 7 | validate rows (warn, quarantine or fail); filter and count the rejected rows; write them to a report | NS `validator.md`, `filter_node`, `aggregation_node` | ⚠ |
| PS-205-L04 | Operate ETL runs: trigger, backfill and DLQ | lab | 7 | run a job with *Trigger now*; backfill a missed night with *Backfill*; replay failed rows from the DLQ tab with *Replay matching* | ETL Ops (Runs / Flows / DLQ) | ⚠ |

**Challenge:** the nightly warehouse manifest load with a rejected-rows report emailed to Aisha.

**More practice (Appendix A):** UC-B10, UC-I08.

#### PS-206 · Documents, email and AI inside flows
**Goal:** turn documents and emails into structured work with local AI. **Prerequisites:** PS-104, PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-206-L01 | Read a scanned document with OCR | lab | 8 | read a proof-of-delivery PDF; extract the fields; check the result | NS `doc_listener`, `ocr_node`; HO OCR use case | ✓ (I-102, I-103) |
| PS-206-L02 | Turn incoming emails into work | lab | 7 | listen to the mailbox; classify each email; route it | NS Email Listener; HO OCR use case | ✓ |
| PS-206-L03 | Use a local language model in a flow | lab | 8 | classify, extract or translate with the LLM node on a local model; keep its output checkable | NS `llm_node` | ✓ |
| PS-206-L04 | Produce a report or document from data | lab | 6 | fill a template; send the report by email | NS `report_generator`, `template_renderer` | ⚠ |
| PS-206-L05 | Turn a PDF form into data, without AI | lab | 7 | read a fillable PDF form with Document Intake; map its fields to a Meridian record; leave empty fields empty | NS `document_intake`; gallery *pdf-form-intake* | ✓ (template) |

**Challenge:** damage claims with photos and delivery notes: clean, small claims are approved automatically; low-confidence or large claims go to Aisha.

**More practice (Appendix A):** UC-B04 ★, UC-B09 ★, UC-I05, UC-I07.

#### PS-207 · Connect the enterprise
**Goal:** know the connector families and use the harder ones. **Prerequisites:** PS-203.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-207-L01 | The connector map: families and packs | concept | 5 | find a connector by family (database, API, messaging, files, cloud, EDI, ERP…); tell a core node from a pack | NS categories; enterprise pack list | ✓ |
| PS-207-L02 | Talk to SOAP and OData services | lab | 8 | call the Coastline Freight SOAP service; read sales orders from the ERP stand-in over OData | NS SOAP / OData nodes; HO SAP finance (OData, SOAP) | ✓ |
| PS-207-L03 | Cloud storage and cloud queues | lab | 7 | write a file to an S3 bucket with the AWS S3 Node; receive a message with the AWS SQS Listener | NS `aws_s3_outbound`, `aws_sqs_listener` | ⚠ (LocalStack) |
| PS-207-L04 | Turn an OpenAPI spec into flows | lab | 7 | paste an API spec into the OpenAPI Editor (Code view); use *Convert to Flows*; run the result | OpenAPI Editor (no file import in 1.2.84) | ⚠ |
| PS-207-L05 | Look at data safely with the Query Workbench | lab | 6 | *Add database connection* (PostgreSQL, MySQL or MongoDB); browse tables; run a read-only probe | Tools ▸ Query Workbench | ⚠ |

**Challenge:** keep the ERP stand-in in step with Meridian bookings: create a sales order once per booking, never twice.

**More practice (Appendix A):** UC-I04, UC-I11, UC-I16.

#### PS-208 · Practitioner capstone: order to invoice
**Prerequisites:** PS-201 to PS-207.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-208-L01 | The brief: Meridian order to invoice | concept | 4 | read the problem and acceptance criteria; plan flows and tickets | this plan | — |
| PS-208-L02 | One way to build it | lab | 8 | compare: booking → carrier choice → approval above a limit → ERP order → delivery proof by OCR → invoice → failures parked and replayed | all Practitioner sources | — |

**Practitioner total: 37 lessons (about 4 hours of video).**

**Pace check for this level:** the Practitioner level is the biggest. If the pilot shows we are slower than planned, PS-207-L03 to L05 and PS-201-L03 are the first candidates to move to a later release.

---

### LEVEL 3 · EXPERT (Phase 3)

#### PS-301 · Conversational processes: Ask the Org
**Goal:** people ask about the process and act on it in plain language. **Prerequisites:** PS-204.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-301-L01 | How Ask the Org works | concept | 6 | explain ticket types → ticket definitions → questions people can ask; and how a process's own APIs are added | DG §7.1 | ✓ |
| PS-301-L02 | Make your process conversational | lab | 8 | name ticket types and labels well; write a real flow description; launch and confirm the registration lines in *Server Logs* | DG §7.2–7.3 | ✓ |
| PS-301-L03 | Ask, act and confirm | lab | 7 | ask "show my pending shipment releases" in Cortex Studio ▸ Explore ▸ Ask; approve one through the confirmation card | DG §7.4 | ✓ |
| PS-301-L04 | Answers from documents: the knowledge lane | lab | 7 | add Meridian's policy documents; ask a policy question; read the source | DG §7.4 (Knowledge mode); Cortex Studio Build ▸ Ingest | ⚠ |
| PS-301-L05 | When Ask the Org gets it wrong | lab | 6 | fix a question routed to the wrong lane; fix a registration refused for the wrong organisation | DG §7.4–7.6, §8 | ✓ |

**Challenge:** Meridian's operations desk works its exception queue only through chat: list, inspect, approve, escalate.

**More practice (Appendix A):** UC-I13, UC-A02.

**Quick Byte ideas:** "Approve from a chat message" (teaser, L03).

#### PS-302 · AI models, data and guard rails
**Goal:** choose models and keep sensitive data where it belongs. **Prerequisites:** PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-302-L01 | Choose and test models | lab | 6 | read each task's model route in Settings ▸ AI Models; test it on this machine; fix "model not installed" | DG §8, §9.4 | ✓ |
| PS-302-L02 | Keep sensitive data on local models | concept | 5 | explain data classification and the provider policy; say why confidential data stays on local models by default | DG §8; knowledge-base article `data-classification-gate` | ⚠ (in 1.2.84) |
| PS-302-L03 | Rehearse the deployed rules on your machine | lab | 6 | turn *Developer mode* off in Settings ▸ Development hub; read Settings ▸ *Explain my setup*; see what QA will refuse | DG §8.1–8.2 | ⚠ (in 1.2.84) |

#### PS-303 · Agent patterns
**Goal:** build AI agents that stay governed: rules first, people in charge. **Prerequisites:** PS-206, PS-301.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-303-L01 | Agents in PSense: rules first, people in charge | concept | 6 | describe the agent patterns (rules before model, human checkpoint, risk scoring and escalation) | NS `patterns/agent-*.md` | ✓ |
| PS-303-L02 | Grounded answers with RAG | lab | 8 | index Meridian documents; answer from them with the LLM node; show the sources | NS `rag_index_node`, `agent-grounded-rag.md` | ⚠ |
| PS-303-L03 | Route, check and retry: orchestrator and evaluator patterns | lab | 8 | let one step route work to specialists; let another check the answer before it goes out | NS `agent-orchestrator-workers.md`, `agent-evaluator-optimizer.md` | ⚠ |
| PS-303-L04 | Offer flows as tools: MCP and agent-to-agent | concept | 6 | explain how a flow becomes a tool other agents can call; find agent runs in Tools ▸ *Agent Runs* | NS `mcp_server_listener`, `a2a_server_listener`, `agent-mcp-tool-surface.md` | ⚠ |

**Challenge:** a customer-email triage agent: classify, draft a reply, check it, and hand anything risky to a person.

**More practice (Appendix A):** UC-A03, UC-A09, UC-A10.

#### PS-304 · Build an app on your flows
**Goal:** give business users screens on top of flows. **Prerequisites:** PS-204, PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-304-L01 | App projects and App Studio | concept | 5 | explain how an *App (flows + UI)* project puts screens on flows; open App Studio (the assistant's *App* scope) | `RUNBOOK_ai-panel-build-an-app.md` (psense-ide v1.2.84) | ⚠ |
| PS-304-L02 | From a plan to working screens | lab | 8 | plan screens; *Materialize* them; *Wire* them to flows | `RUNBOOK_ai-panel-build-an-app.md` | ⚠ |

#### PS-305 · Bring work from other platforms
**Goal:** reuse integrations built elsewhere. **Prerequisites:** PS-203.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-305-L01 | Import a Mule, Boomi, BPMN or n8n project | lab | 7 | import an export with the Explorer icon *Import from Boomi / Mule / Infor ION / BPMN / n8n*; read the fidelity report; open the result on the canvas | HO Beyond Boomi; 1.2.84 import dialog | ✓ (the app shows no Beta label; see open items) |
| PS-305-L02 | Finish the job after an import | lab | 7 | work through *Not mapped (review & complete in the editor)* and Problems ▸ *Not migrated*; run it; compare with the source | importer report; FA pitfalls | ✓ |


**Quick Byte ideas:** "From a Mule project to a running flow" (before/after, L01).

#### PS-306 · Design for production
**Goal:** design choices that hold up under real load and real failures. **Prerequisites:** PS-202, PS-203.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-306-L01 | Effectively once: durability, idempotency and replay by design | concept | 6 | design a flow so no message is lost or done twice; know why we say "effectively once", never "exactly once" | durable replay doc; ADR-112 | ✓ |
| PS-306-L02 | Long business transactions: saga and compensation | concept | 6 | undo completed steps in reverse when a later one fails | WE §19.16 | Preview |
| PS-306-L03 | Routing slip and process manager | lab | 7 | let each message carry its own route; coordinate several flows | NS `routing-slip.md`, `process-manager.md` | ⚠ |
| PS-306-L04 | Version control: history, commits and sharing | lab | 6 | read project history; commit, push and pull from the Source Control rail; work on a branch | Source Control rail | ⚠ (no checkpoint restore for flow projects in 1.2.84) |
| PS-306-L05 | From desktop to servers | concept | 6 | explain how a project moves from the desktop to a runtime managed by Cerebra (Tools ▸ AMC Runtime ▸ *Deploy to Cerebra*) | Cerebra / AMC docs; OG | ⚠ (needs a Cerebra connection; deploy never run) |

**More practice (Appendix A):** UC-A06.

#### PS-307 · Expert capstone: Meridian claims and finance desk
**Prerequisites:** PS-301 to PS-306.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-307-L01 | The brief: claims and finance desk | concept | 4 | read the problem; plan flows, tickets and questions | this plan | — |
| PS-307-L02 | One way to build it | lab | 8 | compare: claims by email with photos → OCR and AI checks → rules → approval with SLA → ERP credit note → the desk asks and approves in chat | all Expert sources | — |

**Expert total: 23 lessons (about 2.5 hours of video).**

---

### ROLE TRACKS (Phase 3)

#### PS-411 · Business users: work with PSense without building
**Audience:** business. **Prerequisites:** PS-100-L01.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-411-L01 | Read a flow: what the boxes mean | concept | 5 | read a Meridian flow left to right and say what it does | PS-102-L01 content | ✓ |
| PS-411-L02 | Handle your tasks in My Tasks | lab | 6 | find what needs you first (*To act — most urgent first*); approve or reject with a comment | DG §6 | ✓ |
| PS-411-L03 | Ask the Org in plain language | lab | 6 | phrase questions that work ("show my pending …"); confirm or cancel an action | DG §7.4 phrasing table | ✓ |
| PS-411-L04 | Write a requirement the AI builder can use | concept | 6 | write a short, clear requirement; leave out what confuses the builder (for example a personas line) | HO AI-panel field tests (I-97) | ✓ |

#### PS-421 · QA: test flows and certify builds
**Audience:** qa. **Prerequisites:** Foundation.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-421-L01 | The one rule: test the installed app | concept | 5 | explain why a build is certified in the installed app, not a dev server | QG §1 | ✓ |
| PS-421-L02 | Turn real messages into regression tests | lab | 7 | fire test inputs with Simulate; replay captured real messages in quarantine; record expected results in the lab's test sheet | DG §5.2, §5.4 | ⚠ (no screen saves named inputs in 1.2.84) |
| PS-421-L03 | Check the conversational features | lab | 7 | confirm ticket types registered; test routing questions; check the cold-start answer time | QG §6 | ✓ |
| PS-421-L04 | Certify a build with the release checklist | lab | 8 | check the installer and checksums; run the checklist; record the result | QG §3, §9 | ✓ |

#### PS-431 · DevOps: install, run and support PSense SCD
**Audience:** devops. **Prerequisites:** PS-100-L02.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-431-L01 | Installers, profiles and licences | concept | 6 | choose complete or lite; install a licence; read the licence errors and the 48-hour grace | OG §1, §6 | ✓ |
| PS-431-L02 | Services, ports and start order | concept | 5 | describe the start order and what fails if each service is down | OG §7.1–7.2 | ✓ |
| PS-431-L03 | Health, logs and the Servers cockpit | lab | 7 | check each service in the Servers tab; set the Workflow API database in its cockpit (Servers ▸ *Settings ↗*); collect the logs folder for support | OG §7.3, §9.3 | ✓ (Export Diagnostics not wired) |
| PS-431-L04 | Backing services: database, mail and local models | lab | 7 | install and start MongoDB, a mail catcher and Ollama (the app ships none of them); pull the models your AI preset needs; point the Workflow API at its database | OG §7.1; Appendix C | ⚠ |
| PS-431-L05 | Upgrade and roll back safely | lab | 7 | upgrade over a previous build; confirm projects and licence survive; roll back | OG §8 | ⚠ |

Building installers from `versions.yaml` and issuing licences are internal skills. They stay in the DevOps guide, not in the public academy.

**Role tracks total: 13 lessons.**

---

### ELECTIVES · NODE FAMILY SPOTLIGHTS (Phase 4)

PSense SCD 1.2.84 ships **552 nodes in 13 categories**. The core route teaches the nodes every builder needs (Appendix B lists them). These ten electives close the remaining gaps: one course per node family that the core route does not reach. A learner picks the ones their work needs, after the Practitioner level.

Every elective uses only nodes that work in the desktop app (`node-availability.json` in 1.2.84 marks 531 of 552 as working). External systems run locally as stand-ins (Appendix C), so a learner never needs a real cloud account or a partner's system.

Not offered as electives yet, by design:
- **Pack or preview only:** HL7 / FHIR (hl7 pack), SAP IDoc (sap pack), the ML lifecycle nodes (ml pack), and the India nodes (Aadhaar, DigiLocker, GSTN, UPI), which are preview stubs.
- **Not runnable on desktop in 1.2.84:** AS2, IBM MQ, SAP RFC/BAPI, SNMP, the voice listener (driver missing), and e-invoice, PEPPOL, Infor ION and DB merge (not shipped).
- **Real accounts needed:** Salesforce, Dynamics 365 and Workday are shown in PS-207-L01 as concepts only.

#### PS-251 · Trading partners: EDI and file drops
**Prerequisites:** PS-207.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-251-L01 | EDI in one picture: X12, EDIFACT and acknowledgements | concept | 5 | explain envelopes and acknowledgements; tell X12 from EDIFACT; know why AS2 is not on desktop | X12 Listener, X12 Outbound, EDIFACT Listener | EDIFACT: Pack (edi), in build |
| PS-251-L02 | Turn a partner's purchase order into a booking | lab | 8 | receive a Brightpath Retail X12 850; map it; validate and store it | X12 Listener, Transformer, Validator, MongoDB Outbound | ⚠ |
| PS-251-L03 | Send an advance ship notice to a partner's SFTP | lab | 8 | build an X12 856 per shipment; upload it to the partner's SFTP; mark it sent | X12 Outbound, FTP Outbound (SFTP), Container For Each | ⚠ SFTP stand-in |

**Challenge:** UC-I10 (advance ship notices to Brightpath).

#### PS-252 · API styles beyond REST and SOAP
**Prerequisites:** PS-207.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-252-L01 | Query a GraphQL API | lab | 7 | ask the Skyway Express tracking API for exactly the fields needed; map the answer | HTTP Listener, GraphQL Outbound, Transformer | ⚠ GraphQL stand-in |
| PS-252-L02 | Offer and call a gRPC service | lab | 8 | publish GetShipmentStatus over gRPC; call it from a second flow | GRPC Listener, GRPC Outbound, MongoDB Outbound | ⚠ (unary only) |
| PS-252-L03 | Read a web page and use a ready-made API node | lab | 7 | read a fuel-surcharge table from a local web page; call an API through a generated OpenAPI node | Web Scraper, a generated OpenAPI node, Transformer | ⚠ (scraper respects robots.txt) |

#### PS-253 · Event streaming
**Prerequisites:** PS-203.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-253-L01 | Queues, topics and streams | concept | 5 | tell a queue from a topic and a stream; pick one for shipment events | Kafka Listener, RabbitMQ Listener, Redis Listener | ✓ |
| PS-253-L02 | Publish and consume shipment events with Kafka | lab | 8 | publish `shipment.status`; consume it in a group; store it | Kafka Outbound, Kafka Listener, Transformer, MongoDB Outbound | ✓ (gallery sample) |
| PS-253-L03 | Count dock scans with a Redis stream | lab | 7 | write scans to a stream; read and count them per dock door | Redis Outbound, Redis Listener, Aggregation Node | ⚠ |

**Challenge:** UC-B03 (shipment status events), UC-I12 (dock label printers).

#### PS-254 · Devices and telemetry
**Prerequisites:** PS-201.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-254-L01 | Watch refrigerated trucks over MQTT | lab | 8 | read temperatures over MQTT; average them over 5 minutes; alert on a breach | MQTT Listener, Window Aggregator, Gate, SMTP Outbound | ⚠ |
| PS-254-L02 | Read a weighbridge over TCP | lab | 7 | receive readings over TCP; parse them; store them | TCP Listener, Transformer, MongoDB Outbound | ⚠ |
| PS-254-L03 | Track forklifts with UDP beacons | lab | 6 | receive UDP beacons; filter them; keep the latest position | UDP Listener, Filter Node, Redis Outbound | ⚠ |

**Challenge:** UC-I09 (cold-chain telemetry), UC-B15 (weighbridge), UC-I18 (depot arrival dispatch).

#### PS-255 · Cloud services on your laptop
**Prerequisites:** PS-207.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-255-L01 | Archive delivery proofs to object storage | lab | 8 | pick up proof-of-delivery PDFs; store them in an S3 bucket | File Listener, AWS S3 Node | ⚠ LocalStack |
| PS-255-L02 | Pass alerts between flows with a cloud queue | lab | 8 | send a cold-chain alert to SQS; receive it in another flow; store it | AWS SQS Node, AWS SQS Listener, MongoDB Outbound | ⚠ LocalStack |
| PS-255-L03 | React when a file lands in a bucket | lab | 7 | start a flow when a manifest lands in S3; parse it; load it | AWS S3 Listener, Unified Parser, PostgreSQL Outbound | ⚠ LocalStack |

**Challenge:** UC-I11 (returns manifests from S3).

#### PS-256 · Chat and notification channels
**Prerequisites:** PS-104.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-256-L01 | Which channel for whom | concept | 5 | choose a channel for managers, drivers and customers; explain signed webhooks | Slack Outbound, Microsoft Teams Outbound, WhatsApp Listener | ✓ |
| PS-256-L02 | Send a delay alert to Teams and Telegram | lab | 7 | route an alert by severity; post it to a Teams webhook; ping a driver on Telegram | OR Gate, Microsoft Teams Outbound, Telegram Outbound | ⚠ webhook stand-in |
| PS-256-L03 | Act on a driver's chat reply | lab | 7 | receive "Delivered" from a driver; update the booking; ignore duplicates | Telegram Listener, Transformer, MongoDB Outbound | ⚠ |

**Challenge:** UC-B11 (big-booking alert), UC-I06 (delay alert ladder).

#### PS-257 · Change capture, cache and search
**Prerequisites:** PS-205.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-257-L01 | Polling, notifications and change streams | concept | 5 | explain how each database listener notices a change | PostgreSQL DB Listener, MySQL DB Listener, MongoDB Listener | ✓ |
| PS-257-L02 | New invoice rows go to the ERP | lab | 8 | start a flow on new Finance DB rows; post them to the ERP stand-in | PostgreSQL DB Listener, Transformer, OData Outbound | ⚠ |
| PS-257-L03 | Keep a search index and a cache in step | lab | 8 | follow Ops DB changes; update a search index and a status cache | MongoDB Listener, Elasticsearch Outbound, Redis Outbound | ⚠ (Mongo replica set) |

**Challenge:** UC-I16 (customer master from the ERP), UC-I15 (duplicate-proof bookings).

#### PS-258 · Security, identity and privacy
**Prerequisites:** PS-204.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-258-L01 | Protect an API with keys and roles | lab | 8 | require an API key; allow only the "ops" role to book | HTTP Listener, Authentication Node, Authorization Node | ⚠ |
| PS-258-L02 | Sign in through Keycloak | lab | 8 | check a Keycloak token; read the user's details into the flow | Keycloak Auth, Keycloak User Info, Auth Context Enricher | ⚠ Keycloak stand-in |
| PS-258-L03 | Keep personal data out of logs and exports | lab | 8 | redact personal data; encrypt a field; tokenise an identifier | PII Redactor, Field Encryption, Tokenisation, Data Privacy | ⚠ |

**Challenge:** UC-I14 (PII-safe logging), UC-A11 (driver data deletion and retention).

#### PS-259 · Observability and compliance operations
**Prerequisites:** PS-202.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-259-L01 | One logger, many places | lab | 7 | log to a file and to a search index; prove the error branch with a forced failure | Logger, Console Error Handler, Throw Exception, Try Catch | ⚠ |
| PS-259-L02 | Turn a monitoring alert into a ticket | lab | 7 | receive a Prometheus alert on carrier latency; open a ticket; notify Teams | Prometheus Listener, Task Node, Microsoft Teams Outbound | ⚠ Prometheus stand-in |
| PS-259-L03 | Retention and the right to be forgotten | lab | 8 | run a dry-run retention sweep; erase one contact's data; keep the audit | Scheduler Node, Data Versioning, Retention Node, GDPR Subject Delete | ⚠ |

**Challenge:** UC-A01 (the 2 a.m. booking failure), UC-A07 (carrier risk scorecard).

#### PS-260 · Analytics, ML and vision
**Prerequisites:** PS-206.

| Lesson | Title | Kind | Min | The learner can… | Nodes | Check |
|---|---|---|---|---|---|---|
| PS-260-L01 | On-time percentage by carrier | lab | 8 | read a delivery CSV; filter and group it; produce a report | Polars CSV Reader, Filter Node, Aggregation Node, Basic Statistical Measures, Report Generator | ⚠ |
| PS-260-L02 | Spot unusual freight invoices | lab | 8 | flag outliers; train a simple model on past late deliveries; route the risky ones | Anomaly Detection, Multi Model Trainer, Gate | ⚠ (ml pack for the extension only) |
| PS-260-L03 | Compare pickup and delivery photos | lab | 8 | compare two photos; read the QR label; raise a damage task | Vision Listener, Before/After Image Comparator, QR Code Node, Task Node | ⚠ |

**Challenge:** UC-A08 (cargo damage claim file).

**Electives total: 30 lessons (about 3.5 hours of video).**

---

## 6. Totals

| Level | Courses | Lessons | Video (approx.) | Phase |
|---|---|---|---|---|
| Quickstart | 1 | 3 | 19 min | 1 |
| Foundation | 7 | 26 | 2 h 45 min | 1 |
| Practitioner | 8 | 37 | 4 h 10 min | 2 |
| Expert | 7 | 23 | 2 h 30 min | 3 |
| Role tracks | 3 | 13 | 1 h 20 min | 3 |
| Electives (node family spotlights) | 10 | 30 | 3 h 35 min | 4 |
| **All** | **36** | **132** | **about 15 hours** | |

**Practice:** 45 problem statements in the use-case library (Appendix A), graded Beginner, Intermediate and Advanced, plus 3 capstones. Each course names the challenges it prepares for. Each has a starter project and a solution project. Nine Beginner problems start from the sample flows that ship with the app.
**Quick Bytes:** 2–3 per approved lesson, so up to about 300 over time. The ideas listed under each course come first.
**Node coverage:** the core route and the electives together reach every one of the 13 node categories (Appendix B).

---

## 7. Production phases and order

| Phase | What | Lessons | Gate to start the next phase |
|---|---|---|---|
| **0 · Set-up** | academy repo, `brand/brand.md`, `brand/glossary.md`, video tools installed for all three of us, Meridian lab environment, product check on the current build, one pilot lesson through the whole pipeline | 1 pilot | pilot lesson reaches `review`; lab environment resets cleanly |
| **1 · Foundation** | PS-100 to PS-107 | 29 | all Foundation lessons `approved` (teasers may follow) |
| **2 · Practitioner** | PS-201 to PS-208 | 37 | all `approved` |
| **3 · Expert and role tracks** | PS-301 to PS-307, PS-411, PS-421, PS-431 | 36 | all `approved` |
| **4 · Electives** | PS-251 to PS-260 | 30 | all `approved` |
| **5 · Assessments** (later) | quizzes, auto-checked challenges, level badges | — | decided after Phase 2 |

**Order inside a phase:** runbook order, so each lesson can refer back to the ones before it. A lesson starts only when its prerequisites are at least `scripted` (the skill's rule).

**Estimate, not a promise:** the skill's team target is 2 lessons reaching `review` per working day. At that pace, Phase 1 takes about 3 weeks, Phase 2 about 4 weeks, Phase 3 about 4 weeks and Phase 4 about 3 weeks, after 1–2 weeks of set-up (about 16 weeks in all). Human narration and approvals add time on top. The pilot lesson will tell us our real pace, and we adjust then. Quality comes before the number.

**When PSense changes version:** we do not re-render on our own. Lessons on the older version get `recheck: needed`, and a person decides which are redone (skill rule). Concept lessons built from motion graphics age slowly; short UI captures age fast. That is why concepts use diagrams and captures stay short.

---

## 8. Production rules in one page

These come from the two skills our manager gave us (`psense-academy-video`, `psense-quick-bytes`). The skills are the full rules; this is the summary.

- **One lesson, one outcome**, 3 objectives at most, all of them actions.
- **Open on the finished result** in the first 10–15 seconds after the logo. No agenda slide.
- **Concept ≤ 6 min, lab ≤ 8 min**, 150–160 words per minute. Logo intro ≤ 3 s. 1920×1080, 30 fps.
- **Every lab step is performed** in the packaged app of the stated version, starting from the starter project, and written down in `labs/<CODE>-L<NN>/run.md`. Captures come from that run.
- **Every statement about PSense has a source** in the script's Source column, or it goes to `product_claims_to_verify` and stays out of the narration.
- **If a step fails or the screen differs, stop.** It is a product finding: note it and tell the team. Never script around it.
- **Names:** use the word the app shows. Product names come from TRUTH.md §2.1. Every term goes into `brand/glossary.md` before a second lesson uses it.
- **Synthetic data only.** Hide machine names, user names, home paths, tokens and account emails.
- **Only nodes that run on desktop.** 21 of the 552 nodes do not run in the 1.2.84 desktop app (`node-availability.json`); no lesson or problem uses them.
- **Title card** says "Applies to PSense SCD 1.2.84". Every video has chapter markers, captions and a transcript.
- **Voice:** a TTS draft for internal review only. Before `approved`, the lesson owner records the voice-over (the three of us narrate our own lessons).
- **Status ladder:** `todo › claimed › scripted › rendered › review › approved › published`. Only a person sets `approved` and `published`: the peer reviewer approves (never the author), and the owner publishes.
- **Quick Bytes:** 1080×1920, captions burned in, works muted, one idea, one next step, numbers only from TRUTH.md §4.7. A teaser cannot reach `review` before its lesson is `approved`.

---

## 9. Publishing on YouTube

| Item | Rule |
|---|---|
| **Playlists** | one per level (*PSense Academy · Quickstart*, *· Foundation*, *· Practitioner*, *· Expert*), one per role track (*· Business users*, *· QA*, *· DevOps*) and one for the electives (*· Node spotlights*). Each lesson sits in its playlist in route order. |
| **Title** | `<lesson title> · PSense Academy <code>`, for example *Projects: types, files and history · PSense Academy PS-101-L02* |
| **Description** | one line on what the viewer will be able to do · "Applies to PSense SCD 1.2.84" · prerequisites (links to the earlier lessons) · the starter project link · chapters (timestamps from the script) · the next lesson · "Meridian Logistics is a fictional company; all data is synthetic." |
| **Captions** | upload our reviewed caption file; do not rely on automatic captions. The transcript goes in the repo. |
| **Thumbnail** | one template for the whole academy: level colour, lesson code, a short title. |
| **End screen** | the next lesson in the route. |
| **Upload** | Unlisted first; the reviewer watches the upload once; then Public. Record the URL in the lesson's `notes`. |
| **Quick Bytes** | uploaded as **YouTube Shorts** (1080×1920, 20–45 s). Check YouTube's current Shorts safe zones before `review`, as the Quick Bytes skill requires. |

A public channel raises three things we still have to settle (section 12): how a viewer gets PSense SCD and a licence, where viewers download the starter projects, and which paid or gated features may appear.

---

## 10. What we took from other academies

We looked at how Pega Academy, UiPath Academy, MuleSoft (Trailhead and the Fundamentals course), Boomi, Automation Anywhere University and Workato's Automation Institute organise learning, and briefly at Camunda, Appian, Microsoft Learn, n8n and Zapier. We use them as reference only.

| Academy | Levels | Split by | Lesson size | Hands-on | Fictional company |
|---|---|---|---|---|---|
| Pega | CSA → CSSA → LSA | role, then version | modules 10–45 min | challenges, then a less guided mission exercise | GoGoRoad |
| UiPath | Explorer → Associate → Professional | 7 career paths | courses 45 min–2 h | practice projects on a fake web app | ACME |
| MuleSoft | Developer I → II, Architect | skill and role | units of ~20–30 min | walkthroughs, then problem-statement exercises | Mule United Airport (REST + SOAP + DB + CRM) |
| Boomi | Essentials → Associate → Professional | role and product | not published | live labs | — |
| Automation Anywhere | Essentials → Advanced → Master | role (Career Quests) | counted in exercises and finished automations | Community Edition | — |
| Workato | Pro I → II → III | level, then role | Pro I about 2 h 15 min | first recipe in the first course | — |

**What we adopt:**

1. **Role routes on top of three levels** (Pega, UiPath, Boomi). Our four routes in section 3.
2. **One fictional company in every lab** (GoGoRoad, Mule United Airport, ACME). Ours is Meridian Logistics.
3. **Messy on purpose:** REST and SOAP, a database, email, files, an ERP. Like Mule United Airport.
4. **Help withdrawn step by step:** lesson → lab → unguided challenge → capstone (Pega, MuleSoft).
5. **Short units with the length shown everywhere** (Microsoft Learn, Zapier).
6. **A first win in about 15 minutes** (Zapier, Workato). PS-100.
7. **A safe practice environment with mock systems,** never real credentials (Trailhead, Community Editions).
8. **Progress counted in things built** (Automation Anywhere's "build 3 automations"). Each Foundation challenge is a working flow.
9. **Every course labelled with the product version** (UiPath, Pega).

**What we avoid (the most common learner complaints):**

1. **Videos that go stale after UI changes** (UiPath, MuleSoft). We label the version, keep captures short, use diagrams for concepts, and re-check on each release.
2. **Labs that need paid features without saying so** (UiPath). Every lesson that needs a pack or a gated feature says so at the start.
3. **Fragile lab environments** (Pega, Trailhead). One reset script, tested on each release.
4. **Multiple-choice-only certificates,** which invite answer dumps. When we certify, a practical build is part of it.

---

## 11. Later: badges and certification (not in scope now)

A proposal to decide after Phase 2:

| Credential | Earned by |
|---|---|
| Foundation badge | Foundation challenges plus the PS-107 capstone, checked |
| Practitioner certificate | an exam plus the PS-208 capstone build |
| Expert certificate | the PS-307 capstone plus a 5-minute recorded walkthrough, reviewed by a person |

---

## 12. Decisions and open items

### 12.1 Decided on 14 November

| Topic | Decision |
|---|---|
| Academy repo | **PSense-ai/psense-academy**, private, laid out the way the skill expects |
| Recording build | **PSense SCD 1.2.84** (`applies_to: "PSense SCD 1.2.84"`). psense-ide is checked out at tag `v1.2.84` for sources |
| Work split | equal: 33 / 34 / 34 lessons (team file) |
| Review and approval | the three of us; the peer reviewer approves, never the author |
| Narration | the three of us; each owner narrates their own lessons |
| Channel | YouTube (public); Quick Bytes as YouTube Shorts |

### 12.2 Still open

| # | Item | Why it matters |
|---|---|---|
| 1 | **psense-web (`TRUTH.md`)** is not visible to our GitHub account. | Product names (§2.1) and any number in a Short (§4.7) must come from it. |
| 2 | **How a YouTube viewer gets PSense SCD and a licence.** 1.2.84 has no public download, and the licence screen only offers "Install a license file" with "Request a key … from your PSense contact". | PS-100-L02 shows this screen; a public viewer needs a download and a licence. |
| 3 | **A public home for the starter projects and challenge sheets.** The academy repo is private. | Every lab and every problem names a starter project. |
| 4 | **Windows.** The newest published Windows build is 1.2.36; no 1.2.84 Windows installer exists. | Until there is one, the academy says "macOS (Apple silicon)". |
| 5 | **Paid and gated features in public videos:** enterprise packs (EDI, SAP, ML, HL7), gated workflow features (SLA, DMN), Preview saga. | Viewers on a trial or community build must be told what they need. |
| 6 | **Import wording.** Older docs call Import "Beta"; the 1.2.84 app shows no Beta label. | PS-305 must say what the product says. |
| 7 | **Brand palette and font:** the skill says PSense purple `#4A2C97`; the brand guidelines make violet `#7B49FB` the primary accent and `#4A2C97` the structural colour. Graphik licence for video? | `brand/brand.md` settles it once. |
| 8 | **Video tools** named in the skills (HyperFrames skills, `/embedded-captions`, `/motion-graphics`, the digitalsamba video toolkit, `/brag`, `/graphify`) are not installed yet. | The skill stops if a required tool is missing. |
| 9 | **Name conflicts for the glossary:** "PSense SCD", "SCD", "PSense Studio" and "Synapse Capsule Designer"; "Cortex Companion" (product) vs "AI panel", "assistant" and "Cortex Studio" (on screen); "AMC" also means Annual Maintenance Contract in our CRM work. | One word per thing, everywhere. |
| 10 | **Product findings in 1.2.84** that touch lessons (Appendix D). | Ask the product team which will be fixed before we record; the rest the lessons work around and say so. |
| 11 | **Known issues to re-check on 1.2.84:** I-96 (save drops container links), I-118 (start the Workflow API before launching), I-64 (cron schedule), I-102/I-103 (OCR confidence, English only), I-97 (requirement personas line becomes a flow), I-106 (empty generated ticket). | A lesson must not hit a known defect on camera. |
| 12 | **Lessons marked ⚠** (present in 1.2.84 but never run end to end by us). | Each is performed on 1.2.84 in the Phase 0 product check before it is scripted. |

---

## 13. Where this plan comes from

- Role guides inside the installed app 1.2.84: `PSense SCD.app/Contents/Resources/backend/dist/help/guides/` (Developer, QA, DevOps; checked against 1.2.52): the daily loop, debugging, My Tasks, Ask the Org, QA and DevOps tracks.
- Node catalogue inside the app: `…/runtime/shared/node-sot/docs/` (552 nodes in 13 categories, 83 pattern pages): node choices, patterns, agent patterns.
- `psense-runtime/docs/workflow-engine/user-guide/`: workflows, tickets, SLAs, maker-checker, saga.
- `psense-scd/docs/for-flow-authors/`: transformer rules, pitfalls, assignment.
- `psense-scd/docs/handover/` (field tests 1.2.13–1.2.62): what really works on screen, real mistakes, demo scenarios.
- `psense-scd/docs/brand/brand-guidelines.md`, `docs/for-sales/`: palette, fonts, tone, positioning.
- `psense-platform/README.md`, `docs/adrs/ADR-0001…`: editions, licences, packs.
- Public academy pages (Pega, UiPath, MuleSoft/Trailhead, Boomi, Automation Anywhere, Workato, Camunda, Appian, Microsoft Learn, n8n, Zapier): structure and lessons learned (section 10).
- `psense-academy-video` and `psense-quick-bytes` skills: lesson format, rules and status ladder.
- `…/runtime/node-availability.json` in the 1.2.84 app (531 of 552 nodes working on desktop): which nodes a lesson may use.
- `…/backend/templates/flow-gallery/` in the 1.2.84 app (10 sample flows): starter projects for Beginner problems.
- `…/runtime/shared/node-sot/flow_shapes.yaml` and `docs/patterns/`: node chains for the use-case library.
- psense-ide at tag `v1.2.84` (`ide/scd-frontend`, `ide/desktop`, `docs/RUNBOOK_*.md`, `docs/GUIDE_enterprise-gpt.md`): screen labels, AI panel, document pipeline, Enterprise GPT.
- `psense-runtime/runtime/test_suite/` and `runtime/tests/demos/`: tested scenarios behind the Intermediate and Advanced problems.

---

## Appendix A · Use-case library: 45 problem statements

Practice for learners, from simple to hard, all at Meridian Logistics. Each problem is written the way a Meridian person would say it, with checks a learner (or a reviewer) can tick. Each becomes a challenge sheet in `labs/` with a starter project and a solution project. **★** = starts from a template that ships with the app (Welcome ▸ *Start from a Template*). **Learn in** = the course that prepares for it. **Needs** = a local stand-in (Appendix C) or an enterprise pack.

Every node named here works in the 1.2.84 desktop app. None of the problems use the nodes that do not (AS2, IBM MQ, SAP RFC, SNMP, voice listener, e-invoice, PEPPOL, Infor ION, DB merge).

### A.1 Beginner (15)

| ID | Problem | Done when | Node chain | Learn in | Needs |
|---|---|---|---|---|---|
| UC-B01 ★ | **Bookings into the Finance DB.** Aisha: "Every booking must reach the Finance DB on arrival; today it is re-keyed every night." | POST a booking → 200 · one row keyed by booking ref · a repeated ref fails visibly, never a silent duplicate | HTTP Listener → Transformer → PostgreSQL DB Outbound | PS-104 | PostgreSQL |
| UC-B02 ★ | **Warehouse manifests into the Ops DB.** Marcus: "Scanner files land in the drop folder and nobody notices." | a file in the inbox → one record within a minute · not ingested twice after a restart · a text file does not crash the flow | File Listener → Transformer → MongoDB Outbound | PS-104 | MongoDB |
| UC-B03 ★ | **Shipment status events.** Sam: "Skyway pushes status events to Kafka; ops screens read the Ops DB." | an event → a record · nothing lost across a restart · bad JSON is logged and consuming continues | Kafka Listener → Transformer → MongoDB Outbound | PS-253 | Redpanda, MongoDB |
| UC-B04 ★ | **Label customer messages.** Marcus: "'Where is my pallet', 'invoice is wrong', 'boxes crushed' — each needs a label." | the label is always one of tracking, billing, damage, other · 8 of Leo's 10 test sentences right · result logged | HTTP Listener → LLM Node (classify) → Logger | PS-206 | Ollama |
| UC-B05 ★ | **Rate-discount approval.** Marcus: "Discount requests get lost in email." | a request → a ticket in My Tasks · Approve and Reject both recorded with who and when | HTTP Listener → Transformer → Task Node → Transformer → MongoDB Outbound | PS-204 | MongoDB, Workflow API |
| UC-B06 ★ | **Archive and log proof of delivery.** Leo: "Each POD must be archived and logged, both at once." | a file in the archive and a log line for every POD · the reply comes after both | HTTP Listener → Parallel Gate {Transformer → File Outbound · Logger} | PS-203 | — |
| UC-B07 ★ | **Booking API health check.** Sam: "Tell me within 5 minutes if the Booking API stops answering." | a line every 5 minutes with status and latency · a timeout recorded as DOWN, no crash | Scheduler Node → HTTP Outbound → Transformer → File Outbound | PS-201 | Booking API mock |
| UC-B08 ★ | **Never lose a bad booking.** Priya: "Bookings without a ref break the mapping and disappear." | valid → accepted folder · invalid → dead-letter folder with the reason · a clear reply either way | HTTP Listener → Try Catch {Transformer → File Outbound} catch {Transformer → File Outbound} | PS-202 | — |
| UC-B09 ★ | **Vehicle inspection forms.** Marcus: "Drivers fill a PDF form before each trip; I want the fields without retyping." | a PDF → one record · empty fields stay empty, nothing invented · no AI model used | HTTP Listener → Document Intake → Transformer → MongoDB Outbound | PS-206 | MongoDB |
| UC-B10 | **Validated stock-count load.** Aisha: "Negative quantities and blank SKUs break our stock valuation." | valid rows bulk-loaded · invalid rows counted with a reason · a 50,000-row file loads in chunks | File Listener → Polars CSV Reader → Validator → Bulk Loader | PS-205 | MongoDB |
| UC-B11 | **Big-booking alert.** Marcus: "Bookings over £20,000 go to the ops Teams channel; smaller ones need nothing." | £25,000 → one message · £5,000 → no message, reply 200 · webhook from config | HTTP Listener → OR Gate {Template Renderer → Microsoft Teams Outbound · Logger} | PS-201, PS-256 | webhook stand-in |
| UC-B12 | **Booking confirmation email.** Marcus: "Customers want an email with the reference and pickup window." | the mail arrives in the local mailbox · subject "Booking … confirmed" · body from our template | HTTP Listener → Template Renderer → SMTP Outbound | PS-104 | Mailpit |
| UC-B13 | **Carrier stand-in and quote.** Priya: "We can't call Skyway's live API; mock it, then quote in our own fields." | the mock returns its contract · /quote returns carrier, price, transit days · carrier down → 502 with a reason | HTTP Listener (mock) · HTTP Listener → HTTP Outbound → Mapping Node | PS-104 | — |
| UC-B14 | **Pending-bookings list.** Marcus: "One call that lists every pending booking with a count." | GET → list and count · nothing written · none pending → count 0, status 200 | HTTP Listener → MongoDB Outbound (find many) → Transformer | PS-104 | MongoDB |
| UC-B15 | **Weighbridge readings.** Sam: "The yard PC broadcasts truck weights over UDP and has no database server." | a reading → a row in SQLite · fields parsed · a garbage line logged, not stored | UDP Listener → Expression Node → SQLite Outbound | PS-254 | — |

### A.2 Intermediate (18)

| ID | Problem | Done when | Node chain | Learn in | Needs |
|---|---|---|---|---|---|
| UC-I01 | **Driver expense gate.** Aisha: "Claims over £1,000 need Marcus; the rest are approved automatically." | £500 → auto-approved, no ticket · £2,500 → a ticket with claim id and amount · empty body → 422 · never both lanes | HTTP Listener → Validator → OR Gate {Transformer → Task Node · Transformer → MongoDB Outbound} | PS-201, PS-204 | MongoDB, Workflow API |
| UC-I02 | **Nightly driver payout.** Aisha: "At 02:00 pay every approved claim and mark it paid." | only approved claims read · one payment per claim · one failure does not stop the rest | Scheduler Node → MongoDB Outbound → For Each {Try Catch {HTTP Outbound → MongoDB Outbound}} | PS-201, PS-202 | payments mock |
| UC-I03 | **Delay inquiry with a 4-hour SLA.** Marcus: "Northgate Pharma inquiries need an answer in 4 hours, or escalate to me." | a request → an assigned ticket · breach → ESCALATED with history · supervisor mail sent · resolve → customer mail | HTTP Listener → MongoDB Outbound → Task Node → SLA Monitor → Escalation Dispatcher → SMTP Outbound | PS-204 | MongoDB, Mailpit |
| UC-I04 | **Carrier fallback.** Priya: "Coastline (SOAP) is cheaper but times out; fall back to Skyway and record who took it." | Coastline up → Coastline · Coastline down → Skyway · both down → 503 and a dead-letter record | HTTP Listener → Mapping Node → OR Gate {SOAP Outbound · HTTP Outbound} → MongoDB Outbound | PS-203, PS-207 | SOAP and REST mocks |
| UC-I05 | **Booking mailbox to ticket.** Marcus: "Customers still email bookings@; raise a ticket from each mail." | a mail → a ticket within one poll · ref, issue and language extracted · no mail processed twice | Email Listener → Detect Language → LLM Node (extract) → Task Node | PS-206 | GreenMail, Ollama |
| UC-I06 | **Delay alert ladder.** Marcus: "Over 2 hours late: message the customer. Over 6 hours: also tell the account manager." | 90 min → nothing · 3 h → one customer message · 7 h → customer and Teams note | HTTP Listener → Decision Node → OR Gate {Telegram Outbound · Twilio Outbound} → Microsoft Teams Outbound | PS-201, PS-256 | messaging stand-in |
| UC-I07 | **Carrier invoice OCR and match.** Aisha: "Send me only the invoices that don't match the booking." | fields extracted from the scan · within ±1% → stored · mismatch → a task with the text · unreadable → never auto-approved | File Listener → OCR → LLM Node (extract) → PostgreSQL DB Outbound → Decision Node → OR Gate {Task Node · PostgreSQL DB Outbound} | PS-206 | Ollama |
| UC-I08 | **8 a.m. ops pack.** Aisha: "Email me yesterday's bookings and revenue by customer, PDF and Excel, at 08:00." | totals equal the SQL totals · both files attached · the pack still goes out if the AI model is down · weekends skipped | Scheduler Node → PostgreSQL DB Outbound → Aggregation Node → LLM Node → Report Generator → SMTP Outbound | PS-205, PS-206 | PostgreSQL, Mailpit, Ollama |
| UC-I09 | **Cold-chain telemetry.** Marcus: "Frozen loads must stay at −18 °C or below; alert on a 5-minute breach." | readings stored per truck · one alert per breach, not per reading · a recovery message · silence for 10 min flagged | MQTT Listener → Window Aggregator → Anomaly Threshold → Decision Node → Slack Outbound | PS-254 | Mosquitto, Slack workspace |
| UC-I10 | **Advance ship notices.** Priya: "Brightpath needs an X12 856 on their SFTP for every truck we load." | one 856 per shipment · the file lands on SFTP · SFTP down → retries, then dead-letter | Scheduler Node → MongoDB Outbound → For Each {Transformer → X12 Outbound → FTP Outbound} | PS-251 | SFTP stand-in |
| UC-I11 | **Returns manifests from S3.** Sam: "Ingest each returns file as it lands and call the label function." | one message per upload · rows stored · the function called with the return id · no file twice | AWS S3 Listener → Unified Parser → Validator → MongoDB Outbound → AWS Lambda Outbound | PS-255 | LocalStack |
| UC-I12 | **Dock label printers.** Sam: "Three printers share the print queue; no label twice." | 30 jobs → about 10 each · a restart loses nothing · a down printer's job is requeued | RabbitMQ Listener → Round Robin {HTTP Outbound ×3} → Logger | PS-253 | RabbitMQ |
| UC-I13 | **Ask our procedures.** Marcus: "Dispatchers should ask our own documents and get a cited answer, never an outdated rule." | the answer cites the 2026 policy, not the 2024 one · an uncovered question says nothing was found · documents stay on local models | Cortex Studio ▸ Ingest → Ask the Org (knowledge lane) | PS-301 | Ollama |
| UC-I14 | **PII-safe logging.** Sam: "Driver phones and customer emails leak into our logs." | no email or phone in the logs · the stored phone is encrypted · ticket notes redacted | HTTP Listener → PII Redactor → Logger; Field Encryption → MongoDB Outbound | PS-258 | Elasticsearch (optional) |
| UC-I15 | **Duplicate-proof bookings.** Priya: "The Booking API retries on timeout and we double-billed a customer." | the same ref sent 3 times → one booking, same id returned · other refs unaffected | HTTP Listener → Redis Outbound (set if absent) → OR Gate {MongoDB Outbound · Transformer} | PS-202, PS-257 | Redis, MongoDB |
| UC-I16 | **Customer master from the ERP.** Aisha: "Our copy of customer addresses and credit terms is stale." | only changed customers updated · ERP field names mapped · the ERP is only read · paging works | OData Listener → OData Outbound → Mapping Node → Entity Resolution → MongoDB Outbound | PS-207, PS-257 | OData mock |
| UC-I17 | **Credit notes: maker and checker.** Aisha: "Big credit notes need Marcus, and nobody approves their own." | small → approved by policy · large → manager ticket, flow waits · the requester trying to approve → refused | HTTP Listener → Expression Node → OR Gate {Task Node → Human Node → SMTP Outbound · SMTP Outbound} | PS-204 | MongoDB, Mailpit |
| UC-I18 | **Depot arrival dispatch.** Marcus: "When a truck enters a depot zone, that depot's supervisor gets a 'prepare dock' task." | inside a zone → the right depot · the task to its supervisor · outside every zone → nothing | MQTT Listener → Geo Fence Monitor → Decision Node → Assignment Node → Task Node | PS-204, PS-254 | Mosquitto |

### A.3 Advanced (12)

| ID | Problem | Done when | Node chain | Learn in | Needs |
|---|---|---|---|---|---|
| UC-A01 | **The 2 a.m. booking failure.** Sam: "If the Ops DB dies at night, no booking may be lost." | retries, then dead-letter with the failing node · an email and a ticket with a deadline · an ignored ticket escalates · quarantine replay writes nothing; live replay inserts once | HTTP Listener → Try Catch {MongoDB Outbound with retry} catch {Transformer → SMTP Outbound → Task Node} → replay | PS-202, PS-204, PS-105 | MongoDB you can stop, Mailpit |
| UC-A02 | **Ops questions in chat.** Marcus: "'Where is SHP-1002?', 'today's exceptions', and approve from chat." | stage, owner and SLA left for a shipment · an exceptions summary · "approve the first one" confirms first and records Marcus | flows from UC-A01 and UC-I03 → Ask the Org (API lane) | PS-301 | PCF, Workflow API |
| UC-A03 | **Customer replies and remittances.** Aisha: "Sort replies to payment reminders and match remittances to open invoices." | a label from a closed set · promised date and invoice numbers extracted · remittance → settled, short or unmatched · the AI never posts a payment | Email Listener → LLM Node (classify, extract) → OR Gate → Document Intake → PostgreSQL DB Outbound → Task Node | PS-206, PS-303 | GreenMail, Ollama |
| UC-A04 | **Month-end billing.** Aisha: "Billing waits on sign-off, and fixing ERP errors risks billing twice." | sign-off task → approve creates the ERP order, reject holds billing · an "incomplete" warning → an exception task · replay after the fix creates nothing new | HTTP Listener → Report Generator → Task Node → Human Node → OR Gate → OData Outbound (look up, then create) → Task Node | PS-208 | OData mock |
| UC-A05 | **Pharma EDI lifecycle.** Priya: "Northgate sends despatch advice; leg events arrive out of order; invoice when every leg is delivered." | bad messages to dead-letter · events applied in order · invoice only when all legs are delivered | EDIFACT Listener → Validator → MongoDB Outbound; Kafka Listener → Resequencer → Correlation Aggregator → EDIFACT Outbound | PS-251, PS-203 | Pack (edi), Redpanda |
| UC-A06 | **All or nothing booking.** Priya: "Book the carrier, reserve a dock slot and charge the wallet: all of it, or visibly none." | a duplicate request ignored · a failed charge undoes the earlier steps in reverse · the carrier's later confirmation resumes the flow | Listener → Mapping Node → Container (saga) {SOAP Outbound · HTTP Outbound ×2} → Correlation Receive → MongoDB Outbound | PS-306 | Preview (saga); Pack (sap) if the trigger is an IDoc |
| UC-A07 | **Carrier risk scorecard.** Marcus: "Monthly late %, damage rate and cost anomalies per carrier, with risky carriers explained." | data-quality failures reported · anomalies flagged · a score with reasons · high risk → escalation with an explanation · a PDF scorecard | Scheduler Node → PostgreSQL DB Outbound → Data Quality → Anomaly Detection → Time Series Forecast → Enhanced Risk Scoring → Decision Node → LLM Node → Report Generator | PS-260, PS-259 | PostgreSQL, Ollama |
| UC-A08 | **Cargo damage claim file.** Leo: "Compare the photos, write the narrative from facts only, fill the claim form, route it for review." | changed areas flagged · every sentence supported by the notes, otherwise left blank · a ranked review task | HTTP Listener → Before/After Image Comparator → Grounded Composer → Document Template Filler → Validator → Triage Node → Task Node | PS-260, PS-307 | Ollama |
| UC-A09 | **Publish Meridian as an agent.** Sam: "Customers' AI assistants want to query our tracking: read-only, own data only." | an MCP client lists the tools · a customer sees only its own shipments · no tool can change data | HTTP Listener → Transformer → A2A Server Listener; MCP Server Listener | PS-303 | — |
| UC-A10 | **Agent rate shopping with a checkpoint.** Marcus: "Ask both carriers' quoting agents, pick the best, and get my sign-off over £5,000." | both asked at once; one timeout does not block · agent replies treated as data · over £5,000 → a task first | HTTP Listener → Container {A2A Outbound ×2} → While {LLM Node · LLM Node (judge)} → OR Gate {Task Node → A2A Outbound · A2A Outbound} | PS-303 | Ollama |
| UC-A11 | **Driver data deletion and retention.** Sam: "A former driver asks to be deleted; only IT may delete, and every deletion is audited." | no IT role → refused · the driver removed everywhere · old telematics swept nightly · a dry run first | HTTP Listener → Keycloak Auth → Authorization Node → GDPR Subject Delete → Logger; Scheduler Node → Retention Node | PS-258, PS-259 | Keycloak, MongoDB |
| UC-A12 | **An app from a requirements document.** Priya: "Generate the driver-expenses app from one document, then prove each flow against the expected design." | the plan shows the expected flows · each generated flow matches its expected shape · it saves into the open project | AI panel (Build) → generated flows → App Studio | PS-106, PS-304 | Ollama, MongoDB |

**Capstones:** PS-107 combines UC-B01, UC-B08 and UC-B12. PS-208 is UC-A04 extended with carrier choice and proof of delivery. PS-307 combines UC-A08, UC-A03 and UC-A02.

---

## Appendix B · Node coverage map

How the route reaches each of the 13 node categories in PSense SCD 1.2.84. "Working" counts nodes marked available on desktop in `node-availability.json`.

| Category | Nodes (working) | Core route | Electives and challenges | Not taught, and why |
|---|---|---|---|---|
| Composition (containers) | 16 (16) | Gate, OR Gate, For Each, While (PS-201); Try Catch and container retry, circuit breaker, DLQ (PS-202); Parallel Gate (PS-203); saga, routing slip (PS-306) | Round Robin (UC-I12) | BusinessFunction (code in other languages) for a later course; Batch Gate is internal; Sub Flow is avoided (the flow spec refuses it at run time) |
| Utility | 77 (77) | Transformer, Mapping, Variable (PS-103); Scheduler, Decision (PS-201); Throw Exception (PS-202); Correlation Aggregator (PS-203); Task, Human, Assignment, SLA Monitor, Escalation (PS-204); Validator, Filter, Aggregation (PS-205); OCR, Report Generator, Template Renderer (PS-206) | statistics, QR code (PS-260); PII Redactor (PS-258); Retention, GDPR Subject Delete (PS-259); Resequencer, Window Aggregator (UC-A05, PS-254) | e-signature nodes; feature store (ml pack) |
| API and web | 70 (70) | HTTP Listener and Outbound (PS-100, PS-104); SOAP, OData (PS-207); MCP and A2A (PS-303) | GraphQL, gRPC, Web Scraper, generated OpenAPI nodes (PS-252) | API gateways and SaaS nodes (Jira, ServiceNow, Stripe…): same pattern as HTTP, named in PS-207-L01; need real accounts |
| Messaging | 59 (57) | Email Listener, SMTP Outbound (PS-104); Event Bus, Correlation Receive, Kafka or RabbitMQ (PS-203) | Kafka, RabbitMQ, Redis (PS-253); MQTT (PS-254); SQS (PS-255); Teams, Telegram, Slack, WhatsApp (PS-256) | Azure, GCP, OCI messaging (same pattern as SQS); IBM MQ (driver missing) |
| Data and files | 47 (47) | File Listener and Outbound, MongoDB Outbound (PS-104); Chunk Listener, Bulk Loader (PS-205); Document Listener, Unified Parser, Document Intake (PS-206); S3 (PS-207) | S3 (PS-255) | cloud drives (Box, Dropbox, Google Drive, OneDrive) and big-data job control (Glue, Databricks, dbt): real accounts needed |
| Database | 78 (77) | PostgreSQL Outbound (PS-205). Note: MongoDB nodes sit in Messaging and Data and files, not here | PostgreSQL, MySQL, MongoDB listeners, Elasticsearch, Redis (PS-257); SQLite (UC-B15); TimescaleDB (UC-I09) | commercial and cloud databases, warehouses: same connect-and-query pattern; DB merge not shipped |
| ML and AI | 58 (57) | LLM Node (PS-206); RAG index and semantic search (PS-303); Detect Language (UC-I05) | Anomaly Detection, model trainer, vision (PS-260) | ML lifecycle (ml pack); voice (preview, driver missing); OCI AI (account) |
| Governance and observability | 44 (44) | Logger (PS-105) | Logger, Console Error Handler, Prometheus, Data Versioning (PS-259); Enhanced Risk Scoring (UC-A07) | Datadog, CloudWatch, Azure Monitor and analytics tools (accounts); ML governance (ml pack) |
| Cloud | 32 (32) | — | S3 Listener (PS-255); Lambda (UC-I11) | compute lifecycle nodes (EC2, AKS, OKE…): real accounts needed |
| EDI and B2B | 24 (12) | — | X12 (PS-251); EDIFACT (PS-251 concept, UC-A05, edi pack) | HL7 / FHIR (hl7 pack); AS2 (driver missing); e-invoice, PEPPOL (not shipped) |
| Security | 23 (23) | connections and secrets (PS-104) | Authentication, Authorization, Keycloak, PII Redactor, Field Encryption, Tokenisation, Data Privacy (PS-258) | cloud secret vaults (accounts); LDAP; India identity nodes (preview) |
| ERP and CRM | 17 (13) | ERP concepts and OData stand-in (PS-207) | SAP IDoc (UC-A06, sap pack) | Salesforce, Dynamics 365, Workday, Oracle ERP: real tenants; SAP RFC (driver missing); Infor ION (not shipped) |
| Transport | 7 (6) | — | TCP, UDP (PS-254); FTP Outbound with SFTP (PS-251) | Socket nodes (same as TCP); SNMP (driver missing) |

### The nodes every builder meets (core route)

| Node | First taught | | Node | First taught |
|---|---|---|---|---|
| HTTP Listener | PS-100-L03 | | Try Catch | PS-202-L02 |
| Transformer | PS-100-L03 | | Throw Exception | PS-202-L02 |
| Variable Setter / Getter | PS-103-L04 | | Container (retry, circuit breaker, DLQ) | PS-202-L03 |
| MongoDB Outbound | PS-104-L02 | | Parallel Gate | PS-203-L02 |
| HTTP Outbound | PS-104-L03 | | Correlation Aggregator | PS-203-L02 |
| SMTP Outbound | PS-104-L04 | | SOAP Outbound | PS-203-L03 |
| Email Listener | PS-104-L04 | | Correlation Receive | PS-203-L04 |
| File Listener, File Outbound | PS-104-L05 | | Event Bus Listener / Outbound | PS-203-L05 |
| Unified Parser | PS-104-L05 | | Task Node, Human Node | PS-204-L02 |
| Logger | PS-105-L04 | | Assignment Node | PS-204-L06 |
| Gate, OR Gate | PS-201-L01 | | SLA Monitor, Escalation Dispatcher | PS-204-L05 |
| Container For Each | PS-201-L02 | | Chunk Listener, Bulk Loader | PS-205-L02 |
| Container While | PS-201-L03 | | PostgreSQL DB Outbound | PS-205-L02 |
| Scheduler | PS-201-L04 | | Validator, Filter, Aggregation | PS-205-L03 |
| Decision Node | PS-201-L05 | | Document Listener, OCR | PS-206-L01 |
| LLM Node | PS-206-L03 | | Report Generator, Template Renderer | PS-206-L04 |
| OData Outbound | PS-207-L02 | | AWS S3 Node, AWS SQS Listener | PS-207-L03 |

---

## Appendix C · What a learner needs, the lab environment, and our recording set-up

### C.1 What a learner needs (PSense SCD 1.2.84)

| Item | Requirement | Source |
|---|---|---|
| Computer | a Mac with Apple silicon, macOS 13 or later (the app is arm64 only) | app `Info.plist`; OG §1 |
| Memory | 16 GB recommended | OG §4; the default AI preset is "Local · 16–24 GB" |
| Disk | about 3.5 GB for the app, plus the AI models (`qwen2.5` ≈ 4.7 GB, `bge-m3` ≈ 1.2 GB; the optional reranker ≈ 2.3 GB) | app bundle; `help/ai-setup.html` |
| Licence | a licence file (`.lic`) installed on the licence screen; 48 hours of grace after expiry | OG §6; `license-policy.json` |
| Local AI | Ollama with `qwen2.5` and `bge-m3` (the app's *Set up AI* step pulls these) | `help/ai-setup.html` |
| Database for human tasks | MongoDB for the Workflow API (the app does not ship one) | `workflow_engine_config.yaml` |
| Lab systems | Docker or Podman, to run the Meridian stand-ins with one script | C.2 |
| Windows | not yet: no 1.2.84 Windows installer exists | §12.2 |

### C.2 Meridian lab environment

One script starts everything; one reset script returns it to the starting data. Samad builds the core set in Phase 0 on top of psense-runtime's `runtime/bin/dev-infra/` (Mongo, Postgres, Redis, Mailpit; its *full* profile adds Keycloak and Ollama). That stack is in the runtime repo, not in the app. Each elective owner adds their stand-ins before Phase 4.

| Service | Port | Stands for | First used in | Set |
|---|---|---|---|---|
| MongoDB | 27017 | Meridian Ops DB; the Workflow API's database | PS-104, PS-204 | core |
| PostgreSQL | 5432 | Finance DB | PS-205 | core |
| Redis | 6379 | cache and duplicate check | PS-202 | core |
| Mailpit | 1025 / 8025 | outgoing mail, viewed in a browser | PS-104-L04 | core |
| GreenMail (IMAP over SSL) | 3993 | the incoming mailbox. The Email Listener reads IMAP over SSL only, and Mailpit has no IMAP | PS-104-L04, PS-206-L02 | core |
| Ollama | 11434 | local AI: `qwen2.5`, `bge-m3`; `qwen3-vl:8b` for vision | PS-106, PS-206 | core |
| Meridian mocks (PSense flows) | — | Booking API caller, Skyway Express (REST), Coastline Freight (SOAP), the ERP (OData), a payments API | PS-104, PS-203, PS-207 | core |
| LocalStack | 4566 | S3, SQS and Lambda | PS-207-L03, PS-255 | Phase 2 |
| Redpanda | 9092 | Kafka | PS-253 | elective |
| RabbitMQ | 5672 | message queue | PS-253 | elective |
| Mosquitto | 1883 | MQTT broker for trucks and devices | PS-254 | elective |
| SFTP server | 2222 | a trading partner's SFTP | PS-251 | elective |
| GraphQL mock | — | a carrier's GraphQL API | PS-252 | elective |
| Webhook receiver (a PSense flow) | — | Teams, Telegram and Twilio endpoints | PS-256 | elective |
| Elasticsearch | 9200 | search index and log store | PS-257, PS-259 | elective |
| MongoDB as a replica set | 27017 | change streams for the MongoDB Listener | PS-257-L03 | elective |
| Keycloak | 8080 | company sign-in | PS-258 | elective |
| Prometheus | 9090 | monitoring alerts | PS-259 | elective |

Slack and WhatsApp send only to their real services. Those lessons show them without a lab, or use Teams, Telegram or Twilio against the webhook receiver instead.

### C.3 Our recording set-up (all three machines the same)

- **Build:** PSense SCD 1.2.84 from the same DMG on all three Macs. Its SHA-256 goes into `brand/brand.md`.
- **AI preset:** before recording, set Settings ▸ AI Models to a preset whose models are installed, or pull the default preset's models. Otherwise the app shows model-fallback notices on screen.
- **Layout:** the default conversation layout, with the window at 1920×1080. Below 1024 px wide the app forces Focus mode. A lesson that needs the full canvas switches to the classic layout and says so.
- **Identity:** not signed in to Cerebra, in the local `demo` org, so *Sandbox as* personas show in My Tasks.
- **Clean screen:** a separate macOS user for recording, with no personal names in paths, window titles or the menu bar. No tokens, keys or account emails on screen.
- **Projects** in `~/psense_projects`; every lab starts from its starter project and the lab reset script.

---

## Appendix D · Product findings in 1.2.84 that affect lessons

Found while checking this plan against the 1.2.84 app and its source. They go to the product team. Until each is fixed, the lesson named works around it and says so on screen.

| # | Finding | Lessons affected |
|---|---|---|
| 1 | Debugger: *Step Out* has no handler and fails; F10 and F11 are not bound (buttons only); F5 while paused starts a new Run | PS-105-L02 |
| 2 | Simulate ▸ *Fire* posts to `/<flow name>`, so it misses when the listener's route differs from the flow name | PS-102-L04, PS-421-L02 |
| 3 | *Suggest input* fails when the AI flow builder is not running | PS-102-L04 |
| 4 | The native macOS menu is mostly unwired (New Project, Open Project, Save, Run / Debug / Stop, Preferences, Export Diagnostics), and its shortcut list shows the dead shortcuts | PS-101-L01, PS-431-L03 |
| 5 | ⌘, does not open Settings, although the AI setup guide says to use it | PS-106-L01 |
| 6 | The default AI preset expects models that the first-run *Set up AI* step does not pull, so every task falls back and shows a notice | PS-100-L02, PS-106, PS-302-L01 |
| 7 | The setup wizard's tip points to "Settings → Preferences", which does not exist | PS-100-L02 |
| 8 | The project-name hint says 20 characters; the real limit is 50 (40 for templates and imports) | PS-101-L02 |
| 9 | There is no general dead-letter screen for flows; the ETL DLQ can be replayed but not cleared | PS-202-L04, PS-205-L04 |
| 10 | Approve / Reject appear only when the ticket type or title reads like a decision (approval, sign-off, consent, authorisation) | PS-204-L02, PS-411-L02 |
| 11 | No checkpoint restore for flow projects (history is read-only) | PS-306-L04 |
| 12 | The guides inside the app say "checked against 1.2.52" and mark as *next release* features that 1.2.84 already has | PS-302, PS-421-L03 |
| 13 | Import shows no Beta label, while older docs call it Beta | PS-305 |
| 14 | The HL7 template's known-issue note refers to runtime 1.2.36 | — (template not used) |
| 15 | The `psense` command-line tool used in the Developer guide is not on the PATH; `huggingface-cli` in the reranker note exists only inside the bundled Python | PS-105, PS-106-L01 |
| 16 | No screen saves named test inputs, although *Suggest input* reads them | PS-421-L02 |
