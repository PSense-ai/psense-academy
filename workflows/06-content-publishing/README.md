# 06 · Content publishing to LinkedIn

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** `qwen2.5` (local, through Ollama)

## What it does

Send an article. A local AI model drafts a LinkedIn post from it. A person reads the draft in a ticket and approves or rejects it. Only an approved draft is posted on LinkedIn.

Every article ends as one record: what was drafted, who decided, and whether it was posted. Most steps are PSense nodes. Four short scripts lay out the ticket, read the decision and write the result.

## What you need

- MongoDB, the Workflow API and Ollama with `qwen2.5` (see [setup](../setup/README.md)).
- Flow to launch: `content_repurpose`.
- These settings, in the `.env` of the `ops-automations` project:

| Setting | Default | What it is for |
|---|---|---|
| `LINKEDIN_ACCESS_TOKEN` | none | your LinkedIn access token. Only for publishing |
| `LINKEDIN_PERSON_ID` | none | the id of the LinkedIn member who posts. Only for publishing |
| `OLLAMA_HOST` | `http://localhost:11434` | where Ollama answers |
| `LLM_MODEL` | `qwen2.5:latest` | the Ollama model that writes the draft. Other flows in the project may read it too |

For a first try, leave the two LinkedIn lines out. The whole flow still runs, and an approved draft is stored as `not configured`. Nothing is posted.

**To get the LinkedIn values** (once; the post goes out on the profile of the person who makes the token):
1. Signed in to LinkedIn, open `https://www.linkedin.com/developers/apps` and click **Create app**. LinkedIn asks for an app name, a LinkedIn Page to attach the app to, and a logo.
2. On the app's **Products** tab, request **Share on LinkedIn** and **Sign In with LinkedIn using OpenID Connect**.
3. Open the token generator, `https://www.linkedin.com/developers/tools/oauth/token-generator`. Choose your app, tick `openid`, `profile` and `w_member_social`, then request the token and allow it.
4. Paste the token into `.env`, straight after `LINKEDIN_ACCESS_TOKEN=`, with no spaces and no quotes.
5. In this folder, let the helper ask LinkedIn for your person id. It saves it in the same `.env`, and prints neither the token nor the id:

   ```bash
   python3 tools/linkedin-person-id.py path/to/ops-automations/.env
   ```

6. Stop the flow and launch it again. PSense reads `.env` only when the flows start.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/content_repurpose/` | the flow (`POST /repurpose_content` with `{"title", "body"}`, and an optional `"url"`). The `body` must be at least 200 characters |
| `test-files/1-too-short.json` | a one-line notice, under 200 characters (refused) |
| `test-files/2-draft-not-confirmed.json` | a draft article with placeholder times, written to be rejected |
| `test-files/3-finished-article.json` | a finished article: four checks before a pallet leaves the warehouse |
| `run_tests.py` | sends the three articles and prints the replies |
| `tools/linkedin-person-id.py` | asks LinkedIn for your person id and saves it in `.env`. Nothing is posted |
| `tools/show-record.py` | prints the stored record of one article (read only). It needs `pymongo` |

The articles are made up for this demo.

## Run it

1. Copy `flows/content_repurpose` into your project's `src/flows/`, then **View ▸ Reload**.
2. Start the Workflow API (**Servers** tab). It shows the approval tickets.
3. **Run ▸ Run Flow**, tick `content_repurpose`, then **Launch (1)**.
4. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

5. Decide. In PSense SCD, open **Tools ▸ Workflow**. It lists the project's tickets, newest first.
   - Click the ticket `Approve LinkedIn post: Four checks before a pallet leaves the warehouse`. The draft is under **Details**, in `linkedin_post`.
   - Scroll down to the buttons, and click **Approve** or **Reject** once. A short message confirms the decision.
   - Reject the ticket `Approve LinkedIn post: DRAFT: New collection times from January (not confirmed)`.
6. See what happened. The flow sends no second reply. A few seconds after your click, the record is in MongoDB:

   ```bash
   python3 tools/show-record.py test-files/3-finished-article.json
   ```

   It prints the digits of the LinkedIn post id as stars. Add `--full` to see them, or `--text` to see the approved wording.

## How it works

| Step | Node | Job |
|---|---|---|
| `content_listener` | HTTP listener | takes the article. It needs a `title` and a `body` of at least 200 characters; a `url` is optional. Anything else is refused with 422 |
| `draft_posts` | LLM node | asks the local model for one LinkedIn post of 80 to 150 words, with only facts from the article, and the link at the end when there is a `url` |
| `build_ticket` | script | gives the article an id made from its url or title, and puts the draft into a ticket |
| `raise_approval` | Task node | raises the ticket `Approve LinkedIn post: …` in **Tools ▸ Workflow** |
| `await_decision` | Human node | waits until a person closes the ticket. The caller already has its reply: `accepted`, with the ticket id |
| `apply_decision` | script | reads the decision, and checks that both LinkedIn settings are in `.env` |
| `route_publish` | Gate | two lanes: |
| ↳ publish: `write_linkedin` → `post_to_linkedin` | script + LinkedIn node | approved, and LinkedIn set up: lays out the person id and the text, then posts it |
| ↳ skip | none | everything else: nothing is published |
| `record_result` | script | works out what happened: posted, failed, not configured or not approved |
| `save_result` | MongoDB | stores one record per article. The same article again updates the same record |

## What you should see

| Case | Result |
|---|---|
| `1-too-short.json` | HTTP 422, refused by the schema. Nothing is drafted and no ticket is raised |
| `2-draft-not-confirmed.json` | `accepted`, `awaiting: human_decision`, and a `ticket_id`. The ticket `Approve LinkedIn post: DRAFT: …` waits for you |
| `3-finished-article.json` | after 5 to 30 seconds (the first draft takes longest, while the model loads): `accepted`, `awaiting: human_decision`, and a `ticket_id`. The ticket `Approve LinkedIn post: Four checks before a pallet leaves the warehouse` waits for you |

After your click, `show-record.py` shows:

| You did | `status` | `publish_linkedin` | `published` |
|---|---|---|---|
| Rejected | `rejected` | `not approved` | `false` |
| Approved, no LinkedIn settings | `approved` | `not configured` | `false` |
| Approved, LinkedIn settings in `.env` | `approved` | `posted` | `true` |
| Approved, but LinkedIn refused the call | `approved` | `failed` | `false` |

The AI writes the post, so your wording will differ from ours.

## Things to know

- **Nothing is published without Approve.** Reject, or any other way of closing the ticket (for example Resolve), publishes nothing.
- **A person reads every draft.** The prompt asks for 80 to 150 words with only facts from the article. Small local models often write shorter posts, and may still add a phrase of their own. That is what the approval step is for.
- **The post is public.** The LinkedIn step publishes a public text post, and has no setting for a smaller audience. Delete a test post on LinkedIn afterwards, or use an account you keep for testing.
- **`failed` means LinkedIn refused the call.** The token is expired, mistyped, or made without `w_member_social`. Nothing was posted. Make a new token and launch again.
- **The token lasts about two months.** After that, repeat steps 3 to 6 of "To get the LinkedIn values".
- **Keep the token secret.** It lives only in `.env`, never in the flow files. Never commit or share `.env`.
- **Where things are stored:**
  - the records: MongoDB database `content_repurpose`, collection `content_drafts` (one per article)
  - the tickets: `ticket_db.tickets`, through the Workflow API
- **The record id comes from the url**, or from the title when there is no url (`C-` and 10 characters). Send the same article again, and the same record is updated.
- **The caller gets its reply before the decision.** The listener answers `accepted` when the flow starts to wait for a person. The result goes only to the database.
- **Four steps are short Python scripts:** `build_ticket`, `apply_decision`, `write_linkedin` and `record_result`. Each one is in three places that must stay the same: the script file under `resources/`, and two copies inside the node's JSON file. The **Script Editor** in PSense SCD keeps them in step when you click **Save**.
- **Do not click Apply Configuration on the gate `route_publish`.** On SCD 1.2.84 that rewrites a gate whose lanes were written as files. Edit the files instead, with the project closed in PSense SCD.
- **The instruction to the model** is `prompt_inline` in `nodes/draft_posts.json`.
- **Memory:** the model stays loaded for 15 minutes after its last use.

## Try it yourself

Run `run_tests.py` again. This time, make the other decision on the pallet ticket: reject it if you approved it before. `show-record.py` still finds one record (`"records": 1`), with the new decision in it.
