# PSense workflows that run a business

Four everyday business workflows, built in **PSense SCD 1.2.84** from nodes, with no code. Each one has a video on YouTube, and this repo has everything the video uses:
- the flow files
- the test files
- a step-by-step guide
- notes on how it works

| # | Workflow | What it does | Video |
|---|---|---|---|
| 1 | [Orders and stock](workflows/01-orders-and-stock/README.md) | takes stock once and only in full, makes a shipping label, writes the ledger; problems go to a person | link added after upload |
| 2 | [Receipt to ledger](workflows/02-receipt-to-ledger/README.md) | a local vision model reads a receipt, MongoDB checks the sums, a correct one is posted as a double entry | link added after upload |
| 3 | [Daily digest](workflows/03-daily-digest/README.md) | every morning, orders, revenue, leads and tickets, with the change since the last digest | link added after upload |
| 4 | [Article atomizer](workflows/04-article-atomizer/README.md) | turns an article into a summary, a newsletter blurb and checked quote cards | link added after upload |

## Start here

1. [Set up once](workflows/setup/README.md). You need PSense SCD 1.2.84, MongoDB, and Ollama for the two AI workflows.
2. Pick a workflow, and follow its README: copy the flows, launch, run `run_tests.py`, and compare with "What you should see".
3. Read the [notes](workflows/notes/README.md) to understand the building blocks, or when something does not work.

## Layout

```text
workflows/
  setup/                how to set up PSense, MongoDB and Ollama once; the project config and .env example
  01-orders-and-stock/  README.md · flows/ · test-files/ · run_tests.py
  02-receipt-to-ledger/ README.md · flows/ · receipts/ · run_tests.py
  03-daily-digest/      README.md · flows/ · run_tests.py
  04-article-atomizer/  README.md · flows/ · test-files/ · run_tests.py
  notes/                how the building blocks work, and troubleshooting
```

Every workflow README has the same parts:
1. what it does
2. what you need
3. what is in the folder
4. how to run it
5. how it works, step by step
6. what you should see
7. things to know
8. a try-it task

## Good to know

- **Everything runs on your own computer.** No cloud account is needed. The AI models run locally through Ollama, so receipts and articles never leave your machine.
- **All data is made up**: the shop, its customers, the receipts and the article.
- **The `_v2` in flow names** (for example `order_fulfilment_v2`) is only the version in our project. It matches what you see in the videos.
- **Questions or problems:** open an issue in this repo. Say which workflow, what you sent, and what came back.
