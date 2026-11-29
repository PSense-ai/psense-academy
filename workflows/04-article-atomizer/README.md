# 04 · Article atomizer

**Video:** link added after upload · **Applies to:** PSense SCD 1.2.84 · **AI model:** `qwen2.5` (local, through Ollama)

## What it does

Send an article, and get back a summary, a newsletter blurb and quote cards.

A local AI model writes them, but two things are checked:
- every quote is in the article word for word, or it is left out
- the blurb is 40 to 70 words, or the model is asked once to rewrite it

Every step is a PSense node. There are no scripts.

## What you need

- MongoDB and Ollama with `qwen2.5` (see [setup](../setup/README.md)).
- Flow to launch: `content_atomizer_v2`.

## What is in this folder

| Path | What it is |
|---|---|
| `flows/content_atomizer_v2/` | the flow (`POST /atomize_content_v2` with `{"title", "url", "markdown"}`) |
| `test-files/1-cron-to-queue.json` | a sample article, made up for this demo, with five sections |
| `test-files/2-too-short.json` | an article under 300 characters (refused) |
| `run_tests.py` | sends both and prints the results |

## Run it

1. Copy `flows/content_atomizer_v2` into your project's `src/flows/`, then **View ▸ Reload**.
2. **Run ▸ Run Flow**, tick `content_atomizer_v2`, then **Launch (1)**.
3. In this folder, run:

   ```bash
   python3 run_tests.py
   ```

The article takes about half a minute, or longer if your computer is short of memory.

## How it works

| Step | Node | Job |
|---|---|---|
| `article_in` | HTTP listener | takes the article. Under 300 characters is refused with 422 |
| `split_sections`, `number_sections` | mappings | cut the article at each `##` heading, and number the sections (at most 12, each cut at 6000 characters) |
| `each_section` | For-Each | one section at a time: |
| ↳ `summarize_section` | LLM node | a short summary, and the section's best sentence |
| ↳ `check_quote` | mapping | keeps that sentence only if it is in the section word for word |
| `collect_notes` | mapping | puts the section summaries together |
| `write_assets` | LLM node | a summary of the whole article, and a newsletter blurb of 40 to 70 words |
| `count_words` | mapping | counts the blurb's words |
| `fix_blurb` | Gate | under 40 or over 70 words: `rewrite_blurb` asks the model once to rewrite it |
| `pick_path`, `keep_chosen` | mappings | take the result of the path that ran |
| `build_record` | mapping | status, summary, blurb, quote cards, sections. Still outside 40-70 words: status `blurb_needs_edit` |
| `save_assets` | MongoDB | stores the record, one per article |
| `reply` | mapping | the reply is read back from what was saved |

## What you should see

| Case | Result |
|---|---|
| `1-cron-to-queue.json` | `assets_ready`, 5 sections, 1 checked quote card: "A scheduler that cannot see failure is not a scheduler, it is an alarm clock." |
| | in our runs, the first blurb was always too short (37, 35, then 32 words) and was rewritten to between 51 and 60 words |
| `2-too-short.json` | HTTP 422, refused by the schema |

The AI writes the summary and the blurb, so your wording will differ from ours.

## Things to know

- **Only quotes are checked word for word.** Whether the summary and the blurb are true is not checked. In one of our runs, the blurb turned "one alert after three failures" into "one alert in three months", which the article does not say. A person should read them before they go out.
- **Asking is not checking.** The prompt asks for 40 to 70 words. `count_words` and `fix_blurb` make sure of it.
- **The record id comes from the title** (`A-why-we-moved-…`). Send the same article again, and the same record is updated.
- **Memory:** the model stays loaded for 15 minutes after its last use (about 5 GB).

## Try it yourself

Send one of your own articles (markdown, with `##` headings), and compare the quote cards with your text.
