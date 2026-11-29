# Set up once

Do this once. After it, every workflow in this repo runs the same way.

Everything runs on your own computer: PSense SCD, MongoDB and the local AI models. No cloud account is needed. Slack and LinkedIn are optional.

## What you need

| What | Version / detail | Used by |
|---|---|---|
| PSense SCD | **1.2.84** (the videos were made on this build) | all |
| MongoDB | on `localhost:27017`, no password | all |
| Workflow API | starts from inside PSense SCD (Servers tab) | orders, receipts, content publishing, support triage, invoicing, meeting to tasks (tickets) |
| Ollama | on `localhost:11434` | receipts, articles, content publishing, support triage, meeting to tasks |
| `qwen3-vl:4b-instruct` | the vision model that reads receipts | receipts |
| `qwen2.5` | the text model that writes and sorts text | articles, content publishing, support triage, meeting to tasks |
| `BAAI/bge-m3` | the search model for the help articles; it downloads by itself on first use (about 2.3 GB) | support triage |
| faster-whisper `large-v3` | the speech model, only for meeting recordings (about 3 GB, see [09](../09-meeting-to-tasks/README.md)) | meeting to tasks |
| A Slack incoming webhook | optional, for the alerts and summaries | lead capture, support triage, invoicing, meeting to tasks, database backup, digest |
| A LinkedIn app token | optional, to publish an approved post (see [06](../06-content-publishing/README.md)) | content publishing |
| Python 3 | only to run the `run_tests.py` scripts | all |

Pull the two models once:

```bash
ollama pull qwen3-vl:4b-instruct
```

```bash
ollama pull qwen2.5
```

The two models take about 9 GB of memory while they work. Run one AI workflow at a time on a 16 GB machine.

## Steps

### 1. Create the project

1. In PSense SCD, create a project named **`ops-automations`**.
2. Copy `workflows/setup/project/config.json` over the project's `src/config.json`.

The name matters. PSense gives the project the id `ops_automations_v1`, and the digest counts only the tickets that carry this id.

The config sets the ports the flows use:

| Port | Use |
|---|---|
| 8000 | the flows' web addresses |
| 8082 | the process API |
| 8888 | the Workflow API |

### 2. Add the flows

1. For each workflow you want, copy the folders inside its `flows/` folder into the project's `src/flows/`.
   - For example, `workflows/01-orders-and-stock/flows/order_fulfilment_v2` goes to `src/flows/order_fulfilment_v2`.
2. In PSense SCD, choose **View ▸ Reload**. The Run window lists flows that were added outside the editor only after a reload.

### 3. Settings in `.env`

1. Copy `workflows/setup/project/.env.example` to the project folder as `.env`.
2. Set `RECEIPT_INBOX` to the folder your receipt pictures are in (an absolute path).
3. Leave the Slack and LinkedIn lines out until you want those messages sent.
4. Workflows 05 to 10 read a few settings of their own. Each README lists them, and `.env.example` has them, commented out. Their Slack messages use the whole webhook address, `SLACK_WEBHOOK_URL`; the digest uses only the part after `/services/`, `SLACK_WEBHOOK_PATH`.

PSense reads `.env` when the flows start. After you change it, stop the flows and launch them again.

### 4. Start the Workflow API

**Servers** tab ▸ **Workflow API** ▸ ▷. The orders, receipt, content publishing, support triage, invoicing and meeting workflows raise their tickets through it.

### 5. Launch

1. Choose **Run ▸ Run Flow**.
2. Tick the flows of the workflow you want.
3. Click **Launch**.

Each workflow's README lists which flows to tick.

### 6. Send the test cases

Each workflow folder has a `run_tests.py`. Run it from that folder:

```bash
python3 run_tests.py
```

It sends every test case to `localhost:8000` and prints what came back. The workflow's README says what you should see.

## Where the results go

| Database | Collection | What is in it |
|---|---|---|
| `ops_automations` | `inventory` | stock per item |
| | `order_ledger` | one row per order |
| | `expense_ledger` | one row per receipt |
| | `digest_history` | one row per digest |
| | `content_assets` | one row per article |
| | `leads` | one row per email address (lead capture) |
| `content_repurpose` | `content_drafts` | one row per article for LinkedIn |
| `support_triage` | `support_cases` | one row per support email |
| `milestone_invoicing` | `invoices` | one row per invoice |
| `meeting_to_tasks` | `meeting_tasks` | one row per meeting, and one per action item |
| `database_backup` | `backup_log` | one row per backup |
| `ticket_db` | `tickets` | review tickets, approvals and meeting tasks. Read them in PSense SCD under **Tools ▸ Workflow** |

Two workflows also write files: support triage keeps its help-article index in the project's `rag_store` folder, and the database backup writes its files to `psense_backups` in your home folder (see their READMEs).

All data in this repo is made up: the shop, the customers, the receipts, the article, the leads, the support emails, the milestones and the meetings.
