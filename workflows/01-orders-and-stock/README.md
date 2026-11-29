# 01 · Orders and stock

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** none

## What it does

A paid order comes in. The stock is taken once, and only in full. A shipping label is made, and the sale goes into the ledger. When something is wrong (too little stock, an unknown item, the courier down), the order goes to a person as a review ticket instead of being lost.

Every step of the order flow is a PSense node. There are no scripts.

## What you need

- MongoDB and the Workflow API (see [setup](../setup/README.md)).
- Flows to launch: `stock_update`, `courier_stub` and `order_fulfilment_v2`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/order_fulfilment_v2/` | the order flow (`POST /order_paid_v2`) |
| `flows/courier_stub/` | a stand-in for the courier (`POST /create_label`). Postcode `00000` plays "the courier is down" |
| `flows/stock_update/` | sets stock levels (`POST /stock_set`). A set-up helper; it uses two short scripts |
| `test-files/` | the stock list and five sample orders |
| `run_tests.py` | sends all 12 test cases and prints the results |

## Run it

1. Copy the three folders in `flows/` into your project's `src/flows/`, then **View ▸ Reload**.
2. Start the Workflow API (**Servers** tab).
3. **Run ▸ Run Flow**, tick `stock_update`, `courier_stub` and `order_fulfilment_v2`, then **Launch (3)**.
4. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

## How it works

| Step | Node | Job |
|---|---|---|
| `order_in` | HTTP listener | takes the order and checks it against a schema (an order with no items is refused with 422) |
| `shape_order` | mapping | cleans the order and prices each line |
| `check_stock` | Parallel Gate | keeps the order on one path, and reads the stock from MongoDB (`find_stock`) on the other |
| `join_stock`, `check_lines`, `assess` | mappings | work out the facts: short lines, unknown items, an item on two lines, whether this order took stock before |
| `decide` | Decision node | three rules that never overlap: **duplicate**, **hold** or **fulfil** |
| `plan_order`, `remember_order` | mappings | lay out the lines to take, and keep the order in the message header |
| `route_order` | Gate | one path per decision |
| ↳ duplicate | mapping | nothing is done twice |
| ↳ hold | mapping + Task node | raises a review ticket (priority 4, Medium); no stock is taken |
| ↳ fulfil | see below | takes the stock, then ships or asks a person |
| `settle` | mapping | the final result |
| `save_ledger` | Gate + MongoDB | writes the ledger and adds up the order total (or counts a repeat) |
| `reply` | mapping | the reply is read back from the ledger |

**The fulfil path:**

1. **`take_stage` ▸ `take_stock` (For-Each).** For each line, `take_line` is one MongoDB update. It takes the stock only if enough is left, and only if this order has not taken it before:

   ```json
   {"sku": "${input.sku}", "stock": {"$gte": "${input.qty}"}, "applied_orders": {"$ne": "${header.order.order_id}"}}
   ```

2. **`recount`.** It reads back what this order now holds.
3. **`ship_or_review` (Gate):**
   - **twin:** the same order arrived twice at once.
   - **review:** a line could not be taken. No label is made, and a ticket is raised at priority 9 (Critical).
   - **ship:** a Try-Catch (`ship_label`) asks the courier for a label. If the courier fails, a ticket is raised at priority 9 (Critical), and the stock stays taken.

## What you should see

Stock at the start: 20 blue mugs, 7 medium T-shirts, 2 red caps.

| # | Case | Result |
|---|---|---|
| 1 | normal order (2 mugs, 1 T-shirt) | `fulfilled`, label made, total 44.99; mugs 20 → 18 |
| 2 | 2 T-shirts | `fulfilled`; low stock: TEE-M, 4 left |
| 3 | postcode 00000 (courier down) | `label_failed`; stock taken; ticket raised (Critical) |
| 4 | 5 caps, 2 in stock | `on_hold`; nothing taken; ticket raised (Medium) |
| 5 | no items | HTTP 422, refused by the schema |
| 6 | order 1 sent again | `duplicate_order`; nothing taken |
| 7 | the same item on two lines | `on_hold`: "MUG-BLUE is on more than one line" |
| 8 | an unknown item | `on_hold`: "unknown product HAT-GREEN" |
| 9-10 | two customers, the last 2 caps, at the same moment | one `fulfilled`; the other `stock_changed`, takes nothing, gets a ticket (Critical) |
| 11-12 | the same order twice at the same moment | one `fulfilled`; the twin `duplicate_order`; the stock is taken once |

Tickets: **Tools ▸ Workflow**.

## Things to know

- **The Decision node must sit at the top level of the flow, not inside a box.** That is why `decide` comes before `route_order`. In 1.2.84, a Decision node inside a box does not load its rules.
- **Step names need at least 5 characters**, or the editor refuses to save the flow.
- **The fulfil path has boxes three levels deep.** The canvas cannot draw that cleanly yet. Open the inner boxes one at a time, or read the flow files.
- **Order ids are remembered.** Send the same id again and you get `duplicate_order`. Use new ids for a fresh run.

## Try it yourself

Set the caps to 6 (edit `test-files/0-stock.json`), and send the 5-cap order (`4-order-too-many.json`) again with a new id. It should now be fulfilled.
