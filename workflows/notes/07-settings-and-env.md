# 7 · Settings and `.env`

## Reading `.env` in a flow

Any text in a node's settings can read the project's `.env`:

```text
${env:NAME:default}
```

| Example | In |
|---|---|
| `${env:RECEIPT_INBOX:receipts-inbox-not-set}` | `find_file`: the receipts folder |
| `${env:SLACK_DIGEST_ENABLED:false}` | `read_request`: is Slack switched on |
| `services/${env:SLACK_WEBHOOK_PATH:not-set}` | `slack_post`: the Slack webhook path |

## Rules

- **The value is read when the flow starts.** After you change `.env`, stop the flows and launch them again.
- **`true` and `false` become real true/false.**
  - With `SLACK_DIGEST_ENABLED=true`, the value is the boolean `true`, not the text `"true"`.
  - A condition that compares with `'true'` never matches. Compare with `` `true` ``, or accept both, as `route_send` does.
- **Keep secrets in `.env`, never in the flow files.** Flow files are meant to be shared (like this repo); `.env` is not.

## The project config

`src/config.json` holds the project's ports and services. The copy in `workflows/setup/project/config.json` uses:

| Setting | Value |
|---|---|
| `http_listener_config.http_port` | 8000: every flow's web address |
| `process_api_config.port` | 8082 |
| `workflow_client.base_url` | `http://127.0.0.1:8888`: the Workflow API (tickets) |
| `engine_config` | MongoDB `ticket_db.tickets` |

The flows themselves name their own MongoDB database (`ops_automations`) and port (8000). Change both together if you move them.
