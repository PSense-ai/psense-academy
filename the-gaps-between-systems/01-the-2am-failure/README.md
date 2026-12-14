# 1 · An order fails at 2 a.m.

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `order-sync-demo` · **AI model:** none

## What it shows

An order comes in while the orders database is down. Any integration platform can retry. This is what happens next:

1. The order is retried with growing waits, then parked with its error.
2. An e-mail goes to the integration team.
3. A task opens for a person, with a priority and a 2-minute deadline.
4. Nobody acts, so at the deadline the task escalates by itself, and the reason is written down.
5. The database comes back. The same order is replayed, and it lands once.

## What you need

- The one-time [set-up](../setup/README.md), with the `order-sync-demo` project.
- The Workflow API's `slaPresetsDir` set to `…/order-sync-demo/presets/sla`.
- Flow to launch: `order_sync`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/order_sync/` | the flow: `POST /order_sync` → MongoDB insert inside a Try/Catch; the catch path parks the order, raises the task and e-mails the team |
| `test-files/1-order-ok.json` | ORD-1001, $4,200: the normal order |
| `test-files/2-order-db-down.json` | ORD-1002, $18,750: sent while the database is down |

## Run it

1. Copy `flows/order_sync` into `order-sync-demo/src/flows/`, **View ▸ Reload**, then **Run ▸ Run Flow ▸ Launch**.
2. Send the normal order:

   ```bash
   curl -s -X POST http://localhost:18240/order_sync -H 'Content-Type: application/json' -d @test-files/1-order-ok.json
   ```

3. Take the orders database down:

   ```bash
   docker stop psense-demo-orders-db
   ```

4. Send the second order. It takes a few seconds while it retries:

   ```bash
   curl -s -X POST http://localhost:18240/order_sync -H 'Content-Type: application/json' -d @test-files/2-order-db-down.json
   ```

5. Open **Tools ▸ Workflow**, refresh, and open the ORD-1002 task. Wait 2 minutes without acting on it.
6. Bring the database back:

   ```bash
   docker start psense-demo-orders-db
   ```

7. In the task's drawer, **↻ Replay live**. Then **Claim ▸ Resolve**.

## What you should see

| Step | Result |
|---|---|
| ORD-1001 | `status: success`, written to `orders-db` (`demo_orders.orders`) |
| ORD-1002 | retried after about 1.3 s and 2.2 s, then the catch path: parked in `/tmp/psense_demo_dlq.jsonl` with `L1B_DB_UNREACHABLE` |
| Mailpit (http://localhost:8025) | one e-mail from `psense-alerts@demo.local`: which step failed, the order, the error |
| The task | PENDING, priority High, a 2-minute clock from the `integration_exception` profile; the drawer shows the order's details and where it came from |
| At the deadline | **ESCALATED by sla-monitor**, with "SLA breach: resolution target missed" in the history; its triage score goes up |
| Replay live | ORD-1002 written; `orders-db` now holds ORD-1001 and ORD-1002, once each |
| History | created → ESCALATED (sla-monitor) → CLAIMED → COMPLETED |

## Things to know

- **The task step sets its own priority** (`"ticket_config": {"priority": "HIGH"}` in `flows/order_sync/nodes/container_tc/catch/nodes/task_node.json`). Builds of 1.2.90 from 2 December on keep the order's own `priority` field only in the task's details, so without this line the task gets no priority, the PROflows/order_sync/nodes/container_tc/catch/nodes/task_node.json profile (High and Critical only) never applies, and the task never escalates.
- **The one limit, said in the video:** this order landed once because the first write never happened. If a target already took a write, a replay can send it again. Make that step safe to re-run, or have it check first.
- **The video also showed a dry run** before the live replay. It ran the same order in quarantine and wrote nothing. The drawer's **↻ Replay live** is the step that writes.
- **The deadline** is the `integration_exception` profile in `presets/sla/overlay.yaml`: 2 minutes here, 4 hours in production. Same file, one value.
- **No e-mail goes out at the deadline.** The task is marked ESCALATED, with the reason. Episode 5 adds the e-mails.

## Try it

Change `target_duration` in the preset to `5m`, **Apply & Restart** the Workflow API, and run steps 3 to 5 again with a copy of `2-order-db-down.json` that has a new order id.
