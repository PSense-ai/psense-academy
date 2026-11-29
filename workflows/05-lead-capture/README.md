# 05 · Lead capture and Slack alert

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** none

## What it does

A lead from a web form comes in messy: stray spaces, capitals, brackets in the phone number. The flow cleans it, keeps exactly one record per email address, and alerts your sales team in Slack when the lead comes from a business address.

Slack is optional. Without a webhook address, the flow still runs and stores every lead. The reply then says `"alert": "not configured"`, and nothing is sent.

Four short scripts (Transformer nodes, 15 lines at most) clean the lead and shape the reply. The database, the gate and the Slack call are PSense nodes.

## What you need

- MongoDB (see [setup](../setup/README.md)). The Workflow API and Ollama are not needed.
- Flow to launch: `lead_intake`.
- Optional: a Slack incoming webhook, for the alert.

The flow reads one setting, from the `ops-automations` project's `.env`:

| Setting | Default | What it is for |
|---|---|---|
| `SLACK_WEBHOOK_URL` | none: no alert is sent | the incoming webhook address of one Slack channel. It must start with `https://hooks.slack.com/services/` |

```text
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/T000/B000/your-webhook-path
```

To get the address (once; choose a channel made for testing):
1. Signed in to Slack, open `https://api.slack.com/apps`, click **Create New App**, choose **From scratch**, give it a name and pick your workspace.
2. Open **Incoming Webhooks**, and switch it on.
3. Click **Add New Webhook to Workspace**, choose a channel, and click **Allow**.
4. Copy the address. Paste it into `.env` straight after `SLACK_WEBHOOK_URL=`, with no spaces and no quotes.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/lead_intake/` | the flow (`POST /receive_request` with `{"email", "company", "phone"}`; only `email` is required) |
| `test-files/1-business-lead-messy.json` | a business lead with stray spaces, capitals and brackets |
| `test-files/2-same-lead-new-phone.json` | the same email again, in capitals, with a new phone number |
| `test-files/3-personal-address.json` | a `gmail.com` address, no company |
| `test-files/4-no-email.json` | a lead with no email (refused) |
| `test-files/5-second-business-lead.json` | another business lead. With Slack set up, this one posts the alert |
| `run_tests.py` | sends the five files in order and prints the replies |

Every company, person and phone number in the test files is made up.

## Run it

1. Copy `flows/lead_intake` into your project's `src/flows/`, then **View ▸ Reload**.
2. **Run ▸ Run Flow**, tick `lead_intake`, then **Launch**. The listener is ready about 20 to 30 seconds later.
3. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

To set up the Slack alert later: add `SLACK_WEBHOOK_URL` to `.env`, stop the flow (**Run ▸ Stop Flow**), launch it again, and send `5-second-business-lead.json`.

## How it works

| Step | Node | Job |
|---|---|---|
| `http_listener` | HTTP listener | takes the lead and checks it against `resources/schemas/lead.schema.json`. No email, or one that is not an address: refused with 422 |
| `transformer_node` | Transformer (script) | cleans the lead: the email trimmed and in lower case, the company trimmed (`Independent` when there is none), only digits and `+` in the phone. Marks `is_business_email`: false for `gmail.com`, `yahoo.com`, `hotmail.com` and `outlook.com`. Keeps the clean lead in the message header, because the next step replaces the message |
| `mongodb_outbound` | MongoDB | an Upsert into `leads`, matched on the email: a known email is updated, a new one is created |
| `transformer_node_2` | Transformer (script) | builds the reply. Adds `is_new` (true when the Upsert created the record) and `slack_ready` (true when `SLACK_WEBHOOK_URL` starts with `https://hooks.slack.com/services/`) |
| `route_lead` | Gate (if-else) | exactly one lane runs: |
| ↳ `business_alert` | Transformer + HTTP outbound | a business address, with the webhook set up. `build_alert` writes the message, and `slack_alert` posts it to Slack |
| ↳ `business_quiet` | lane | a business address, no webhook: nothing is sent |
| ↳ `other` | lane | a personal address (also the default lane): nothing is sent |
| `transformer_node_3` | Transformer (script) | finishes the reply with `alert` (`sent`, `failed`, `not configured` or `not needed`) and `route` (`business` or `other`) |

## What you should see

Without Slack set up:

| Case | Result |
|---|---|
| `1-business-lead-messy.json` | `company` `Wrenfield Ceramics`, `phone` `+442079460142`, `is_business_email` true, `is_new` **true**, `alert` `not configured`, `route` `business` |
| `2-same-lead-new-phone.json` | the same company, `phone` `+442079460199`, `is_new` **false**: still one record, now with the new phone. `route` `business` |
| `3-personal-address.json` | `company` `Independent`, `is_business_email` **false**, `alert` `not needed`, `route` `other`. The lead is still stored |
| `4-no-email.json` | HTTP 422, `'email' is a required property`. The flow does not run, and nothing is stored |
| `5-second-business-lead.json` | `is_new` true, `route` `business`. `alert` is `sent` once your webhook is set up, otherwise `not configured` |

With the webhook set up, file 5 posts this message to your channel:

```text
Business lead (new): Quillbrook Tea Company | amara.osei@quillbrooktea.example | +442079460188
```

The email in a reply can show as `***@***.***`: SCD's privacy setting hides personal data in replies, as in the video. The stored record holds the real address.

Send the files a second time, and `is_new` is false for every lead: the records are already there.

## Things to know

- **One record per email.** The records are in MongoDB, database `ops_automations`, collection `leads`. The email is cleaned before the match, so a lead typed in capitals or with spaces is still the same lead. The [daily digest](../03-daily-digest/README.md) counts these records: leads in total, and leads from business addresses.
- **Without the webhook, nothing is lost.** With no `SLACK_WEBHOOK_URL`, or an address that does not start with `https://hooks.slack.com/services/`, the lead is stored and the reply says `alert: not configured`. PSense reads `.env` when the flow starts: after a change, stop the flow and launch it again.
- **`alert: failed`** means Slack refused the call: the address is wrong, deleted or rate-limited. Make a new webhook, put it in `.env`, and launch again.
- **The webhook address is a secret.** The flow reads it from `.env` when it runs, and never writes it into a node file. Never commit `.env`, and never share it: anyone with the address can post to your channel.
- **The daily digest uses a different Slack setting.** This flow reads the whole address (`SLACK_WEBHOOK_URL`). The digest reads only the part after `/services/` (`SLACK_WEBHOOK_PATH`). For both in Slack, set both.
- **Two things are set in the flow files, not in `.env`:** the address `POST /receive_request` on port 8000 (`nodes/http_listener.json`), and where the records go, MongoDB `localhost:27017`, `ops_automations`, `leads` (`nodes/mongodb_outbound.json`).
- **Do not click Apply Configuration on the gate `route_lead`.** On SCD 1.2.84 that rewrites a gate whose lanes were written as files. Edit the files instead, with the project closed in SCD. When SCD asks about unsaved changes as you close the project, choose **Discard**, unless you changed something on the canvas yourself.
- **Each script is in three places that must stay the same:** the script file, and two copies inside the node's JSON file. Three scripts are in `resources/`, and `build_alert`'s is in the lane folder `nodes/route_lead/business_alert/resources`. The **Script Editor** keeps them in step when you click **Save**. `build_alert`'s script is also written out in the gate file `nodes/route_lead.json`; change it there too if you edit by hand.

## Try it yourself

In `transformer_node`, change `Independent` to `Private customer`, save, stop and launch the flow again, and send `3-personal-address.json` again. The reply's `company` is now `Private customer`, and `is_new` is false: the same record was updated.
