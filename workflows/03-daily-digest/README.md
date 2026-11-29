# 03 · Daily digest

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** none

## What it does

Every morning at 08:00, one digest. It covers orders and revenue, leads, open tickets, and what changed since the last digest.

MongoDB does the counting. Mappings write the text. Slack is used only when you ask for it and switch it on. Every step is a PSense node. There are no scripts.

## What you need

- MongoDB (see [setup](../setup/README.md)). The numbers come from the orders and tickets already in MongoDB, so run [01 · Orders and stock](../01-orders-and-stock/README.md) first.
- Flows to launch:
  - `ops_digest_v2`, the digest itself.
  - `digest_schedule_v2`, the 08:00 timer. It is optional.
- Optional: Slack. Set `SLACK_DIGEST_ENABLED=true` and `SLACK_WEBHOOK_PATH` in `.env`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/ops_digest_v2/` | the digest (`POST /digest_now_v2` with `{"send": true or false}`) |
| `flows/digest_schedule_v2/` | every day at 08:00 (Asia/Kolkata), asks for a preview digest. Change the time and time zone in `nodes/daily_trigger.json` |
| `run_tests.py` | asks for three digests: a preview, a second preview, and one with `send: true` |

## Run it

1. Copy the two folders in `flows/` into your project's `src/flows/`, then **View ▸ Reload**.
2. **Run ▸ Run Flow**, tick `ops_digest_v2` (and `digest_schedule_v2` if you want the timer), then **Launch**.
3. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

## How it works

| Step | Node | Job |
|---|---|---|
| `digest_in` | HTTP listener | takes the request |
| `read_request` | mapping | should this digest be sent? Also reads the Slack switch from `.env` |
| `gather` | Parallel Gate | asks MongoDB four questions at the same time (see below) |
| `the_numbers` | mapping | collects the answers, and notes any source that failed |
| `compare` | mapping | what changed since the last digest, with the change and the percent |
| `write_digest` | mapping | the digest text and HTML, and its id |
| `remember_digest` | mapping | keeps the digest in the message header |
| `route_send` | Gate | **slack** (only if `send` is true and Slack is switched on) or **quiet** |
| ↳ `post_slack` | Try-Catch | posts to Slack. If Slack fails, the catch path marks the digest `failed`, and it is still saved |
| `delivery` | mapping | `sent`, `failed`, `not configured` or `preview, not sent` |
| `save_digest` | MongoDB | stores the digest in `digest_history` |
| `reply` | mapping | the reply is read back from what was saved |

The four questions in `gather` are each one MongoDB aggregate pipeline:

| Path | Step | Counts |
|---|---|---|
| sales | `count_orders` | orders fulfilled, revenue (in exact decimals), orders needing attention |
| leads | `count_leads` | leads in total, leads from business addresses |
| work | `count_tickets` | open tickets of this project, and urgent ones (priority 7 or higher) |
| history | `last_digest` | the last digest, to compare with |

## What you should see

With the data from the orders workflow:

| Number | Example from our run | In the database |
|---|---|---|
| Orders fulfilled | 8 | fulfilled orders in `order_ledger` |
| Revenue | 299.91 USD | the sum of the fulfilled orders' totals |
| Orders needing attention | 9 | label failed, on hold, stock changed |
| Open tickets | 10 | PENDING tickets of `ops_automations_v1` only |
| Urgent open tickets | 2 | priority 9 (Critical) |

Your numbers depend on how many orders you sent.

The three requests give:
1. **preview:** a digest compared with the last one.
2. **again:** every line says "no change".
3. **send:** with Slack off, `delivery: not configured`. The digest is still saved.

## Things to know

- **Mapping formulas cannot format dates** (`strftime` does not run in the formula sandbox). The date text is cut out of the ISO timestamp instead.
- **Values from `.env` become real true/false.** `${env:SLACK_DIGEST_ENABLED:false}` with `true` in `.env` gives the boolean `true`, not the text `"true"`. A condition that compares with `'true'` never matches. `route_send` accepts both.
- **A Try-Catch whose try path failed returns both parts**, `try` and `catch`. That is why `delivery` checks for `catch` first.
- **The tickets are counted for this project only**, by `registered_process_id`. That is why the project must be named `ops-automations` (see setup).

## Try it yourself

Ask for two digests a minute apart, send one more order with the orders workflow in between, and read the changes in the second digest.
