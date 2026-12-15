# 2 · Build it with the assistant

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `customers-ai` · **AI model:** `qwen3.5:9b` (local, Ollama)

## What it shows

The same flow as [lesson one](../01-build-it-by-hand/README.md), built by the assistant in **Build mode**: you describe the
work, check the plan, let it build, test what it made, and finish the two settings it couldn't know.

```
Start ─▶ HTTP Listener ─▶ Transformer ─▶ MongoDB Outbound ─▶ End
         POST /customers   maps the fields    Insert one
         port 8000         (you add this)     localhost:27017 · academy.customers
```

## What you need

- PSense SCD 1.2.90, and lesson one done.
- MongoDB on `localhost:27017`.
- Ollama with `qwen3.5:9b`. Load it before you plan (a cold model can miss the planner's time limit):
  `curl -s localhost:11434/api/generate -d '{"model":"qwen3.5:9b","prompt":"OK","stream":false,"keep_alive":"60m"}'`
- An empty project named `customers-ai`, with lesson one's two test files in its `test-files/` folder.

## What is in this folder

| Path | What it is |
|---|---|
| `project/customers-ai/` | the finished project: the assistant's flow `map_the_fields_of`, after the two fixes |
| `project/customers-ai/test-files/` | `1-create-asha.json` and `2-create-ravi.json` (the same as lesson one) |
| `psense-academy-first-flow-2-build-it-with-the-assistant.pdf` / `.docx` | this lesson as a written guide with marked screenshots |

## Build it

1. Open `customers-ai`. Under the chat box, choose **Build** in the mode menu (Chat · Build · Edit).
2. In **Plan & Generate**, type the request and press **Plan**:

   ```text
   Map the fields of each new customer with a Transformer. Insert the customer into MongoDB, database academy, collection customers.
   ```

3. Check the plan: it starts when a request arrives over HTTP POST (the default), then the Transformer, then MongoDB, Insert one.
4. Fill in **Database** `academy` and press **Confirm**. On 1.2.90 the first press only saves your answers: press **Confirm** again.
5. The build asks for the MongoDB server: `localhost`, database `academy`. **Submit**.
6. **Save to: customers-ai** ▸ **Save to project & Run**.

## Check it, and finish it

| Node | As built | Change |
|---|---|---|
| HTTP Listener | POST, port 8088, path `map_the_fields_of` | port **8000**, path **customers** |
| Transformer | mapping empty | paste lesson one's `transformer-mapping.json` (Mapping Editor ▸ Script ▸ Save) |
| MongoDB Outbound | localhost:27017, `academy`, `customers`, Insert one | nothing |

Then **Validate** (one warning: the flow has no description), **Save**, **Run** ▸ **Launch**.

## Test it

```bash
curl -s -w '\n' -X POST localhost:8000/customers -H 'Content-Type: application/json' -d @test-files/1-create-asha.json
curl -s -w '\n' -X POST localhost:8000/customers -H 'Content-Type: application/json' -d @test-files/2-create-ravi.json
```

Each customer is stored with `customer_id` and `name`, just like in lesson one.

## Good to know

- **Describe the steps, not how the flow starts.** A sentence like "Receive a customer from the website" is read as a step: the plan may turn it into an outgoing HTTP call, or ask which service you mean. The plan's start choice gives you the listener.
- The listener's path is named after the first words of your request; change it on the node.
- The draft canvas's **Apply** makes a new project named after the plan (`plan_…`). Use **Save to project** in the plan instead.
- The assistant set up the Transformer step but not its field names: always test what it builds.
