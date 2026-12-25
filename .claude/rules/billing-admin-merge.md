<!-- Synced from jlnerd/Portfolio:.claude/rules/billing-admin-merge.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Admin-Merge When CI Is Blocked by Billing

This rule applies in every one of John's repositories. When GitHub Actions can't run because of the account's billing, a pull request's checks fail without testing anything. John has asked agents not to leave a pull request open for that: verify the change locally, then merge it with the repository admin's bypass.

## Recognize a Billing Block

- The job never started, and its annotation (`gh api repos/<owner>/<repo>/check-runs/<job_id>/annotations`) says "recent account payments have failed" or "spending limit needs to be increased".
- Every failed check on the pull request must be a billing block. A check that ran a step and failed is a real failure: fix it as usual, and don't admin-merge.
- The same applies to CI you would dispatch yourself before merging (for example in a `run-*` skill, which waits for green CI): if the dispatched run is blocked by billing, follow this rule instead of waiting.
- One blocked run is enough evidence. Don't re-run or re-dispatch the workflow to see whether billing is fixed.

## Then Admin-Merge

1. Run locally what the blocked workflows would have run, using the commands in the repository's `CLAUDE.md` (or `AGENTS.md`) — build, tests, lint, docs build. All of it must pass. Name anything that can't run in the session (for example OpenUSD or GUI builds) as "not run locally".
2. The pull request must otherwise be ready under `merge-prs.md`: not a draft, review comments resolved, no merge conflict.
3. Comment on the pull request: CI blocked by billing (link one blocked run), what you ran locally and the result, what wasn't run, and that you are admin-merging. End the comment with an agent-written footer.
4. Squash-merge through the REST API as the repository admin: `gh api -X PUT repos/<owner>/<repo>/pulls/<number>/merge -f merge_method=squash`. John's admin role bypasses the repository's ruleset, so this works while the checks are red. Where the GitHub CLI's porcelain works, `gh pr merge <number> --squash --admin` does the same.
5. If GitHub still refuses the merge, stop. Leave the pull request open and say what refused it; don't look for another route.

## Afterwards

- Say in the reply that the pull request was admin-merged past a billing block, and that John can lift the block in GitHub Settings > Billing & plans.
- Don't file a "re-run CI" follow-up issue: `no-ci-followups.md` says CI runs are owned by the weekly `ci-health` routine. Say "not run in CI" in the pull request instead.

The admin bypass is for billing blocks only. Never use it to get past a failing test, a requested review, a merge conflict or any other rule.
