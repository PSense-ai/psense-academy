# 8 · Troubleshooting

| You see | Likely cause | Do this |
|---|---|---|
| A flow you copied in is not in **Run ▸ Run Flow** | the Run window still has the old list | **View ▸ Reload**, then open Run again |
| `404 Not Found` from `localhost:8000/...` | the flow is not running, or it was added after the last launch | Run ▸ Stop Flow, then Run ▸ Run Flow and tick it |
| `422` with "does not conform to schema" | the request does not match the flow's schema | read the `errors` in the reply; it names the field |
| the editor refuses to save: "Name for node … must be at least 5 characters" | a step name is shorter than 5 characters | rename the step (for example `plan` → `plan_order`) |
| the flow's files changed after you looked at the canvas | expanding, collapsing or moving a box saves the whole flow | keep a copy of your flow files; restore it if you did not mean to change anything |
| a mapping field comes out `null` | the expression failed (Server Logs: "degraded (null)") | check the functions you used ([mappings](02-mappings.md)): `sum`, `sorted`, `strftime` are not available |
| a Decision node answers `escalate` for everything | it sits inside a box, so it did not load its rules | move it to the top level of the flow |
| the Mapping Editor opens empty | 1.2.84 does not always show mappings kept in the node file | read `nodes/<step>.json`, or the step's **Config ▸ Expert (JSON)** |
| no ticket appears, or the status says the ticket failed | the Workflow API is not running | **Servers** tab ▸ **Workflow API** ▸ ▷ |
| Slack says `not configured` | Slack is off, or `.env` changed after the launch | set `SLACK_DIGEST_ENABLED=true` and the webhook path, then stop and launch again |
| an AI step takes minutes | not enough free memory; the model is swapping | close other apps; run one AI workflow at a time |
| "no such file in the receipts folder" | `RECEIPT_INBOX` is not set, or the picture is not in it | set it in `.env` (absolute path), copy the picture, stop and launch again |
| port 8000 is already in use | another project's flows are running | stop them, or move these flows to another port (in every listener and in `config.json`) |

## Reading what happened

- **Server Logs** (the panel under the canvas) shows each step as it runs.
  - It can print full paths of your computer, so keep it closed when you record your screen.
- **The reply** of every workflow is read back from MongoDB, so it shows what was saved.
- **MongoDB** holds every record. See [setup](../setup/README.md) for the collections.
