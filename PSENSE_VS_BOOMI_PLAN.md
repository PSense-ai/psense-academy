# PSense vs Boomi: video series plan (draft 1, 1 Dec 2026)

> **Update, 1 Dec:** the series is now **led by PSense's advantages**. The advantage list, its proof and the new episode order are in **`PSENSE_VS_BOOMI_ADVANTAGES.md`**; that order replaces §3 below. §4 rule 6 changed: lead with the PSense advantage, give Boomi's side in one sourced line, and never say "Boomi can't". The setup (§6), the claim rules (§4.1–5) and the Boomi facts (§7, Appendix A) still apply.

> Internal planning notes for Nikhil and Claude. They build on `PSENSE_LEARNING.md` (§14, the video playbook) and on the Beyond-Boomi demo kit in `~/Downloads/demo-kit-beyond-boomi-20261011 2/`.
>
> The Boomi facts in this plan come from Boomi's public docs, checked 1 Dec 2026. Links are in §7.

---

## 1. The idea in one paragraph

We show **the same business process on both platforms** and let the screen do the talking:
- An order sync from an ERP into an orders database. When it fails at 2 am, nothing should be lost, a person should own it, and the fix should be replayed once.
- The Boomi side is the kit's **Boomi process export "Order Sync"**. The PSense side is the kit's **`order_sync` flow**. Both are synthetic, and both exist already.

Then each feature the user asked for gets its own short episode:
- SLAs
- the escalation matrix
- rule-based decisions
- presets
- document processing

There are also a few more where PSense is clearly different: replay, approvals with maker-checker, and keeping Boomi while PSense owns the exceptions.

**Tone:** fair and factual. Every episode says what Boomi does, with its source on screen, before it shows PSense. Where Boomi has a real answer (DLQs, rerun, approvals in Boomi Flow), we say so.

---

## 2. The two flows you already have, side by side

| Step | Boomi process "Order Sync" (`kit/boomi/components/process_order_sync.xml`) | PSense flow `order_sync` (`kit/projects/order-sync-demo`) |
|---|---|---|
| Receive | **Start** step, Web Services listener ("Receive order") | **HTTP listener** `POST /order_sync` (port 18240) |
| Shape | **Map** "ERP order to DB row" | none (the order goes in as sent) |
| Guard | **Try/Catch**, catch all, retry count **0** | **Try-Catch** box `container_tc` |
| Write | Try: **Database connector** "Insert order" (Postgres) | try path: **MongoDB** `INSERT_MANY`, with a **retry policy** (3 attempts, exponential backoff 1–8 s) and a **circuit breaker** in its settings |
| On failure | Catch: **Notify** "Log failure" → **Mail connector** "Email ops" → Stop | catch path: **Task node** (ticket `INTEGRATION_EXCEPTION`, a person owns it) → **SMTP** e-mail to integration-ops |
| After | nothing; the failed document shows in Process Reporting and can be rerun from there | SLA clock on the ticket, automatic escalation, replay of the exact message from the ticket, audited close |

The kit also imports the Boomi export into PSense SCD (runbook Act 3). The import reports **"100% fidelity · 6/6 elements mapped"** plus warnings (map imported as pass-through, password not imported), and the Boomi process runs on PSense.

---

## 3. The series

**Format:**
- one **flagship** video (about 5 min) that tells the whole 2 am story;
- **short feature episodes** (2–3 min each) that each go deeper on one feature.

Every episode has the same parts:
1. **The job**, in one line.
2. **How Boomi does it**, from Boomi's docs, with the source on screen. Drawn as a diagram, not Boomi's UI (§5).
3. **How PSense does it**, recorded live in SCD.
4. **Proof on screen**: a ticket, an e-mail, a database row, a history line.
5. **The honest note**: what we don't claim, or where Boomi is stronger.
6. **Try it / next.**

**Readiness key:**
- ✅ rehearsed in the kit (on 1.2.35) or the academy (on 1.2.84). It still needs one check on the installed **1.2.90**.
- 🔧 must be built and rehearsed first.

| # | Episode | The job | Boomi (docs) | PSense (what we record) | Proof on screen | Honest note | Ready? |
|---|---|---|---|---|---|---|---|
| **F** | **Flagship: the 2 am order failure** | an order fails because the database is down | Try/Catch retries up to 5 times on a fixed schedule (0, 10, 30, 60, 120 s). Notify step. E-mail alerts are per-user subscriptions, checked every 15 min. Failed documents can be rerun from Process Reporting. Human approvals live in a separate product, **Boomi Flow** | kit Acts 1–2: clean run → database down → 3 retries with backoff → message parked with its typed error → templated e-mail → ticket with SLA → **escalated by the SLA monitor** → database back → replay the exact message → "one message, delivered once, one alert" | Server Logs `Attempt 1/3…`, DLQ record, Mailpit e-mail, Workflow ticket `ESCALATED by sla-monitor`, `verify_clean_state.sh` four PASS lines | Boomi has DLQs too (Event Streams, Atom Queue). Say "delivered once, checked on screen", never "exactly once". Circuit breaker: said, not shown | ✅ kit |
| **E1** | **Same process, two platforms** | "our Boomi processes — do we rebuild them?" | no Boomi-built importer for other vendors' processes; partner tools on Boomi Marketplace | kit Act 3: Explorer ▸ **Import from Boomi / Mule / BPMN / n8n** ▸ the export ▸ "100% fidelity · 6/6", read the warnings aloud ▸ open the canvas ▸ run ▸ row in Postgres + e-mail. Then **drag a Task node into the catch path** | import report, canvas, the `BOOMI-1001` row, the e-mail | Import is **Beta**, proven on a **synthetic** export only. The map comes across as pass-through. Passwords never import. **Never "one-click migration"** | ✅ kit (needs Postgres) |
| **E2** | **A person owns the exception** | a failed order must become someone's job | Integration has **no human-task step**. Approvals and forms are built in **Boomi Flow** (swimlanes, e-mail decisions), connected through Flow Services | the Task node in the Try-Catch catch path → **Tools ▸ Workflow** ▸ the drawer: priority, the order's details, triage score, **Origin** (which flow run and message raised it), Claim / Assign / Resolve | the ticket drawer, the history with actors | Boomi *can* do approvals, in Flow; our point is "same flow, same trace, no second product". The drawer has no Approve/Reject buttons (those go through the API or chat) | ✅ kit |
| **E3** | **SLA clocks and automatic escalation** | "who notices when nobody acts in time?" | Boomi's docs describe **no SLA clock or escalation tiers**. Boomi Flow has Wait steps, timed outcomes on a step, and state expiry | SLA preset `presets/sla/overlay.yaml` (resolution target **2 min**, demo value; "4 h in production"), ticket shows `1m left`, then **Breached** filter ▸ `ESCALATED by sla-monitor` + the comment "SLA breach: resolution target missed…"; triage re-scores | the SLA column counting down, the escalation line in History | **Since 1 Nov the breach fires at the deadline** (timer), so no long wait. Warning-threshold actions do not run by themselves. The SLA engine sends no message itself (escalation does, E4) | ✅ kit (1.2.90 behaves better: re-time the scene) |
| **E4** | **Escalation matrix** | level 0 on-call → level 1 manager → level 2 head, each with a grace time | not found in Boomi's docs | an escalation chain in `src/shared/escalations/overlay.yaml` (`PSENSE_ESCALATIONS_ROOT`): levels, contacts, channels, `grace_minutes`. Escalate the ticket to the next level → **the next tier gets an e-mail** (Mailpit) → history `escalation.dispatched`, level 1 | the YAML, the Mailpit e-mail to the level-1 contact, the ticket's level | **Not in the kit; must be built.** The grace clock is wall-clock time, so the demo escalates by hand (`notify: next_escalation_level`). Reassignment is not automatic (it needs a flow or hook). No UI: YAML + restart | 🔧 build |
| **E5** | **Presets, not code** | change a target for all tickets without touching flows | **Process extensions**, set per environment (Environment Extensions; Professional/Enterprise editions) | open the SLA preset ▸ change `2m` → `4h` ▸ **Cockpit ▸ Apply & Restart** ▸ a new ticket shows the new deadline. Show the layers: platform default → industry → project overlay → org hub (hot reload) | the file, the Cockpit, two tickets with different deadlines | Boomi has real config layering too. Our point: **workflow rules** (SLA, escalation, who may decide) are preset files in git, not code. Profiles are picked by `applies_to`, not by name | ✅ partly (kit preset); 🔧 rehearse the change |
| **E6** | **Rule-based decisions** | fulfil / hold / duplicate; within tolerance / needs review | **Decision** step (true/false), **Route**, **Business Rules** (accepted / rejected), Cross Reference Tables. **No DMN** documented | (a) academy orders flow: **Decision node** with three rules → Gate routes each case → hold raises a ticket. (b) a **DMN decision table** opened in SCD's **DMN editor** (grid), e.g. the vendor invoice matching tolerance (`shared/rules/matching_tolerance.dmn`) | the rules in Expert (JSON), the DMN grid, the replies, the ticket for the held order | DMN: first-match only, FEEL subset. In SCD the Decision node must sit at the top level (I-161 on 1.2.84; check on 1.2.90) | ✅ academy (orders); 🔧 DMN part |
| **E7** | **Document processing** | a scanned receipt or invoice must be read, checked and posted | no standalone OCR/IDP product found. Documents go to **Agentstudio AI agents** (Boomi-managed Claude on Amazon Bedrock, or your own model). Boomi's marketplace has an "IDP – Invoice Processing" recipe | academy **receipt to ledger**: a **local** vision model (Ollama) reads the receipt, MongoDB checks the sums in exact decimals, a wrong one becomes an audit ticket, a right one posts a double entry. Option: `vendor_invoice_matching` (OCR node → 3-way match → review ticket) | the extracted fields, the sum check, the ticket, the ledger entry | AI can misread; that's why plain nodes check it and a person reviews. Say "AI-agent based" for Boomi, not "Boomi has no OCR" | ✅ academy (02); 🔧 invoice option |
| **E8** | **Replay the exact message** | the cause is fixed; re-run the failed order once | rerun documents from **Process Reporting** (errored, selected…), kept **30 days** by default; Platform API "Rerun Document" | kit step 6: **↻ Replay** (quarantined) in **Debug ▸ Timeline** first (runs the flow, writes nothing), then **↻ Replay live** from the ticket ▸ the order lands once ▸ `verify_clean_state.sh` | `ok: True · quarantine: True`, then both orders in the DB, still **1** e-mail | Boomi reruns are real. Our difference is the dry run, replay from the ticket, and the audit line. The replay store is durable only when it is configured | ✅ kit |
| **E9** | **Approval in the middle of a running flow (maker-checker)** | an order over $50,000 waits for a manager; the requester can't approve their own | Boomi Flow approvals (swimlanes); connecting back to Integration through Flow Services | kit Act 5b: the big order waits ▸ the requester's approve is **refused** ▸ the Manager approves ▸ the flow resumes and writes the order; the small order goes straight through | the refusal, the approval, the order written, the history | Waiting approvals surviving a restart: **not claimed**. On 1.2.35 the rejection in chat was off (P73); recheck on 1.2.90 | ✅ kit (recheck) |
| **E10** | **Keep Boomi, let PSense own the exceptions** | no rip-and-replace: Boomi keeps running, failures become owned tickets | — | kit overlay act: Boomi-shaped failure notices → **one ticket per failed document** (the same notice three times = one ticket) → SLA → daily exception report; ticket store down → on-call e-mail | three sends, one ticket; the report | The notice shape is illustrative (Boomi's execution-record fields); the Boomi side is not shown in a Boomi account | ✅ kit (from source; recheck on 1.2.90) |
| *E11* | *optional: ask in plain words* | "why did ORD-1002 fail?" | Boomi AI "Resolve Agent" suggests fixes for errors (docs) | `ask_why.sh` / the Ask pane on the exception queue (kit Act 5) | the answer with evidence | On 1.2.35 "where is order…" did not work (P72). Only if it works cleanly on 1.2.90 | 🔧 recheck |

**Suggested recording order:**
1. **F** (it sets up the order sync and the failure).
2. **E1, E2, E3, E8**: they reuse F's setup.
3. **E5, E6, E7**.
4. **E4, E9, E10** last: they need building or another project.

---

## 4. Rules for these videos (on top of `PSENSE_LEARNING.md` §0)

1. **Every Boomi statement has a Boomi source on screen** (help.boomi.com page and the check date). If we can't cite it, we don't say it. Safe lines and lines to avoid are in §7.
2. **Our own guard list** (from `psense-scd/docs/handover/2026-10-16-competitive-comparison…md` and the kit runbook §10). Never claim:
   - connector or node counts, throughput, savings, or Boomi prices;
   - "exactly once" (say "delivered once, checked on screen");
   - "one-click Boomi migration";
   - node-by-node stepping;
   - Teams or Slack alerts in the demo;
   - restart-safety of a waiting approval;
   - Microsoft connectors tested against live systems;
   - SOC 2 / ISO / 99.9%.
3. **Show "said, not shown" items as words, never as proof.** These are: the circuit breaker, per-route timeouts and multi-level chains (until E4 is built).
4. **Name Boomi in plain text only.** No Boomi logo, no Boomi colours, no screenshots of Boomi's UI or docs. Use our own diagrams of the steps. End card: "Boomi is a trademark of Boomi, LP. PSense is not affiliated with Boomi."
5. **All data is made up.** The kit uses US companies and USD amounts (written for a Seattle prospect). Any client names from the prospect work stay out.
6. **Lead with the PSense advantage** (changed 1 Dec). Show what PSense does, then give Boomi's side in **one sourced line** ("in Boomi this needs Boomi Flow, a separate product"; "Boomi's documentation doesn't describe…"). Never "Boomi can't…". No mocking.

---

## 5. The Boomi side on screen

We have **no Boomi account** in this plan. So the Boomi side is shown as **our own clean diagram** with step names as Boomi names them (Start → Map → Try/Catch → Database → Notify → Mail). It is drawn from the kit's export XML and Boomi's step docs, with the source line under it.

If you can get a Boomi account to record its real screens, **check its terms first**. Trial and service terms often limit competitive use and benchmarking. Until someone has checked, diagrams only.

---

## 6. How we make it

### 6.1 Setup on this Mac (once, before rehearsal)

**Found on 1 Dec:**

| Item | State |
|---|---|
| **PSense SCD 1.2.90** (built 27 Nov) | installed. The academy videos were 1.2.84; this series should name **1.2.90** |
| The kit's needs: Boomi import, Replay live, Breached filter, triage, and the nodes (OCR, PDF parser, document intake, LLM, Decision, Task, Human, SLA monitor, escalation dispatcher, SMTP) | all in the 1.2.90 UI or loading "ok" |
| MongoDB 27017, Mailpit 1025/8025, Workflow API 8888 | running |
| Docker | installed, **not running** (needed for orders-db :27118 and Postgres :35432, or Homebrew equivalents) |
| Kit projects (`order-sync-demo`, `order-release-demo`, `boomi-overlay-demo`, `service-desk-demo`) | **not installed** in `~/psense_projects` |

**Steps** (Claude can run them once you say go; they change `~/psense_projects` and start containers):
1. Start Docker Desktop.
2. `kit/scripts/install_kit.sh` installs the 4 projects and writes their `.env` files.
3. `kit/scripts/infra_up.sh` starts orders-db, Postgres and Mailpit, and reuses what's running.
4. In SCD: open `order-sync-demo` ▸ Servers ▸ Workflow API ▸ **Cockpit**:
   - SLA preset folder = the path `install_kit.sh` prints;
   - check interval 15 s;
   - triage on.

   Then **Apply & Restart**.

**Also ready:**
- Tesseract 5.5.2 (needed by the OCR node).
- Ollama with `qwen3-vl:4b-instruct`, `qwen3-vl:8b` and `qwen2.5` (for E7).

### 6.1b What changed in the app since the kit was written (runbook was 1.2.35)

This was checked in the 1.2.84 source and the installed 1.2.90 bundle. Confirm each item in rehearsal.

| Runbook says | Now |
|---|---|
| Servers ▸ Workflow API ▸ **Cockpit ↗** | button reads **Settings ↗**; also **Tools ▸ Local services ▸ Workflow API**. The card "Configuration (applies on restart)" has a new field, `transitionsDir` |
| start the app with `PSENSE_TRANSITIONS_ROOT` for the role guards | optional: each project registers its own rules at Launch. **Start the Workflow API before Launch** (I-118) |
| Import button "Import", names ≤ 20 characters | dialog **"Import an integration project"**, button **"Create & Import"**, names ≤ 40 characters. The converter runs in PCF (:9001), which must be up. The report adds "Your custom code" and "Not migrated (N)" (Problems tab, canvas badges) |
| plain (quarantined) Replay only by script `6a_…` | **Debug ▸ Timeline** has **↻ Replay** (quarantined) and **↻ Replay live** buttons. E8 can be done all in the app |
| the drawer has Claim / Assign / Resolve / Escalate | adds **Approve / Reject**, but only on "decision" tickets (title or type like approv… / `ticket_config.decision: true`). The kit's `ORDER_RELEASE` does not qualify, so E9's approval stays in chat. New **"Change before replaying…"** |
| "replays the same message id" | a replay runs under a **new message id** |
| no Tools ▸ Cortex Studio | **Tools ▸ Cortex Studio** exists (licence feature). The persona switch is also in the status-bar identity menu ("Act as (demo sandbox)") |
| DMN | **the IDE opens `.dmn` files in a decision-table editor** ("DMN — <file>", grid + XML). Great for E6. On 1.2.84, DMN needed an extra library or it silently used the simple engine. Fixed 15 Nov, so likely fine on 1.2.90 (check) |
| SLA monitor checks every 15 s (kit setting) | the default is 60 s, plus a **deadline timer**: the breach fires at the deadline |
| — | **still open:** P76 (close and reopen the drawer to refresh), I-166 (don't expand nested boxes on camera), I-159 (expanding or moving boxes rewrites the flow: record from a copy), I-172 (View ▸ Reload before Run), P72/P73 (chat "where is order" / reject: untested since). The flow DLQ has no viewer in the IDE: keep `4_show_dlq.sh` and show its output as a card |
| — | **PCF + SLM hold about 8.4 GB idle** (I-128), and the app writes about 2 GB of logs every few hours (I-127). Close other apps when recording E7 (vision model) |

### 6.2 Rehearsal on 1.2.90 (Claude runs the scripts, you drive the UI)

- Run each act once, step by step.
- Log every difference from the runbook in a new table, the same way the runbook's §13 logs its rehearsals.
- Expect these changes:
  - SLA breach at the deadline (faster);
  - transitions registered by the project (`PSENSE_TRANSITIONS_ROOT` may be optional);
  - DMN without an extra library.
- Fix the script before recording.

### 6.3 Recording (per episode)

- Claude writes `SCRIPT.md` and a **shot list** per episode.
- You record per `PSENSE_LEARNING.md` §14.2: no voice, one clip per shot, **Server Logs only when a log line is the proof**. Server Logs can show your home folder; Claude will blur or crop it.
- The kit's shell commands run in the SCD **Shell** tab or Terminal. Their output can be shown as a clean card instead of a raw terminal.

### 6.4 Edit and voice

Same pipeline as the finished series (`PSENSE_LEARNING.md` §14.3):
- Kokoro voice, scene by scene;
- word-timed captions;
- HyperFrames scenes in the same palette;
- the Boomi side as our own diagrams;
- a source line on every Boomi fact;
- the end card with the trademark line.

**Files:** one folder per episode in `~/Movies/psense-vs-boomi/<NN-slug>/`, with the same layout as `PSENSE_LEARNING.md` §14.4.

---

## 7. Boomi facts we can use (Boomi docs, checked 1 Dec 2026)

Boomi now calls shapes **"steps"**, Atoms "runtimes", Molecules "runtime clusters", and AtomSphere the "Boomi Enterprise Platform".

| Topic | What Boomi's docs say | Source |
|---|---|---|
| Try/Catch | Retry Count 0–5. Fixed waits: retry 1 immediately, then 10 s, 30 s, 60 s, 120 s. Failure trigger "Document Errors" or "All Errors". No retries in Test Mode | help.boomi.com … Try_Catch_shape |
| Editions | Try/Catch, Business Rules and Process Route are "Advanced Workflow" steps (Professional and Enterprise editions) | … process_shapes |
| E-mail alerts | per-user subscriptions by event type and level. Checked every **15 minutes** and grouped into one e-mail per window. None for low-latency processes or Test environments | … Email_alert_management |
| Dead letters | Atom Queue (marked **Legacy**) has View/Retry/Clear dead letters. Event Streams has a DLQ per subscription, max retries 1–50 | … Queue_Management_panel; … event_streams_operation |
| Human tasks | Integration's Logic and Execute step lists have **no human-task step**. Human workflow is **Boomi Flow** (swimlanes, e-mail decision requests), connected through Flow Services | … Logic_shapes; … Flow_overview; … Swimlane; … AS_Flow_Integration |
| SLA / escalation | **not found** in Integration or Flow docs. Flow has the Wait step (5 s to 120 days), timed outcomes on a step, and state expiry | … flo-ME-Wait; … ME_modal; … Flow_States |
| Rules | Decision (true/false), Route, Business Rules (accepted/rejected, AND/OR groups), Cross Reference Tables. **No DMN** found | … decision_shape; … Business_Rules_shape; … Cross_Reference_Table_Components |
| Config | process extensions set per environment (Environment Extensions); versioned packages deployed to environments, with rollback | … Process_extensions; … Setting_environment_extensions; … deployment |
| Documents | Agentstudio agents take documents and images. Boomi-managed models are Claude on Amazon Bedrock, or bring your own. Agent step input limit 200K tokens. Marketplace recipe "IDP – Invoice Processing and Decision Flow". **No standalone OCR/IDP product** found | … Agentstudio; … BoomiAI_FAQ; … int-Agent_step_faq; marketplace.boomi.com |
| Rerun | Process Reporting reruns documents (all, errored, successful or selected; 25 per page; one execution at a time). Data purged after **30 days** by default. Platform API "Rerun Document" | … Rerunning_documents_in_Process_Reporting; … Purging |
| Import | **no Boomi-built importer** for other vendors found. Partner tools on Marketplace (e.g. MuleSoft/TIBCO migration) | marketplace.boomi.com |
| Deployment | runtimes can be customer-hosted or Boomi-hosted. Managed from the Boomi platform (North America or UK instance). Process Reporting data is sent from the runtime to the platform | … Atoms_Molecules_and_Atom_Clouds; … process_reporting |
| AI | Boomi GPT, DesignGen, Resolve Agent (suggests error fixes), Agentstudio (Designer, Garden, Control Tower) | … Boomi_AI_agents |

**Safe on camera:**
- "Boomi Integration has no human-task step; approvals are built in Boomi Flow."
- "Boomi's docs describe no built-in SLA clock or escalation matrix."
- "Try/Catch retries up to five times on a fixed schedule."
- "Failed documents can be rerun from Process Reporting, for 30 days by default."
- "Boomi reads documents through Agentstudio AI agents."
- "No DMN support is documented."

**Never say:**
- "Boomi can't do approvals." (Flow can.)
- "Boomi has no dead letter queue." (Event Streams has one.)
- "Boomi has no OCR." (Agents read documents.)
- Anything about Boomi prices, editions you haven't checked, or Orchestrate's runtime approvals.

Exact URLs are in Appendix A. Claude copies the relevant ones into each episode's `SCRIPT.md` sources column and re-checks them the week of recording.

---

## 8. Decisions for Nikhil

1. **Build:** record on the installed **1.2.90**? (Recommended: it is what's installed, and it has the faster SLA breach.)
2. **Boomi side:** our own diagrams only (recommended), or do you have a Boomi account and a terms check?
3. **Audience:** public YouTube, or sales use only (unlisted, sent to prospects)? This changes how strict the claims must be. The plan assumes public.
4. **Data:** keep the kit's US companies and USD, or switch to neutral or Indian examples?
5. **Go-ahead** for Claude to install the kit projects, start the demo databases and rehearse on 1.2.90.

---

## Appendix A. Boomi sources (public pages, read 1 Dec 2026)

- Terminology changes (shape→step, Atom→runtime): https://help.boomi.com/docs/Atomsphere/Platform/atm-Boomi_terminology_changes
- Try/Catch step: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/r-atm-Try_Catch_shape_7b3dd8df-426e-4ed7-824a-40cc0b5dc68d
- Exception step: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/r-atm-Exception_shape_db794c33-dd6f-490d-8b5c-237409c86ef4
- Process steps (editions): https://help.boomi.com/docs/atomsphere/integration/process%20building/r-atm-process_shapes_79b3f010-5269-46cf-95d1-db2387afe0f4/
- Execute steps (Notify): https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/r-atm-Execute_shapes_1bcfafd3-d821-437e-88f0-ad10c9526eaf
- Logic steps: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/r-atm-Logic_shapes_7a64683e-8ddc-4606-97b4-497867883094
- Email alerts: https://help.boomi.com/docs/Atomsphere/Platform/c-atm-_Email_alert_management_88a27564-0062-4cd8-9dfb-2226b122b1da
- Event Notifications: https://help.boomi.com/docs/Atomsphere/Platform/atm-Event-Notifications
- Retry execution schedules: https://help.boomi.com/docs/Atomsphere/Integration/Integration%20management/c-atm-Retry_execution_schedules_aebf64ee-0cdc-4985-9263-2dff0a463d56
- Queue Management (dead letters): https://help.boomi.com/docs/Atomsphere/Integration/Event-based%20integration/r-atm-Queue_Management_panel_42e5cf29-d88d-4d9a-b196-bc0283eff4b5
- Atom Message Queuing (legacy): https://help.boomi.com/docs/Atomsphere/Integration/Event-based%20integration/c-atm-Atom_Message_Queuing_5310fd40-efdf-4bb2-bb3c-6ef099472b36
- Event Streams operation (DLQ): https://help.boomi.com/docs/Atomsphere/Event%20Streams/es-event_streams_operation_c4a09f7a-17fb-4212-8955-dd561a3fb121
- Flow overview: https://help.boomi.com/docs/Atomsphere/Flow/Flow_overview
- Flow swimlane: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Building_and_publishing_flows/Steps/c-flo-ME_Swimlane_872bacc3-8123-4bfa-9b87-8bc3ee9d8beb
- Flow email decision: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Setting_up_and_managing_flows/Connectors/Email_connector/flo-Email_Service_email_decision_d52111d1-9a81-4f38-9625-6af47dc44096
- Flow ↔ Integration: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Getting_Started/Boomi_Flow_and_Boomi_Integration/c-flo-AS_Flow_Integration_29be6cb0-f11a-4eaa-a03a-d1ce7c42e77d
- Flow Wait step: https://help.boomi.com/docs/Atomsphere/Flow/Topics/Building_and_publishing_flows/Steps/flo-ME-Wait_24d8b1a1-2f6e-4a55-821a-26c6928b2432
- Flow modal (timed outcome): https://help.boomi.com/docs/Atomsphere/Flow/Topics/Building_and_publishing_flows/Steps/c-flo-ME_modal_17f92e0b-08e4-47f1-bf7f-19af4ddb7d33
- Flow states (expiry): https://help.boomi.com/docs/Atomsphere/Flow/Topics/Setting_up_and_managing_flows/Flows/c-flo-Flows_Flow_States_32129a7c-a51a-4566-a406-3a66906818c6
- Decision step: https://help.boomi.com/docs/atomsphere/integration/process%20building/r-atm-decision_shape_5f328651-9d49-4362-b8bf-8d46937c9ac0/
- Business Rules step: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/r-atm-Business_Rules_shape_342f8e88-c004-4736-9b8b-2f5ea2f96811
- Cross Reference Tables: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/c-atm-Cross_Reference_Table_Components_325eacb1-04ac-48fe-b6b2-9b57e0a14c93
- Process extensions: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/c-atm-Process_extensions_75b3842c-67d8-4baa-9884-1e62e829052a
- Environment extensions: https://help.boomi.com/docs/Atomsphere/Integration/Integration%20management/Setting_environment_extensions
- Deployment: https://help.boomi.com/docs/atomsphere/integration/deployment/c-atm-deployment_4e723d20-3e2b-41b7-8d57-010dccb940b8/
- Agentstudio: https://help.boomi.com/docs/Atomsphere/Platform/Agentstudio
- Boomi AI FAQ (models, training): https://help.boomi.com/docs/Atomsphere/Platform/atm-BoomiAI_FAQ_8a8705a8-4773-44bd-92ed-41105186781c
- Agent step FAQ: https://help.boomi.com/docs/Atomsphere/Integration/Process%20building/int-Agent_step_faq
- OCR in Agentstudio (blog, 30 Jul 2026): https://boomi.com/blog/bring-files-into-the-agent-conversation/
- IDP invoice recipe (marketplace): https://marketplace.boomi.com/solutions/idp---invoice-processing-and-decision-flow
- Rerunning documents: https://help.boomi.com/docs/Atomsphere/Integration/Integration%20management/c-atm-Rerunning_documents_in_Process_Reporting_bc807a70-0433-4770-9f91-779e573fb816
- Rerun via Platform API: https://developer.boomi.com/docs/APIs/PlatformAPI/Usecases/Rerun_failed_documents_api_usecase
- Purging (30-day default): https://help.boomi.com/docs/Atomsphere/Integration/Integration%20management/c-atm-Purging_of_Atom_Molecule_or_Cloud_logs_and_data_c3d9858e-c3de-4817-b08a-d8d6a5ac1e9a
- Migration partner tools: https://marketplace.boomi.com/solutions/bapon-migration-studio · https://marketplace.boomi.com/solutions/boomi-bridge-migration
- Runtimes: https://help.boomi.com/docs/Atomsphere/Integration/Getting%20started/int-Atoms_Molecules_and_Atom_Clouds_d8fe8ad8-3ba5-4eb1-967d-cd0fc9ffb062
- Process Reporting (data sent to platform): https://help.boomi.com/docs/atomsphere/integration/integration%20management/c-atm-process_reporting_c49a74c4-026d-4c0d-a69e-4fca30ed34a3
- Boomi AI agents: https://help.boomi.com/docs/Atomsphere/Platform/Boomi_AI_agents
- Trademark notice (press release, 18 Mar 2026): https://www.businesswire.com/news/home/20260318987091/en
