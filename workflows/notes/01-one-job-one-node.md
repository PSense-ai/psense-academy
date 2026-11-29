# 1 · One job, one node

The rule behind all four workflows: **give each job to the node made for it**, and keep code out of the flow.

| Job | Node | In these workflows |
|---|---|---|
| receive a request | HTTP listener, with a JSON schema | every workflow |
| reshape data, work out simple facts | Transformer, **mapping only** | `shape_order`, `judge`, `write_digest`, `check_quote` |
| read, write, count, add up | MongoDB (FIND_ONE, UPDATE_ONE, AGGREGATE) | stock, ledgers, `check_sums`, `count_orders` |
| decide between a few outcomes | Decision node, or a Gate with conditions | `decide`, `route_receipt` |
| do the same steps for each item | For-Each | `take_stock`, `each_section` |
| keep going when a call can fail | Try-Catch | `ship_label`, `post_slack` |
| ask a person | Task node (a review ticket) | `raise_hold_review`, `raise_audit` |
| read or write text, read a picture | LLM node | `read_receipt`, `summarize_section` |
| run on a timer | Scheduler | `daily_trigger` |

## Why

- **You can open every step and read it.** A mapping or a MongoDB filter is a few lines in the step's settings. A script hides its logic in a file.
- **Each step does one thing**, so when something goes wrong, the trace shows which step.
- **The maths happens where it is exact.** MongoDB adds up in decimals. The AI model is never asked to calculate.
- **The AI only writes.** What it writes is checked by plain nodes: quotes word for word, the blurb's word count, the receipt's sums.

## A Transformer only maps

A Transformer can run a script, but in these workflows it never does. It holds a **declarative mapping**: a list of fields and how to fill them. See [mappings](02-mappings.md).

When a mapping cannot do something, the job goes to another node:

| A mapping cannot… | So we use… |
|---|---|
| add up a list | a MongoDB aggregate (`$sum`, `$toDecimal`) |
| format a date with `strftime` | slices of the ISO text |
| hash a value | an id built from the title or file name |
| read a file | the LLM node, which takes a file path |
