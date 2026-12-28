<!-- Synced from jlnerd/Portfolio:.claude/rules/gpu-jobs.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Paid GPU Jobs on Hugging Face: Tight Budget, CPU First

This rule applies in every one of John's repositories. GPU runs go through Hugging Face, and **the budget is very limited**: at most $30 a month, shared by all repositories. Treat every GPU minute as scarce. A failed job still costs money.

## Ask Before Every Paid Job

John approves each paid job before it starts, CPU flavors included. Ask with the script and commit, the GPU, the time limit, the maximum cost (hourly price times time limit), this month's spend so far, and what CPU testing passed. One approval covers one job: a retry, a longer time limit or a bigger GPU needs a new one. An access token or a working `hf` command in the session is not approval.

This overrides the "carry on" defaults in `autonomy.md`. While you wait, keep doing work that needs no GPU.

## Test on CPU First

No GPU job until all of this passes on CPU:

- The exact entry script runs end to end on a tiny input (a few samples, a few steps), with the same arguments, config and output paths as the real run.
- Unit tests for the data loading, the metrics and the saving of results pass.
- Saving a checkpoint and resuming from it works.
- Dependencies are pinned, and every model and dataset the job fetches exists and loads.

What only a GPU can show (CUDA kernels, memory use, speed) goes in a smoke test: the cheapest GPU that fits, a few minutes, approved like any job. Size the full run from its measured speed, not from a guess.

## Keep Each Job Cheap and Recoverable

- Use the cheapest GPU with enough memory, and one GPU. Read current prices with `hf jobs hardware`.
- Always set `--timeout`. The default is 30 minutes, and the time limit counts image pulls and volume mounts. Billing is per minute while a job is starting or running, downloads included.
- Save checkpoints, logs and results to Hugging Face storage as the job runs, so a timeout or crash loses little.
- Watch the logs at the start and cancel (`hf jobs cancel <id>`) as soon as something is wrong.
- After a failure, reproduce and fix it on CPU before asking to run again. Never retry in a loop.
- Cache what you can (weights, preprocessed data), and don't redo a run whose saved result still answers the question.

## Nothing That Keeps Billing

Don't create any of these without John's approval for that specific thing: scheduled jobs, paid Space hardware (an upgraded Space runs until paused), Inference Endpoints, paid Inference Providers calls, SSH or port-exposing jobs, or multi-GPU flavors. After any job, check with `hf jobs ps` that nothing of yours is still running.

Never change billing settings or add credits. Automatic recharge stays off; the prepaid balance is the hard stop.

## Track Spend

The shared ledger is [jlnerd/Portfolio#194](https://github.com/jlnerd/Portfolio/issues/194). Before asking, add up this month's entries (`hf jobs ps -a` shows recent jobs to cross-check). After each job, add one comment there with the actual cost. Keep $5 of the month's $30 in reserve for reruns: don't plan into it.

## Free Option for Demos

ZeroGPU Spaces give a free daily GPU quota (about 5 minutes for a free account) to Gradio demos. Use it for demos only, not training or batch work.

## Data

Keep uploads private unless John asks to publish. Upload only what the job needs, never secrets, tokens or private data.

## Starting Point

`jlnerd/CoFoldBench` has a job runner that prints the maximum cost and refuses to submit without it (`scripts/hf_job.py`, `docs/gpu-jobs.md`). Follow its pattern for new runners.
