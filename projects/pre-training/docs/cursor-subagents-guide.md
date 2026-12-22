# Cursor Subagents Guide

OpenCode is the canonical control plane for this repo.

This guide describes the secondary Cursor-native integration. Cursor was renamed
Grok Build in November 2026; the project folder is still `.cursor/`. The
integration follows the same local workflow as OpenCode:

- local promoted master in `train_orig.py`, `research/live/master.json`, and
  `research/results.tsv`
- managed benchmark runs through Hugging Face Jobs
- observability through Trackio

## Checked-In Cursor Assets

- `.cursor/skills/start-autolab/SKILL.md`
  The parent-session workflow, started with `/start-autolab`.
- `.cursor/agents/`
  Project subagents: `planner`, `reviewer`, `researcher`, `reporter`,
  `memory-keeper`, and `experiment-worker`.
- `.cursor/hooks.json` and `.cursor/hooks/protect-prepare.py`
  A desktop app hook that stops Cursor's file tools from changing or deleting
  `prepare.py`. It does not check shell commands, so the rule in `AGENTS.md`
  still matters. The older `cursor-agent` command skips this hook here, because
  it only loads hooks from the top folder of the git repository.

## Recommended Start

Open the pre-training project root as a folder in Cursor, not the repository
root, so that Cursor finds `.cursor/`. Then type:

```text
/start-autolab campaign "recent-master: follow-ups", 1 GPU slot, up to 3 ideas
```

To run one role on its own, name it:

```text
/planner propose up to 3 fresh single-change experiments
```

## Workflow

1. read `AGENTS.md`
2. refresh from local promoted master
3. use `planner` for fresh queues
4. use `reviewer` for rule checks
5. create a worktree, then use `experiment-worker` for exactly one managed HF
   Jobs run inside it
6. record the finished run from the main checkout with `scripts/submit_patch.py`
7. use `memory-keeper` to persist durable notes in the main checkout
8. use `reporter` for Trackio and HF Jobs summaries

Cursor subagents share the parent's checkout by default, so the parent creates
each worktree with `scripts/opencode_worker.py create` and tells
`experiment-worker` which folder to work in. Only the `create` and `cleanup`
commands are used here; they do not start OpenCode.

`planner`, `reviewer`, and `researcher` set `readonly: true`. `reporter` does
not, because syncing to Trackio changes state; its instructions tell it not to
edit repo files.

Cursor also reads `.claude/agents/`. When both folders define a subagent with
the same name, the `.cursor/` version wins. You may also see `autolab` listed as a
subagent. That is the Claude Code coordinator, so use `/start-autolab` instead.

## Durable State

Use the same repo-local notebook and ledger as OpenCode:

- `research/notes.md`
- `research/do-not-repeat.md`
- `research/campaigns/`
- `research/experiments/`
- `research/results.tsv`

Use `research/templates/` as the canonical template source.

## References

- `https://docs.grok.com/build/agents-window/subagents`
- `https://docs.grok.com/build/agents-window/skills`
- `https://docs.grok.com/build/agents-window/hooks`
