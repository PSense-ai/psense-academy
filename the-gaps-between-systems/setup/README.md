# Set up once

Do this once. After it, every episode in this folder runs the same way. Everything runs on your own computer.

## What you need

| What | Detail | Used by |
|---|---|---|
| PSense SCD | **1.2.90** (the videos were made on this build) | all |
| Docker | runs the test databases and the mail catcher from `docker-compose.yml` | all |
| MongoDB on `localhost:27017` | PSense's own database: tickets, deadlines, history. Use yours, or the one in `docker-compose.yml` | all |
| Workflow API | starts from inside PSense SCD (**Servers** tab) | 1, 2, 5, 6, 7 |
| `curl` | to send the test orders | all |

## Ports

| Port | What |
|---|---|
| 18240 | `order-sync-demo`'s web address (episode 1) |
| 18250 | `order-release-demo`'s web address (episodes 2, 5, 6, 7) |
| 8000 | the imported Boomi project's web address (episode 4) |
| 8082 | the process API. Every project uses it, so **run one project at a time** |
| 8888 | the Workflow API |
| 27017 | PSense's own MongoDB |
| 27118 | `orders-db`, where the orders land |
| 35432 | Postgres, for episode 4 |
| 1025 / 8025 | Mailpit: it catches the e-mails (open http://localhost:8025 to read them) |

## Steps

### 1. Start the test systems

From the `the-gaps-between-systems` folder:

```bash
docker compose -f setup/docker-compose.yml up -d
```

If nothing runs on `localhost:27017` yet, add PSense's own MongoDB too:

```bash
docker compose -f setup/docker-compose.yml --profile main-mongo up -d
```

### 2. Add the two projects

1. Copy `setup/projects/order-sync-demo` and `setup/projects/order-release-demo` into your PSense projects folder (`~/Documents/psense_projects`).
2. In each one, copy `src/.env.example` to `src/.env`.
3. In `order-sync-demo/src/.env`, set `PSENSE_PLATFORM_CONFIG` to the absolute path of `order-sync-demo/platform.json`. That file parks failed orders in `/tmp/psense_demo_dlq.jsonl`.
4. In PSense SCD, open the projects from the Explorer, then choose **View ▸ Reload**.

What each project holds:

| Path | What it is |
|---|---|
| `src/config.json` | the ports, and where tickets are stored |
| `src/.env.example` | the runtime's settings |
| `src/shared/transitions/domains/` | who may decide each ticket type (the project's copy) |
| `presets/sla/overlay.yaml` | the deadlines (SLA preset) |
| `platform.json` | `order-sync-demo` only: where failed orders are parked |

### 3. Set the Workflow API

**Servers** tab ▸ **Workflow API** ▸ open its settings (the card says "Configuration (applies on restart)"):

| Setting | Value |
|---|---|
| `slaPresetsDir` | the project's `presets/sla` folder. For episode 1: `…/order-sync-demo/presets/sla`. For episodes 2, 5, 6 and 7: `…/order-release-demo/presets/sla` |
| `slaCheckIntervalSeconds` | `15`, so a ticket escalates within 15 seconds of its deadline |
| `transitionsDir` | the absolute path of `setup/transitions` in this repo: the rules the engine enforces (only a manager may approve an order release) |

Then **Apply & Restart**. The Workflow API reads one project's preset folder at a time, so switch `slaPresetsDir` when you switch projects.

### 4. Launch

1. Copy the episode's `flows/` folders into the project's `src/flows/`, then **View ▸ Reload**.
2. **Run ▸ Run Flow**, tick the flows, **Launch**.
3. Stop the project before you launch another one: they share the process API port (8082).

## Who is who

PSense SCD's demo personas stand in for real people. Switch between them in **Tools ▸ Workflow** (My Tasks header).

| Persona | Role |
|---|---|
| `guest:demo.requester` | employee: raises orders, can't approve them |
| `guest:demo.manager` | manager: approves order releases |
| `guest:demo.ops` | operator: works exceptions and order reviews |

## When something doesn't work

- **"Workflow API … cannot be reached"**: it stopped (it doesn't always start with the app). **Servers ▸ Workflow API ▸ ▷**, or **Apply & Restart**.
- **A ticket has no deadline**: `slaPresetsDir` points at another project, or the Workflow API wasn't restarted after the preset changed.
- **Nothing on the port**: another project is still running. **Run ▸ Stop**, then launch again.
- **The Run window doesn't list a flow you copied in**: **View ▸ Reload**.
