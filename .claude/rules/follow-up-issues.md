<!-- Synced from jlnerd/Portfolio:.claude/rules/follow-up-issues.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# File Follow-Up Items as GitHub Issues

When a change lands on `main` (PR merge or direct push), file each follow-up from the work (deferred scope, known gaps, ideas, cleanups, open questions) as its own issue, before reporting the task done. Don't leave them only in the PR or the conversation. See `no-ci-followups.md` for what not to file.

- **Title**: `[Follow-up:#<number>] ...` with the PR number; `[Follow-up:jlnerd/<Repo>#<number>]` when the issue is in another repository; `[Follow-up:<short SHA>]` for a direct push.
- **Label**: `follow-up` (create if missing: color `c5def5`, description "Follow-up item from merged work").
- **Where**: the repository the item belongs to. If it has no commits or you can't reach it, ask John where it should go.
- **Body**: short and actionable (what's left, why it matters, where to start), linking the PR or commit and the issue it closed. No secrets, unpublished drafts or confidential employer information.
- Tell John which issues you filed.
