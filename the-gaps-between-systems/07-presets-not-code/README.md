# 7 · Change a setting, not the flow: presets

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `order-release-demo` · **AI model:** none

## What it shows

In [episode 6](../06-rules-not-yes-no/README.md) the rules table sent some orders to a person, but nothing said how fast: their tickets had no deadline. Here one preset file fixes that, and the flow isn't touched:

1. **Presets are files the platform reads, in layers:** the platform's defaults, an industry pack, your project, and your organisation's rules on top. The more specific layer wins.
2. **The change:** one more profile in the project's SLA preset. Tickets of type `ORDER_REVIEW` get a clock: 2 minutes for the demo, 4 hours in production. Save.
3. **Apply:** the Workflow API's **Apply & Restart**, back in about 4 seconds. No flow is relaunched.
4. **The next credit hold** goes through the same flow and the same table. Its ticket has a deadline, and when nobody picks it up, it escalates by itself.
5. **"Who may decide" is a preset too:** `setup/transitions/domains/order_release.yaml` lets only a manager approve an order release ([episode 2](../02-nobody-replied/README.md)).

## What you need

- [Episode 6](../06-rules-not-yes-no/README.md) working (the `order_rules` flow launched).
- The Workflow API's `slaPresetsDir` set to `…/order-release-demo/presets/sla`.

## What is in this folder

| Path | What it is |
|---|---|
| `presets/sla/overlay.yaml` | the project's SLA preset **after** the change: `order_release` (3 min), `integration_exception` (2 min) and the new `order_review` (2 min) |
| `test-files/credit-on-hold.json` | ORD-2221, Bayside Foods, $9,600, credit on hold |

The new profile, the part you add:

```yaml
  order_review:
    description: "Orders the rules table sent to a person (credit hold, sales check, no rule fitted)."
    applies_to:
      priority: [High, Critical]
      ticket_type: ORDER_REVIEW
    clocks:
      - metric: resolution
        start_event: 'ticket.created'
        stop_event: 'ticket.closed'
        target_duration: 2m          # demo value = 4h in production
        warning_threshold_pct: 50
```

## Run it

1. Open `order-release-demo/presets/sla/overlay.yaml` in PSense SCD. Add the `order_review` block under `profiles:` (or copy this folder's file over it). Save.
2. **Servers ▸ Workflow API** ▸ **Apply & Restart**. Leave the flows running.
3. Send the order:

   ```bash
   curl -s -X POST http://localhost:18250/order_rules -H 'Content-Type: application/json' -d @test-files/credit-on-hold.json
   ```

4. **Tools ▸ Workflow**: compare the new ticket with episode 6's credit hold (ORD-2212). Then wait 2 minutes without acting on it.

## What you should see

| Step | Result |
|---|---|
| Apply & Restart | "Applying…", then running again in about 4 seconds, with the same settings |
| ORD-2221 | route hold, "Credit on hold: finance checks": a ticket, as in episode 6 |
| The list | ORD-2212 (episode 6): SLA "—". ORD-2221: "1m left" |
| The drawer | SLA "within · order_review" |
| At the deadline | **ESCALATED by sla-monitor**: "SLA breach: resolution target missed (profile order_review, …)"; its triage score goes up |

## Things to know

- **Two limits, said in the video:** a changed preset applies when the Workflow API restarts. And the Workflow API reads one project's preset folder: the one in its settings (`slaPresetsDir`).
- **A profile is picked by `applies_to`**: ticket type and priority. The first one that fits wins.
- **Tickets that were already open** were not tested with the new profile: in the video they were closed first.

## Try it

Change `target_duration` to `4h`, **Apply & Restart**, and send a copy of the order with a new id. The ticket should now say about 4 hours left.
