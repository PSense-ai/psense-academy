# PSense Academy

Training videos for PSense: a learning path from a first-time user to an expert, plus short clips (Quick Bytes) for YouTube Shorts. Team: Nikhil, Samad, Praneetha. Recording build: **PSense SCD 1.2.84**.

## Learning from our videos

The workflows from our YouTube videos are in **[workflows/](workflows/README.md)**:
- orders and stock
- receipt to ledger
- daily digest
- article atomizer

Each one has its flow files, test files and a step-by-step guide. Learning notes are in [workflows/notes/](workflows/notes/README.md).

## For the team

Start with the two plan files:

- `runbook/PSense-Academy-Plan.md` (and `.pdf`): the route. Every course and lesson, in order.
- `runbook/PSense-Academy-Team-Plan.md` (and `.pdf`): who owns what, who reviews whom, how a day runs.

## Layout

```
workflows/ the workflows from our videos: flows, test files, guides and learning notes (for learners)
runbook/   the plan (source of truth for courses, lessons, durations, rules)
brand/     brand.md (version, colours, fonts, logo), glossary.md (one word per thing), assets/
lessons/   one YAML file per lesson: the work state
labs/      starter project + run.md for each lab lesson
scripts/   narration script + scene plan per lesson
bytes/     one YAML file per Quick Byte
logs/      one file per person per day, append-only
out/       renders (not committed)
```

## Every session

**Start:** `git pull` → read the lesson statuses and the 3 newest logs → pick your next lesson → claim it (status, owner, time), commit and push at once.

**End:** update your lesson file → add to `logs/<date>-<name>.md` → commit and push.

Never edit someone else's log, claim or lesson file. Never commit `out/`, credentials or customer data. The full rules are in the plan files.
