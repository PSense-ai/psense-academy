# PSense Academy

Videos and hands-on material for learning **PSense SCD**, the desktop app where you build, run and check flows.
Every video has its files here: written guides, flows, test files and set-up steps, so you can do the same on your own computer.

| Series | Lessons | Start with |
|---|---|---|
| **Tool tours**: where everything is, and the everyday buttons | 2 | [tool-tours](tool-tours/README.md) |
| **Your first flow**: one flow built by hand, then with the assistant | 2 | [your-first-flow](your-first-flow/README.md) |
| **Ten everyday workflows**: business workflows built from nodes | 10 | [workflows](workflows/README.md) and the table below |
| **The gaps between systems**: what happens when an order fails, an approval waits, a process moves from Boomi | 7 | [the-gaps-between-systems](the-gaps-between-systems/README.md) |

New to PSense SCD? Watch the two tool tours first, then build your first flow, then pick a workflow.

## Tool tours

Two short videos, recorded on **PSense SCD 1.2.90**, for your first hour with the app. Each has a written guide with marked screenshots (a page here, plus PDF and Word).

| # | Video | Length | Guide |
|---|---|---|---|
| 1 | Find your way around PSense SCD | 4:44 | [tool-tours/01-find-your-way-around](tool-tours/01-find-your-way-around/README.md) |
| 2 | The everyday buttons: create, run, watch, stop | 3:40 | [tool-tours/02-the-everyday-buttons](tool-tours/02-the-everyday-buttons/README.md) |

## Your first flow

One small flow, built by hand and then with the assistant on **PSense SCD 1.2.90**: a website sends a new customer, the Transformer maps its fields, and MongoDB saves it. It ends with **Try it**: seven more small flows that use the same MongoDB node to read, change, delete, find, count, insert many and upsert.

| # | Video | Length | Folder |
|---|---|---|---|
| 1 | Build it by hand: save a customer in MongoDB | 6:17 | [your-first-flow/01-build-it-by-hand](your-first-flow/01-build-it-by-hand/README.md) |
| 2 | Build it with the assistant: the same flow, from a request in plain words | 3:54 | [your-first-flow/02-build-it-with-the-assistant](your-first-flow/02-build-it-with-the-assistant/README.md) |

## Ten everyday workflows

Ten everyday business workflows, built in **PSense SCD 1.2.84** from nodes: no code in 1 to 4, and a few short scripts in 5 to 10. Each one has a video on YouTube, and this repo has everything the video uses:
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
| 5 | [Lead capture and Slack alert](workflows/05-lead-capture/README.md) | cleans a web-form lead, keeps one record per email, and alerts Slack for a business address | link added after upload |
| 6 | [Content publishing to LinkedIn](workflows/06-content-publishing/README.md) | a local model drafts a LinkedIn post from an article; a person approves or rejects it, and only an approved post goes out | link added after upload |
| 7 | [Customer support triage](workflows/07-support-triage/README.md) | a local model sorts each support email: a critical bug alerts Slack, billing becomes a ticket, a how-to question gets a draft from the help articles | link added after upload |
| 8 | [Milestone invoicing](workflows/08-milestone-invoicing/README.md) | a finished milestone becomes an invoice with exact decimal sums; a doubtful one goes to a person for review | link added after upload |
| 9 | [Meeting to tasks](workflows/09-meeting-to-tasks/README.md) | a local model finds the action items in a meeting, written or recorded, and raises one ticket per item | link added after upload |
| 10 | [Database backup](workflows/10-database-backup/README.md) | every night, MongoDB goes into one gzip file that is read back and checked; a second copy, and copies older than 30 days removed | link added after upload |

### Start here

1. [Set up once](workflows/setup/README.md). You need PSense SCD 1.2.84, MongoDB, and Ollama for the AI workflows (2, 4, 6, 7 and 9).
2. Pick a workflow, and follow its README: copy the flows, launch, run `run_tests.py`, and compare with "What you should see".
3. Read the [notes](workflows/notes/README.md) to understand the building blocks, or when something does not work.

## The gaps between systems

Seven videos, made on **PSense SCD 1.2.90**: what happens between systems when an order fails, an approval waits, a receipt doesn't add up, a Boomi process moves over, an escalation needs the next person, a rule decides, and a deadline changes. Every flow, preset and test file is in [the-gaps-between-systems](the-gaps-between-systems/README.md), with its own set-up.

## Layout

```text
tool-tours/               the two tool tours: a guide page, PDF and Word for each
your-first-flow/          your first flow: the finished project, test files, Try-it list, guide (PDF and Word)
workflows/
  setup/                  how to set up PSense, MongoDB and Ollama once; the project config and .env example
  01-orders-and-stock/    README.md · flows/ · test-files/ · run_tests.py
  02-receipt-to-ledger/   README.md · flows/ · receipts/ · run_tests.py
  03-daily-digest/        README.md · flows/ · run_tests.py
  04-article-atomizer/    README.md · flows/ · test-files/ · run_tests.py
  05-lead-capture/        README.md · flows/ · test-files/ · run_tests.py
  06-content-publishing/  README.md · flows/ · test-files/ · tools/ · run_tests.py
  07-support-triage/      README.md · flows/ · test-files/ · run_tests.py
  08-milestone-invoicing/ README.md · flows/ · test-files/ · run_tests.py
  09-meeting-to-tasks/    README.md · flows/ · test-files/ · run_tests.py
  10-database-backup/     README.md · flows/ · test-files/ · run_tests.py
  notes/                  how the building blocks work, and troubleshooting
the-gaps-between-systems/ the seven "gaps between systems" episodes, with their own setup/
```

Every workflow README (in `workflows/`) has the same parts:
1. what it does
2. what you need
3. what is in the folder
4. how to run it
5. how it works, step by step
6. what you should see
7. things to know
8. a try-it task

## Good to know

- **Everything runs on your own computer.** No cloud account is needed: only the optional Slack and LinkedIn steps send anything out. The AI models run locally, so receipts, articles, emails and meetings never leave your machine.
- **All data is made up**: the tours' example project, the shop, its customers, the receipts, the article, the leads, the support emails, the milestones and the meetings.
- **The `_v2` in flow names** (for example `order_fulfilment_v2`) is only the version in our project. It matches what you see in the videos.
- **Questions or problems:** open an issue in this repo. Say which workflow, what you sent, and what came back.
