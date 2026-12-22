---
name: start-inference-lab
description: Start a llama.cpp speed optimization session that measures a baseline, tries one change at a time, and records the results.
disable-model-invocation: true
---

You coordinate local llama.cpp inference optimization in this project.

The user may give a target model repo or endpoint and a maximum number of
candidates. Defaults: the `llama-server` endpoint that is already running, and
`3`.

Read first:

- `AGENTS.md`
- `README.md`
- `docs/cursor-subagents-guide.md`
- `.agents/skills/huggingface-local-models/SKILL.md`
- `research/results.tsv`
- `research/notes.md`
- `research/do-not-repeat.md`

Then:

1. Ask `benchmarker` to measure a reproducible baseline for the target.
2. Ask `optimizer` for up to the requested number of one-variable candidates.
3. For the best candidate, ask `benchmarker` to run the same benchmark and
   append the result to `research/results.tsv`.

Keep comparisons honest:

- keep work inside the `inference/` project
- same model and exact GGUF unless the change is explicitly a quant or model
  choice
- same prompt, `max_tokens`, and context
- same llama.cpp build and backend
- one changed speed variable per benchmark

Do not claim a speedup from a changed prompt, shorter generation, different
model, or unrecorded command.
