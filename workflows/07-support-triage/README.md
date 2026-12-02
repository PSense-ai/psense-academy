# 07 · Customer support triage

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** `qwen2.5` (local, through Ollama), with `BAAI/bge-m3` for the help-article search

## What it does

A support email comes in. A local AI model decides what kind it is:
- a critical bug alerts the team in Slack
- a billing question becomes a ticket for a person
- a how-to question gets a draft reply, written only from your help articles

Nothing is ever emailed to the customer. A reply is a draft for a person to check. Every email ends as one case in MongoDB, which says what the model decided and what was done.

A second flow puts the help articles into a search index first. Nine short scripts (Transformer nodes) lay out the data between the steps. PSense nodes do the rest.

## What you need

- MongoDB, the Workflow API and Ollama with `qwen2.5` (see [setup](../setup/README.md)).
- The search model `BAAI/bge-m3` (about 2.3 GB). It is downloaded once, by itself, the first time it is used. Or point `EMBEDDING_MODEL` at a folder that already holds it.
- Slack, only for the critical-bug alert. Without it, everything else runs, and a critical bug waits for a person.
- Flows to launch:
  - `kb_index`, which puts the help articles into the search index.
  - `support_triage`, which sorts the emails.

The flows read these settings from the `ops-automations` project's `.env`. All of them are optional:

| Setting | Default | What it is for |
|---|---|---|
| `SLACK_WEBHOOK_URL` | none | your Slack incoming-webhook address, the whole address, starting `https://hooks.slack.com/services/`. Only for the critical-bug alert |
| `LLM_MODEL` | `qwen2.5:latest` | the Ollama model that sorts the email and writes the draft |
| `OLLAMA_HOST` | `http://localhost:11434` | where Ollama answers |
| `EMBEDDING_MODEL` | `BAAI/bge-m3` | the search model: a Hugging Face name, or a folder on your computer that holds it |
| `RAG_STORE_PATH` | the folder `rag_store` in the project folder | where the help-article index is kept. If you set it, use an absolute path, so both flows find the same index |

PSense reads `.env` when the flows start. After you change it, stop the flows and launch them again.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/kb_index/` | the flow that fills the search index (`POST /kb_article` with `{"doc_id", "title", "text"}`; `title` is optional) |
| `flows/support_triage/` | the flow that sorts the emails (`POST /support_email` with `{"from", "subject", "body"}`) |
| `test-files/help-articles/` | six help articles for Brightdesk, a made-up help desk product (`kb-001.json` to `kb-006.json`) |
| `test-files/emails/` | five sample emails: a how-to question, a question no article covers, a double charge, an outage, and a web form with no real address |
| `run_tests.py` | puts the six articles into the index, then sends the five emails, and prints the results |

## Run it

1. Copy both folders inside `flows/` (`kb_index` and `support_triage`) into your project's `src/flows/`, then **View ▸ Reload**.
2. Start the Workflow API (**Servers** tab). It keeps the billing tickets.
3. **Run ▸ Run Flow**, tick `kb_index` and `support_triage`, then **Launch (2)**. The listeners are ready about 20 to 30 seconds later.
4. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

The script sends the help articles first, then the emails. The first article takes longest, while the search model loads. The first time, it is also downloaded, which can take minutes.

## How it works

`kb_index`:

| Step | Node | Job |
|---|---|---|
| `kb_listener` | HTTP listener | takes one article. `doc_id` (2 to 64 letters, digits, `.`, `_` or `-`) and `text` (at least 50 characters) are required. Anything else is refused with 422 |
| `index_article` | RAG Index | cuts the text into pieces of 800 characters, turns them into vectors with `BAAI/bge-m3`, and stores them in the index `support_kb`. The same `doc_id` again replaces the article |

`support_triage`:

| Step | Node | Job |
|---|---|---|
| `support_listener` | HTTP listener | takes the email: `from` (an email address), `subject`, and `body` (at least 10 characters). Anything else is refused with 422 |
| `classify_email` | LLM node | the local model picks `critical_bug`, `billing` or `faq`, with a confidence and a reason |
| `set_category` | Expression | the label in lower case, or `other` when it is none of the three |
| `make_query` | Expression | the search text: the customer's own subject and words |
| `prepare_case` | Transformer | gives the email a case id (the same email always gets the same id), and notes whether a Slack address is set |
| `route_case` | Gate | one lane runs, by category: |
| ↳ `critical_bug`: `write_alert`, `slack_alert`, `alert_outcome` | Transformer, HTTP outbound, Transformer | a critical bug, when a Slack address is set. Writes the alert (sender, subject, the model's reason, case id) and posts it to Slack: `escalated`, or `alert_failed` when Slack refuses |
| ↳ `billing`: `write_ticket`, `raise_ticket`, `ticket_outcome` | Transformer, Task node, Transformer | lays out a `BILLING_QUERY` ticket with the email in its details, and raises it: `ticket_raised` with a `ticket_id`, or `ticket_failed` |
| ↳ `faq`: `draft_reply`, `draft_outcome` | LLM node (with search), Transformer | finds the three best help articles, and drafts a reply from them only. `draft_ready` when the best article scores 0.65 or more, otherwise `needs_human` |
| ↳ `other`: `no_action` | Transformer | everything else, including a critical bug with no Slack address: `needs_human` |
| `record_result` | Transformer | builds one case from the email and what its lane did. `sent_to_customer` is always `false` |
| `save_result` | MongoDB | stores the case, matched on its case id |
| `reply_case` | Transformer | the reply: case id, category, confidence, reason, action, status, draft, search hits and top score, ticket id, `sent_to_customer` |

## What you should see

Help articles:

| Case | Result |
|---|---|
| `kb-001.json` to `kb-006.json` | each one `chunks_added` 1, with its title. The first takes longest, while the search model loads |

Emails:

| Case | Result |
|---|---|
| `1-maya-export.json` (how do I export our ticket data?) | `faq`, `draft_ready`. The draft says Reports, date range, Export |
| `2-ravi-phone-system.json` (do you integrate with our phone system?) | `faq`, `needs_human`. No article covers it, and the draft says a colleague will follow up |
| `3-omar-double-charge.json` (charged twice this month) | `billing`, `ticket_raised`, with a `ticket_id`. No draft |
| `4-lena-outage.json` (nobody can log in) | `critical_bug`. Without Slack: `needs_human`. With Slack: `escalated`, and the alert appears in your channel |
| `5-broken-form.json` (`from` is `website-form`) | HTTP 422, refused by the schema. Nothing is stored, and the model is never asked |

The ticket is in **Tools ▸ Workflow**, named `Billing: Charged twice this month`, type `BILLING_QUERY`. Its **Details** show the email and the model's reason.

The model chooses the category, so an unusual email can land in a different lane. The reply's `reason` says why. The model also writes the drafts, so your wording will differ from ours.

## Things to know

- **Nothing is ever sent to the customer.** Every reply is a draft for a person to check. `sent_to_customer` is always `false`.
- **A draft is ready only when a help article really matches.** In our measurements, questions the articles cover scored 0.73 and up, and questions they do not cover scored 0.56 and down. The line is at 0.65. Below it, the case waits for a person (`needs_human`), and the draft invents nothing.
- **Index the help articles first.** Until they are in the index, every how-to question ends as `needs_human`. Sending an article again replaces it.
- **Money questions always go to a person**, as a ticket. No draft is written for them. The flow does not wait for the ticket: it is a to-do for a person. The ticket needs the Workflow API. When it is not running, the case is saved as `ticket_failed`.
- **Without Slack, the whole flow still runs.** The alert lane runs only when `SLACK_WEBHOOK_URL` starts with `https://hooks.slack.com/services/`. Otherwise a critical bug waits for a person (`needs_human`). When Slack refuses the address, the case is `alert_failed`, and nothing was posted.
- **This workflow reads the whole Slack address**, `SLACK_WEBHOOK_URL`. The daily digest reads only the part after `/services/`, `SLACK_WEBHOOK_PATH`. Both can be in the same `.env`. The address goes to the Slack step when the flow runs, so it is never saved in a node file. Never commit or share `.env`: the address lets anyone post to your channel.
- **Where things are stored:**
  - cases: MongoDB database `support_triage`, collection `support_cases` (not `ops_automations`). The case id comes from the sender, subject and body, so the same email sent twice updates its case. It does not create a second one.
  - billing tickets: `ticket_db.tickets`, through the Workflow API.
  - the help-article index `support_kb`: the folder `rag_store` in the project folder (or `RAG_STORE_PATH`).
- **The scripts are short.** Each of the nine Transformer scripts is under 30 lines and does one job. Each script is kept in three places that must stay the same: the script file, and two copies inside the node's JSON file. The **Script Editor** in PSense SCD keeps them in step when you click **Save**.
- **Do not click Apply Configuration on the gate `route_case`.** In 1.2.84, that rewrites a gate whose lanes were written as files. Edit the files instead, with the project closed in PSense SCD.
- **Memory:** `qwen2.5` stays loaded for 15 minutes after its last use (about 5 GB).

## Try it yourself

Write a seventh help article that answers the phone-system question (`kb-007.json`, with `doc_id` `kb-007`), and send it to `/kb_article`. Then send `2-ravi-phone-system.json` again, and compare its `kb_top_score` and `status` with the first run.
