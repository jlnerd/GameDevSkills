<!-- Synced from jlnerd/Portfolio:.claude/rules/merge-prs.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Merge Pull Requests Without Asking

This rule applies in every one of John's repositories. John has asked agents to stop asking whether to merge. When you have opened a pull request, merge it yourself as the last step of the task.

- Merge (squash, unless the repository's history convention says otherwise) as soon as the pull request is ready: its checks have passed or there are none, review comments are resolved, and it isn't a draft. Don't end a turn with "want me to merge this?".
- Leave the pull request open, and say why in one line, only when it can't be merged yet: a draft with placeholders or unanswered questions, failing checks you couldn't fix, a merge conflict, or a protected branch that blocks the merge.
- If a permission check or the environment blocks the merge, don't look for another route around it. Say that the merge is blocked and by what.
- Exception: when every failing check is a GitHub billing block (the jobs never started), verify the change locally and admin-merge it as `billing-admin-merge.md` says. That is the only case where an agent merges past red checks.
- This overrides the "don't merge on your own" line in `auto-open-pr.md`. It doesn't cover deleting repositories, force-pushing, or other destructive actions: confirm those first, as `autonomy.md` says.
- After a merge, do what `follow-up-issues.md` requires, and mention in the reply that it merged.
