# 1 · Build it by hand: save a customer in MongoDB

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `customers-api` · **AI model:** none

## What it shows

Your first flow, built node by node. A website sends a new customer to one web address; the flow renames two fields
and saves the customer in MongoDB.

1. Create an empty project and flow. The flow already has a start marker and an end marker.
2. Drag three nodes from the Nodes panel onto the canvas: **HTTP Listener**, **Transformer**, **MongoDB Outbound**.
3. Connect them: drag from the dot on the right of one node to the dot on the left of the next.
4. Set each node up: the listener's path, the transformer's **mapping**, MongoDB's **Insert one**. Validate, save and run.
5. Test it from the **Shell** tab with `curl`, and look at Debug and Monitor.
6. **Try it:** seven small flows that use the same MongoDB node's other operations (`TRY-IT.md`).

```
Start ─▶ HTTP Listener ─▶ Transformer ─▶ MongoDB Outbound ─▶ End
         POST /customers   maps the fields    Insert one
         port 8000         (mapping only)     localhost:27017 · academy.customers
```

The Transformer only reshapes data. What the database does is chosen in the MongoDB node's **Operation Type**.

## What you need

- PSense SCD 1.2.90.
- MongoDB on `localhost:27017`: your own, or `docker run -d --name academy-mongo -p 27017:27017 mongo:7`.
- `curl` (already on macOS and Linux).

## What is in this folder

| Path | What it is |
|---|---|
| `project/customers-api/` | the finished project, as built in the video |
| `project/customers-api/test-files/` | `1-create-asha.json` and `2-create-ravi.json` for the lesson; `try-update-plan.json`, `try-insert-many.json` and `try-upsert-plan.json` for Try it |
| `transformer-mapping.json` | the transformer's mapping, to paste in the Mapping Editor's **Script** view instead of drawing the links |
| `TRY-IT.md` | seven more flows with the same MongoDB node: read, change, delete, find by city, count, insert many, create or update |
| `psense-academy-first-flow-1-build-it-by-hand.pdf` / `.docx` | this lesson as a written guide with marked screenshots |

## Build it

1. **Projects ▸ Create a project**: name `customers-api`, type Integration / API, **Create**. Keep the project settings, **Save & Continue**. Name the flow `customers_api`, **Create**.
2. **Nodes** ▸ search `http` ▸ drag **HTTP Listener** onto the canvas; search `transformer` ▸ drag **Transformer**; search `mongodb` ▸ drag **MongoDB Outbound**.
3. Connect start ▸ listener ▸ transformer ▸ MongoDB ▸ end.
4. **HTTP Listener** (Run tab ▸ Config ▸ Wizard): port `8000`; Endpoint path `customers`; method POST; **Apply Configuration**.
5. **Transformer ▸ Mapping Editor**: import the source from the example request (**Paste Data**: the content of `test-files/1-create-asha.json`) and the target from `{"customer_id": "C-1001", "name": "Asha Rao", "city": "Pune", "plan": "basic"}`. In **Visual**, drag id → customer_id, full_name → name, city → city, plan → plan. **Save**, and close the editor.
6. **MongoDB Outbound** (expand): connection string `mongodb://localhost:27017`; database `academy`, collection `customers`; Operation **Insert one**, name `customers`; **Apply Configuration**.
7. **Validate** (shield) ▸ **Save** ▸ **Run** (F5) ▸ **Launch**.

## Test it

In the **Shell** tab (already in the project folder):

```bash
curl -s -w '\n' -X POST localhost:8000/customers -H 'Content-Type: application/json' -d @test-files/1-create-asha.json
curl -s -w '\n' -X POST localhost:8000/customers -H 'Content-Type: application/json' -d @test-files/2-create-ravi.json
```

Each answer says `success` and shows the stored customer with `customer_id` and `name` (the mapping worked), plus the
`created_at` and `updated_at` MongoDB added.

## Use the finished project instead

Copy `project/customers-api` into your projects folder (the one PSense SCD shows under **Projects**), open it, and run it.

## Good to know

- The MongoDB wizard writes a default filter, `{"_id": "${input.id}"}`. Insert one doesn't use it; the Try-it flows that read, change or delete one customer set their own.
- The Script Editor's own **Run** button does not work on PSense SCD 1.2.90; test a transformer by running the flow.
