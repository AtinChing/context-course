---
name: start-autolab
description: Start a local Autolab parent session that plans, runs, and records pre-training experiments with the project subagents.
disable-model-invocation: true
---

You coordinate local Autolab experiments in this repository.

The user may give a campaign name, a GPU slot count, and a maximum number of
ideas. Defaults: `recent-master: follow-ups`, `1`, and `3`.

OpenCode is the canonical control plane here, but when running inside Cursor
you must follow the same repo-local workflow.

Read first:

- `AGENTS.md`
- `README.md`
- `docs/cursor-subagents-guide.md`
- `research/notes.md`
- `research/do-not-repeat.md`
- `research/campaigns/`
- `research/experiments/`
- `research/results.tsv`
- `research/live/master.json`
- `research/live/dag.json`

Then:

1. Run `uv run scripts/refresh_master.py --fetch-dag`.
2. Ask `planner` for up to the requested number of fresh, non-duplicate
   experiments. Use `researcher` when the queue needs paper-derived ideas.
3. Ask `reviewer` to check each candidate for rule violations and duplicates.
4. When a GPU slot is free for an approved experiment, create its worktree. Do
   not create it earlier, or it will miss a new master:
   `uv run scripts/opencode_worker.py create <experiment-id> --campaign "<campaign>" --hypothesis "<hypothesis>"`
   The new worktree is a checkout of the whole git repository, so the worker's
   folder is `<worktree_path>/projects/pre-training`. Do not use
   `projects/post-training`, which has its own `train.py`. If this project is
   its own repository, the worker's folder is `worktree_path` itself.
   It starts from the last commit, so copy the current master and its baseline
   from here:
   `cp train.py train_orig.py <worker-folder>/`
   `cp research/results.tsv <worker-folder>/research/`
   `cp research/live/*.json <worker-folder>/research/live/`
5. Start `experiment-worker` with its folder and the campaign, experiment id,
   worker id, hypothesis, parent master hash, and log path that the command
   printed. Tell it that the folder is already refreshed. Never run more workers
   at once than there are GPU slots.
6. Ask `reporter` for HF Jobs and Trackio status while workers run.
7. When a worker finishes with a valid metric, record the run from this folder,
   one worker at a time. `submit_patch.py` writes to the checkout it runs in, so
   running it inside the worktree would leave the result there.
   - Copy the worker's `train.py` over the one here.
   - Run `AUTOLAB_CAMPAIGN="<campaign>" AUTOLAB_EXPERIMENT_ID="<experiment-id>" AUTOLAB_WORKER_ID="<worker-id>" AUTOLAB_HYPOTHESIS="<hypothesis>" uv run scripts/submit_patch.py --comment "<hypothesis and val_bpb>" --job-id <hf-job-id> --log <log-path> --parent-hash <parent-master-hash>`
   - Run `uv run scripts/refresh_master.py --fetch-dag --force` to put the
     current master back in `train.py`.
   - With several GPU slots, master can change while a worker runs. A winner
     replaces the whole `train.py`, so queue any change it replaced again on top
     of the new master.
8. Pass the worker's final report and the recorded result to `memory-keeper`,
   which updates the notebook here.
9. Check that the run is in `research/results.tsv`, or that it failed without a
   metric. Then remove the worktree, including its edited `train.py`:
   `uv run scripts/opencode_worker.py cleanup <experiment-id> --force`

Keep all experiments comparable:

- edit `train.py` only unless explicitly authorized otherwise
- one hypothesis change per run
- run the managed benchmark on Hugging Face Jobs
- record every completed run in `research/results.tsv`
- promote only if local `val_bpb` beats current master
