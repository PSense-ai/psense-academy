# The gaps between systems

Seven short videos on what happens **between** systems: a failed order, an approval nobody answers, a receipt that doesn't add up, a process moved from Boomi, an escalation, a rule, a deadline. Each one is a real run on **PSense SCD 1.2.90**, and this folder has the flows and test files from that run, so you can repeat it on your own machine.

| # | Video | What you run | Folder |
|---|---|---|---|
| 1 | An order fails at 2 a.m. | an order sync that retries, parks the order, opens a task with a deadline, and replays the order once the database is back | [01-the-2am-failure](01-the-2am-failure/README.md) |
| 2 | Nobody replied by Friday. The ticket escalated itself. | a big order waits for a manager inside the flow; the requester can't approve it; the deadline escalates it | [02-nobody-replied](02-nobody-replied/README.md) |
| 3 | The AI copies. The database counts. | a local vision model copies a receipt, MongoDB does the maths, a mismatch goes to a person | [workflows/02-receipt-to-ledger](../workflows/02-receipt-to-ledger/README.md) (the same flow, unchanged) |
| 4 | Bring your Boomi process | import a Boomi process export, read the six warnings, run it | [04-bring-your-boomi-process](04-bring-your-boomi-process/README.md) |
| 5 | Nobody answered. Who gets told next? | an escalation matrix as a file, and a small flow that e-mails each level | [05-escalation-matrix](05-escalation-matrix/README.md) |
| 6 | More than yes or no | a decision table (DMN) routes each order and gives the reason | [06-rules-not-yes-no](06-rules-not-yes-no/README.md) |
| 7 | Change a setting, not the flow | one more profile in a preset file gives those tickets a deadline | [07-presets-not-code](07-presets-not-code/README.md) |

## Start here

1. [Set up once](setup/README.md): PSense SCD 1.2.90, Docker for the test databases and the mail catcher, two projects, and the Workflow API settings.
2. Pick an episode and follow its README.

Episodes 2, 5, 6 and 7 build on one project, `order-release-demo`, in that order. Episode 1 uses `order-sync-demo`; episode 4 makes its own project.

## Layout

```text
the-gaps-between-systems/
  setup/                         docker-compose.yml, the two project skeletons, the who-may-decide rules
  01-the-2am-failure/            README.md · flows/ · test-files/
  02-nobody-replied/             README.md · flows/ · test-files/
  04-bring-your-boomi-process/   README.md · boomi-export/ · imported/ · test-files/
  05-escalation-matrix/          README.md · flows/ · shared/escalations/ · test-files/
  06-rules-not-yes-no/           README.md · flows/ · test-files/
  07-presets-not-code/           README.md · presets/sla/ · test-files/
```

## Good to know

- **Everything runs on your own computer.** The e-mails go to Mailpit, a local mail catcher. Nothing is sent out.
- **The deadlines are demo values**: 2 or 3 minutes, so you can watch them pass. Each file says what it would be in production.
- **All data is made up**: the companies, orders, people and e-mail addresses.
- **The Boomi side** in the videos comes from Boomi's public documentation, read on the dates the videos give. The Boomi export in episode 4 is synthetic: written in Boomi's component-XML format, not taken from a customer. Boomi is a trademark of Boomi, LP. PSense is not affiliated with Boomi.
- **Questions or problems:** open an issue in this repo. Say which episode, what you sent, and what came back.
