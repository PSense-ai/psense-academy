# Your first flow

Two lessons that build **the same flow**: a website sends a new customer, the flow maps its fields, and MongoDB saves it.
Watch them after the two [tool tours](../tool-tours/README.md).

| # | Lesson | Applies to | Folder |
|---|---|---|---|
| 1 | Build it by hand: drag, connect, map, insert, run, test; then Try it with the node's other operations | PSense SCD 1.2.90 | [`01-build-it-by-hand/`](01-build-it-by-hand/README.md) |
| 2 | Build it with the assistant: describe, plan, build, check, fix, test | PSense SCD 1.2.90 | [`02-build-it-with-the-assistant/`](02-build-it-with-the-assistant/README.md) |

The flow: `Start → HTTP Listener (POST /customers, port 8000) → Transformer (maps the fields) → MongoDB Outbound (Insert one, localhost:27017, academy.customers) → End`.
