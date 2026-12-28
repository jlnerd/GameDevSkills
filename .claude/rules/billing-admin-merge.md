<!-- Synced from jlnerd/Portfolio:.claude/rules/billing-admin-merge.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Admin-Merge When CI Is Blocked by Billing

When GitHub Actions can't run because of the account's billing, checks fail without testing anything. John has asked agents to verify locally and merge with the admin bypass instead of leaving the PR open.

## Recognize a Billing Block

- The job never started, and its annotation (`gh api repos/<owner>/<repo>/check-runs/<job_id>/annotations`) says "recent account payments have failed" or "spending limit needs to be increased".
- **Every** failed check must be a billing block. A check that ran a step and failed is real: fix it, don't admin-merge.
- The same applies to CI you dispatch before merging (e.g. in a `run-*` skill).
- One blocked run is enough evidence: don't re-run to check.

## Then Admin-Merge

1. Run locally what the blocked workflows would have run (commands in `CLAUDE.md` or `AGENTS.md`). All must pass. Name anything that can't run here as "not run locally".
2. The PR must otherwise be ready under `merge-prs.md`: not a draft, comments resolved, no conflict.
3. Comment on the PR: CI blocked by billing (link one run), what you ran and the result, what wasn't run, and that you are admin-merging. End with an agent-written footer.
4. Squash-merge as repository admin: `gh api -X PUT repos/<owner>/<repo>/pulls/<number>/merge -f merge_method=squash` (or `gh pr merge <number> --squash --admin` where porcelain works).
5. If GitHub refuses, stop, leave the PR open and say what refused it. No other route.

Say in the reply that it was admin-merged past a billing block, which John can lift in GitHub Settings > Billing & plans. File no "re-run CI" issue (`no-ci-followups.md`). The bypass is for billing blocks only, never to get past a failing test, requested review, conflict or other rule.
