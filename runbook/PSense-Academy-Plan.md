---
title: "PSense Academy: learning path and video plan"
subtitle: "Every course and lesson, from a first-time user to an expert"
version: "Draft 0.2"
date: "14 November 2026"
---

# PSense Academy: learning path and video plan

**Draft 0.2, 14 November 2026.** Prepared by Nikhil for Samad and Praneetha.
The team split is in the companion file `PSense-Academy-Team-Plan.md`.

**Decided on 14 November:** we record every lesson on **PSense SCD 1.2.84**; the three of us review, approve and narrate; videos are published on **YouTube**; the academy lives in the private repo **PSense-ai/psense-academy**.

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

---

## 2. How the academy is organised

### 2.1 Structure

```
Level (0 Quickstart · 1 Foundation · 2 Practitioner · 3 Expert · role tracks)
  └─ Course            PS-101, PS-102 …            one topic, 2–6 lessons, ends in a challenge
       └─ Lesson       PS-101-L01 …                one video, one outcome, 3 objectives at most
            └─ Quick Byte   QB-001 …               20–45 s vertical clip cut from an approved lesson
```

| Item | What it is | Length |
|---|---|---|
| **Concept lesson** | one mental model, one diagram that builds up as the narration names each piece, then the same idea shown once in the real app | 6 min or less |
| **Lab lesson** | a walkthrough the learner repeats on their own machine: each step, then what they should see; one real mistake and its fix | 8 min or less |
| **Challenge** (written, not a video) | a problem statement with acceptance criteria and a starter project in `labs/`. No step-by-step help. The solution project sits beside it | 15–40 min of learner work |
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
| **Developer / integration builder** (main audience) | PS-100 → all of Foundation → all of Practitioner → all of Expert | ~11 h of video + challenges |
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
| Mailbox (Mailpit) | customer emails, confirmations, proof-of-delivery PDFs | PS-104 |
| Warehouse drop folder | daily CSV manifests | PS-104, PS-205 |
| **Skyway Express** carrier (REST, JSON) | modern carrier API: rates, tracking | PS-104, PS-203 |
| **Coastline Freight** carrier (SOAP, XML) | legacy carrier service | PS-203, PS-207 |
| ERP stand-in (OData) | the finance system: sales orders, invoices | PS-207, PS-208 |
| Local AI (Ollama: `qwen2.5`, `bge-m3`) | the AI builder and AI nodes | PS-106 |

**Rules for all lab data:** synthetic only. No customer names, no real credentials, no machine user names or home-folder paths on screen. The real demo work we did (SAP finance, Beyond Boomi, OCR claims, filings) gives us scenarios and lessons learned, but none of its customer or prospect names may appear.

**Starter projects** live in `labs/<CODE>-L<NN>/`, one per lab, with a reset script so a learner (and we) can start again cleanly.

---

## 5. The route

Legend for the **Check** column:

- **✓** seen working in our field tests (builds up to 1.2.62). Still performed again on 1.2.84 before scripting, as the skill requires.
- **⚠** never field-tested. Perform it on 1.2.84 first. If it fails, it is a product finding, not a lesson.
- **Beta** / **Preview**: shown with that label on screen and in narration.
- **Pack**: needs an enterprise pack or a gated feature; the lesson says so at the start.
- **[next]**: in the next release only (branch `cortex-tuning`). Not scripted until a build carries it.

Sources are abbreviated: **DG** Developer guide, **QG** QA guide, **OG** DevOps guide (the three ship inside the app: `PSense SCD.app/Contents/Resources/backend/dist/help/guides/`), **NS** node docs (`…/runtime/shared/node-sot/docs/`), **WE** workflow-engine user guide (`psense-runtime/docs/workflow-engine/user-guide/`), **FA** flow-author docs (`psense-scd/docs/for-flow-authors/`), **HO** our field-test reports (`psense-scd/docs/handover/`).

---

### LEVEL 0 · QUICKSTART

#### PS-100 · Your first flow in 15 minutes
**Goal:** a new user goes from download to a working flow. **Audience:** everyone. **Prerequisites:** none.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-100-L01 | What PSense does: one morning at Meridian Logistics | concept | 4 | name what PSense does for Meridian (connect systems, bring people in, ask in plain language); recognise the product names | product names (TRUTH.md §2.1, not on this Mac yet); sales playbook five verbs | names to confirm |
| PS-100-L02 | Install PSense SCD and get it ready | lab | 7 | install the DMG and open it; activate a licence; finish the setup wizard and the local-AI setup | OG §6.2; `help/ai-setup.html`; HO first-run notes | ✓ |
| PS-100-L03 | Your first flow: answer a shipment-status request | lab | 8 | create an Integration project; build listener → transformer → response; launch it and call it | DG §2–4; `psense-runtime/runtime/projects/hello_world_http` | ✓ |

**Challenge:** add an estimated delivery date to the reply.

**Quick Byte ideas:** "A working API in 8 minutes" (teaser, L03).

---

### LEVEL 1 · FOUNDATION (Phase 1)

#### PS-101 · Find your way around PSense SCD
**Goal:** the learner knows where everything is and what runs on their machine. **Prerequisites:** PS-100.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-101-L01 | A tour of the workbench | lab | 6 | open each main surface (Explorer, canvas, palette, AI panel, Workflow, Cortex Studio); use the bottom-panel tabs; use the in-app menu, not the macOS one | DG §1–4; UI map (menu bar, bottom panel) | ✓ |
| PS-101-L02 | Projects: types, files and history | lab | 6 | pick the right project type; find a project's files on disk; read its history (every save is a git checkpoint) | DG §2 | ✓ |
| PS-101-L03 | What runs on your machine | concept | 5 | name the services (backend, Config API, AI builder, PCF, flow runtime, Workflow API) and their ports; check them in the Servers tab; start the Workflow API | DG §1; OG §7 | ✓ |
| PS-101-L04 | Find the right node and read its documentation | lab | 5 | search the palette by category; open a node's documentation; use its Troubleshooting and Error codes sections | NS (552 nodes, 13 categories); DG §5.1 | ✓ |

**Challenge:** find the node you would use for five Meridian needs (read a CSV, call a SOAP service, send a Teams message, wait for a person, read a PDF) and note one error code for each.

#### PS-102 · Build, run and test a flow
**Goal:** the daily loop: build, validate, run, test. **Prerequisites:** PS-101.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-102-L01 | How a flow works: one path from start to end | concept | 5 | describe start marker → listener → steps → end marker; explain why branches live inside containers; avoid conditions on plain connections | NS flow topology; FA pitfalls §1 | ✓ |
| PS-102-L02 | Configure nodes with the wizard or JSON | lab | 7 | configure a node with the wizard; switch to the JSON view; read why a save is refused and fix it | DG §3.1 | ✓ |
| PS-102-L03 | Run flows and save run configurations | lab | 7 | run with F5 and Launch (all flows); run one flow only; save a run configuration with environment variables | DG §4 | ✓ |
| PS-102-L04 | Test a flow with Simulate | lab | 6 | open Debug ▸ Simulate; use Suggest input; Fire and read the events | DG §5.2 | ⚠ |

**Challenge:** the Meridian booking API: accept a booking, return a booking id, return a clear error when a field is missing.

**Quick Byte ideas:** "Launch (all flows): start a whole project in one click" (tip, L03); "Let PSense suggest a test message" (tip, L04).

#### PS-103 · Shape your data
**Goal:** understand a message and change its shape. **Prerequisites:** PS-102.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-103-L01 | Inside a message: payload, header and IDs | concept | 5 | tell payload from header; find the message id and run id; know what a database step does to the payload | NS `transformer_node`; engine concepts (proto_data / proto_header) | ✓ |
| PS-103-L02 | Map fields with a mapping | lab | 8 | rename and compute fields in the Mapping Editor; add a timestamp or id; keep postcodes as text, not numbers | NS `transformer_node` ("When to use what"); FA transformer rules | ✓ |
| PS-103-L03 | When a mapping is not enough: a short script | lab | 8 | write a transformer script that follows the rules (imports inside `transform()`, no database or HTTP calls, short); test it | FA `transformer-rules.md` R1–R6 | ✓ |
| PS-103-L04 | Settings, environment variables and .env | lab | 6 | use `${VAR:-default}`; keep values in the project's `.env`; override one in a run configuration | DG §4.2; NS env resolver notes | ✓ |

**Challenge:** Kestrel Foods sends bookings as JSON, Brightpath Retail as CSV rows. Turn both into one Meridian booking shape.

**Quick Byte ideas:** "Why your postcode became a number" (tip, L02).

#### PS-104 · Connect to systems
**Goal:** read from and write to the systems Meridian already has. **Prerequisites:** PS-103.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-104-L01 | Connections and secrets | lab | 6 | add a named connection in Settings ▸ Connections; refer to it from a node; use Test Connection | DG §3.1, §9.4; ADR-022 | ✓ |
| PS-104-L02 | Save and read data in a database | lab | 8 | write a booking to MongoDB; read it back; keep values you still need before a database step replaces the payload | NS MongoDB nodes; FA pitfalls §11.4 | ✓ |
| PS-104-L03 | Call another API | lab | 7 | call the Skyway Express rate API with HTTP Outbound; send authentication; handle an error reply | NS `http_outbound` | ✓ |
| PS-104-L04 | Send and receive email | lab | 7 | send a confirmation with SMTP Outbound to the local mailbox; start a flow from an incoming email | NS SMTP Outbound, Email Listener; HO mail ports | ✓ |
| PS-104-L05 | Pick up files from a folder | lab | 7 | start a flow when a CSV manifest lands; read its rows; move the file when done | NS file listener / parsers | ⚠ |

**Challenge:** Meridian order intake, first version: booking arrives → validated → saved → confirmation email.

#### PS-105 · Debug and fix a flow
**Goal:** find why something failed and fix it safely. **Prerequisites:** PS-104.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-105-L01 | How PSense reports an error | concept | 5 | read an error code, the failed node and the fix hint; tell a save problem (Problems tab) from a run problem; open "How to fix" | DG §5.1; `error_taxonomy.yaml` | ✓ |
| PS-105-L02 | Find the failed step in the Debug tab | lab | 7 | follow a message through Events and Timeline; find the failed node; set a breakpoint and step | DG §5.1, §5.3 | ⚠ breakpoints |
| PS-105-L03 | Replay a message safely | lab | 8 | replay a failed message in quarantine (nothing leaves the system); replay it live after the fix; know why outbound steps must be safe to repeat | DG §5.4; HO Beyond Boomi | ✓ |
| PS-105-L04 | Read the logs | lab | 5 | find the runtime output, the service logs in the Servers tab, and the log folder (Help ▸ Open Logs Directory) | DG §5.6; OG §7.3 | ✓ |

**Challenge:** a Meridian flow with three planted faults (wrong port, bad mapping, missing connection). Find and fix all three.

**Quick Byte ideas:** "Replay vs Replay live" (term, L03); "Stop reading logs: the error tells you the fix" (before/after, L01–L02).

#### PS-106 · Build with the AI panel
**Goal:** describe a flow in plain words, let PSense draft it, and check the result. **Prerequisites:** PS-102.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-106-L01 | How the AI builder works, and where it runs | concept | 5 | explain plan → cards → save; say where the model runs (local Ollama by default); know that Chat mode does not read your flows | DG §3.2; `help/ai-setup.html`; Settings ▸ AI Models | ✓ |
| PS-106-L02 | Describe a flow and let PSense build it | lab | 8 | describe a Meridian need in Build mode; review and accept the plan; answer the cards and use Save to project & Run | DG §3.2; HO AI-panel prompts and gold flows | ✓ |
| PS-106-L03 | Review and correct what the AI built | lab | 7 | validate the generated flow; spot a wrong branch or an empty step; fix it on the canvas | HO AI-panel field tests; DG §3.1 | ✓ |

**Challenge:** use the AI panel to build the PS-104 order intake from a written requirement, then compare it with your hand-built one.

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
| PS-201-L01 | Branch with Gate and OR Gate | lab | 7 | route bookings by weight or region with a Gate; write a condition (numbers in backticks); handle "no path matched" | NS `GATE.md`, `OR_GATE.md` | ✓ (check I-62) |
| PS-201-L02 | Handle each record with For Each | lab | 7 | split a manifest into records; process each one; keep one failed record from stopping the rest | NS `FOR_EACH.md` | ✓ |
| PS-201-L03 | Repeat until done with While | lab | 6 | poll a carrier until a shipment is picked up; stop safely | NS While container | ⚠ |
| PS-201-L04 | Run a flow on a schedule | lab | 6 | trigger a flow every hour and every night with the Scheduler; put the schedule settings in the right place | NS `scheduler_node`; FA pitfalls §2 | ⚠ (I-64 cron) |
| PS-201-L05 | Decide with rules: the Decision node | lab | 8 | write a rule table (DMN) for carrier choice; route on its result | NS `decision_node` | ⚠ Pack (`workflow_advanced`) |

**Challenge:** an hourly sweep that finds late shipments and routes them by customer priority.

#### PS-202 · Make flows resilient
**Goal:** a flow that fails safely, retries sensibly and never does the same thing twice. **Prerequisites:** PS-201.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-202-L01 | Plan for failure | concept | 5 | list what fails in an integration (down, slow, bad data, duplicates); match each to a PSense tool | NS `CONTAINER_NODE.md` outcome block; HO Beyond Boomi | ✓ |
| PS-202-L02 | Catch errors with Try/Catch | lab | 7 | wrap risky steps in Try/Catch; read the failed node and error in the catch path; send an alert | NS `TryCatch.md` | ✓ (check I-96) |
| PS-202-L03 | Retry, back off and stop calling a broken system | lab | 7 | add retry with backoff; add a circuit breaker; set the path timeout these need | NS `CONTAINER_NODE.md` | ✓ |
| PS-202-L04 | Park failures in a dead-letter queue | lab | 7 | send what still fails to the DLQ; find it; replay it once fixed | NS DLQ; DG §5.4 | ✓ |
| PS-202-L05 | Make writes safe to repeat | lab | 7 | use a business key so a replay or retry does not book twice; see "Already posted ✓" | durable replay and idempotency doc (psense-runtime) | ✓ |

**Challenge:** "The booking that fails at 2 a.m.": the carrier API goes down overnight. Retry, park, alert a person in the morning, replay without duplicates.

**Quick Byte ideas:** "Dead-letter queue in 30 seconds" (term, L04); "Idempotency: why a replay must not book twice" (term, L05).

#### PS-203 · Integration patterns in PSense
**Goal:** use proven enterprise integration patterns instead of inventing them. **Prerequisites:** PS-202.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-203-L01 | Why patterns: the PSense pattern library | concept | 5 | find a pattern in the node documentation (83 pattern pages); match a Meridian problem to a pattern | NS `patterns/eip-catalog.md` | ✓ |
| PS-203-L02 | Split, gather and compare: carrier rate shopping | lab | 8 | ask two carriers for a rate in one flow; gather the answers; pick the cheapest | NS `scatter-gather.md`, `aggregator.md`, correlation aggregator | ⚠ (avoid placeholder containers) |
| PS-203-L03 | One shipment shape: enrich and normalise | lab | 7 | turn SOAP and JSON carrier replies into one canonical shipment; add customer details from the database | NS `normalizer.md`, `content-enricher.md`, `canonical-data-model.md` | ✓ |
| PS-203-L04 | Wait for a reply: request-reply and correlation | lab | 7 | send a pickup request and wait for the carrier's confirmation with a Correlation Receive node | NS `request-reply.md`, `correlation-identifier.md`; WE §2.4 | ⚠ |
| PS-203-L05 | Event-driven flows: queues and flow-to-flow events | lab | 7 | publish a "booking created" event; start a second flow from it | NS Event Bus Listener/Outbound, Kafka / RabbitMQ nodes | ⚠ |

**Challenge:** rate shopping across Skyway Express (REST) and Coastline Freight (SOAP), choose the carrier, record why.

#### PS-204 · People in the process: Intelligent Workflows
**Goal:** add human decisions, roles and deadlines to a running flow. **Prerequisites:** PS-202.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-204-L01 | Flows and workflows: tickets, tasks and deadlines | concept | 6 | explain how a flow waits for a person; describe a ticket's life (pending, claimed, approved, rejected, escalated) | WE §1–2; DG §6 | ✓ |
| PS-204-L02 | Add a human approval to a flow | lab | 8 | start the Workflow API **before** launching; add a Task node with a ticket type and label; see the flow wait | WE §2; DG §6, §7.2 | ✓ (I-118) |
| PS-204-L03 | Work the queue in My Tasks | lab | 7 | switch persona; claim a task; Approve or Reject (never Resolve an approval) | DG §6 | ✓ |
| PS-204-L04 | Who may approve: roles and maker-checker | lab | 7 | give a ticket type role rules; see a requester refused; see the manager succeed | WE §1.5; transition YAML | ✓ |
| PS-204-L05 | Deadlines: SLAs and escalation | lab | 7 | set an SLA on a ticket type; watch it escalate; send the escalation message yourself (the SLA engine sends none) | WE §4–5 | ✓ Pack (`workflow_advanced`) |
| PS-204-L06 | Send work to the right person | lab | 6 | assign tickets round-robin or to the least-loaded person | FA `ASSIGNMENT_LAYERING.md` | ⚠ |

**Challenge:** shipments above a value limit wait for Marcus's approval; if Marcus does not act in time, it escalates.

**Quick Byte ideas:** "Maker-checker in one picture" (term, L04); "Never press Resolve on an approval" (tip, L03).

#### PS-205 · Data pipelines and ETL
**Goal:** move and clean data in bulk. **Prerequisites:** PS-201.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-205-L01 | ETL projects: thinking in batches | concept | 5 | tell a message flow from a batch job; choose an ETL project | ETL nodes (`psense-runtime/runtime/integ/psense/etl/`) | ✓ |
| PS-205-L02 | Load a CSV manifest into a database in chunks | lab | 8 | read a large CSV in chunks; bulk-load it into PostgreSQL; check the counts | NS chunk listener, bulk loader | ⚠ |
| PS-205-L03 | Validate and quarantine bad rows | lab | 7 | validate rows (warn, quarantine or fail); write rejected rows to a report | NS `validator.md` | ⚠ |
| PS-205-L04 | Operate ETL runs: trigger, backfill and DLQ | lab | 7 | run a job now; backfill a missed night; clear its DLQ in ETL Ops | ETL Ops panel | ⚠ |

**Challenge:** the nightly warehouse manifest load with a rejected-rows report emailed to Aisha.

#### PS-206 · Documents, email and AI inside flows
**Goal:** turn documents and emails into structured work with local AI. **Prerequisites:** PS-104, PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-206-L01 | Read a scanned document with OCR | lab | 8 | read a proof-of-delivery PDF; extract the fields; check the result | NS `doc_listener`, `ocr_node`; HO OCR use case | ✓ (I-102, I-103) |
| PS-206-L02 | Turn incoming emails into work | lab | 7 | listen to the mailbox; classify each email; route it | NS Email Listener; HO OCR use case | ✓ |
| PS-206-L03 | Use a local language model in a flow | lab | 8 | classify, extract or translate with the LLM node on a local model; keep its output checkable | NS `llm_node` | ✓ |
| PS-206-L04 | Produce a report or document from data | lab | 6 | fill a template; send the report by email | NS `report_generator`, `template_renderer` | ⚠ |

**Challenge:** damage claims with photos and delivery notes: clean, small claims are approved automatically; low-confidence or large claims go to Aisha.

#### PS-207 · Connect the enterprise
**Goal:** know the connector families and use the harder ones. **Prerequisites:** PS-203.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-207-L01 | The connector map: families and packs | concept | 5 | find a connector by family (database, API, messaging, files, cloud, EDI, ERP…); tell a core node from a pack | NS categories; enterprise pack list | ✓ |
| PS-207-L02 | Talk to SOAP and OData services | lab | 8 | call the Coastline Freight SOAP service; read sales orders from the ERP stand-in over OData | NS SOAP / OData nodes; HO SAP finance (OData, SOAP) | ✓ |
| PS-207-L03 | Cloud storage and cloud queues | lab | 7 | write a file to object storage; read a message from a cloud queue | NS cloud and messaging nodes | ⚠ (needs local stand-ins) |
| PS-207-L04 | Turn an OpenAPI spec into flows | lab | 7 | import an API spec in the OpenAPI Designer; use Convert to Flows; run the result | OpenAPI Designer | ⚠ |
| PS-207-L05 | Look at data safely with the Query Workbench | lab | 6 | connect; browse tables; run a read-only probe | `query-workbench-guide.md` | ⚠ |

**Challenge:** keep the ERP stand-in in step with Meridian bookings: create a sales order once per booking, never twice.

#### PS-208 · Practitioner capstone: order to invoice
**Prerequisites:** PS-201 to PS-207.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-208-L01 | The brief: Meridian order to invoice | concept | 4 | read the problem and acceptance criteria; plan flows and tickets | this plan | — |
| PS-208-L02 | One way to build it | lab | 8 | compare: booking → carrier choice → approval above a limit → ERP order → delivery proof by OCR → invoice → failures parked and replayed | all Practitioner sources | — |

**Practitioner total: 36 lessons (about 4 hours of video).**

**Pace check for this level:** the Practitioner level is the biggest. If the pilot shows we are slower than planned, PS-207-L03 to L05 and PS-201-L03 are the first candidates to move to a later release.

---

### LEVEL 3 · EXPERT (Phase 3)

#### PS-301 · Conversational processes: Ask the Org
**Goal:** people ask about the process and act on it in plain language. **Prerequisites:** PS-204.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-301-L01 | How Ask the Org works | concept | 6 | explain ticket types → ticket definitions → questions people can ask; and how a process's own APIs are added | DG §7.1 | ✓ |
| PS-301-L02 | Make your process conversational | lab | 8 | name ticket types and labels well; write a real flow description; launch and confirm registration in the Terminal | DG §7.2–7.3 | ✓ |
| PS-301-L03 | Ask, act and confirm | lab | 7 | ask "show my pending shipment releases" in Cortex Studio ▸ Explore ▸ Ask; approve one through the confirmation card | DG §7.4 | ✓ |
| PS-301-L04 | Answers from documents: the knowledge lane | lab | 7 | add Meridian's policy documents; ask a policy question; read the source | DG §7.4 (Knowledge mode); Cortex Studio Build ▸ Ingest | ⚠ |
| PS-301-L05 | When Ask the Org gets it wrong | lab | 6 | fix a question routed to the wrong lane; fix a registration refused for the wrong organisation | DG §7.4–7.6, §8 | ✓ |

**Challenge:** Meridian's operations desk works its exception queue only through chat: list, inspect, approve, escalate.

**Quick Byte ideas:** "Approve from a chat message" (teaser, L03).

#### PS-302 · AI models, data and guard rails
**Goal:** choose models and keep sensitive data where it belongs. **Prerequisites:** PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-302-L01 | Choose and test models | lab | 6 | read each task's model route in Settings ▸ AI Models; test it on this machine; fix "model not installed" | DG §8, §9.4 | ✓ |
| PS-302-L02 | Keep sensitive data on local models | concept | 5 | explain data classification and the provider policy | DG §8 [next] | [next] |
| PS-302-L03 | Rehearse the deployed rules on your machine | lab | 6 | turn Developer mode off; read Explain my setup; see what QA will refuse | DG §8.1–8.2 [next] | [next] |

#### PS-303 · Agent patterns
**Goal:** build AI agents that stay governed: rules first, people in charge. **Prerequisites:** PS-206, PS-301.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-303-L01 | Agents in PSense: rules first, people in charge | concept | 6 | describe the agent patterns (rules before model, human checkpoint, risk scoring and escalation) | NS `patterns/agent-*.md` | ✓ |
| PS-303-L02 | Grounded answers with RAG | lab | 8 | index Meridian documents; answer from them with the LLM node; show the sources | NS `rag_index_node`, `agent-grounded-rag.md` | ⚠ |
| PS-303-L03 | Route, check and retry: orchestrator and evaluator patterns | lab | 8 | let one step route work to specialists; let another check the answer before it goes out | NS `agent-orchestrator-workers.md`, `agent-evaluator-optimizer.md` | ⚠ |
| PS-303-L04 | Offer flows as tools: MCP and agent-to-agent | concept | 6 | explain how a flow becomes a tool other agents can call | NS `agent-mcp-tool-surface.md`, `a2a-*.md` | ⚠ (check in build) |

**Challenge:** a customer-email triage agent: classify, draft a reply, check it, and hand anything risky to a person.

#### PS-304 · Build an app on your flows
**Goal:** give business users screens on top of flows. **Prerequisites:** PS-204, PS-106.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-304-L01 | App projects and App Studio | concept | 5 | explain how an App project puts screens on flows | HO AI-panel and App Studio field tests | ⚠ |
| PS-304-L02 | From a plan to working screens | lab | 8 | plan screens, build, materialise and wire them to flows | HO App Studio notes | ⚠ |

#### PS-305 · Bring work from other platforms (Beta)
**Goal:** reuse integrations built elsewhere. **Prerequisites:** PS-203.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-305-L01 | Import a Mule, BPMN, Boomi or n8n project | lab | 7 | import an export; read the fidelity report; open the result on the canvas | `import-and-run-beta.md`; HO Beyond Boomi | ✓ Beta |
| PS-305-L02 | Finish the job after an import | lab | 7 | fix what was not mapped; run it; compare with the source | importer warnings; FA pitfalls | ✓ Beta |


**Quick Byte ideas:** "From a Mule project to a running flow" (before/after, L01).

#### PS-306 · Design for production
**Goal:** design choices that hold up under real load and real failures. **Prerequisites:** PS-202, PS-203.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-306-L01 | Effectively once: durability, idempotency and replay by design | concept | 6 | design a flow so no message is lost or done twice; know why we say "effectively once", never "exactly once" | durable replay doc; ADR-112 | ✓ |
| PS-306-L02 | Long business transactions: saga and compensation | concept | 6 | undo completed steps in reverse when a later one fails | WE §19.16 | Preview |
| PS-306-L03 | Routing slip and process manager | lab | 7 | let each message carry its own route; coordinate several flows | NS `routing-slip.md`, `process-manager.md` | ⚠ |
| PS-306-L04 | Version control: history, commits and sharing | lab | 6 | read project history; commit and push from the Source Control rail; restore a checkpoint | Source Control rail; DG §3.1 | ⚠ |
| PS-306-L05 | From desktop to servers | concept | 6 | explain how a project moves from the desktop to a runtime managed by Cerebra | Cerebra / AMC docs; OG | ⚠ (deploy never run) |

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
| PS-411-L02 | Handle your tasks in My Tasks | lab | 6 | find what needs you first; approve or reject with a comment | DG §6 | ✓ |
| PS-411-L03 | Ask the Org in plain language | lab | 6 | phrase questions that work ("show my pending …"); confirm or cancel an action | DG §7.4 phrasing table | ✓ |
| PS-411-L04 | Write a requirement the AI builder can use | concept | 6 | write a short, clear requirement; leave out what confuses the builder (for example a personas line) | HO AI-panel field tests (I-97) | ✓ |

#### PS-421 · QA: test flows and certify builds
**Audience:** qa. **Prerequisites:** Foundation.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-421-L01 | The one rule: test the installed app | concept | 5 | explain why a build is certified in the installed app, not a dev server | QG §1 | ✓ |
| PS-421-L02 | Turn real messages into regression tests | lab | 7 | save inputs; fire them with Simulate; replay captured messages in quarantine | DG §5.2, §5.4 | ⚠ |
| PS-421-L03 | Check the conversational features | lab | 7 | confirm ticket types registered; test routing questions; check the cold-start answer time | QG §6 | ✓ |
| PS-421-L04 | Certify a build with the release checklist | lab | 8 | check the installer and checksums; run the checklist; record the result | QG §3, §9 | ✓ |

#### PS-431 · DevOps: install, run and support PSense SCD
**Audience:** devops. **Prerequisites:** PS-100-L02.

| Lesson | Title | Kind | Min | The learner can… | Start from | Check |
|---|---|---|---|---|---|---|
| PS-431-L01 | Installers, profiles and licences | concept | 6 | choose complete or lite; install a licence; read the licence errors and the 48-hour grace | OG §1, §6 | ✓ |
| PS-431-L02 | Services, ports and start order | concept | 5 | describe the start order and what fails if each service is down | OG §7.1–7.2 | ✓ |
| PS-431-L03 | Health, logs and the Servers cockpit | lab | 7 | check each service; set the Workflow API database; collect logs for support | OG §7.3, §9.3 | ✓ |
| PS-431-L04 | Backing services: database, mail and local models | lab | 7 | start MongoDB, the mail catcher and Ollama; pull the models | OG §7.1; `psense-runtime/runtime/bin/dev-infra/` | ⚠ |
| PS-431-L05 | Upgrade and roll back safely | lab | 7 | upgrade over a previous build; confirm projects and licence survive; roll back | OG §8 | ⚠ |

Building installers from `versions.yaml` and issuing licences are internal skills. They stay in the DevOps guide, not in the public academy.

**Role tracks total: 13 lessons.**

---

## 6. Totals

| Level | Courses | Lessons | Video (approx.) | Phase |
|---|---|---|---|---|
| Quickstart | 1 | 3 | 19 min | 1 |
| Foundation | 7 | 26 | 2 h 45 min | 1 |
| Practitioner | 8 | 36 | 4 h | 2 |
| Expert | 7 | 23 | 2 h 30 min | 3 |
| Role tracks | 3 | 13 | 1 h 20 min | 3 |
| **All** | **26** | **101** | **about 11 hours** | |

Challenges: 16 written challenges and 3 capstones, each with a starter and a solution project.
Quick Bytes: 2–3 per approved lesson, so up to about 250 over time. The ideas listed under each course come first.

---

## 7. Production phases and order

| Phase | What | Lessons | Gate to start the next phase |
|---|---|---|---|
| **0 · Set-up** | academy repo, `brand/brand.md`, `brand/glossary.md`, video tools installed for all three of us, Meridian lab environment, product check on the current build, one pilot lesson through the whole pipeline | 1 pilot | pilot lesson reaches `review`; lab environment resets cleanly |
| **1 · Foundation** | PS-100 to PS-107 | 29 | all Foundation lessons `approved` (teasers may follow) |
| **2 · Practitioner** | PS-201 to PS-208 | 36 | all `approved` |
| **3 · Expert and role tracks** | PS-301 to PS-307, PS-411, PS-421, PS-431 | 36 | all `approved` |
| **4 · Assessments** (later) | quizzes, auto-checked challenges, level badges | — | decided after Phase 2 |

**Order inside a phase:** runbook order, so each lesson can refer back to the ones before it. A lesson starts only when its prerequisites are at least `scripted` (the skill's rule).

**Estimate, not a promise:** the skill's team target is 2 lessons reaching `review` per working day. At that pace, Phase 1 takes about 3 weeks, Phase 2 about 4 weeks and Phase 3 about 4 weeks, after 1–2 weeks of set-up. Human narration and approvals add time on top. The pilot lesson will tell us our real pace, and we adjust then. Quality comes before the number.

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
- **Title card** says "Applies to PSense SCD 1.2.84". Every video has chapter markers, captions and a transcript.
- **Voice:** a TTS draft for internal review only. Before `approved`, the lesson owner records the voice-over (the three of us narrate our own lessons).
- **Status ladder:** `todo › claimed › scripted › rendered › review › approved › published`. Only a person sets `approved` and `published`: the peer reviewer approves (never the author), and the owner publishes.
- **Quick Bytes:** 1080×1920, captions burned in, works muted, one idea, one next step, numbers only from TRUTH.md §4.7. A teaser cannot reach `review` before its lesson is `approved`.

---

## 9. Publishing on YouTube

| Item | Rule |
|---|---|
| **Playlists** | one per level (*PSense Academy · Quickstart*, *· Foundation*, *· Practitioner*, *· Expert*) and one per role track (*· Business users*, *· QA*, *· DevOps*). Each lesson sits in its level or track playlist in route order. |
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
| 1 | **psense-web (TRUTH.md)** is not visible to our GitHub account on this Mac. | Product names (§2.1) and any number in a Short (§4.7) must come from it. |
| 2 | **Video tools** named in the skills (HyperFrames skills, `/embedded-captions`, `/motion-graphics`, the digitalsamba video toolkit, `/brag`, `/graphify`) are not installed yet. | The skill stops if a required tool is missing. |
| 3 | **Brand palette:** the skill says PSense purple `#4A2C97`; the brand guidelines make violet `#7B49FB` the primary accent and `#4A2C97` the deep structural purple. **Font:** Graphik (licence for video use?). | `brand/brand.md` must settle it once. |
| 4 | **How a YouTube viewer gets PSense SCD and a licence.** Every desktop build is licence-gated. | PS-100-L02 shows activation; a public viewer needs a download and a licence. |
| 5 | **Where viewers get the starter projects.** The academy repo is private. | Every lab names a starter project. |
| 6 | **Paid and gated features in public videos:** enterprise packs (SAP, ML), `workflow_advanced` (SLA, DMN), Beta import, Preview saga. | Viewers on a trial or community build must be told what they need. |
| 7 | **Name conflicts to settle in the glossary:** the app is called "PSense SCD", "SCD", "PSense Studio" and "Synapse Capsule Designer" in different places; "Cortex Companion" (product) vs "AI panel" and "Cortex Studio" (on screen); "AMC" also means Annual Maintenance Contract in our CRM work. | One word per thing, everywhere. |
| 8 | **Known issues to re-check on 1.2.84** before the lessons that touch them: I-62 (a gate runs every true lane), I-96 (save drops container links), I-118 (start the Workflow API before launching), I-64 (cron schedule never fired on 1.2.17), I-102/I-103 (OCR confidence, English only), I-97 (requirement personas line becomes a flow), I-106 (empty generated ticket). | A lesson must not hit a known defect on camera. |
| 9 | **Surfaces never field-tested** (marked ⚠ above): Simulate, breakpoints, Query Workbench, OpenAPI Designer, ETL Ops, Source Control, App Studio, AMC deploy, scheduler cron, cloud stand-ins. | Each must be performed on 1.2.84 before its lesson is scripted (product check, Phase 0). |

---

## 13. Where this plan comes from

| Source | Used for |
|---|---|
| Role guides inside the installed app 1.2.84: `PSense SCD.app/Contents/Resources/backend/dist/help/guides/` (Developer, QA, DevOps; checked against 1.2.52) | the daily loop, debugging, My Tasks, Ask the Org, QA and DevOps tracks |
| Node catalogue inside the app: `…/runtime/shared/node-sot/docs/` (552 nodes in 13 categories, 83 pattern pages) | node choices, patterns, agent patterns |
| `psense-runtime/docs/workflow-engine/user-guide/` | workflows, tickets, SLAs, maker-checker, saga |
| `psense-scd/docs/for-flow-authors/` | transformer rules, pitfalls, assignment |
| `psense-scd/docs/handover/` (field tests 1.2.13–1.2.62) | what really works on screen, real mistakes, demo scenarios |
| `psense-scd/docs/brand/brand-guidelines.md`, `docs/for-sales/` | palette, fonts, tone, positioning |
| `psense-platform/README.md`, `docs/adrs/ADR-0001…` | editions, licences, packs |
| Public academy pages (Pega, UiPath, MuleSoft/Trailhead, Boomi, Automation Anywhere, Workato, Camunda, Appian, Microsoft Learn, n8n, Zapier) | structure and lessons learned (section 10) |
| `psense-academy-video` and `psense-quick-bytes` skills | lesson format, rules and status ladder |
