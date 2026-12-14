# 4 · Bring your Boomi process

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** a new one, `orders_from_boomi` · **AI model:** none

## What it shows

A Boomi process export goes into PSense SCD's importer, and comes out as one flow with the same shape. Then we read every warning out loud and run it:

1. The import maps 6 of 6 elements: listener, map, Try/Catch, insert, log, e-mail.
2. It lists six warnings: confirm the listener path, rebuild the field mappings, set the database password (Boomi encrypts it in exports, so none comes across), and check the SQL dialect.
3. It runs. A good order lands in Postgres. A bad one fails at the insert, and the team gets the e-mail.

## What you need

- PSense SCD 1.2.90, and Postgres and Mailpit from the [set-up](../setup/README.md) (`docker compose … up -d`; Postgres creates the `boomi_orders` table on its first start).
- No other project running: this one uses ports 8000 and 8082.

## What is in this folder

| Path | What it is |
|---|---|
| `boomi-export/order_sync_boomi_export.zip` | the Boomi export: a process (Order Sync) with two connections, three operations, a map and a profile. **Synthetic**: written in Boomi's public component-XML format, not taken from a customer |
| `imported/Order_Sync/` | what the importer produced on 1.2.90 in the video, to compare with yours |
| `test-files/1-good-order.json` | `{"id": "BOOMI-2001", "total": 4850}` |
| `test-files/2-bad-order.json` | `{"id": "BOOMI-2002", "total": "not-a-number"}` |

## Run it

1. Explorer ▸ **PROJECTS** ▸ **Import from Boomi / Mule / Infor ION / BPMN / n8n**.
2. Name the project `orders_from_boomi`, choose `boomi-export/order_sync_boomi_export.zip`, then **Create & Import**.
3. Read the report, then open the steps it names: the listener, the map and the insert.
4. **Run ▸ Run Flow ▸ Launch**.
5. Send both orders:

   ```bash
   curl -s -X POST http://localhost:8000/orders -H 'Content-Type: application/json' -d @test-files/1-good-order.json
   ```

   ```bash
   curl -s -X POST http://localhost:8000/orders -H 'Content-Type: application/json' -d @test-files/2-bad-order.json
   ```

6. Look in Postgres, and in Mailpit (http://localhost:8025):

   ```bash
   docker compose -f ../setup/docker-compose.yml exec postgres psql -U postgres -d psense_test_suite -c "select * from boomi_orders"
   ```

## What you should see

| Step | Result |
|---|---|
| Import | "Successfully imported 1 flow! · 100% fidelity · 6/6 elements mapped", then one info line and **6 warnings** |
| The flow | `Order_Sync__start_1` (listener, `POST /orders`) → `ERP_order_to_DB_row_2` (Transformer, pass-through) → a Try/Catch: try `Insert_order_4` (PostgreSQL); catch `Log_failure_5` → `Email_ops_6` |
| The insert step | `localhost:35432`, user `postgres`, table `boomi_orders`, and `"password": "${credential:Orders_DB__password}"`: a credential for you to fill in |
| BOOMI-2001 | try path: `INSERT 0 1` |
| BOOMI-2002 | catch path: "Mail sent successfully". Not written |
| Postgres | one row: `BOOMI-2001 | 4850` |
| Mailpit | "Order sync failed - PIPELINE Error Notification from TRY_CATCH", from `boomi-alerts@demo.local` to `integration-ops@demo.local`, with the failed step and the error (`invalid input for query argument $2: 'not-a-number'`) |

## Things to know

- **The one limit, said in the video:** the demo database doesn't check passwords (trust authentication), so this ran without one. On a real database, set the credential first.
- **This is a six-step process.** A bigger one will have a longer list of warnings. Read every one before you run it.
- **The field mappings came across as a pass-through.** The input already matches the table, so it works here. With your own data, rebuild the mapping.
- **The importer also takes MuleSoft, Infor ION, BPMN and n8n exports.** Only the Boomi import is shown here.

## Try it

Add a **Task** node to the catch path, so a failed order also opens a ticket for a person (as in [episode 1](../01-the-2am-failure/README.md)).
