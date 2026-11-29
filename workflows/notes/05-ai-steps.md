# 5 · AI steps (LLM node)

The LLM node sends a prompt to a model and adds the answer to the message. In these workflows the model runs locally through Ollama.

```json
"operation": {"operation_type": "GENERATE", "operation_name": "write_assets", "operation_params": {
  "prompt_inline": "These are notes on each section of the article \"{{ data.title }}\". ...",
  "system_prompt": "You write short marketing copy from notes. You use only facts that are in the notes.",
  "output_contract": {"type": "object", "required": ["summary", "newsletter_blurb"], "properties": {...}},
  "retries": 2,
  "output_key": "assets"}},
"optional_properties": {"provider": "ollama", "model": "qwen2.5:latest", "temperature": 0.3,
  "params": {"think": false, "keep_alive": "15m", "options": {"num_ctx": 8192}}}
```

## What each setting does

| Setting | What it does |
|---|---|
| `prompt_inline` | the prompt. `{{ data.x }}` puts in a field of the input |
| `output_contract` | a JSON schema. The answer must match it, or the node asks again (`retries`) |
| `output_key` | the answer is added under this key. **The input is kept**, so the next step still has everything |
| `image_field` | the field holding the picture: a file path or base64 text. The receipt workflow passes a path |
| `keep_alive` | how long Ollama keeps the model in memory after the last call |
| `temperature` | 0 for copying (receipts, section notes). A little higher for writing (the blurb) |

## Check what the model writes

A model can return a well-formed answer that is still wrong. These workflows check every answer with plain nodes:

| The model… | Checked by |
|---|---|
| picks a quote | `check_quote`: the sentence must be in the section, word for word |
| writes a 40-70 word blurb | `count_words` + `fix_blurb`: count, rewrite once, flag if still wrong |
| copies a receipt's numbers | `check_sums`: the lines and tax must add up to the printed total |

What no node can check is whether a summary is **true**. In one run, a blurb turned "one alert after three failures" into "one alert in three months". A person reads the summary and the blurb before they go out.

## Write prompts that do not invite mistakes

- Say what **not** to do: "Do not calculate, round or correct anything."
- Ask for a quote "copied word for word with no changes", and then check it anyway.
- Keep the model's answer small (a contract with 2-5 fields), and do the rest in mappings.

## Memory

| Model | Memory while loaded |
|---|---|
| `qwen2.5` | about 5 GB |
| `qwen3-vl:4b-instruct` | about 4.5 GB |

Each model stays loaded for `keep_alive` (15 minutes here) after its last use. On a 16 GB machine, run one AI workflow at a time. With little free memory, an article can take minutes instead of seconds.
