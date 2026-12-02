# PSense learning notes: rules, research and video playbook

> **Internal working notes for Nikhil and Claude**, written 30 Nov 2026 from the repos in `~/Documents/GitHub`, the psense.ai website and the finished video series in `~/Movies/psense-n8n-series`. These notes are not learner material.
>
> Read §0 before every session on the course. When a fact here turns out to be wrong, fix it here, with the date.

---

## 0. Ground rules (read first)

**About PSense facts**

1. **Teach what runs in the app version the video names.** The course targets **PSense SCD 1.2.84** (see §3). Every claim in a video must have been seen working in that build: a run, a reply, a ticket, a file.
2. **Never claim what we have not run.** Two kinds of source must never become claims:
   - Website claims (563 nodes, 24 DB engines, Kubernetes) are marketing.
   - "Planned" and "placeholder" features are not shipped.

   In a video, say only what the run shows. The Boomi runbook's rule applies to everything we make: *never improvise, never claim what is not covered.*
3. **The flow files are the truth, not the canvas.** The canvas sometimes draws or saves wrongly (§12). Read `nodes/<step>.json` when unsure.
4. **Use the right name for each thing:**
   - **PSense SCD** means *Synapse Capsule Designer*, as on psense.ai.
     - The legacy README's "Smart Code Development" is retired. Do not use it.
     - "Synapse" is the product. "SCD" is the desktop app.
   - The scheduler's enum is spelled `SCHEDULAR` (sic). Keep that spelling in JSON, and say "scheduler" aloud.
5. **Where the repos disagree** (§10.3), the academy flows (`psense-academy/workflows`) win for video content, because they are tested on 1.2.84.

**About the videos**

6. **Videos split the work.** Nikhil drives SCD and records the screen with no voice. Claude does the rest: script, shot list, editing, voice, captions, titles, render and YouTube text. See §14.
7. **Plain-language style** applies to narration, captions and README text:
   - Short sentences, active voice, everyday words.
   - One idea per sentence.
   - No hype. No unexplained jargon.
8. **Privacy and on-screen hygiene:**
   - All data is made up.
   - No home-folder paths on screen: **Server Logs prints them** (I-157).
   - No real customer data, licence files, tokens, `.env` values or email addresses.

---

## 1. PSense in one page (from psense.ai, read 30 Nov 2026)

**Headline:** "Stop revenue loss due to gaps in systems". *Your systems, your paperwork, your approvals and your questions, working as one, on your own servers.*

**Positioning.** One Python-native runtime shows up as six products. It runs **on the customer's servers**: "PSense cloud doesn't exist", with zero subprocessors. That suits regulated and India-DPDP customers.

**Six products ("one nervous system").** They are listed below in three lanes: build, run and operate.

| Lane | Product | One line | What a learner meets |
|---|---|---|---|
| Build | **Synapse** (SCD) | "The IDE for every flow": visual, prompt-driven DAG design | the desktop app itself |
| Build | **Cortex Companion** | conversational copilot that builds and operates by talking (PCF = typed knowledge of every node) | the AI assistant column, Cortex Studio |
| Run | **Integ** | "Connect anything": every source is a node (HTTP, DBs, Kafka, files…) | listeners and outbounds |
| Run | **Pipelines** | "Pipelines that think": OCR, STT, vision, ETL, ML as nodes | the LLM, OCR and ETL nodes |
| Run | **Intelligent Workflows** | "Workflows with judgement": Task, Decision, Assignment, Approval, Escalation, SLA; one transition funnel, append-only audit | Task node, Tools ▸ Workflow |
| Operate | **Cerebra** | control plane, API gateway, K8s operator, Relay agent, on-prem | "Deploy to Cerebra…" |

**Shared by all six:** one message envelope (PSenseMessage), one event bus, one trace, one HITL surface, one audit trail.

**Customers named on the site:**
- **SSSPL** (Cummins dealer): CRM and field service, 430+ production processes.
- An engineering-works HR deployment (that is psense-hrms).
- GeoKiks, Infinia IT, Intellect, Uynite.
- Site total: "670+ processes in production".

**How they sell.** Pick one process, put a number on it, pilot it on your servers, then grow. Calls to action: *Request a demo* · *Request a 30-day desktop trial* (macOS Apple silicon, Windows x64).

**Website pages worth reusing:**

| Page | What it holds |
|---|---|
| `/platform` | architecture and capability matrix |
| `/developers/concepts` | the six primitives |
| `/docs/nodes` | node catalog: 563 nodes in 16 categories |
| `/docs/patterns` | pattern catalog |
| `/learn` | **the official curriculum: 8 tracks, 41 lessons, 3 published** (§15 maps our videos onto it) |

**Brand on the site:** Inter font, primary button `#4A2C96`, text `#363E4A`, page `#FAFAFA`. Brand guidelines (`psense-scd/docs/brand/brand-guidelines.md`): violet `#7B49FB`, aubergine `#1B1233`, Graphik. The video palette is in §14.6.

**Tone to copy:** concrete and honest. Examples: "We don't quote savings from other companies", "Status is shown honestly", and "'I don't know' when the answer isn't there".

---

## 2. The repos (`~/Documents/GitHub`)

| Repo | What it is | Use it for |
|---|---|---|
| **psense-academy** | public learner repo (github.com/PSense-ai/psense-academy). Holds the 4 "workflows that run a business", their notes and setup. | **video content source of truth** |
| psense-workflows | older, untracked copy of the academy; flow JSON identical | ignore |
| **psense-common** | contracts: `flow-spec/` (schemas, enums, topology rules), `node-sot/` (552-node registry lock and 555 node docs), `contracts/` | exact node facts and rules |
| **psense-runtime** | the Python engine (sdk, integ, node, pipelines, workflow…); `docs/workflow-engine/user-guide/01-20` (tickets/HITL) | how nodes behave |
| **psense-ide** | SCD desktop app (Electron, React + xyflow, Fastify BFF), v1.2.84. Guides: `ide/desktop/docs/guides/DEVELOPER-GUIDE.md` (best UI walkthrough), QA-GUIDE, DEVOPS-DESKTOP-GUIDE. Starter flows: `ide/scd-backend/templates/flow-gallery/` (10) | UI names, menus, templates |
| psense-platform | release manifest and build (`versions.yaml`, `build.yaml`; `versions.yaml` is stale) | packaging only |
| psense-scd | **retired** monorepo, history only. Its `docs/handover/` holds the video scripts, YouTube details, issue lists (I-153…I-172) and the brand guide. | past scripts and issue list |
| **psense-hrms** | SSSPL HRMS: 283 flows, React SPA + Express BFF + flows + payroll engine. **`hrm_flows/FLOW_AUTHORING_GUIDE.md`** is the best rules document. | production patterns, script transformers |
| **crm-ssspl** | SSSPL CRM: ~540 flows. **`docs/learning/flow-author-patterns-and-pitfalls.md`** has the "if you see X, suspect Y" table. | patterns, pitfalls |
| psense-erp | cooperative/agri ERP: 308 flows compiled by `tools/flowc`. Shape `HTTP > Validator > Transformer > BusinessFunction > Mongo`. `thoughts/shared/SLM_FLOW_AUTHORING_INSIGHTS_2026-08-02.md` is good teaching material. | DMN decisions, HITL shape |
| vendor-sync-spark | vendor invoice 3-way match demo: 18 flows, OCR, DMN, HITL. Env hygiene is weak, which makes it a good "before" example. | nested-box example (`Matching_Execute`) |
| claude-code-video-toolkit | Remotion-based video toolkit (Digital Samba, MIT) | alternative to HyperFrames; not used so far |
| `~/Downloads/demo-kit-beyond-boomi-20261011 2` | sales demo kit, "Beyond Boomi" (SCD 1.2.35): runbook, decks, 4 demo projects | sales story; not course material |

**Apps share one architecture:** browser → nginx → SPA (React) → BFF (Express, Keycloak sign-in, RBAC) → flows on the runtime (:5030) → MongoDB. Tickets and approvals go through the **Workflow API**, and only through it.

---

## 3. Versions (keep straight)

| Thing | Version | Note |
|---|---|---|
| **PSense SCD app (course target)** | **1.2.84** (tagged 11 Nov 2026) | loads 531 of 552 nodes. Pins runtime v1.2.57, cortex v1.7.48, common v1.3.27 |
| **PSense SCD installed on this Mac (1 Dec 2026)** | **1.2.90** (built 27 Nov, git `79083be89`) | probe: 485 ok / 63 error (licence-gated packs) / 4 missing driver of 552. The local `psense-ide` checkout is still 1.2.84. New recordings should name 1.2.90 (decision pending, see `PSENSE_VS_BOOMI_PLAN.md` §8) |
| psense-runtime latest tag | v1.2.63 | |
| HRMS/CRM runtime wheels | "1.2.91" | a different numbering (app release), not a runtime tag |
| psense-common checkout | v1.3.15 | behind: the runtime pins v1.3.30 |
| node-sot | 552 registry keys, 526 classes | the website says 563 |

On screen, the title card reads "Applies to PSense SCD 1.2.84".

---

## 4. Core concepts (the vocabulary every lesson uses)

From psense.ai `/developers/concepts`, confirmed in the code:

1. **Node.** The unit of work: listener, transformer, DB outbound, decision, LLM, task…
   - Fields: `node_name`, `node_type`, `node_nature`, `module_path` + `class_name`, `node_config`.
   - Lifecycle: initialize → start → process → stop → finalize.
2. **Message (PSenseMessage).** The envelope passed between nodes.
   - **`meta`**: flow control and trace ids.
   - **`data`**: holds **`proto_data`** (the payload, "the body") and **`proto_header`** (headers, `path_params`, `query_params`, a stash).
   - **`trace`**: per-node timings.
3. **Flow.** A DAG of nodes plus connections, in a folder. **A flow is linear**: one entry (listener or scheduler), one outgoing edge per node. Branching happens only inside containers.
4. **Process.** A project at runtime: `src/config.json` + `flows/`. It has one event bus, and the **Process API** (:8082) starts, stops and traces it.
5. **Container ("box").** A node that holds paths (mini-flows): Gate, Parallel Gate, For-Each, Try-Catch, While, Round-robin…
6. **Workflow (HITL).** A flow with human steps: Task (ticket), Human (wait), Assignment, Approval, Escalation, SLA.
   - Every ticket status change goes through **one funnel** in the Workflow API, with pre/post hooks and an append-only audit.
   - **Flows never write ticket state directly.**

**What a node sees:**
- A DB or HTTP node **replaces** `proto_data` with its own result (e.g. `{status, operation_result}`).
- To keep earlier data, do one of these:
  - put it in the **header** (`header_mapping` / `proto_header._stash`);
  - run it beside the DB call in a Parallel Gate with an empty path.

---

## 5. PSense SCD, the desktop app (1.2.84)

### 5.1 What runs where

| Service | Port | Starts |
|---|---|---|
| App backend (BFF) | 3001–3099 | at launch |
| Config API (node wizards, Test Connection) | 8200–8299 | at launch |
| AI flow builder (SLM) | 8086 | background |
| AI hub (PCF: Cortex Studio, Ask the Org) | 9001 | background, ~1 min |
| Flow runtime + **Process API** | **8082** | on Run |
| Event bus (WebSocket) | 8889 | on Run |
| **HTTP listener** (all flows of the project share it) | **8000** by default (`http_listener_config.http_port`) | on Run |
| **Workflow API** (tickets, My Tasks, SLA) | **8888** | **only when you press ▷ in the Servers tab**; needs MongoDB |
| MongoDB | 27017 | you start it |
| Ollama | 11434 | you start it |

Only one project runs at a time.

### 5.2 The screen, by name (use these exact labels in narration and callouts)

**Native macOS menu bar.** Mostly *not wired*. The items that work:
- **View ▸ Reload (⌘R)**
- **File ▸ Choose Projects Folder…**
- Toggle Developer Tools

**In-app menu bar** (inside the window):

| Menu | Items |
|---|---|
| **File** | Open Folder…, Recent, New Project…, Close Project, Save Flow (⌘S), Settings… |
| **Edit** | Undo/Redo, Find in Command Palette… (⌘K), Duplicate (⌘D), Delete |
| **View** | classic / conversation layout, Split/Focus/Peek (⌘⇧I), sidebar, bottom panel, **Servers panel**, zoom, Fit to Screen, Auto-Arrange, Mini Map, Compact/Standard nodes, Dark/Light |
| **Run** | **Run Flow (F5)**, **Stop Flow (⇧F5)**, **Validate Flow (⌘⇧V)** |
| **Tools** | OpenAPI Designer, ETL Ops, **Workflow**, Agent Runs, Query Workbench, DB Studio, ML Workbench, **Cortex Studio**, AMC Runtime, Local services ▸ …, AI setup… |
| **Help** | Command Palette, Keyboard Shortcuts (?), AI Builder Guide, **Node Documentation**, User Guides, About SCD |

**Left rail:** Explorer, **Node Palette**, Search, Source Control, OpenAPI, DB Studio, More tools, Workflow, Cortex Studio.

**Welcome view:** Open Folder…, New Project…, **Start from a Template**, Keyboard Shortcuts, Command Palette, Recent.

**Bottom panel tabs:** **Server Logs**, Shell, Problems, Debug, Monitor, Config, Flows, PCF, Workflow API, **Servers**. A Relevant / All toggle sits beside them.

**Project and flow:**
- **New project** opens the "Create New Project" dialog:
  - Types: Integration / API · Workflow · ETL · Enterprise AI Hub · App (flows + UI).
  - Name: max 20 alphanumeric characters.
  - Default location: `~/psense_projects`.
  - Creating it runs `git init` and makes the first commit.
- **New flow:** Name (starts with a letter), Description, Flow Type (Integration/ETL), Flow Nature.
- **Project settings:** Explorer right-click ▸ **Configure project** opens three tabs: Process wizard / Platform & IDE / JSON.
- **Explorer right-click on a flow:**
  - Run ▸ Run only this flow / with dependencies
  - New Flow, Configure, Edit config (JSON), Source Control, Download
  - **Deploy to Cerebra…**, Move to Trash…

**Canvas:**
- Drag a node from the **Node Palette**. Connect port to port.
- A box shows "Drop nodes here". A Try-Catch box shows "Drop Try flow here / Drop Catch flow here".
- Right-click on a node: Copy/Cut/Duplicate/Delete, Move to <path>, Remove from container.
- **Save** is blocked by validation errors, duplicate names, missing connections or cycles.
- Every save makes a git checkpoint (`canvas: save <flow>`).

**Configure a node:** select it to open the **Config** panel.
- Toggle **Wizard | Expert (JSON)**.
- Buttons: **Apply Configuration**, **Test Connection (Optional)**.
- "Open:" **Mapping Editor** (Script and Visual tabs) or **Script Editor**.
- Docs and "Learn more" open the node page.
- With no wizard you see "Configuration Wizard Unavailable" ▸ **Switch to Expert Mode**.

**Run a flow:**
1. Press **F5**. The app saves and validates first.
2. The **Run** dialog opens: tick flows ▸ **Launch (N)**.
3. Stop with **⇧F5**.

The Run dialog also offers Run configurations and per-launch env overrides.

**Servers tab:** ▷ next to **Workflow API**. "Cockpit ↗" opens its settings (DB, Redis, SLA presets).

**Tools ▸ Workflow ("Workflow · Tickets"):**
- My Tasks (To act / Claimable), Breached, SLA sort, Org fleet / This process.
- Click a ticket to open the drawer: Claim, Assign, Resolve, Escalate, Approve/Reject, Replay live, History.
- **Priority: 1 Low · 4 Medium · 7 High · 9 Critical** (a higher number is more urgent).

**Debugging:**
- Debug tab: Overview, Data Flow, Events, Timeline, Variables, Breakpoints.
- 🧪 **Simulate** offers 💡 Suggest input and 🧪 Fire.
- Breakpoints: right-click a node, during a debug session only.
- Timeline errors show the error code and a **How to fix** link.

**Built-in AI:**
- An assistant column with **Flow / App** scopes and modes **Chat · Build · Edit** (`/ask /build /edit /fire /logs`).
- The Build lane: describe it or upload a BRD → plan → **Accept & Generate** → Configure cards → **Open on canvas** / **Apply to project**.
- Chat is *not* grounded in the project.

**Starter templates** (Welcome ▸ Start from a Template), ready-made lesson seeds:
1. HTTP API → PostgreSQL
2. File pickup → MongoDB
3. Scheduled heartbeat
4. Kafka → MongoDB
5. HL7 v2 with ACK
6. PDF form intake
7. **Approval (human task)**
8. **LLM classify (qwen2.5)**
9. **TRY_CATCH dead-letter**
10. **PARALLEL fan-out**

**Logs:** `~/Library/Application Support/psense-scd-desktop/logs/main.log`

---

## 6. Flow files on disk

```
<project>/
  .env                                 secrets and switches (never committed; read when flows START)
  src/config.json                      the process: ports, bus, workflow client, engine config
  src/flows/<flow>/
    config/config.json                 flow_name (= folder name), flow_description, flow_type, flow_nature
    config/connections.json            {"connections":[{from_node,to_node,connection_name,connection_type:"link"}]}
    nodes/start_marker.json            reserved name
    nodes/<step>.json                  one file per node; file stem == node_name
    nodes/end_marker.json              reserved name
    nodes/<box>.json                   a container definition
    nodes/<box>/config/{config.json,result.json}
    nodes/<box>/<path>/config/{config.json,connections.json}   first edge leaves the BOX node
    nodes/<box>/<path>/nodes/*.json    incl. the path's own end_marker; no start_marker
    resources/schemas/*.json           listener schemas
    resources/<node>/scripts/script.py | mappings/mapping.json
  .psense/                             IDE state: run configs, layout positions
```

**Node file (SCD style):**

```json
{
  "id": "<uuid>",
  "node_name": "shape_order",
  "node_nature": "TRANSFORMER",
  "node_type": "TRANSFORMER",
  "module_path": "node.psense.transformer.transformer",
  "class_name": "Transformer",
  "node_config": { "...": "..." },
  "label": "shape_order"
}
```

- Containers also carry `"node_format": "subflow"`.
- **A container must not declare `"type": "CustomNode"`.** If it does, its paths load empty and the write never runs (HRMS L-N8).

**Process `src/config.json`** (academy `workflows/setup/project/config.json`):

| Key | What it holds |
|---|---|
| `process_id`, `process_name` | the process identity |
| `global_config.http_listener_config` | `{host_name, http_port: 8000}` |
| `process_api_config` | `{port: 8082}` |
| `bus_config` | `{event_bus_type: IN_MEMORY, protocol.port}` |
| `engine_config` | the ticket store: Mongo `ticket_db.tickets`, or named `pools` |
| `workflow_client` | `{binding: http, base_url: http://127.0.0.1:8888}` |

**Project id.** The project name gives the id: `ops-automations` becomes `ops_automations_v1` (`registered_process_id`). Ticket counts filter on that id.

---

## 7. Node reference (the teaching set)

**Node types:**
- `node_type`: MARKER, LISTENER, TRANSFORMER, OUTBOUND, SCHEDULAR, BUSINESS_FUNCTION, DECISION, GATE, OR_GATE, PARALLEL_GATE, FOR_EACH, TRY_CATCH, RESULT, TASK, HUMAN, PROCESS.
- Legacy values such as `HTTP_LISTENER` or `MONGODB_OUTBOUND` are **boot-fatal for the whole runtime**.

| Job | Node (class) | `module_path` | Key config |
|---|---|---|---|
| start / end | `Marker` | `sdk.psense.node.marker` | `{}`; names `start_marker`, `end_marker` |
| receive a request | `HTTPListener` (LISTENER / COMMUNICATION_PROTOCOL) | `node.psense.http.http_listener` | `operation {operation_name: "order_paid_v2", operation_type: "POST"}`; `optional_properties {port, schema_validation_enabled, response_timeout_seconds}`; `schema_path: resources/schemas/x.schema.json`. `:id` in the route → `proto_header.path_params`. Reply = `{"result": <final proto_data>}`; a schema failure gives **422** |
| run on a timer | `SchedulerNode` (SCHEDULAR) | `node.psense.scheduler.scheduler_node` | `schedule_type: cron/interval/daily/…`; `daily_config {times, timezone}` or `cron_expression`; **all at `node_config` root**, never under `operation`; `enabled` |
| reshape data | `Transformer` | `node.psense.transformer.transformer` | `mapping.data_mapping/header_mapping` (declarative) **or** `script_path`; `preserve_strings: true` |
| read / write MongoDB | `MongoDBOutbound` (OUTBOUND / DATA_PROTOCOL) | `node.psense.db.mongodb.db_outbound` | `optional_properties {connection_string, database, collection, upsert_default, return_updated_document}`; `operation {operation_type, data {filter, update, document, pipeline}, on_no_match}` |
| call HTTP / another flow | `HTTPOutbound` | `node.psense.http.http_outbound` | `optional_properties {host, port, ssl, timeout, retries}`; `operation {operation_type: POST, operation_name: "create_label"}`; **host + port + path, never `url`**. The previous body becomes the POST body |
| decide | `DecisionNode` (DECISION / UTILITY) | `node.psense.decision.decision_node` | `rule_engine: simple` (or `dmn` + `rule_file`); `output_shape: enrich`; `rules.rules[{id, action, conditions:[{field, operator, value}]}]`. Operators: eq, ne, lt, lte, gt, gte, in, contains, exists, regex, is_true, is_false. **It adds `decision`; it does not route** |
| route / repeat / catch | `ContainerNode` | `integ.psense.container.container` | see §7.1 |
| ticket for a person | `TaskNode` (TASK) | `workflow.psense.task_node` | `operation_type: CREATE_TICKET`; `engine_config {connection_string, db_name, collection_name}`; input fields: `ticket_type, ticket_name, label, status: PENDING, priority, tags, ticket_config, domain_payload` |
| wait for a person | `HumanNode` | — | parks on a ticket, resumes on a terminal status |
| AI read / write | `LLMNode` (PROCESS) | — | `operation_type: GENERATE` (also CLASSIFY, EXTRACT, JUDGE, EMBED, TOOL_LOOP); `operation_params {prompt_inline ({{ data.x }} Jinja), system_prompt, output_contract (JSON schema), retries, output_key, image_field}`; `optional_properties {provider: ollama, model, base_url, temperature, params {think, keep_alive, options.num_ctx}}` |
| call Python logic | `BusinessFunction` | `integ.psense.library.business_function` | `library {module_path, class_name, method}`, `binding {args_from_proto, result_to_proto}`, `resilience` |
| others met in apps | `SMTPOutbound`, `TelegramOutbound`, `KafkaOutbound`, `PostgreDBOutbound`, `AuthenticationNode` (JWT), `Validator`, `AssignmentNode`, `SLAMonitorNode`, `OCRNode` | | look up `psense-common/node-sot/docs/<Class>.md` |

**MongoDB operations.** FIND_ONE → `operation_result.document`; FIND_MANY (alias FIND) → `documents`; INSERT_ONE/MANY; UPDATE_ONE/MANY → `matched_count, modified_count` (+ `updated_document` when `return_updated_document`); UPSERT_MANY with `conflict_columns`; AGGREGATE → `documents`; COUNT; DELETE_ONE/MANY. Two things are not supported:
- `arrayFilters`.
- A pipeline as the UPDATE_ONE update in 1.2.84. Use AGGREGATE + `$merge` instead.

### 7.1 Containers ("boxes")

| Box | `node_type` | Runs | Canvas badge |
|---|---|---|---|
| **Gate** | `GATE` + `selection {mode: if_else, default_path}` | first path whose condition is true, else `default_path` | IF ELSE |
| Gate (all) | `GATE` (no if_else) | **all** truthy paths | (wrongly) IF ELSE, I-168 |
| Or-Gate | `OR_GATE` | first truthy path (put the catch-all `true` last) | |
| **Parallel Gate** | `PARALLEL_GATE` + `selection {mode: all_paths}` | every path at once | PARALLEL GATE |
| **For-Each** | `FOR_EACH` + `input_contract {iterate_path, expected_kind: list, on_empty: produce_empty_result}`, `records_per_batch: 1`, `iteration.on_item_error` | its one path once per item; **each item arrives as a list of one**, so start the path with a merge of `"[0]"` | FOR EACH |
| **Try-Catch** | `TRY_CATCH`, paths named `try` and `catch` | `try`; on failure `catch`. **A failed try returns both keys**, so check `'catch' in …` first | TRY CATCH |

- Paths: `operation.paths[{path_name, condition}]`.
- Result collector: `operation.return_type` = a `ResultNode` (`integ.psense.container.result`).
- **After a box, the data is keyed by path:** `record['<path>']['data']['proto_data']`.
- Pick the path that ran with a mapping (`… if 'rewrite' in record else …`).
- **Conditions:** JMESPath on the step's input:
  - `` decision == 'hold' ``
  - `` send == `true` && slack_switch == `true` ``
  - `` blurb_words < `40` || blurb_words > `70` ``

  Numbers and booleans go in back-ticks, text in single quotes. `` `true` `` means always: put it last.
- The legacy Python form (`proto_data.get('error') == True`) still works, with a deprecation warning. HRMS prefers it because some older local environments lacked `jmespath`.

---

## 8. The Transformer (most-used, most-abused node)

**Rule: a Transformer only reshapes.** No database, no HTTP, no decisions, no SLA or money maths, no auth. Target ≤30 lines; above 60 is a lint warning. Anything bigger becomes a node.

### 8.1 Declarative mapping (academy style, no code; what the videos teach)

```json
"mapping": {
  "data_mapping":   {"_type": "declarative", "mappings": [ ... ]},
  "header_mapping": {"_type": "declarative", "mappings": [{"target": "order", "compute": {"op": "merge", "args": ["$"]}}]}
}
```

| Entry | Does |
|---|---|
| `{"target": "$", "compute": {"op": "merge", "args": ["$"]}}` | keep the whole input (put it first) |
| `{"target": "x", "source": "a.b"}` | copy a field |
| `{"target": "x", "const": 9}` | a fixed value; `"${env:NAME:default}"` reads `.env` |
| `{"target": "x", "compute": {"op": "expr", "expr": "…"}}` | Python expression over `record` |
| `{"target": "lines[]", "source": "items[]", "each": [ … ]}` | map a list item by item |
| `"args": ["[0]"]`, `"args": ["request.data.proto_data"]` | merge from part of the input |

- Other ops: `concat, split, substring, regex, format, cast, lookup`.
- Entry options: `valueType`, `stdType` (email, phone, pan, gstin, ifsc, date), `onError` (skip / null / fail).
- **Every entry reads the step's input, not the entries above it.** To reuse a computed value, add a second mapping step.
- **A mapping cannot read the header**, only write it. MongoDB steps read it with `${header.x}`.
- **The expression sandbox allows only:** `datetime, timedelta, round, len, max, min, abs, int, float, str, bool, re, re_sub, re_search`.
  - **No** `sum, sorted, any, all, list, dict, range, zip, enumerate, isinstance`, and **no `strftime`**.
  - Comprehensions, `.get()`, `.split()` and `{**a}` work.
  - A failing expression gives **null** and a "degraded (null)" line in Server Logs.

### 8.2 Script mode (HRMS/CRM production style)

- `node_config.script_path` → `resources/<node>/scripts/script.py`.
- Only `input = {proto_data, proto_header}` and `output = {"body": None}` exist inside the script. **It must assign `output["body"]`.** A bare `def transform` returns nothing, unless `entrypoint: transform` is set.
- To set headers: `output["proto_header"] = {...}`. **Merge into a copy of the input header**, or `path_params` and `_stash` are lost.
- Before a DB node, return **only the bind payload** (`{document}`, `{filter, update}`, `{query, limit}`), never the whole envelope.
- Default `isolation: in_process` (full Python, no sandbox). `isolation: host` runs in a separate killable process.
- **`preserve_strings: true`** must sit at the `node_config` root, on every Transformer. Without it, digit strings ("560001", phone numbers) are saved as **ints**.

---

## 9. Templates and placeholders (cheat sheet)

| Syntax | Where | Means |
|---|---|---|
| `${input.x}` | MongoDB filter/update/document, other DB/outbound slots | field of the step's input. A whole token keeps its type (a list stays a list) |
| `${header.x.y}` | same | field of the message header |
| `"{{a.b}}"` | inside an AGGREGATE pipeline (legacy) | field of the input, as text |
| `{{ data.x }}` | LLM prompts, SMTP templates (Jinja) | field of the input |
| `${env:NAME:default}`, `${VAR:default}` | any node setting | `.env` / environment, **read when the flow starts**; `"true"/"false"` become booleans (I-171) |
| `${config:ns.key}` | ERP business config | variant config per org |
| `:id` | HTTP listener route | → `proto_header.path_params.id` |
| `{id}` | HTTP outbound path | filled from `path_params` |
| `` x == `1` `` | box conditions | JMESPath |

---

## 10. The rules

### 10.1 Golden rules for building flows

1. **One job, one node.** Give each job to the node made for it:

   | Job | Node |
   |---|---|
   | receive | listener + JSON schema |
   | reshape | mapping |
   | read, write, count, add up | MongoDB |
   | decide | Decision or Gate |
   | repeat | For-Each |
   | survive a failure | Try-Catch |
   | ask a person | Task |
   | read or write text, read pictures | LLM |
   | timer | Scheduler |

2. **Database access only through DB nodes.** Never `pymongo` / `MongoClient` in a script.
3. **Ticket and workflow state only through the Workflow API.** Never write ticket collections from a flow.
4. **No secrets or connection strings in flow files.** Use `${env:VAR}` or `${HRM_MONGO_URI:mongodb://localhost:27017}`. Secrets go in `.env`, which is never committed.
5. **One outgoing edge per node.** Branch only with a container. `connections.json` has no `condition` key: with two edges from one node, **the last one silently wins**.
6. **Every file in `nodes/` must be wired.** One bad flow (an orphan node, a bad enum) **stops the whole runtime from booting**, not just that flow.
7. **Validation errors must not reach a DB node.** Gate them away first. Otherwise the error envelope is inserted as a document and the caller gets HTTP 200. An ungated update with a missing filter once hit the first document in the collection.
8. **After a DB node, strip `operation_result`** before the next DB node binds `${input.*}`. Carry what you need in the header.
9. **Exact maths happens in MongoDB.** Use `$toDecimal`, then `$round` at the end. Never do maths in a float formula, and **never ask the AI to calculate**.
10. **The AI only writes, and plain nodes check what it writes:**
    - quotes word for word
    - word counts
    - sums against the printed total

    A person reviews what no node can check (is the summary true?).
11. **Read the reply back from what was saved** (`return_updated_document`), so the caller sees the truth.
12. **Guard state changes in the filter.** `require_status`, `{"stock": {"$gte": qty}}` and `{"applied_orders": {"$ne": order_id}}` make a stale or duplicate request match 0 documents, which is safe and idempotent.
13. **Every write needs an idempotency key.** Test it by replaying the same request.
14. **A gate fails closed.** Always give a catch-all / `default_path` that goes to review or escalation.
15. **Copy a working sibling flow, then change only what you must.** Don't improvise the JSON contract.
16. **Scheduled flows must handle a tick that finds nothing.**

### 10.2 Naming

| Convention | Used in |
|---|---|
| Step names: **≥ 5 characters**, start with a letter, unique in the flow, `[A-Za-z0-9_-]`. The editor refuses to save otherwise (markers exempt) | SCD |
| File stem == `node_name` | all |
| Flow folder == `flow_name` | all |
| Academy flows: snake_case verbs (`shape_order`, `check_stock`, `take_line`, `raise_take_review`) with a version suffix (`_v2`) | academy |
| HRMS/CRM flows: `Entity_Action` in PascalCase (`LeaveRequest_Approve`, `Holiday_Create`); fixed node names (`http_listener`, `transformer`, `mongodb_insert`) | HRMS, CRM |
| ERP flows: module prefix, snake_case (`dp_deposit`, `trd_convert`) | ERP |
| Reserved: `start_marker`, `end_marker`, `result_node`; Try-Catch paths `try` / `catch` | all |

### 10.3 Where sources disagree (settled)

| Topic | Academy / SCD 1.2.84 | HRMS / CRM / ERP | What we teach |
|---|---|---|---|
| Transformer | declarative mapping, no scripts | Python scripts + shared builders | **Mapping first.** Scripts in a later lesson, as "when a mapping can't" (and prefer another node) |
| Box conditions | JMESPath | Python subset | **JMESPath** (canonical; the Python form is deprecated) |
| Decision node | at the **top level**, then a Gate routes on `decision` (inside a box it loads no rules: I-161) | "only meaningful inside a container" | **Decide at the top level, branch inside a Gate.** Both sources agree it never routes by itself |
| Listener config | `operation_name` + project port 8000 | `routes` + port 5030 in `optional_properties` | the SCD style |
| PARALLEL_GATE | works (used in 5 places) | enum lists it as "placeholder" | it runs in 1.2.84; academy uses it |
| SCD expansion | Synapse Capsule Designer | (legacy README: Smart Code Development) | **Synapse Capsule Designer** |

---

## 11. Patterns (each one is a lesson)

| Pattern | Shape | Live example |
|---|---|---|
| API → database (CRUD) | `start → listener → mapping → MongoDB → end` | HRMS `LeaveRequest_Submit`, CRM `Assets_Create` |
| Validate then write | `listener (schema) → mapping → OR_GATE{reject: error emitter · ok: DB write} → respond → end` | HRMS `Permission_Approve` |
| Keep the request beside a DB answer | Parallel Gate with an empty path + a DB path | academy `check_stock`, `gather` |
| Facts → decision → route | mappings → Decision (top level) → Gate on `decision` | academy `decide` → `route_order` |
| Guarded update (all-or-nothing, once) | UPDATE_ONE whose filter is the guard, `on_no_match: not_found` | academy `take_line` |
| For each item | For-Each, path starts with merge `"[0]"` | academy `take_stock`, `each_section` |
| Survive a failing call | Try-Catch around HTTP outbound; catch raises a ticket | academy `ship_label`, `post_slack` |
| Ticket for a person | mapping lays out the ticket → TaskNode CREATE_TICKET | academy `take_ticket` → `raise_take_review` |
| Exact sums | AGGREGATE with `$toDecimal`, `$sum`, `$round`; `$merge` to write back | academy `check_sums`, `add_total` |
| AI writes, nodes check | LLM (output_contract) → mapping checks → Gate rewrite once | academy `write_assets` → `count_words` → `fix_blurb` |
| Timer | Scheduler → (HTTP outbound to the flow) | academy `digest_schedule_v2`, HRMS `CompOff_Lapse_Monitor` |
| Flow → flow | HTTP outbound to `127.0.0.1:<port>/<route>` (there is no sub-flow node) | HRMS `Notification_Dispatch_Entry` |
| Multi-write | build → insert → carry (stash id) → build → insert; parent first | CRM `SSSPL_Allocation_Create` |
| DMN + HITL | Validator → BF assess → Gate{approved · escalated: Task → Human → BF} | ERP `trd_convert`, vendor-sync `Matching_Execute` |
| Follow-up / escalation monitor | Scheduler (env switch) → read open records → decide who is due → upsert a notice keyed `monitor:ticket:level` → Gate on new → send → note / mark sent | HRMS `Helpdesk_SLA_Monitor`; CRM `AMCBilling_DueDateMonitor`; episode 5 `escalation_ladder` (EscalationDispatcher + `shared/escalations/overlay.yaml`) |

---

## 12. Known issues in 1.2.84 and symptom → fix

**Known issues (from `psense-scd/docs/handover/2026-11-26-psense-issues-I153-I172.md`):**

| Id | Issue | What to do |
|---|---|---|
| I-172 | Run window uses a stale flow list | **View ▸ Reload** before Run; check the **Launch (N)** count |
| I-159 | Moving, expanding or collapsing a box **saves and rewrites the whole flow** | record from a copy of the project; restore files after |
| I-166 | Boxes nested 3 deep draw badly | show briefly, say so, then draw it as a diagram |
| I-167 | Names under 5 letters refused | name steps properly |
| I-168 | an all-paths GATE is badged IF ELSE | — |
| I-170 | Mapping Editor opens empty for a mapping kept in the node file | show **Expert (JSON)** instead |
| I-161 | Decision node inside a box answers `escalate` for everything | top level |
| I-171 | `.env` "true" becomes a boolean | compare with `` `true` `` |
| I-163/169 | no `sum/any/all/sorted/strftime` in mappings | — |
| I-157 | Server Logs prints the home-folder path | **keep Server Logs off camera** |
| I-160 | ticket priority looks backwards | 9 = Critical |
| I-153 | Windows-made flows have `\` in script paths | — |
| — | "Apply Configuration" on a gate or loop rewrites the node | — |
| — | Steps inside a gate don't open on double-click | — |

**Symptom → cause → fix:**

| Symptom | Cause | Fix |
|---|---|---|
| A copied-in flow is missing from Run | stale list | View ▸ Reload |
| `404` from `localhost:8000/...` | flow not launched | Stop, Run, tick it |
| `422 does not conform to schema` | request vs schema | read `errors` |
| Field comes out `null` | expression failed | Server Logs "degraded (null)"; check §8.1 functions |
| No ticket / ticket failed | Workflow API not started | Servers ▸ Workflow API ▷ |
| Second branch never runs | two edges from one node | use a container |
| Runtime refuses to boot | legacy enum / orphan node / bad JSON in **any** flow | preflight, fix that flow |
| Container returns 200 but nothing written | container declares `"type"` | remove it |
| `employee_code` saved as int | missing `preserve_strings` | add it |
| Transformer edit not applied | stale `__pycache__` or flows load once at start | restart flows |
| AI step takes minutes | model swapping (16 GB Mac) | one AI workflow at a time; close the AI chat panel |
| Port 8000 in use | another project running | stop it |

---

### 12b. Found on 1.2.90 (2 Dec 2026, by testing)

| Symptom | Cause / fix |
|---|---|
| Inside FOR_EACH, `record[0]` in a mapping expression is null; the engine sees an empty ticket | the data side gets the item itself: start with merge `"$"`. The header side still reads a list of one (merge `"[0]"`) |
| A "tell once" gate never fires after an upsert | MongoDB UPDATE_ONE with `return_updated_document: true` runs find_one_and_update and reports `matched_count: 1` even for a new record. Use plain counts (`matched_count == 0`, `upserted_id`), then FIND_ONE the new record |
| SMTP: "Template file not found" for a template in the flow folder | a bare `template_path` resolves from the SMTP step's own folder (inside containers, the path folder). Production also uses names resolved from `shared/templates` |
| Escalation chains in `src/shared/escalations` are ignored | the Workflow API never gets `PSENSE_ESCALATIONS_ROOT`. The EscalationDispatcher node reads the runtime's environment: set it in Run ▸ Run Flow ▸ Environment overrides (per launch) |
| Expanding a box on the canvas makes the tab "dirty", then the editor **auto-saves** and rewrites the flow (steps embedded in the box file, new ids, mappings moved to `resources/<node>/mappings/mapping.json`) | don't expand boxes in a generated flow you want to keep as written; capture from a copy, or regenerate afterwards (I-159 family) |
| SCD refuses to run: `LANE_CALL_SENDS_WRITE_REPLY` | an HTTP call right after a DB write would send the write's reply as its body: reorder, or add a mapping that builds the body |
| Decision node with `rule_engine: dmn` (episode 6) | it adds `_decision`: `decision` (output 1), `reason` (output 2), `rule_id`, `rule_matched`, `dmn_outputs`. Hit policies FIRST / RULE ORDER / ANY stop at the first row. Cells: `-`, `"text"`, `"a","b"`, `not(…)`, `[a..b]`, `< <= > >= =` (number or another input). No row fits → `escalate`, "No matching DMN rule"; a value a row needs is missing → "Could not decide …, so a person decides". Route with a Gate on `_decision.decision`. With `domain_mode: generic` outcome names are free. Keep `ticket_id` / `ticket_type` / `ticket_nature` out of the message at the Decision node, or it takes the ticket path |
| A changed SLA preset has no effect | the Workflow API caches the composed SLA presets: Workflow API card ▸ **Apply & Restart** (or `POST :3001/api/v1/workflow-api/restart` with the overrides). Layers by specificity: core 0 · industry (leaf) 1 · platform overlay 2 · project (`slaPresetsDir`) 3 · org 4 (most specific wins). A profile is picked by `applies_to` (priority, ticket_type). New tickets get `current_sla_state` {profile, deadline_at}; at the deadline the reconciler runs `_core.yaml`'s breach actions (ESCALATED by sla-monitor + reason). Tested episode 7 |
| Pasting into SCD's code editor from a script | SCD's Monaco uses an EditContext element (`div.native-edit-context`), not a textarea, and `window.monaco` isn't exposed: dispatch a `ClipboardEvent('paste')` with a `DataTransfer` on the focused element (episode 7 `cap.py paste`) |
| A changed `.dmn` has no effect | the Decision node reads the table when the flow starts: relaunch (Run ▸ Run Flow ▸ Launch) |
| DMN editor shows "Request failed with status code 404" | **SCD 1.2.90 bug:** the editor reads `fs?path=src/…` through the src-relative API (`src/src/…`); the text editor is fine. Reported in `~/Movies/psense-vs-boomi/06-rules-not-yes-no/run.md` |
| After Save in the DMN editor, rule ids are `Rule_1…` | the editor rewrites the XML: rule ids renumbered, output `name`s and comments dropped (cells, labels, descriptions, hit policy kept). Don't rely on rule ids surviving an edit; it expects the `http://www.omg.org/spec/DMN/20191111/MODEL/` namespace |
| A mapping expression returns null | the sandbox has only abs, bool, datetime, float, int, len, max, min, re, re_search, re_sub, round, str, timedelta (no `isinstance`); method calls such as `'{:,}'.format(x)` work. A failing expression gives null, and a Task node then refuses a null `ticket_name` |
| Each DB step replaces the message body with its `operation_result` | carry what later steps need in the header (`header_mapping` merge "$"); Mongo steps read it as `${header.x}`. To keep a whole order through lookups, upsert it into a log keyed by its number and read it back (episode 6 `log_receipt` / `read_receipt`) |
| A ticket step fails "Workflow API … cannot be reached" | the Workflow API stopped (e.g. after an overnight restart): check `GET :3001/api/v1/workflow-api/status`, restart with the saved settings |

## 13. Existing material to reuse

**Learner repo:** `psense-academy/workflows/`. Four workflows, each with README, flows, test files and `run_tests.py`, plus `notes/01-08` and `setup/`. Every workflow README uses the same 8 sections. Learner docs keep that structure.

**Finished series** (`~/Movies/psense-n8n-series/`), "Workflows that run a business", 1.2.84:
- Folders: `06-article-atomizer`, `07-orders-and-stock`, `07b-orders-and-stock-nodes`, `08-receipt-to-ledger`, `08b-…-nodes`, `09-daily-digest`, `thumbnails/`.
- Posting order: 07b → 08b → 09 → 06. Unlisted first.
- YouTube text: `psense-scd/docs/handover/2026-11-26-youtube-details-n8n-series.md`.

**Older scripts and cue cards** (Finance Ops on SAP, Beyond Boomi): `psense-scd/docs/handover/2026-10-*`, `2026-11-0*`.

**Positioning:**
- Sales playbook: `psense-scd/docs/for-sales/PSense-Sales-Playbook.md`.
- Competitor notes, incl. "what we must not claim": `…/2026-10-16-competitive-comparison-n8n-pega-mulesoft.md`.

**Good longer reads for lesson scripts:**
- `psense-ide/ide/desktop/docs/guides/DEVELOPER-GUIDE.md`
- `psense-runtime/docs/workflow-engine/user-guide/` (chapters 02, 10, 14)
- `crm-ssspl/docs/learning/flow-author-patterns-and-pitfalls.md`
- `psense-hrms/hrm_flows/FLOW_AUTHORING_GUIDE.md`

**Stale, do not use:**
- `psense-ide/ide/desktop/docs/USER_GUIDE.md`
- `psense-scd/docs/for-end-users/user-guide.md`
- `psense-platform/versions.yaml`
- `psense-ide/wheel-manifest.json`

---

## 14. Video production playbook

### 14.1 Who does what

| Nikhil | Claude |
|---|---|
| keeps SCD, MongoDB, Ollama and the Workflow API running | writes `SCRIPT.md` (scene table) and a **shot list** before recording |
| records the screen, **no voice**, one clip per shot | reviews the raw clips: frames, timings, what is on screen |
| sends the replies and tickets the script needs (or runs `run_tests.py`) | cuts dead time, speeds up waits, zooms and pans onto the action |
| approves the script, the review draft and the final | voice, word-timed captions, title and chapter cards, callouts, music, mix |
| uploads to YouTube | thumbnail, YouTube title, description and chapters |

### 14.2 Recording guide for Nikhil

**Before recording:**
- Use a **copy** of the project (I-159).
- View ▸ Reload, then launch only the flows the lesson needs.
- Start the Workflow API if tickets appear.
- Close the AI chat panel (memory), Slack, mail and notifications (Focus / Do Not Disturb). Hide desktop icons.
- **Keep Server Logs off camera**: it prints your home folder.
- Pick **one theme** (Light or Dark) for the whole series.
- Use the same window size every time.

**Capture settings:**
- The SCD window at **1920×1080**: a display at "looks like 1920×1080", or the window sized to it. 30 fps (60 is fine).
- macOS **⌘⇧5 ▸ Record Selected Portion**, Options ▸ **Show Mouse Clicks**, microphone **None**.
- A higher resolution is fine (Retina gives 2×). Claude scales and zooms.

**How to move:**
- Move the mouse slowly and straight to the target.
- **Pause ~2 s after every click** and after every result appears.
- Hover on the thing being explained for 1–2 s.
- Scroll slowly. Do not drag the canvas from a box: dragging a box saves the flow (I-159).
- On a mistake: stop moving for 3 s, then redo the step in the same clip. Claude cuts it.

**Files:**
- Save one clip per shot as `L<lesson>-s<scene>-t<take>.mov` (e.g. `L04-s05-t1.mov`).
- Put them in `~/Movies/psense-academy/<lesson-folder>/raw/`.
- Add one line per clip to `raw/NOTES.md` ("good", "use the second half").

### 14.3 Claude's pipeline

**Tools on this Mac:**

| Tool | Use |
|---|---|
| ffmpeg 8.1 / ffprobe | cutting, freeze detection, scaling |
| whisper-cli (whisper.cpp) | word timings |
| **HyperFrames 0.9.104** | HTML compositions → MP4. Skills: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` |
| macOS `say` | rough drafts only |
| local **Kokoro** voice **`af_heart`** | **final voice**, as decided for the series on 29 Nov |

**Steps:**

1. **Script first.** `SCRIPT.md` is a table: `# | Narration | Visual | Source`. Every number or claim cites the run or file it comes from.
2. **Shot list**, derived from the script: exact clicks, what must be visible, how long to hold.
3. **Raw review:**
   - `ffprobe` each clip.
   - Contact sheets of frames.
   - `freezedetect` / `mpdecimate` to find idle stretches.
   - Note the timecodes of each action.
4. **Voice:**
   - One `narration/sNN.txt` per scene.
   - **Respell hard names in the voice text only**: "Oh-lama" (Ollama), "Kwen" (Qwen), "dot E N V" (.env). Add new ones here as found.
   - Render with Kokoro `af_heart`, scene by scene → `assets/voice/sNN.wav`.
5. **Word timings:**
   - Transcribe each scene → `assets/words/sNN.json`.
   - Captions keep the **script's spelling** and take the transcript's timing (difflib alignment, as in `07b/source/build.py`).
6. **Build:**
   - A generator script (`source/build.py`) writes the HyperFrames project: `video/index.html` + `compositions/sNN.html` + `captions.html`.
   - Scene length = lead 0.45 s + voice + tail 0.8 s (+ extra hold where needed).
   - Screen clips get zoom and pan onto the action, highlight boxes and step labels.
7. **Render** a review draft → `out/<name>-review-draft.mp4`. Nikhil reviews it, then Claude fixes and renders the final, `out/<name>.mp4`.
   - Loudness about −14 LUFS for YouTube.
   - Check frames at each scene cut before saying "done".
8. **Deliverables:**
   - `video/out-text/captions.srt`, `transcript.txt`, `chapters.txt`
   - a 1280×720 thumbnail (each pill states a fact from that video's own run)
   - the YouTube block

### 14.4 Folder per video (same as the finished series)

```
~/Movies/psense-academy/<NN-slug>/
  SCRIPT.md          scene plan
  run.md             the recording run: date, build, steps, what appeared, which clip
  raw/               Nikhil's clips + NOTES.md
  captures/          stills (2x PNG) when a still is better than motion
  source/            build.py, helpers (captions.json = caption text per scene)
  video/             HyperFrames project (narration/, assets/{voice,words,img,clips}, compositions/, out-text/)
  out/               review draft and final MP4, render.log
```

### 14.5 Script and style rules

- **Opening:**
  - PSense logo title.
  - "What it does" in 1–2 sentences.
  - "Who it is for / what you need": "PSense SCD 1.2.84 and MongoDB".
- **Closing:**
  - Recap.
  - **"Try it yourself"**: one small change to try.
  - **"Next: …"**.
- **Length** about 3–4 minutes per workflow video. Short concept lessons are about 2–3 minutes.
- **One scene = one idea.** Each scene is 1–4 short sentences of narration, about 150 words per minute.
- **Say what the viewer sees, as it appears:**
  - Use exact UI labels ("Run ▸ Run Flow", "Expert (JSON)", "Tools ▸ Workflow").
  - Say node names as written (`shape_order` → "shape order").
- **Be honest on screen.** If the canvas draws something wrongly, show it, say so in one sentence, then show it clearly (diagram or JSON). That is what we did for I-166.
- **Only real runs.** Results shown come from replies, tickets and documents captured on the day. Note them in `run.md`.
- The **YouTube description** ends with the GitHub folder link, then "Start with one process, your data, your servers: https://psense.ai", then the hashtags.

### 14.6 Video look (continuity with the finished series)

| Name | Colour |
|---|---|
| ground (aubergine) | `#1B1233` |
| card | `#241A40` |
| ink | `#F3F1FA` |
| deep violet | `#4A2C97` |
| violet | `#7B49FB` (hover / dark `#9B78FF`) |
| magenta | `#C24FC0` (`#D877D2`) |
| green (OK) | `#1E8E5A` |
| amber (warning) | `#B4741A` |

- Fonts: **Inter** for text, **JetBrains Mono** for code and JSON.
- Frame: 1920×1080, 30 fps, H.264 + AAC.
- Title card line: "Applies to PSense SCD 1.2.84".

---

## 15. Proposed course plan (mapped to psense.ai/learn)

The site's curriculum lists these lessons as planned or drafting, so our videos can fill them. Series A comes first ("How to use SCD, nodes, how to build flows, the rules"). The four finished workflow videos act as the "projects" series.

| # | Lesson | Shows | psense.ai/learn slot |
|---|---|---|---|
| A1 | What is PSense? | 6 products, 1 runtime, your servers (motion graphics, no SCD) | Fundamentals: "What is PSense?" (planned, video) |
| A2 | A tour of PSense SCD | Welcome, new project, Explorer, Node Palette, canvas, Config panel (Wizard / Expert), bottom panel, Run, Servers, Tools ▸ Workflow | Synapse: "Synapse Capsule Designer, a tour" (planned, video) |
| A3 | Five words to know | node, message (proto_data / header), flow, container, workflow; project = process | Fundamentals: "The five primitives" |
| A4 | Your first flow: an API that saves to MongoDB | listener + schema → mapping → MongoDB → reply read back; Run, curl, 422 | Synapse: "Build an API from a database with SCD" (drafting) |
| A5 | Mappings: shaping data with no code | merge, source, const, expr, each; what a Transformer must not do; the "degraded (null)" trap | Transformer track: 101 + "What belongs in a Transformer" |
| A6 | MongoDB steps | FIND / UPDATE / AGGREGATE, `${input}` / `${header}`, guarded update, exact decimals | Integ: "DB outbound binding" |
| A7 | Boxes: Gate, Parallel Gate, For-Each, Try-Catch | one small flow per box; reading a box's output | Containers track |
| A8 | Decisions | Decision node rules → Gate on `decision`; top-level rule | HITL: "DecisionNode" (drafting) |
| A9 | Tickets for a person | Task node, Workflow API, Tools ▸ Workflow, priority | HITL: "TaskNode" |
| A10 | Timers, settings and `.env` | Scheduler, `${env:…}`, restart after a change | — |
| A11 | AI steps with a local model | LLM node, output_contract, check what it writes | Integ/Pipelines |
| A12 | When it doesn't work | Validate, Problems, Debug / Simulate, the symptom table | (debug) |

**Suggested first recording: A2 (the tour).** It needs no new flows, and it teaches every UI label the later lessons use.

---

## 15b. Second series: PSense vs Boomi

The plan is in **`PSENSE_VS_BOOMI_PLAN.md`**:
- a flagship video (the 2 am order failure) and 11 feature episodes: import, a person owns it, SLA, escalation matrix, presets, rules/DMN, documents, replay, maker-checker, coexistence, and an optional "ask in plain words";
- Boomi facts from Boomi's own docs, with links (Appendix A);
- what changed in the app since the demo kit (1.2.35 → 1.2.90).

The demo kit lives in `~/Downloads/demo-kit-beyond-boomi-20261011 2/`. Its `RUNBOOK.md` gives Say / Do / Expect for every step; §5 and §10 say what may and may not be claimed.

## 16. Open questions

- **Theme:** Light or Dark for all recordings?
- **Voice:** keep Kokoro `af_heart` for continuity? An Indian-English voice was also suggested (`say` has "Aman" en_IN, but its quality is low).
- **Publishing:** does this file stay out of the public academy repo? It contains internal issue ids and paths. If so, add `PSENSE_LEARNING.md` to `.gitignore` or move it.
- **Workspace:** a fresh demo project per lesson, or `ops-automations` throughout?
- **Builds:** confirm 1.2.84 stays the target, or whether a newer DMG is due before recording.
