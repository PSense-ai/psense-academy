# 5 · Nobody answered. Who gets told next?

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `order-release-demo` · **AI model:** none

## What it shows

In [episode 2](../02-nobody-replied/README.md) a ticket escalated itself at its deadline. But "escalated" only changes a status. This episode makes sure the next person hears about it:

1. **The matrix is a file:** level 0 the approver (3 minutes), level 1 the head of sales (2 more), level 2 the finance director.
2. **A small flow, built from nodes, delivers it.** Every 15 seconds it finds the open order releases. The Escalation Dispatcher node asks the engine which level each one has reached. Each new level gets one e-mail and a note on the ticket.
3. **When someone decides, it stops.** The manager approves, the order is written, and no more e-mails go out.

## What you need

- [Episode 2](../02-nobody-replied/README.md) working: the `order_release` flow, the project's SLA preset, and the Workflow API settings.
- Mailpit from the [set-up](../setup/README.md), to read the e-mails (http://localhost:8025).
- Flows to launch: `order_release` and `escalation_ladder`.

## What is in this folder

| Path | What it is |
|---|---|
| `shared/escalations/overlay.yaml` | the matrix: chain `order_release_ladder` for ticket type `ORDER_RELEASE`, with three levels, their people and their grace times |
| `flows/escalation_ladder/` | the flow: a timer (every 15 s) → find the open order-release tickets → for each one, the Escalation Dispatcher → record the notice once per ticket and level → e-mail → note on the ticket → mark the notice sent |
| `test-files/big-order.json` | ORD-2101, Olympic Metals, $186,000 |

The ladder's settings come from `src/.env`, with local defaults:

| Setting | Default | What |
|---|---|---|
| `WORKFLOW_MONGO_URI` | `mongodb://localhost:27017` | where the tickets are (`ticket_db.tickets`); the notices go in `psense_demo.escalation_notices` |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_FROM` | `127.0.0.1`, `1025`, `escalations@demo.local` | the mail server (Mailpit) |
| `WORKFLOW_API_HOST`, `WORKFLOW_API_PORT` | `127.0.0.1`, `8888` | where the note on the ticket is posted |
| `ESCALATION_LADDER_ENABLED` | `true` | set `false` to stop the timer |

## Run it

1. Copy `shared/escalations/overlay.yaml` to `order-release-demo/src/shared/escalations/overlay.yaml`.
2. Copy `flows/escalation_ladder` into `order-release-demo/src/flows/`, then **View ▸ Reload**.
3. **Run ▸ Run Flow**. Under **Environment overrides**, add `PSENSE_ESCALATIONS_ROOT` with the absolute path of `order-release-demo/src/shared/escalations`. **Launch** (all flows).
4. Send the order:

   ```bash
   curl -s -X POST http://localhost:18250/order_release -H 'Content-Type: application/json' -d @test-files/big-order.json
   ```

5. Watch Mailpit and the ticket's history for 5 minutes. Don't act on it.
6. Switch to the **Manager** persona, add a note ("Finance director asked: release it."), then **Approve**.

## What you should see

| Time after the order | What happens |
|---|---|
| 0 s | HTTP 202: waiting for a manager's release |
| about 2 s | e-mail **level 0** to `manager@demo.local`; note on the ticket "Escalation level 0 (Approver (manager)): e-mailed manager@demo.local" |
| 3 min | **ESCALATED by sla-monitor** (the deadline from episode 2), then e-mail **level 1** to `sales-head@demo.local` |
| 5 min | e-mail **level 2** to `finance-director@demo.local` |
| Manager approves | APPROVED; the flow resumes and ORD-2101 is written to `orders-db`. No more e-mails |

Each e-mail says what is waiting, at which level, and since when.

## Things to know

- **Two limits, said in the video:** in 1.2.90 the platform doesn't send these e-mails by itself; this flow does, and you build it once. And the flow finds the matrix through one launch setting, `PSENSE_ESCALATIONS_ROOT`.
- **Demo times.** In production the grace times would be hours or days. Change `grace_minutes` in the matrix.
- **The levels come from the clock.** Each level's time starts when the one before it runs out.
- **Don't expand the boxes on the canvas** if you want to keep the files as they are: the editor saves the flow in its own layout when you do. It still works, but the files change.

## Try it

Change the head of sales' `grace_minutes` from 2 to 1, relaunch with the same override, and send a copy of the order with a new id. The finance director's e-mail should now come at 4 minutes.
