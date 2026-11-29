# 3 · Boxes: Gate, Parallel Gate, For-Each, Try-Catch

A box (container) holds paths, and each path is a short chain of steps. The box decides which paths run.

| Box | Runs | Badge on the canvas | Used for |
|---|---|---|---|
| **Gate**, `selection.mode: if_else` | the first path whose condition is true, else `default_path` | IF ELSE | `route_order`, `route_receipt`, `route_send`, `fix_blurb` |
| **Parallel Gate** | every path, at the same time | PARALLEL GATE | `gather` (four MongoDB questions at once), `check_stock` |
| **For-Each** | its path once per item of a list | FOR EACH | `take_stock` (each order line), `each_section` |
| **Try-Catch** | `try`; if a step in it fails, `catch` | TRY CATCH | `ship_label` (the courier), `post_slack` |

## Conditions

Path conditions are JMESPath expressions on the step's input:

```text
decision == 'hold'
send == `true` && slack_switch == `true`
blurb_words < `40` || blurb_words > `70`
```

- Numbers and `true`/`false` go in back-ticks.
- Text goes in single quotes.
- A path whose condition is `` `true` `` always matches. Put it last, as the "else".

## Patterns from these workflows

**Keep the request next to a database answer.** A Parallel Gate has one empty path (`request` or `order`) and one path with the MongoDB step. The empty path passes its input through, so after the box you have both.

**For-Each gives each item as a list of one.** Start the path with a mapping that keeps `"[0]"`:

```json
{"target": "$", "compute": {"op": "merge", "args": ["[0]"]}}
```

Set these on the For-Each itself:

```json
"input_contract": {"iterate_path": "sections", "expected_kind": "list", "on_empty": "produce_empty_result"}
```

**A failed Try-Catch returns both parts.** When `try` fails, the output has `try` (unfinished) and `catch`. Check for `catch` first:

```python
'failed' if 'catch' in record['slack']['data']['proto_data'] else 'sent'
```

**Pick the path that ran**, with a mapping after a Gate:

```python
record['rewrite']['data']['proto_data'] if 'rewrite' in record else record['keep']['data']['proto_data']
```

## Things to know in 1.2.84

- **Put a Decision node at the top level of the flow, not inside a box.** Inside a box it does not load its rules, and it answers `escalate` for everything.
- **Boxes nested three deep do not draw cleanly** on the canvas. The flow still runs.
- **Expanding, collapsing or moving a box saves the whole flow** in the editor's own format. Keep a copy of your flow files before you rearrange the canvas.
