# Where PSense is better than Boomi: the advantages, with proof (1 Dec 2026)

> Internal research for the PSense vs Boomi videos. It replaces the episode order in `PSENSE_VS_BOOMI_PLAN.md` §3. The plan's setup, rules and Boomi fact table still apply.
>
> **Sources:**
> - PSense: what ran in our rehearsal on SCD 1.2.90 (`PSENSE_VS_BOOMI_REHEARSAL.md`), the product and runtime docs, the 1.2.90 node probe, and psense.ai (`/compare`, `/platform`).
> - Boomi: Boomi's own public docs, read 1 Dec 2026 (links in Appendix B and in the plan's Appendix A).
>
> **How to read the Boomi column:** "not found in Boomi docs" means we searched Boomi's sites and found nothing. On camera we say "Boomi's documentation doesn't describe…", **never "Boomi can't…"**.

**Proof key:**
- ✅ shown working in our rehearsal on 1.2.90
- 🟡 in the product and loads on 1.2.90, but the demo is not built or not re-checked yet
- ⚠️ claim only, keep it off camera for now

---

## 1. The big picture (the line for the trailer)

**Boomi is built to move data between systems. PSense does the whole job in one flow, on your own servers:**
1. connect the systems;
2. read the documents;
3. decide;
4. hand the hard cases to a person, with a deadline;
5. replay the fix.

With Boomi, the person, the deadline, the documents and the AI live in other products or other clouds:
- **Boomi Flow** for people (licensed separately);
- **Event Streams** for queues;
- **Agentstudio agents on Claude via Amazon Bedrock** for documents;
- **Boomi's SaaS platform** for design and monitoring.

Each of these is in Boomi's own docs (Appendix B).

---

## 2. The advantages

| # | PSense advantage | PSense (what we show) | Boomi today (Boomi docs) | Proof |
|---|---|---|---|---|
| **A1** | **A person in the same flow.** No second product | a **Task node** in the flow's catch path makes a ticket: priority, the order's details, which flow run raised it, history | Integration has **no human-task step**. People and approvals are in **Boomi Flow**, a **separately licensed** product, joined through Flow Services | ✅ Act 2 step 5 |
| **A2** | **Deadlines that escalate by themselves** | SLA profile in a preset file. The ticket shows "1m left". At the deadline: **ESCALATED by sla-monitor**, with the reason, and the triage score goes up. **Escalation chains** (level 0 → 1 → 2, grace times, contacts, channels) are in the engine | **SLA clocks and escalation tiers: not found** in Integration or Flow docs. Flow has Wait steps and timed outcomes | ✅ SLA (fired **0.06 s** after the deadline; again in episode 2, 1 Dec). ✅ multi-level chain built and filmed (episode 5, 2 Dec: L0 approver → L1 head of sales → L2 finance director, e-mailed by the `escalation_ladder` flow with the EscalationDispatcher node; ORD-2101 run in `~/Movies/psense-vs-boomi/05-escalation-matrix/run.md`). **Found 1 Dec (runtime source):** a breach only marks ESCALATED unless the profile's `breach_actions` add `notify_escalation_engine` (records the next level, sends nothing) or `fire_hook:<name>`. An e-mail to the next level goes out only on an Escalate with `notify: ["next_escalation_level"]`. Say "the escalation doesn't e-mail anyone" unless a hook is built and filmed |
| **A3** | **A work queue for operators** | Tools ▸ Workflow: **My Tasks** (To act / Claimable), **Breached** filter, **SLA sort**, a **triage score that says why**, Claim · Assign · Approve/Reject · Resolve · Escalate, history with actors | Flow has swimlanes and e-mail approvals. **A task inbox, claim/assign, priorities and SLA-breach views: not found** | ✅ drawer, Claim, Resolve |
| **A4** | **Maker-checker built in** | per ticket type, **who may decide** (e.g. only a manager releases a big order). The requester's own approval is **refused**; every action names its actor | Flow limits steps to users or groups. **A rule that the submitter can't approve: not found.** Flow's audit events cover design and admin actions only, and finished state content is **deleted after 3 days** | ✅ re-checked 1 Dec on 1.2.90 (episode 2 run): the requester's Approve in the ticket drawer is refused by the engine ("actor role 'employee' not authorised … require one of ['manager']"), the manager approves, the flow resumes and writes the order. Needs the Workflow API setting `transitionsDir` = the kit's `transitions` folder |
| **A5** | **Retries that back off, and an error that says what failed** | typed error (`L1B_DB_UNREACHABLE`) → retries with **exponential backoff**, attempts and waits set in the node's settings (+ circuit breaker in config) → the **exact message parked** with its error and failed step | Try/Catch retries **0–5 times** on **fixed** waits (0, 10, 30, 60, 120 s). **Not an advantage:** a Boomi process can e-mail at once from its catch path (the kit's export does: "Email ops"), and it keeps failed documents in Process Reporting for rerun. Don't compare the alert or "nothing lost" | ✅ Act 2 |
| **A6** | **Replay with a dry run first** | **↻ Replay** (quarantined: the whole flow runs, nothing is written, no one is paged), then **↻ Replay live** from the ticket. "Change before replaying…" fixes the data first. Result: "one message, delivered once, one alert" | rerun documents from Process Reporting (kept **30 days** by default). **A dry-run / quarantine replay: not found** | ✅ step 6 (4 × PASS) |
| **A7** | **Real decision tables** | **Decision node** with rules that give many outcomes (duplicate / hold / fulfil), and **DMN decision tables with an editor** in SCD (grid + XML) | Decision step = true/false. Business Rules step = **accept or reject only**; its text operators shouldn't be used for numbers; changing the profile erases all rules. **Decision tables / DMN: not found** | ✅ Decision node + DMN table built and filmed on 1.2.90 (episode 6, 2 Dec: fulfil / duplicate / hold / review, no row → a person; table edited in SCD's DMN editor). ⚠️ 1.2.90 DMN editor 404s on `.dmn` under `src/` (capture used a proxy path fix; publish gate) and renumbers rule ids on save. Boomi Route step (by one field's value) also exists: say so |
| **A8** | **Documents, speech and pictures as steps in the flow** | OCR (Tesseract), PDF parser, document intake, a **vision model reading a receipt**, **speech-to-text**, object detection. All load "ok" on 1.2.90. Plain nodes **check** what the AI read (sums, quotes) | **native OCR / speech / vision / ML steps: not found.** Files go to **LLM agents** (Agentstudio). AWS Rekognition / Transcribe connectors are **Tech Preview**; Textract only as an MCP connector in **Boomi Connect** (a separate service) | ✅ receipt workflow re-checked on 1.2.90 (2 Dec, episode 3: 5/5 cases). 🟡 speech / vision demo. **Boomi update (2 Dec):** a Boomi blog of 30 Jul 2026 announces "OCR Support in Boomi Agentstudio": agents read files. Never say Boomi can't read documents; the difference is where the model runs (A9) |
| **A9** | **AI that never leaves your machine** | local models through **Ollama** (`qwen3-vl`, `qwen2.5`): the receipt and the prompt stay on the laptop. No per-request AI bill | Boomi's own model is **Claude on Amazon Bedrock**, and agents using it run **only on Boomi-managed runtime clouds**. Boomi GPT runs only on "USA East Agent Garden Cloud 01", English only. **Local models (Ollama etc.): not found.** The self-hosted Flex runtime is **Early Access** and needs your own cloud model account | ✅ receipt workflow (local model), 1.2.90, 2 Dec: `qwen3-vl:4b-instruct` 4.3 GB in memory, 4.6–4.7 s per receipt warm, 28.7 s cold. Boomi FAQ re-read 2 Dec (updated 20 Nov): Claude via Amazon Bedrock; Boomi-managed-model agents run only on Boomi-managed clouds; Flex still Early Access |
| **A10** | **Everything on your servers: design, run, monitor** | designer, runtime, workflow store and models all on your machine or cluster. There is no PSense cloud | design happens in Boomi's **multi-tenant cloud platform**. The runtime sends **status, run records and tracking info** to it. Telemetry opt-out goes through Boomi Support. **Fully air-gapped operation: not found** | 🟡 a "Wi-Fi off" take (to test) |
| **A11** | **Your flows are plain files in your git** | each flow is a folder of readable JSON. **Every save is a git commit** ("canvas: save …"). Diff and review in any git tool | Boomi's own **Branch & Merge** (max 20 branches, Pro edition and above). Components are XML inside the platform; diff via Boomi GPT or an API. **Native Git: not found** | 🟡 partly checked. Projects **created in SCD** are git repos from the start (`order_sync_bhoomi`: `chore: scaffold …`). Copied-in projects (kit, academy) are **not** repos. "Every save is a commit" is not yet seen on 1.2.90: test one save |
| **A12** | **Real tests on your laptop, no test-mode limits** | the real listener, real retries, real e-mails, real database, all local | **Test Mode:** 100 docs per step, 10 MB, 5,000 messages. **Listener processes can't be tested.** **Try/Catch doesn't retry, and Notify sends no e-mail in Test Mode.** Higher limits need a Boomi rep or a test runtime cloud with test licensing | ✅ Act 2 ran exactly this way |
| **A13** | **Bring your Boomi process with you** | Import ▸ Boomi export ▸ **6/6 elements mapped (100%)**, plus an honest list of 6 things to finish. It runs: row in Postgres, e-mail on failure. Also imports Mule, n8n, BPMN, BPEL, Infor ION | **no Boomi-built importer** of other vendors' processes. Partner tools on Marketplace | ✅ Act 3 |
| **A14** | **Keep Boomi; PSense owns the exceptions** | Boomi's failure notices → **one ticket per failed document** (the same notice three times = one ticket) → SLA → daily report | dedup step: **not found**. Event Streams is at-least-once ("your client should manage occasional duplicates") | 🟡 kit overlay act (re-check) |
| **A15** | **Ask your processes in plain words** | "what is waiting for me, what will miss its deadline, why did this escalate", and act in chat after a confirmation, with your permissions | Boomi's **Resolve Agent** explains a failed integration run | 🟡 kit Act 5 (P72/P73 risks; re-check) |
| A16 | API gateway + developer portal in the same platform | Cerebra API mesh | API Management is a **separate product line** | ⚠️ not demoable in SCD, keep off camera |
| A17 | India stack (GSTN, Aadhaar, DigiLocker) | nodes exist | DigiLocker MCP connector only; GSTN / Aadhaar not found | ⚠️ **licence-gated, fail to load on 1.2.90**, and preview / stub. Off camera |

**Don't claim** (our own guard list):
- step-through debugging (breakpoints are Preview);
- "exactly once" (say "delivered once, checked on screen");
- "one-click migration";
- connector counts, throughput, prices;
- restart-safety of a waiting approval;
- Teams / Slack alerts.

---

## 3. The episodes, led by the advantages

Every episode follows the same pattern:
1. **The job.**
2. **The PSense way, live.**
3. **One sourced line on Boomi.** For example: "In Boomi, this needs Boomi Flow, a separate product" or "Boomi's documentation doesn't describe SLA clocks".
4. **The proof on screen.**
5. **Try it / next.**

About 2–3 minutes each. The flagship is about 5.

| Order | Episode (working title) | Advantages | Ready |
|---|---|---|---|
| 1 | **The 2 am order failure, owned from start to finish** (flagship) | A5 · A1 · A2 · A3 · A6 | ✅ |
| 2 | **A person in the same flow, no second product** | A1 · A3 | ✅ |
| 3 | **Deadlines that escalate themselves** | A2 (SLA), then the escalation matrix | ✅ SLA (ep 2) / ✅ chain (ep 5) |
| 4 | **Replay with a dry run first** | A6 | ✅ |
| 5 | **Test the real thing on your laptop, and keep it in git** | A12 · A11 | ✅ test part / 🟡 git (one save test) |
| 6 | **Bring your Boomi process with you** | A13 | ✅ |
| 7 | **Read a receipt with AI that never leaves your machine** | A8 · A9 | ✅ (re-check on 1.2.90) |
| 8 | **Decision tables, not just accept / reject** | A7 | ✅ episode 6 (publish gate: DMN editor fix) |
| 9 | **Maker-checker: the requester can't approve their own order** | A4 | 🟡 re-check |
| 10 | **Keep Boomi; let PSense own the exceptions** | A14 | 🟡 re-check |
| 11 | **Speech and pictures in the same flow** | A8 | 🟡 build |
| 12 | **It all ran with the Wi-Fi off** (closing proof or trailer) | A10 · A9 | 🟡 test |
| opt | **Ask your processes in plain words** | A15 | 🟡 only if clean |

**Recording order:** 1 → 2 → 3 (SLA part) → 4 → 6 first: all ✅, all from the setup that is running now. Then 5, after a one-save git test. Then 7, then the 🟡 builds.

---

## 4. Safe lines about Boomi (with the source to show)

| Say | Source on screen |
|---|---|
| "In Boomi, people and approvals live in Boomi Flow, a separately licensed product." | help.boomi.com Logic steps + Flow overview; boomi.com/pricing |
| "Boomi's documentation doesn't describe SLA clocks or escalation tiers." | Flow Wait / modal docs (what does exist) |
| "Boomi's Try/Catch retries up to five times, on fixed waits." | Try/Catch step page |
| ~~"Boomi's e-mail alerts are checked every 15 minutes and grouped."~~ **Withdrawn 1 Dec.** It applies only to Boomi's platform alerts; a Boomi process can e-mail at once from its catch path. Not a fair comparison | — |
| "In Boomi's Test Mode, Try/Catch doesn't retry and listener processes can't be tested." | Process testing page |
| "Boomi reruns documents from Process Reporting, kept 30 days by default; its docs don't describe a dry-run replay." | Rerunning documents; Purging |
| "Boomi's Business Rules step accepts or rejects; its docs don't describe decision tables." | Business Rules step |
| "Boomi's own AI runs on Claude through Amazon Bedrock, on Boomi-managed clouds." | Boomi AI FAQ |
| "Boomi keeps processes in its own Branch & Merge, not in your git." | Branch & Merge FAQ |
| "Boomi designs in its cloud platform; the runtime reports status and run records to it." | Atom communication security |

**Never say:**
- "Boomi can't do approvals." (Flow can.)
- "Boomi has no DLQ." (Event Streams has one.)
- "Boomi has no OCR." (Its agents read files.)
- "Boomi can't run on-prem." (Its runtimes can; the platform is the cloud part.)

---

## Appendix B. Extra Boomi sources (read 1 Dec 2026)

- Branch & Merge overview / FAQ: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/int-Branch_merge_overview · https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/int-Branch_and_merge_FAQ
- Revision history (diff via Boomi GPT): https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/r-atm-Components_Revision_History_dialog_23affb25-b8a8-4d5c-aa4e-99db5e3d65ed
- Component Diff API: https://developer.boomi.com/docs/api/platformapi/ComponentDiffRequest
- Boomi Companion: https://boomi.com/platform/companion/
- Platform core concepts (cloud, multi-tenant): https://help.boomi.com/docs/Atomsphere/Platform/atm-core_concepts_4b20131f-8460-4a0c-935f-5f32320ed6ad
- Process testing (Test Mode limits): https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/c-atm-Process_testing_d7682d9d-8515-4069-a6da-132880d29755
- Editions: https://help.boomi.com/docs/atomsphere/integration/getting%20started/c-atm-atomsphere_editions_bde0b272-5d32-46ec-82ea-6f9ffe98bd63
- Logs and documents in Test Mode: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/c-atm-Logs_and_documents_in_test_mode_844762ff-8656-41c4-ab6b-498d8f2e10dd
- Document tracking: https://help.boomi.com/docs/Atomsphere/Integration/Integration%20management/c-atm-Document_Tracking_bf2f68f0-a8b1-4efc-8726-424341acaccc
- OpenTelemetry: https://help.boomi.com/docs/Atomsphere/Integration/Atom,%20Molecule,%20and%20Atom%20Cloud%20setup/int-OpenTelemetry_enabling_observability_for_runtimes
- Boomi AI FAQ: https://help.boomi.com/docs/atomsphere/platform/atm-boomiai_faq_8a8705a8-4773-44bd-92ed-41105186781c
- Agent runtime clouds: https://help.boomi.com/docs/Atomsphere/Platform/ai-agent_runtime_clouds
- Flex runtime (Early Access): https://help.boomi.com/docs/Atomsphere/Platform/ai-Deploying_an_agent_to_a_Flex_runtime
- LLM Gateway install: https://help.boomi.com/docs/Atomsphere/AIGateway/LLMGateway/installation
- Boomi GPT: https://help.boomi.com/docs/Atomsphere/Platform/atm-BoomiAI_BoomiGPT
- Files in agents (blog): https://boomi.com/blog/bring-files-into-the-agent-conversation/
- Textract MCP (Boomi Connect): https://marketplace.boomi.com/public-mcp-connectors/aws-textract
- Flow states (retention): https://help.boomi.com/docs/Atomsphere/Flow/Topics/Setting_up_and_managing_flows/Flows/c-flo-Flows_Flow_States_32129a7c-a51a-4566-a406-3a66906818c6
- Flow properties (allowed users): https://help.boomi.com/docs/Atomsphere/Flow/Topics/Building_and_publishing_flows/c-flo-Flow_Properties_b74d944d-9fec-43da-9ae3-fe0a5a370d00
- Flow audit events: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Setting_up_and_managing_flows/Auditing/Auditing_Event_Types/flo-Auditing_Events_40ed897d-7fd0-4fbe-80b7-29ccfa3722fa
- Event Streams consume (at-least-once): https://help.boomi.com/docs/Atomsphere/Event%20Streams/es-Consume_REST_API
- Atom Queue operation: https://help.boomi.com/docs/Atomsphere/Integration/Event-based%20integration/r-atm-Atom_Queue_operation_ba5cb28f-a734-4106-845b-e616826e56bf
- Flow outcome rules: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Building_and_publishing_flows/Steps/Outcomes/c-flo-Canvas_Business_Rules_e8860ab5-4260-449c-b72d-137d9902baec
- Flow page components: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Setting_up_and_managing_flows/Pages/Creating_a_Page/Using_the_page_builder/Components/Data_components/flo-pages-components-data_9d62c740-1181-4e91-86f8-1e8dbb46022b
- Flow Multi-cloud: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Getting_Started/Flow_Multi-cloud/c-flo-MC_149c8266-5449-4c3c-afc4-a53f814bd7bb
- Runtime communication security: https://help.boomi.com/docs/Atomsphere/Platform/c-atm-Atom_communication_security_63f5d42d-614e-4b0a-942d-d8693fd8000b
- Community Intelligence (telemetry): https://help.boomi.com/docs/Atomsphere/Platform/ci-Community_Intelligence_19c17ab6-b3fe-4e69-95f2-bcb438f3fa47
- Pricing (separate product lines): https://boomi.com/pricing/
- DigiLocker MCP connector: https://marketplace.boomi.com/mcp-connectors/digitallocker-gov-in-authpartner

**Check before recording:** the Event Streams retry timings (a search summary disagreed with the page), and whether Boomi's on-prem agent runtime has moved from Early Access.
