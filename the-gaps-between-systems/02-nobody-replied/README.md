# 2 · Nobody replied by Friday. The ticket escalated itself.

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `order-release-demo` · **AI model:** none

## What it shows

A $240,000 order needs a manager's yes. Here the request lives inside the flow, not in an inbox:

1. Orders under $50,000 are written straight away. Bigger ones raise an approval task and wait, without holding up the line.
2. The task has an owner (the manager) and a deadline (3 minutes for the demo).
3. The person who raised the order tries to approve it. The workflow engine refuses: only a manager may.
4. Nobody acts, so at the deadline the task escalates by itself, with the reason written down.
5. The manager approves with a note. The flow picks up where it waited and writes the order.

## What you need

- The one-time [set-up](../setup/README.md), with the `order-release-demo` project.
- The Workflow API's `slaPresetsDir` set to `…/order-release-demo/presets/sla`, and `transitionsDir` set to `setup/transitions` (that is what makes the engine refuse the requester).
- Flow to launch: `order_release`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/order_release/` | the flow: `POST /order_release` → orders at or above $50,000 raise an approval task and wait for the decision; smaller ones are written to `orders-db` |
| `test-files/1-big-order.json` | ORD-2001, Rainier Tooling Co., $240,000 |
| `test-files/2-small-order.json` | ORD-2002, Cascade Industrial Supply, $9,800 |

The deadline is in the project's `presets/sla/overlay.yaml` (profile `order_release`, 3 minutes). The who-may-decide rule is `setup/transitions/domains/order_release.yaml`.

## Run it

1. Copy `flows/order_release` into `order-release-demo/src/flows/`, **View ▸ Reload**, then **Run ▸ Run Flow ▸ Launch**.
2. Send both orders, one after the other:

   ```bash
   curl -s -X POST http://localhost:18250/order_release -H 'Content-Type: application/json' -d @test-files/1-big-order.json
   ```

   ```bash
   curl -s -X POST http://localhost:18250/order_release -H 'Content-Type: application/json' -d @test-files/2-small-order.json
   ```

3. **Tools ▸ Workflow**: open the ORD-2001 ticket. As the requester (the default persona), click **Approve**.
4. Wait 3 minutes.
5. Switch to the **Manager** persona. Open the ticket, add a comment ("Credit limit checked. Release it."), then **Approve**.

## What you should see

| Step | Result |
|---|---|
| ORD-2001 | HTTP **202** in under a second: accepted, waiting for the decision. The runtime log says the wait is detached, so the flow's other messages keep flowing |
| ORD-2002 | HTTP **200**: written to `orders-db` while ORD-2001 waits |
| The ticket | PENDING, assigned to `guest:demo.manager`, a 3-minute clock from the `order_release` profile, with Approve and Reject buttons |
| Requester approves | refused: "actor role 'employee' not authorised for 'APPROVED' … require one of ['manager']". The ticket stays PENDING |
| At the deadline | **ESCALATED by sla-monitor**, with "SLA breach: resolution target missed (profile order_release …)"; its triage score goes up |
| Manager approves | APPROVED by `guest:demo.manager`, with the note. The flow resumes, and ORD-2001 is written to `orders-db` |

## Things to know

- **The task step sets its own priority** (`"ticket_config": {"priority": "HIGH"}` in `flows/order_release/nodes/container_route/review_path/nodes/task_node.json`). Builds of 1.2.90 from 2 December on keep the order's own `priority` field only in the task's details, so without this line the task gets no priority, the PROflows/order_release/nodes/container_route/review_path/nodes/task_node.json profile (High and Critical only) never applies, and the task never escalates.
- **The one limit, said in the video:** in this setup the escalation doesn't e-mail anyone. Telling the next person is a step you add. [Episode 5](../05-escalation-matrix/README.md) adds it.
- **The ticket title starts with "Approve release ·".** In 1.2.90 that is what gives the drawer its Approve and Reject buttons.
- **If the requester's approve goes through**, the Workflow API isn't reading `setup/transitions`: check `transitionsDir`, then **Apply & Restart**.

## Try it

Send a copy of `1-big-order.json` with a new order id and an amount of $49,000. It should be written straight away, with no ticket.
