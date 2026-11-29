# 02 · Receipt to ledger

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** `qwen3-vl:4b-instruct` (local, through Ollama)

## What it does

A receipt picture goes in. A few seconds later it is in the books, as a balanced double entry. When the numbers on it do not add up, it goes to a person as an audit ticket instead.

The model only copies what is printed. MongoDB does the maths, in exact decimals. Every step is a PSense node. There are no scripts.

## What you need

- MongoDB, the Workflow API and Ollama with `qwen3-vl:4b-instruct` (see [setup](../setup/README.md)).
- `RECEIPT_INBOX` in the project's `.env`, pointing at your receipts folder.
- Flow to launch: `receipt_ledger_v2`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/receipt_ledger_v2/` | the flow (`POST /receipt_uploaded_v2` with `{"file_name": "..."}`) |
| `receipts/` | three sample pictures: a café receipt that adds up, an office receipt whose total is wrong, and a note that is not a receipt |
| `run_tests.py` | sends five test cases and prints the results |

## Run it

1. Copy `flows/receipt_ledger_v2` into your project's `src/flows/`, then **View ▸ Reload**.
2. Copy the three pictures from `receipts/` into your receipts folder (`RECEIPT_INBOX`).
3. Start the Workflow API (**Servers** tab).
4. **Run ▸ Run Flow**, tick `receipt_ledger_v2`, then **Launch (1)**.
5. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

## How it works

| Step | Node | Job |
|---|---|---|
| `receipt_in` | HTTP listener | takes a file name. The schema refuses a path or a file that is not .png, .jpg, .jpeg or .webp |
| `find_file`, `image_path` | mappings | the receipt id and the file's path in the receipts folder |
| `try_read` ▸ `read_receipt` | Parallel Gate + LLM node | the vision model copies the shop, the date, every line, the tax and the total. Its prompt says: never calculate |
| `the_facts` | mapping | the amounts as text, and the date as an ISO date |
| `save_draft` | MongoDB | stores the draft |
| `check_sums` | MongoDB (Aggregate) | turns every amount into an exact decimal, sums the lines, adds the tax, and compares with the printed total. A difference under 2 cents counts as a match |
| `judge` | mapping | writes the problems in plain words, and the double entry |
| `remember_check` | mapping | keeps the judged receipt in the message header |
| `route_receipt` | Gate | **missing** file (no ticket) · **audit** (a ticket, priority 4, Medium) · **post** |
| `pick_path`, `keep_chosen` | mappings | take the result of the path that ran |
| `save_entry` | MongoDB | stores the result |
| `reply` | mapping | the reply is read back from what was saved |

The double entry for a posted receipt:

| Account | Debit | Credit |
|---|---|---|
| 6100 Expenses | total − tax | |
| 1400 Input tax | tax | |
| 2000 Accounts payable | | total |

## What you should see

| Case | Result |
|---|---|
| `cafe.png` (Corner Cup Cafe) | `posted`: 24.75 + 1.98 = 26.73, the same as the printed total. Journal: 24.75 and 1.98 debit, 26.73 credit |
| `2-office-supplies.png` | `needs_audit`: "the items plus tax come to 113.58 but the receipt total says 123.58 (difference 10.00)". A ticket is raised |
| `3-not-a-receipt.png` | `needs_audit`: no purchased items, no total, no vendor. A ticket is raised |
| `no-such-receipt.png` | `file_not_found`: "no such file in the receipts folder". No ticket |
| `..\notes.txt` | HTTP 422, refused by the schema |

The ticket's details carry the database's own figures, such as `items_total`, `computed_total`, `variance` and `total_matches`. Open it under **Tools ▸ Workflow**.

## Things to know

- **The model reads the picture straight from its path.** The LLM node's `image_field` accepts a file path, so no script is needed to load the file.
- **Mapping formulas cannot add up a list**, and decimals in plain formulas are not exact. That is why the maths is a MongoDB pipeline with `$toDecimal`.
- **The receipt id comes from the file name.** Send the same picture under another name, and it is a second receipt.
- **Every attempt is kept** in `expense_ledger` with its status. Only `posted` receipts carry a journal.
- **The date** is read in these formats: 2026-11-18, 18/11/2026, 18-11-2026, 18.11.2026, 18 Nov 2026, Nov 18, 2026. An impossible date (31/02) is not accepted.

## Try it yourself

Make a copy of `cafe.png` with a different tax amount on it, put it in the receipts folder, and send its name. It should go to audit, and the ticket should show the difference.
