# 09 · Meeting to tasks

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** `qwen2.5` (local, through Ollama), and the speech model faster-whisper `large-v3` for recordings (local)

## What it does

Send what was said in a meeting, as text or as a recording. A local AI model finds the action items: who does what, by when, and how urgent it is. Each action item becomes a ticket for a person, and a short summary goes to Slack if you set it up. A meeting sent twice creates nothing new.

The model's answer is not trusted as it is. A short script checks the names, the priorities, the quoted sentences and the duplicates. A recording is turned into text on your own computer, so the meeting never leaves the machine. Only the short summary goes to Slack.

## What you need

- MongoDB, the Workflow API and Ollama with `qwen2.5` (see [setup](../setup/README.md)).
- Flow to launch: `meeting_tasks`.
- Settings, in the `ops-automations` project's `.env`. All of them are optional:

  | Setting | Default | What it is for |
  |---|---|---|
  | `SLACK_WEBHOOK_URL` | none | the summary in Slack: your full incoming-webhook address, starting with `https://hooks.slack.com/services/`. Without it, nobody is told |
  | `WHISPER_MODEL` | `large-v3`, downloaded on first use | recordings: the full path of the folder that holds the speech model |
  | `OLLAMA_HOST` | `http://localhost:11434` | where Ollama listens |
  | `LLM_MODEL` | `qwen2.5:latest` | the Ollama model that finds the action items |

  This flow reads the whole Slack address, not `SLACK_WEBHOOK_PATH` like the digest. PSense reads `.env` when the flows start. After you change it, stop the flow and launch it again. Never share `.env`: the webhook address lets anyone post to your channel.
- Optional: Slack. Make an incoming webhook for a test channel (`https://api.slack.com/apps` ▸ **Create New App** ▸ **Incoming Webhooks**), and put its address in `SLACK_WEBHOOK_URL`, with no spaces and no quotes.
- Only for recordings: the speech model, about 3 GB. PSense SCD 1.2.84 already contains faster-whisper; you only need the model. Download it once, on Windows, in SCD's **Shell** tab, from the `ops-automations` project folder:

  ```powershell
  $py = "$env:LOCALAPPDATA\Programs\PSense SCD\resources\runtime\python\python.exe"
  & $py -c "from huggingface_hub import snapshot_download; snapshot_download('Systran/faster-whisper-large-v3', local_dir='models/faster-whisper-large-v3')"
  ```

  Then set `WHISPER_MODEL` to the full path of that folder, with forward slashes and no quotes, for example `WHISPER_MODEL=C:/path/to/ops-automations/models/faster-whisper-large-v3`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/meeting_tasks/` | the flow (`POST /meeting_transcript` with `{"meeting_id", "transcript"}` or `{"meeting_id", "audio_path"}`; `title`, `held_on` and `attendees` are optional) |
| `test-files/1-weekly-sync.json` | a weekly project sync with five action items |
| `test-files/2-status-chat.json` | a short status chat where nothing is left to do |
| `test-files/3-too-short.json` | a transcript of one word (refused) |
| `test-files/4-recording.json` | the same weekly sync as a recording: `audio_path` names `weekly-sync-notes.wav` |
| `test-files/weekly-sync-notes.wav` | spoken notes of the weekly sync, 39 seconds |
| `run_tests.py` | sends the written meetings and prints the results. With `--recording`, it sends the recording too |

The meetings are made up for this demo.

## Run it

1. Copy `flows/meeting_tasks` into your project's `src/flows/`, then **View ▸ Reload**.
2. Start the Workflow API (**Servers** tab).
3. **Run ▸ Run Flow**, tick `meeting_tasks`, then **Launch (1)**. The listener is ready about 20 to 30 seconds later.
4. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

   To send the recording too (set up the speech model first):

   ```bash
   python3 run_tests.py --recording
   ```

On a computer without a graphics card, each written meeting takes about a minute. The first recording takes about two minutes: loading the speech model alone takes about 20 seconds, and it stays loaded for the next one.

## How it works

| Step | Node | Job |
|---|---|---|
| `meeting_listener` | HTTP listener | takes the meeting. Without `meeting_id`, or with neither a transcript of at least 40 characters nor an audio path, it is refused with 422 |
| `route_input` | Gate (If-Else) | **audio** when an audio path is given, otherwise **text** |
| ↳ `transcribe` | Transformer | audio lane: turns the recording into text with faster-whisper, on this computer |
| `read_transcript` | Transformer | takes the text from the lane that ran. It stops when a recording holds too little speech |
| `extract_tasks` | LLM node | the local model lists the action items: title, assignee, due date, priority, and the sentence it came from |
| `make_meeting` | Expression | the meeting, tidied: id, title, date, attendees, source and transcript |
| `clean_tasks` | Transformer | checks the model's answer: names, priorities, quotes, duplicates. Gives each item its id |
| `find_existing` | MongoDB | looks for stored records of this meeting |
| `pick_new` | Transformer | a meeting handled before gets no new tickets |
| `each_task` | For-Each | one item at a time: |
| ↳ `write_ticket` | Transformer | lays out the ticket: name, priority and details |
| ↳ `raise_ticket` | Task node | creates the ticket |
| `pair_tickets` | Transformer | pairs each item with its ticket, sets the status, and decides whether a Slack summary is due |
| `route_summary` | Gate (If-Else) | **notify** when at least one ticket was created and a Slack address is set, otherwise **quiet** |
| ↳ `write_summary`, `slack_summary`, `summary_outcome` | Transformer, HTTP outbound, Transformer | notify lane: writes the summary, posts it to Slack, and notes `sent` or `failed` |
| ↳ `quiet_outcome` | Transformer | quiet lane: notes `not set up` or `none` |
| `build_records` | Transformer | one record for the meeting, and one per item |
| `save_tasks` | MongoDB | stores the records, matched on their ids |
| `reply_meeting` | Transformer | answers with the status, the counts and the items |

## What you should see

| Case | Result |
|---|---|
| `1-weekly-sync.json` | `tasks_created`: about 5 tasks, and as many tickets |
| `2-status-chat.json` | `no_tasks`, no ticket |
| `3-too-short.json` | HTTP 422, refused by the schema. Nothing is stored |
| `1-weekly-sync.json` again | `already_processed`: no ticket, no Slack message |
| `4-recording.json` (with `--recording`) | `source: audio`, and `heard` holds what the speech model heard. It is a different meeting from the written one, so it creates its own tickets |

`slack_summary` in the reply says what happened in Slack: `not set up` without a Slack address, `sent` with one, `failed` when Slack refused, and `none` when there was nothing to post.

The model's wording can differ a little from run to run, so your titles may not match ours word for word. Run the script a second time, and every meeting that made tickets comes back `already_processed`.

## Things to know

- **The tickets** are in PSense SCD under **Tools ▸ Workflow**, type `MEETING_TASK`, each named after its assignee and task. A ticket's **Details** hold the meeting, the assignee, the due date, the priority and the sentence the item came from.
- **Priorities:** high is 7 (High), medium is 4 (Medium), low is 1 (Low). The tickets carry the project's id `ops_automations_v1`, so the [daily digest](../03-daily-digest/README.md) counts them as open tickets, and the high ones as urgent.
- **The records** are in MongoDB, database `meeting_to_tasks`, collection `meeting_tasks`: one record for the meeting (`M-` and the meeting id) and one per item (`T-…`).
- **The model's answer is checked.** A name that never appears in the transcript becomes `unassigned`. A priority other than high, medium or low becomes medium. Each item carries the sentence it came from, and `evidence_found` says whether that sentence really is in the transcript. The same item listed twice is kept once.
- **The same meeting gives the same ids.** Each item's id is made from the meeting id and its wording. A meeting that already has stored tasks creates no tickets and posts nothing. A meeting whose model answer could not be read stored no task, so it can be sent again.
- **`status`** is one of `tasks_created`, `no_tasks`, `already_processed`, `partly_failed` (a ticket could not be created; start the Workflow API), `extract_failed` (the model's answer could not be read) or `lookup_failed` (MongoDB could not be read).
- **Without a Slack address the whole flow still runs.** The tickets are created, and nobody is told. The summary names the meeting and lists each new task with its assignee and due date. It is posted only when at least one ticket was created.
- **Speech recognition is not perfect.** In our run, it heard "mock-ups" as "mock UPS". Recordings are read as English: the constant `LANGUAGE` at the top of the `transcribe` script. Set it to `None` to let the model detect the language.
- **The recording's path must be a full path**, because the `transcribe` script does not run in this folder. `run_tests.py` makes it one before it sends.
- **Every Transformer script is short** (30 lines at most) and does one job. SCD's own nodes do the rest. Each script is in three places that must stay the same: the script file, and two copies inside the node's JSON file. The **Script Editor** keeps them in step when you click **Save**.
- **Change the gates `route_input` and `route_summary` in their files**, with the project closed in SCD, not with **Apply Configuration**. On SCD 1.2.84, that button rewrites a gate whose lanes were written as files. When SCD asks about unsaved changes as you close the project, choose **Discard** unless you changed something on the canvas yourself.

## Try it yourself

Copy `1-weekly-sync.json`, give it a new `meeting_id` (for example `MTG-1120-01`), and add a line where someone promises an urgent job by Wednesday. Send it, and look for the new ticket at priority 7 (High) under **Tools ▸ Workflow**.
