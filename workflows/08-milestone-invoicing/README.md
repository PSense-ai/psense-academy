# 08 · Milestone invoicing

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** none

## What it does

A project milestone is marked complete. The flow works out the invoice from the hourly rate, the hours, the discount and the tax.

- A correct invoice is stored ready to send, and a notice goes to Slack if you set it up.
- A doubtful invoice goes to a person as a review ticket.

A short script does the sums with exact decimals. No AI model touches the numbers. Nothing is ever sent to the client: the flow prepares invoices, and a person sends them.

## What you need

- MongoDB and the Workflow API (see [setup](../setup/README.md)). The Workflow API keeps the review tickets.
- Flow to launch: `invoice_create`.
- Optional: Slack, for the "ready to send" notice. Set it in the `ops-automations` project's `.env`:

| Variable | Default | What it is for |
|---|---|---|
| `SLACK_WEBHOOK_URL` | none | your Slack incoming-webhook address, the whole address (`https://hooks.slack.com/services/…`). Without it, a correct invoice is stored ready to send, and nobody is told |

## What is in this folder

| Path | What it is |
|---|---|
| `flows/invoice_create/` | the flow (`POST /milestone_done` with `{"task_id", "client_name"}`, and also `project`, `milestone`, `client_id`, `client_email`, `hourly_rate`, `logged_hours`, `discount_pct`, `tax_pct`, `currency`) |
| `test-files/1-design-signoff.json` | 42.5 hours at 85, 10% discount, 18% tax |
| `test-files/2-odd-cents.json` | 13.75 hours at 72.35, 2.5% discount, no tax; the numbers sent as text, an untidy email, the currency in lower case |
| `test-files/3-zero-hours.json` | 0 hours logged |
| `test-files/4-over-limit.json` | 160 hours at 150, 18% tax |
| `test-files/5-no-client-email.json` | good numbers, no client email |
| `test-files/6-no-task-id.json` | no task id (refused) |
| `run_tests.py` | sends all six and prints the results |

The six milestones are made up for this demo.

## Run it

1. Copy `flows/invoice_create` into your project's `src/flows/`, then **View ▸ Reload**.
2. Start the Workflow API (**Servers** tab).
3. **Run ▸ Run Flow**, tick `invoice_create`, then **Launch (1)**. The listener is ready about 20 to 30 seconds later.
4. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

## How it works

| Step | Node | Job |
|---|---|---|
| `milestone_listener` | HTTP listener | takes the milestone. Without `task_id` or `client_name` it is refused with 422 |
| `tidy_email` | Expression | the client email without spaces, in lower case |
| `set_currency` | Expression | the currency code in capitals; USD when none is given |
| `make_number` | Expression | the invoice number: `INV-` plus the task id |
| `read_numbers` | Transformer | reads rate, hours, discount and tax as exact decimals, and lists any that are missing or out of range |
| `check_email` | Expression | adds a problem when the client email is missing or is not an email address |
| `calculate_amounts` | Transformer | the sums, each rounded to the cent once. A total above 20,000 is a problem |
| `build_invoice` | Transformer | puts the invoice together, and notes whether Slack is set up |
| `route_invoice` | If-Else gate | three lanes; exactly one runs: |
| ↳ `review` | Transformer + Task node | at least one problem: `write_review` → `raise_review` raises a review ticket → `review_outcome` |
| ↳ `notify` | Transformer + HTTP outbound | no problem, and a Slack address is set: `write_notice` → `slack_notice` posts to Slack → `notice_outcome` |
| ↳ `ready` | Transformer | no problem, no Slack address: `ready_outcome` |
| `record_invoice` | Transformer | adds what the lane did: status, ticket, Slack notice |
| `save_invoice` | MongoDB | stores the invoice, matched on its invoice number |
| `reply_invoice` | Transformer | the reply: invoice number, amounts, problems and status |

## What you should see

| Case | Result |
|---|---|
| `1-design-signoff.json` | `ready_to_send`, `INV-PRJ-142`: subtotal 3612.50, discount 361.25, tax 585.23, total 3836.48 |
| `2-odd-cents.json` | `ready_to_send`, `INV-PRJ-157`: subtotal 994.81, discount 24.87, tax 0.00, total 969.94. The email is tidied, the currency is `USD` |
| `3-zero-hours.json` | `needs_review`, no amounts, a ticket id; problem: `logged_hours must be a number above 0` |
| `4-over-limit.json` | `needs_review`, total 28320.00, a ticket id; problem: `total_due is above the review limit of 20000` |
| `5-no-client-email.json` | `needs_review`, total 807.12, a ticket id; problem: `client_email is missing or is not an email address` |
| `6-no-task-id.json` | HTTP 422, refused by the schema; nothing is stored |

`slack_notice` says what happened in Slack: `not set up` without a Slack address, `sent` with one, `none` for an invoice that went to review.

Tickets: **Tools ▸ Workflow**. Each one is named `Review invoice INV-…`, type `INVOICE_REVIEW`. Its **Details** carry the whole invoice and its problems.

## Things to know

- **The sums are done by a script, never by an AI model.** The order is fixed: subtotal, then discount, then tax on what is left, then the total. Each amount is rounded to the cent once, half up, with exact decimals.
- **Amounts are stored as text**, such as `"3836.48"`, so nothing can turn them into a floating-point number later. The stored record also has `amount_minor`, the total in cents, the form payment services expect.
- **An invoice goes to review** when a number is missing or out of range, when the client email is missing or not an email address, or when the total is above 20,000. The limit is `REVIEW_OVER` at the top of `calculate_amounts`.
- **One invoice per milestone.** The same milestone sent twice gives the same invoice number and updates the same record. Invoices are stored in MongoDB, database `milestone_invoicing`, collection `invoices`. Tickets go to `ticket_db`, collection `tickets`.
- **Nothing is sent to the client.** `sent_to_client` is always `false`.
- **Without Slack, the whole flow still runs.** A correct invoice is stored ready to send, and nobody is told. `SLACK_WEBHOOK_URL` is read when the flow is launched, so stop and launch again after you set it. `slack_notice` `failed` means Slack refused the address; nothing was posted, and the invoice is still ready to send.
- **Keep the webhook address in `.env` only.** It lets anyone post to your channel. The flow hands it to `slack_notice` while it runs, so it is never saved in a node file.
- **Without the Workflow API**, an invoice that needs review gets the status `review_ticket_failed`. Start it in the **Servers** tab.
- **The flow does not wait for the ticket.** After a person corrects the data, the milestone is sent again.
- **Every script is short** (23 lines at most) and does one job. SCD's own nodes do the rest. Each script is in three places: the script file, and two copies inside the node's JSON file. The **Script Editor** keeps them the same when you click **Save**.
- **Do not click Apply Configuration on the gate `route_invoice`.** In 1.2.84, that rewrites a gate whose lanes were written as files. Edit the files instead, with the project closed in SCD.

## Try it yourself

In `test-files/3-zero-hours.json`, set `logged_hours` to `8`, and run `run_tests.py` again. The milestone should now be `ready_to_send`, with a total of 849.60, under the same number `INV-PRJ-163`. The record is updated, not doubled.
