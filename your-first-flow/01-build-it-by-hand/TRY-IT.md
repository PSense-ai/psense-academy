# Try it: the rest of CRUD, and more of what MongoDB Outbound can do

The lesson's flow **creates** a customer. The same MongoDB Outbound node can do much more: you choose the work in its
**Operation Type**, and its filter and update can take values from the request with `${input.<name>}`.

Each idea below is its own small flow in the same `customers-api` project. One HTTP Listener answers one method and one
path, so make a new flow for each (start → HTTP Listener → MongoDB Outbound → end), keep port **8000**, and use the same
connection (`mongodb://localhost:27017`, database `academy`, collection `customers`). Add a Transformer only when the
data needs reshaping, as in number 7.

Create C-1001 and C-1002 with the lesson's flow first, then run all the flows together (**Run ▸ Launch**).

| # | Try | HTTP Listener (method · path) | MongoDB Outbound: Operation Type | Filter / update (Expert JSON, under `operation.data`) | Test it from the Shell |
|---|---|---|---|---|---|
| 1 | Read one customer | GET · `customers/:customer_id` | Find one | `"filter": {"customer_id": "${input.customer_id}"}` | `curl -s localhost:8000/customers/C-1001` |
| 2 | Change the plan | PUT · `customers/:customer_id` | Update one | the filter in 1, and `"update": {"$set": {"plan": "${input.plan}"}}` | `curl -s -X PUT localhost:8000/customers/C-1001 -H 'Content-Type: application/json' -d @test-files/try-update-plan.json` |
| 3 | Delete a customer | DELETE · `customers/:customer_id` | Delete one | the filter in 1 | `curl -s -X DELETE localhost:8000/customers/C-1002` |
| 4 | Everyone in a city | GET · `customers` | Find many | `"filter": {"city": "${input.city}"}` | `curl -s 'localhost:8000/customers?city=Pune'` |
| 5 | How many in a city | GET · `customers_count` | Count | the filter in 4 | `curl -s 'localhost:8000/customers_count?city=Pune'` |
| 6 | Several at once | POST · `customers_batch` | Insert many | none | `curl -s -X POST localhost:8000/customers_batch -H 'Content-Type: application/json' -d @test-files/try-insert-many.json` |
| 7 | Create it, or update it if it exists | POST · `customers_upsert/:customer_id` | Upsert | the filter in 1; the update comes from the message: add a **Transformer** with the mapping below | `curl -s -X POST localhost:8000/customers_upsert/C-1005 -H 'Content-Type: application/json' -d @test-files/try-upsert-plan.json` |

Mapping for 7 (the Transformer's mapping, as JSON):

```json
{"_type": "declarative", "mappings": [{"target": "update.$set.plan", "source": "plan", "onError": "skip"}]}
```

## What you should see

| # | Answer |
|---|---|
| 1 | `"document"`: the customer |
| 2 | `"matched_count": 1, "modified_count": 1`; read it again: plan `premium` |
| 3 | `"deleted_count": 1`; read it again: `"document": null` |
| 4 | `"documents"`: a list of every customer in Pune |
| 5 | `"count"`: how many |
| 6 | `"inserted_ids"`: two new ids |
| 7 | the first time `"upserted_id"` (created); the second time `"modified_count": 1` (updated) |

## Good to know

- The node reads `${input.customer_id}` straight from the URL, and `${input.city}` from the query string or the body.
- Update one takes its update from the node's settings; **Upsert** needs the update in the message, which is why number 7 has a Transformer.
- A filter must not be empty for update, delete and upsert: the node refuses it, so a flow can never change every document by mistake.
- Reading an id that does not exist is not an error: the answer is `"document": null`.
- The Operation Type list has more: replace one, update many, delete many, distinct, exists, aggregate, text search, geo queries, bulk write and index or collection management. Open **Docs** on the node to see what each needs.
