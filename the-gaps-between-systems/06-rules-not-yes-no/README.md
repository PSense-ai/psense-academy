# 6 · More than yes or no: a decision table

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.90 · **Project:** `order-release-demo` · **AI model:** none

## What it shows

Most flows ask one question with two answers. This one routes each order with a decision table (DMN), and every outcome carries its reason:

| Row | When | Route | Why |
|---|---|---|---|
| 1 | times received > 1 | duplicate | "Seen before: not written twice" |
| 2 | credit "on hold" | hold → a ticket | "Credit on hold: finance checks" |
| 3 | credit "new account" and amount > 10,000 | review → a ticket | "New account: sales checks it" |
| 4 | credit "good" or "new account" | fulfil → written to `orders-db` | "Within the rules: written now" |
| none fits | | escalate → a ticket: a person decides | "No matching DMN rule" |

The hit policy is FIRST: the first row that fits wins. Then a finance change to one cell (the new-account limit, 10,000 → 25,000) changes what happens to the next order, and the flow isn't touched.

## What you need

- The `order-release-demo` project from the [set-up](../setup/README.md), with the Workflow API running (the tickets go through it).
- Flow to launch: `order_rules`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/order_rules/` | the flow: `POST /order_rules` → keep the order → log it by its order number (`demo_orders.received`, counting how often it came) → the facts → the Decision node → a gate by route |
| `flows/order_rules/resources/rule_table/rules/order_rules.dmn` | the table, as it starts (limit 10,000) |
| `test-files/1-…` to `5-…` | the five orders from the video: good credit, the same order again, credit on hold, a new account at $32,000, and one with no credit status |
| `test-files/6-after-the-change-new-account-18400.json` | the order sent after the table change |

## Run it

1. Copy `flows/order_rules` into `order-release-demo/src/flows/`, **View ▸ Reload**, then **Run ▸ Run Flow ▸ Launch**.
2. Send the five orders, in order:

   ```bash
   for f in test-files/[1-5]-*.json; do curl -s -X POST http://localhost:18250/order_rules -H 'Content-Type: application/json' -d @"$f"; echo; done
   ```

3. **Tools ▸ Workflow**: open the three new tickets.
4. Change the table: in row 3, set the amount cell from `> 10000` to `> 25000`. Save.
5. Relaunch the flow (**Run ▸ Stop**, then **Launch**), and send the last order:

   ```bash
   curl -s -X POST http://localhost:18250/order_rules -H 'Content-Type: application/json' -d @test-files/6-after-the-change-new-account-18400.json
   ```

## What you should see

| Order | Result |
|---|---|
| ORD-2211, Granite Works, $24,800, good | written to `orders-db` |
| ORD-2211 again | "seen before": nothing written |
| ORD-2212, Bayside Foods, $18,400, on hold | ticket, route hold: "Credit on hold: finance checks" |
| ORD-2213, Larkspur Tools, $32,000, new account | ticket, route review: "New account: sales checks it" |
| ORD-2214, Kestrel Labs, $6,200, no credit status | ticket, route escalate: "No matching DMN rule" |
| ORD-2215, Harbor & Pine, $18,400, new account (after the change) | written to `orders-db` |

Each ticket (type `ORDER_REVIEW`, for `guest:demo.ops`) shows the route, the rule that fired, why, and which table it came from.

## Things to know

- **Two limits, said in the video:** in 1.2.90 the engine reads part of DMN: first-match tables (hit policy FIRST, RULE ORDER or ANY take the first row that fits) and simple cells (`-`, `"text"`, `"a","b"`, `not(…)`, `[a..b]`, `<`, `<=`, `>`, `>=`, `=`). And a changed table takes effect when the flow is relaunched.
- **The DMN editor in 1.2.90:** opening a `.dmn` under `src/` from the Explorer may show a 404. Edit the file as text instead: the cell is `<text>&gt; 10000</text>` in the `new_account_limit` rule. Saving from the DMN editor also renumbers the rule ids (Rule_1, Rule_2 …), so the tickets then name the row by number.
- **Nothing is guessed.** An order that fits no row goes to a person, with "No matching DMN rule".
- **The order log** (`demo_orders.received`) is how the table knows an order came before. To start again, empty it and `demo_orders.orders` in `orders-db`.

## Try it

Add a row above row 4: credit "good" and amount > 100,000 → `review`, "Big order: sales checks it". Relaunch and send a $150,000 order with good credit.
