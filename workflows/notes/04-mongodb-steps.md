# 4 · MongoDB steps

The MongoDB node (`MongoDBOutbound`) reads, writes and counts. In these workflows it also does all the maths.

## Templates

| Template | Where it can be used | Value |
|---|---|---|
| `${input.x}` | filter and update of FIND / UPDATE | a field of the step's input. A whole object or list is put in as it is |
| `${header.x.y}` | filter and update | a field of the message header (written earlier by a mapping) |
| `"{{a.b}}"` | an AGGREGATE pipeline | a field of the step's input, as text |

## The operations used here

**FIND_ONE.** Returns `operation_result.document`.

**UPDATE_ONE.** Writes or updates one document:

```json
"operation": {"operation_type": "UPDATE_ONE", "operation_name": "save_digest", "data": {
  "filter": {"digest_id": "${header.digest.digest_id}"},
  "update": {"$set": {"text": "${header.digest.text}", "delivery": "${input.delivery}"}}}},
"optional_properties": {"upsert_default": true, "return_updated_document": true}
```

- With `return_updated_document`, the saved document comes back in `operation_result.updated_document`.
- Every workflow builds its reply from that document, so the reply is what was saved.

**A guarded update (take stock only if enough is left).** The filter is the guard:

```json
"filter": {"sku": "${input.sku}", "stock": {"$gte": "${input.qty}"}, "applied_orders": {"$ne": "${header.order.order_id}"}},
"update": {"$inc": {"stock": "${input.minus_qty}"}, "$addToSet": {"applied_orders": "${header.order.order_id}"}}
```

- With `"on_no_match": "not_found"`, a refused line comes back as "not found" instead of an error.
- Two customers cannot both take the last item: MongoDB applies one update at a time.

**AGGREGATE.** Runs a pipeline and returns `operation_result.documents`:

```json
{"$group": {"_id": null,
  "orders_fulfilled": {"$sum": {"$cond": [{"$eq": ["$status", "fulfilled"]}, 1, 0]}},
  "revenue": {"$sum": {"$cond": [{"$eq": ["$status", "fulfilled"]}, {"$toDecimal": "$order_total"}, {"$toDecimal": "0"}]}}}}
```

## Exact decimals

- Plain numbers are floating point: 0.1 + 0.2 is not exactly 0.3.
- For money, turn every amount into a decimal inside the pipeline (`$toDecimal`, or `$convert` with `onError`), add up, and round to 2 places with `$round` at the end.
- The receipt workflow keeps the amounts as text until `check_sums`, so nothing is rounded on the way.

## A pipeline update

UPDATE_ONE does not take a pipeline (a list) as the update in 1.2.84. To set a field worked out from other fields, use an AGGREGATE that ends in `$merge` back into the same collection, as `add_total` does in the orders workflow.
