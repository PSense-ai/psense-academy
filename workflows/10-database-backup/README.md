# 10 · Database backup

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** none

## What it does

Every night at 02:00, your MongoDB databases go into one compressed file. The flow then opens the file again and reads every document back, to prove the backup is complete.

- A good backup gets a second copy in another folder, and backups older than 30 days are removed.
- A bad backup is renamed, so it is never taken for a backup. It can raise an alert in Slack.
- Every backup, good or bad, is logged in MongoDB.

PSense nodes take the request, pick the lane, post to Slack and write the log. Short scripts (Transformers) do the file work.

## What you need

- MongoDB (see [setup](../setup/README.md)).
- Flows to launch:
  - `db_backup`, the backup itself.
  - `backup_schedule`, the 02:00 timer. It is optional.
- Disk space: about the size of your databases, compressed, for each day kept.
- Optional: Slack, only for the alert about a failed backup. Set `SLACK_WEBHOOK_URL` in `.env`.
- No AI model is needed.

The settings go in the `ops-automations` project's `.env`. All of them are optional: leave a line out for its default.

| Setting | Default | What it is |
|---|---|---|
| `BACKUP_DATABASES` | every database except `admin`, `config` and `local` | the databases to back up, separated by commas |
| `BACKUP_DIR` | `psense_backups/primary` in your home folder | where the backups are written |
| `BACKUP_OFFSITE_DIR` | `psense_backups/offsite` in your home folder | where the second copy goes. Best on another disk or a network share |
| `BACKUP_KEEP_DAYS` | 30 | how many days of backups to keep |
| `BACKUP_MONGO_URI` | `mongodb://localhost:27017` | the MongoDB to back up |
| `SLACK_WEBHOOK_URL` | none | your Slack incoming-webhook address (the whole address, `https://hooks.slack.com/services/…`), for the alert |

**Which databases, by default:** every database on that MongoDB. In this project that is `ops_automations` and `ticket_db` (the other workflows' data), `database_backup` (this flow's own log), and any other database on the same server. To back up only some, set for example `BACKUP_DATABASES=ops_automations,ticket_db`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/db_backup/` | makes and checks one backup (`POST /backup_now` with `{}`, or with `{"min_bytes": 500}`, the smallest size a backup may have; 500 when it is not sent) |
| `flows/backup_schedule/` | every day at 02:00 (Asia/Kolkata), asks `db_backup` for a backup. Change the time and time zone in `nodes/nightly_trigger.json` (`daily_config`) |
| `test-files/1-backup-now.json` | an empty request: a normal backup |
| `test-files/2-too-small.json` | `{"min_bytes": 999999999}`, a size no backup here reaches, so this backup fails on purpose |
| `run_tests.py` | sends both and prints the replies |

## Run it

1. Copy the two folders in `flows/` into your project's `src/flows/`, then **View ▸ Reload**.
2. **Run ▸ Run Flow**, tick `db_backup` (and `backup_schedule` if you want the nightly backup), then **Launch**. The listener is ready about 20 to 30 seconds later.
3. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

## How it works

`db_backup`:

| Step | Node | Job |
|---|---|---|
| `backup_listener` | HTTP listener | takes `POST /backup_now`, with an optional `min_bytes` |
| `stamp_backup` | Expression | the date and time of this backup, to the millisecond |
| `name_backup` | Expression | from that time, the backup's id (`B-…`) and file name (`backup-YYYYMMDD-HHMMSS-mmm.json.gz`), so two backups never share a name. Also how it was started, and the minimum size (500 bytes unless sent) |
| `export_database` | Transformer | writes every document of every database into one gzip file, one line per document. A failed export is noted, not raised, so it still reaches the check |
| `read_back` | Transformer | opens the file again and reads every document. Notes a missing document, or a file under the minimum size |
| `compare_previous` | Transformer | notes a backup less than half the size of the previous one. Renames a bad backup to `.failed` |
| `route_backup` | If-Else gate | **good**, **bad** (only if a Slack address is set) or **quiet** (bad, and no Slack address: nothing more, it is still logged). Exactly one lane runs |
| ↳ `copy_offsite` | Transformer | lane **good**: the second copy, in `BACKUP_OFFSITE_DIR` |
| ↳ `prune_old` | Transformer | lane **good**: removes this flow's backups older than `BACKUP_KEEP_DAYS`, in both folders |
| ↳ `write_alert` | Transformer | lane **bad**: the alert text, and the Slack address from `.env` |
| ↳ `slack_alert` | HTTP Outbound | lane **bad**: posts the alert to Slack |
| `record_backup` | Transformer | the `status` and the `alert`, from the lane that ran |
| `save_backup` | MongoDB | stores the log record in `backup_log`, matched on the backup's id |
| `reply_backup` | Transformer | answers with the status, the file name, the counts, what was removed, the alert and the problems |

`backup_schedule`:

| Step | Node | Job |
|---|---|---|
| `nightly_trigger` | Scheduler | every day at 02:00, time zone `Asia/Kolkata` |
| `call_backup` | HTTP Outbound | `POST http://localhost:8000/backup_now` |

## What you should see

| Case | Result |
|---|---|
| `1-backup-now.json` | `backed_up`, alert `not needed`. `documents_read_back` equals `documents`: every document was read back from the file |
| | `pruned` is empty, unless a backup older than 30 days is in the folders |
| `2-too-small.json` | `backup_failed`. The file name ends in `.failed`, and `problems` says why: the archive is only so many bytes, under the minimum of 999999999 |
| | alert `not set up`, or `sent` when `SLACK_WEBHOOK_URL` is in `.env`. No second copy is made |

The counts and sizes depend on what is in your MongoDB. In this repo, that is the made-up data of the other workflows.

| `status` | Meaning |
|---|---|
| `backed_up` | the backup is complete, it has a second copy, and old backups were removed |
| `backup_failed` | the backup is missing documents, too small, much smaller than the previous one, or could not be made. See `problems` |
| `offsite_failed` | the backup is good, but the second copy could not be made |

The files on disk, after the two tests:

| Where | What |
|---|---|
| `psense_backups/primary` in your home folder (`BACKUP_DIR`) | `backup-YYYYMMDD-HHMMSS-mmm.json.gz` from test 1, and `….json.gz.failed` from test 2 |
| `psense_backups/offsite` in your home folder (`BACKUP_OFFSITE_DIR`) | the second copy of the test 1 backup only |
| MongoDB `database_backup`, collection `backup_log` | one record per backup: its time, status, file name, counts, size, what was removed, the alert and the problems |

## Things to know

- **A backup is good only when** every document reads back, the file is at least 500 bytes (or the `min_bytes` you send), and it is not less than half the size of the previous backup. Each backup is compared with the newest good one before it. If you narrow `BACKUP_DATABASES` or remove data on purpose, move the older, larger backups out of the folder first.
- **Only this flow's own files are ever removed:** files named `backup-YYYYMMDD-HHMMSS-mmm.json.gz` (or `.failed`), in the two backup folders, and only when the date in the name is more than `BACKUP_KEEP_DAYS` days ago. They are removed only after a good backup.
- **The log always goes to MongoDB on `localhost:27017`**, database `database_backup`, collection `backup_log` (set in `db_backup/nodes/save_backup.json`). `BACKUP_MONGO_URI` changes only which MongoDB is backed up.
- **The log and the reply hold file names and numbers only**, never the folders of your computer.
- **One line per document**, `{"db": …, "collection": …, "doc": …}`, in MongoDB's own JSON format (Extended JSON), so dates and ids keep their types.
- **The flow does not restore.** To restore, read the file with any gzip reader and insert each `doc` into its database and collection, for example with Python's `gzip`, `bson.json_util.loads` and `pymongo`. Try a restore into a test database now and then: a backup is only as good as the last restore that worked.
- **Without a Slack address the whole flow still runs:** a bad backup is renamed and logged, and nobody is told. A good backup posts nothing. Other workflows in this repo read the same `SLACK_WEBHOOK_URL`, so the alert goes to the same channel.
- **The Slack address stays out of the flow files.** `write_alert` hands it to `slack_alert` while the flow runs. Keep `.env` to yourself: the address lets anyone post to your channel.
- **A nightly backup runs only while the flows run.** Keep PSense SCD open with `backup_schedule` launched, and the computer awake at 02:00.
- **Every script is short** (30 lines at most) and does one job. Each one is in three places that must stay the same: its `script.py`, and two copies inside the node's JSON file. The **Script Editor** in PSense SCD keeps them in step when you click **Save**.
- **Do not click Apply Configuration on the gate `route_backup`.** On SCD 1.2.84 that rewrites a gate whose lanes were written as files. Edit the files instead, with the project closed in PSense SCD.

## Try it yourself

See the rotation work. Put a pretend backup dated 1 September, a file named `backup-20260901-020000-000.json.gz` with any text in it, in the `primary` backup folder. Run `run_tests.py` again: in the first reply, `pruned` now lists `primary/backup-20260901-020000-000.json.gz`, because it was more than 30 days old.
