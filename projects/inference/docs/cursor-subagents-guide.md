# Cursor Subagents Guide

This guide describes the Cursor-native inference setup. Cursor was renamed Grok
Build in November 2026; the project folder is still `.cursor/`.

## Checked-In Cursor Assets

- `.cursor/skills/start-inference-lab/SKILL.md`
  The parent-session workflow, started with `/start-inference-lab`.
- `.cursor/agents/optimizer.md`
  Speed candidate proposer. Its instructions tell it not to edit files. It does
  not set `readonly`, because Cursor can then refuse its hardware inspection
  commands.
- `.cursor/agents/benchmarker.md`
  Local benchmark runner and result recorder.

## Recommended Start

Open `inference/` as a folder in Cursor, not the repository root, so that Cursor
finds `.cursor/`. Then type:

```text
/start-inference-lab <owner/repo>, up to 3 candidates
```

## Workflow

1. Read `AGENTS.md`, `README.md`, and this guide.
2. Resolve the target GGUF with `scripts/resolve_hf_gguf.py`.
3. Ask `benchmarker` to record a baseline.
4. Ask `optimizer` for one speed variable to change.
5. Ask `benchmarker` to repeat the same benchmark.
6. Keep the fastest reproducible command in `research/results.tsv`.

Cursor also reads `.claude/agents/`. When both folders define a subagent with
the same name, the `.cursor/` version wins. You may also see `inference-lab` listed
as a subagent. That is the Claude Code coordinator, so use `/start-inference-lab`
instead.

## References

- `https://docs.grok.com/build/agents-window/subagents`
- `https://docs.grok.com/build/agents-window/skills`
