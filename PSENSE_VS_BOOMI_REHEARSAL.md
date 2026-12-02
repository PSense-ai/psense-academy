# PSense vs Boomi: rehearsal log on SCD 1.2.90

This log follows `PSENSE_VS_BOOMI_PLAN.md` §6.2. Each row is one step run on this Mac, with what appeared and how it differs from the kit runbook (written for 1.2.35).

## Setup (1 Dec 2026)

| Item | State |
|---|---|
| App | PSense SCD **1.2.90** (backend built 27 Nov, git `79083be89`), running. Licence valid: internal, expires 2027-10-01 |
| Projects folder | **`~/Documents/psense_projects`** (the app's `settings.json`), not `~/psense_projects` |
| Kit projects | `order-sync-demo`, `order-release-demo`, `boomi-overlay-demo`, `service-desk-demo` were **already installed** there, identical to the kit and with their `.env`. `install_kit.sh` was **not** re-run, because it deletes and recopies them |
| Outside systems | `infra_up.sh` started Docker containers `psense-demo-orders-db` (:27118) and `psense-demo-pg` (:35432, tables `boomi_orders`, `batch_orders`). It reused Homebrew MongoDB (:27017) and Homebrew Mailpit (:1025 / :8025) |
| Workflow API | settings changed via the app backend (`POST /api/v1/workflow-api/restart`), the same call the Settings card makes:<br>`slaPresetsDir = …/order-sync-demo/presets/sla`, `slaCheckIntervalSeconds = 15`, `triageEnabled = 1`, `transitionsDir = <kit>/transitions`.<br>Log: deadline timer on, reconciler every 15 s, transition rules installed for `order_sync_demo_v1`, `order-release-demo`, `service-desk-demo` |
| **To restore afterwards** | before this change, `slaPresetsDir` was `~/Documents/psense_projects/finance-ops-demo/src/shared/sla` and `transitionsDir` was not set |
| Leftovers | none: 0 demo tickets, 0 kit e-mails, no DLQ file. `reset_demo.sh` was not needed |

## Steps

| # | Act / step | Who | Result on 1.2.90 | Differs from runbook? |
|---|---|---|---|---|
| 1 | Launch `order-sync-demo` (Run ▸ Launch) | Nikhil | listener :18240, process API :8082, event bus :8889 up | — |
| 2 | Act 1: `1_send_order_ok.sh` | Claude | `status: success \| inserted [...]` (ORD-1001) | — |
| 3 | Act 2 step 0: `2_take_orders_db_down.sh` (11:20:03) | Claude | `orders-db is DOWN` | — |
| 4 | Act 2 steps 1–2: `3_send_order_fail.sh` | Claude | 14 s. `try: failed after retries → catch path`, `catch: Mail sent successfully`. Log: `Attempt 2/3 failed … Connection refused … Retrying in 2.09s`, then `All 3 retry attempts exhausted` | — (runbook says about 10 s) |
| 5 | Step 3: `4_show_dlq.sh` | Claude | one record: `error_type ServerSelectionTimeoutError`, `taxonomy L1B_DB_UNREACHABLE`, `failed_node mongodb_outbound`, the full ORD-1002 (Cascade Industrial Supply, 18750 USD) | — |
| 6 | Step 4: `5_show_email.sh` | Claude | Subject **"Order sync - PIPELINE Error Notification from TRY_CATCH"**, to integration-ops@demo.local, with the failed node, time and error | subject has "from TRY_CATCH" at the end |
| 7 | Step 5: the ticket (engine data) | Claude | `INTEGRATION_EXCEPTION`, **PENDING**, priority **7** (High), assigned `guest:demo.requester`, process `order-sync-demo`. Stored in Mongo db **`ticket_db`** (not `psense_demo` as the project's `engine_config` says). Triage 23.37 "low" (priority_weight + sla_urgency). SLA deadline = created + **2 min** (05:52:15 UTC) | **new:** history starts with a `ticket.created` row. `13_ticket_history.sh` prints nothing for it (it only prints rows with `status` or `note`) |
| 8 | Step 5b: live SLA | engine | **ESCALATED at 05:52:15.196 UTC, 0.06 s after the deadline.** History: `status.entered ESCALATED`, by **sla-monitor**, comment "SLA breach: resolution target missed (profile integration_exception, deadline …)". Triage re-scored **65.08 · medium** | **faster:** the runbook saw 2–14 s after the deadline. The deadline timer fires at the deadline, so the scene needs no waiting margin |
| 9 | Step 6.1: `6_bring_orders_db_up.sh` | Claude | `orders-db is UP`; ORD-1001 still in it | — |
| 10 | Step 6 D9: `6a_replay_quarantined.sh` | Claude | `ok: True \| status: replayed \| quarantine: True`; `orders-db: ORD-1001 — ORD-1002 NOT written`; `DLQ records: 1 (still 1) · alert e-mails: 1 (still 1)` | — (the same beat should also be clickable in Debug ▸ Timeline ▸ ↻ Replay) |
| 11 | Step 5 in the app: Tools ▸ Workflow ▸ ORD-1002 drawer | Nikhil | done; no differences reported | Debug ▸ Timeline replay buttons: not reported yet |
| 12 | Step 6.2: drawer **Origin ▸ ↻ Replay live** | Nikhil | ORD-1002 now in orders-db (`7_check_orders_db.sh`: ORD-1001 4200, ORD-1002 18750; DLQ 1, e-mails 1) | — |
| 13 | Step 6.4: drawer **Claim**, **Resolve** | Nikhil | ticket **COMPLETED**. History: `ticket.created` → `ESCALATED by sla-monitor` (+ the same text as a note) → `CLAIMED by guest:demo.requester` → `COMPLETED by guest:demo.requester` | **new** first row `ticket.created`. The replay itself is **not** a line in the ticket history; its audit lives in the replay audit (in memory, no replay store configured) |
| 14 | Step 6.5: `verify_clean_state.sh` | Claude | 4 × PASS: DLQ 1, e-mails 1, ORD-1001 ×1, ORD-1002 ×1 → **"CLEAN — one message, delivered once, one alert"** | — |

**Acts 1–2 on 1.2.90: green.** Episodes F, E2, E3 and E8 can be recorded on this build.

Script changes for recording:
- E3: no waiting margin is needed. The breach lands at the deadline, so the drawer shows ESCALATED the moment the 2 minutes are up.
- Don't say "the replay is on the ticket's record". Say "the replay is audited, with who asked for it". Better still, show the replay outcome (`replayed`) in the drawer.
- To print the new `ticket.created` row, `13_ticket_history.sh` needs a small fix, or show the drawer's History instead.

### Act 3: "your Boomi process, running here" (1 Dec, about 11:45–11:50)

| # | Step | Who | Result on 1.2.90 | Differs from runbook? |
|---|---|---|---|---|
| 15 | Stop the order-sync run; Explorer ▸ PROJECTS ▸ **Import from Boomi / Mule / Infor ION / BPMN / n8n** ▸ `order_sync_boomi_export.zip` ▸ **Create & Import** | Nikhil | project created as **`order_sync_bhoomi`** (git: `chore: scaffold order_sync_bhoomi`) | button "Create & Import". **Import report text not captured.** The project folder does not keep it, and the converter refuses to write a copy outside the projects folder. Read it aloud or screenshot it at the next import |
| 16 | The imported flow (files) | Claude | `Order_Sync`: listener `POST /orders` → Transformer **PASSTHROUGH** ("ERP order to DB row") → **TRY_CATCH** [try: **PostgreDBOutbound** INSERT `boomi_orders (id, total)`, password `${credential:Orders_DB__password}` · catch: **ConsoleLogger** ("Log failure") → **SMTPOutbound** to integration-ops@demo.local, subject "Order sync failed"]. 6 Boomi elements → 6 nodes | `flow_type` written as `WORKFLOW` |
| 17 | Run ▸ Launch | Nikhil | listener on **127.0.0.1:8000**, process API :8082. **The runtime took about 10 s to come up** after Launch (11:48:56 → 11:49:03); the first send landed before it was ready | wait for "Uvicorn running on …:8000" (or about 10 s) before sending |
| 18 | `8_boomi_orders.sh` | Claude | good order: `try path: INSERT 0 1`. Bad order: `catch path: {'status': 'Mail sent successfully'}`. Postgres: `BOOMI-1001\|4200`. Mailpit: **"Order sync failed - PIPELINE Error Notification from TRY_CATCH"** | — |
| 19 | Drag a **Task** node into the catch path (the "one drag" beat) | — | **not rehearsed yet** | do it on a copy (saving rewrites the flow, I-159) |
| 20 | Import report, captured from the converter (`POST :9001/api/v1/convert/boomi`, the dialog's own call), as project **`boomi_order_sync`** | Claude | **"Imported 'boomi_order_sync': 1/1 flow(s), 6/6 elements mapped (100.0%). Everything mapped — no items need review. 6 warning(s) to skim."** See the warnings below | the summary says "no items need review", yet the warnings are real work. **Say the warnings aloud** |

**The 6 import warnings (verbatim, 1.2.90):**
1. Boomi start 'Receive order' → HTTP listener POST /orders; confirm path/method.
2. Boomi map 'ERP order to DB row' (ERP Order to DB Row) → Transformer (passthrough); re-create the field mappings (and any map functions/scripts) in the editor.
3. Boomi database connector 'Insert order' → DB outbound (INSERT); Boomi encrypts passwords in exports — set the password in the connection.
4. db:insert in 'Order_Sync': no password in the <db:config>; emitted a CredentialStore reference ${credential:Orders_DB__password} — populate it (Vault on the AMC).
5. db:insert in 'Order_Sync': DB engine not recognised from the <db:config> connection; defaulted to PostgreSQL (verify SQL dialect).
6. flow 'Order_Sync': node 'Order_Sync__ERP_order_to_DB_row_2' config warning [script_path]: No script_path/script_inline/mapping_path — the Transformer will run as PASSTHROUGH (input forwarded unchanged). Add a script or mapping to shape the data.

The imported project's `src/config.json` has **no `workflow_client` / `engine_config`**; the kit's `order-sync-demo` has both. Step 21 tests what a Task node needs there.

**Act 3 on 1.2.90: green** (import → run → database row + e-mail).

For the take:
- Name the project **`boomi_order_sync`**. "bhoomi" would show on screen.
- Read the import report's warnings aloud; they are the honest list of what a person finishes.
- Rehearse the Task-node drag once before filming.

### To reset before a recording take

- `reset_demo.sh`. It removes the kit's tickets (only kit order ids) and the kit's e-mails, empties the DLQ file, and recreates orders-db and the Postgres rows.
- Then relaunch `order-sync-demo` in SCD and run Act 1 again (it opens the database connection Act 2 needs).

## Episode 2 run (1 Dec 2026, 14:13–14:31): order release with a person in the flow

Full record: `~/Movies/psense-vs-boomi/02-nobody-replied/run.md`. Captured by Claude in a hidden Chrome; Nikhil's SCD window untouched.

| # | Step | Result on 1.2.90 |
|---|---|---|
| 21 | Stop order-sync-demo, Launch order-release-demo (Run ▸ Run Flow ▸ Launch (all flows)) | listener :18250 up after 8 s |
| 22 | New SLA preset `order-release-demo/presets/sla/overlay.yaml` (profile `order_release`, 3 min, plus the kit's `integration_exception`); Workflow API `slaPresetsDir` pointed at it | profile matched: drawer "2m left · within · order_release" |
| 23 | ORD-2001 $240,000 / ORD-2002 $9,800 (kit data; ORD-2001 title "Approve release · …" for the drawer's Approve/Reject) | 202 waiting on await_release (0.66 s) / 200 written (0.02 s). Log: "DETACHED … this flow's other messages keep flowing" |
| 24 | Requester ▸ drawer ▸ Approve | **refused**: "actor role 'employee' not authorised for 'APPROVED' (… require one of ['manager'])"; still PENDING, no history row |
| 25 | Deadline | ESCALATED by sla-monitor at 14:26:24, 0.06 s after the deadline; triage 22.36 → 65.08 |
| 26 | Persona ▸ Manager (My Tasks header) ▸ note ▸ Approve | APPROVED by guest:demo.manager; flow resumed (`resumed_by=notification, waited 265.91s`); ORD-2001 written 14:27:50 |
| 27 | Persona back to Requester | done |

**Workflow API now:** `slaPresetsDir` = `~/Documents/psense_projects/order-release-demo/presets/sla` (changed from order-sync-demo's). The restore value at the top of this log is unchanged.

