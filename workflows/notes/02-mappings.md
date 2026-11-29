# 2 · Mappings (Transformer, declarative)

A mapping is a list of entries. Each entry fills one field of the output (`target`), from the step's input.

```json
"mapping": {
  "data_mapping": {
    "_type": "declarative",
    "mappings": [
      {"target": "$", "compute": {"op": "merge", "args": ["$"]}},
      {"target": "file_name", "source": "file_name"},
      {"target": "status", "const": "posted"},
      {"target": "blurb_words", "compute": {"op": "expr", "expr": "len(str(record.get('newsletter_blurb') or '').split())"}}
    ]
  },
  "header_mapping": {
    "_type": "declarative",
    "mappings": [{"target": "digest", "compute": {"op": "merge", "args": ["$"]}}]
  }
}
```

## The four kinds of entry

| Entry | What it does |
|---|---|
| `{"target": "$", "compute": {"op": "merge", "args": ["$"]}}` | keeps everything from the input (put it first, then add or overwrite fields) |
| `{"target": "x", "source": "a.b"}` | copies a field |
| `{"target": "x", "const": ...}` | a fixed value. `"${env:NAME:default}"` reads `.env` when the flow starts |
| `{"target": "x", "compute": {"op": "expr", "expr": "..."}}` | a Python expression. The input is `record` |

`merge` can also start from part of the input: `"args": ["[0]"]` (the first item of a list), or `"args": ["request.data.proto_data"]` (the output of a box's path).

## Rules that matter

- **Every entry reads the step's input, not the entries above it.** To reuse a value you worked out, add a second mapping step, as in `split_sections` → `number_sections`.
- **A mapping cannot read the message header.** It can only write it (`header_mapping`). MongoDB steps can read it (`${header.x}`).
- **The formula sandbox has only these functions:** `datetime`, `timedelta`, `round`, `len`, `max`, `min`, `abs`, `int`, `float`, `str`, `bool`, `re`, `re_sub`, `re_search`.
  - There is no `sum`, `sorted`, `any`, `all`, `list`, `dict`, `range`, `zip`, `enumerate` or `isinstance`.
  - List comprehensions, `{**a, 'k': v}`, `.get()`, `.split()` and `.index()` work.
- **`strftime` does not work** in the sandbox. Cut the date from the ISO text instead:

  ```python
  record['created_at'][8:10] + ' ' + ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(record['created_at'][5:7]) - 1] + ' ' + record['created_at'][0:4]
  ```

- **A failed expression gives `null`**, with a "degraded (null)" warning in Server Logs. Check the log when a field comes out empty.

## Reading a box's output

After a box (Gate, Parallel Gate, Try-Catch, For-Each), the next step sees one key per path that ran:

```python
record['<path name>']['data']['proto_data']
```

Examples:
- `record['sales']['data']['proto_data']` in the digest
- `record['rewrite']` or `record['keep']` after the blurb gate

## Where to see a mapping

The mapping is in the step's file, `nodes/<step>.json`, under `node_config.mapping`. Reading that file is the surest way to see it. In 1.2.84, the editor's Mapping Editor can open empty for a mapping kept in the node file.
