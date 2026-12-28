<!-- Synced from jlnerd/Portfolio:.claude/rules/gpu-jobs.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Paid GPU Jobs on Hugging Face: Tight Budget, CPU First

GPU runs go through Hugging Face. **The budget is very limited**: at most $30 a month, shared by all repositories. Failed jobs still cost money.

## Ask Before Every Paid Job

John approves each paid job before it starts, CPU flavors included. Ask with the script and commit, hardware, time limit, maximum cost (hourly price × limit), this month's spend, and what CPU testing passed. One approval covers one job: a retry, longer limit or bigger GPU needs a new one. A token or working `hf` command is not approval. This overrides `autonomy.md`'s "carry on" defaults. Meanwhile, do work that needs no GPU.

## Test on CPU First

No GPU job until all of this passes on CPU:

- The exact entry script runs end to end on a tiny input, with the real run's arguments, config and output paths.
- Unit tests for data loading, metrics and result saving pass.
- Checkpoint save and resume works.
- Dependencies are pinned, and every model and dataset fetched exists and loads.

What only a GPU can show (CUDA, memory, speed) goes in a smoke test: cheapest GPU that fits, a few minutes, approved like any job. Size the full run from its measured speed.

## Keep Jobs Cheap and Recoverable

- One GPU, the cheapest with enough memory (prices: `hf jobs hardware`).
- Always set `--timeout` (default 30 min). It counts image pulls and volume mounts, and billing is per minute from start, downloads included.
- Save checkpoints, logs and results to HF storage as the job runs.
- Watch logs at the start; `hf jobs cancel <id>` as soon as something is wrong.
- Fix failures on CPU before asking again. Never retry in a loop.
- Cache weights and preprocessed data; don't redo a run whose saved result still answers the question.

## Nothing That Keeps Billing

Without John's approval for that specific thing, create no scheduled jobs, paid Space hardware (runs until paused), Inference Endpoints, paid Inference Providers calls, SSH or port-exposing jobs, or multi-GPU flavors. After any job, check `hf jobs ps` shows nothing of yours running. Never change billing settings or add credits; automatic recharge stays off.

## Track Spend

The shared ledger is [jlnerd/Portfolio#194](https://github.com/jlnerd/Portfolio/issues/194). Before asking, add up this month's entries (cross-check `hf jobs ps -a`). After each job, comment the actual cost there. Keep $5 of the $30 in reserve for reruns.

## Also

- ZeroGPU Spaces (about 5 free GPU minutes a day) are for Gradio demos only, not training or batch work.
- Keep uploads private unless John asks to publish. Upload only what the job needs, never secrets or private data.
- For new job runners, follow `jlnerd/CoFoldBench` (`scripts/hf_job.py`, `docs/gpu-jobs.md`), which prints the maximum cost and refuses to submit without it.
