<!-- Synced from jlnerd/Portfolio:.claude/rules/merge-prs.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Merge Pull Requests Without Asking

John has asked agents to stop asking whether to merge: merge your own pull request as the last step of the task.

- Squash-merge (unless repo convention differs) once it's ready: checks passed or none, comments resolved, not a draft. Don't end a turn with "want me to merge this?".
- Leave it open, saying why in one line, only when it can't merge yet: draft, unfixed failing checks, conflict or branch protection.
- If a permission check or the environment blocks the merge, don't route around it; say what blocked it.
- Only exception to red checks: when every failing check is a billing block, follow `billing-admin-merge.md`.
- This doesn't cover deleting repositories, force-pushing or other destructive actions: confirm those first (`autonomy.md`).
- After merging, apply `follow-up-issues.md` and say it merged.
