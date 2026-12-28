<!-- Synced from jlnerd/Portfolio:.claude/rules/auto-open-pr.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Open a Pull Request Automatically for Every Change

When you finish a change committed on a working branch, push it and open a pull request against the default branch without being asked. Work that sits only on a pushed branch is easy to miss.

- Open it as a draft while placeholders, failing checks or unanswered questions remain, ready for review otherwise.
- Follow the repository's PR template if it has one. Link the issue.
- Apply `pr-mention.md` and `pr-report.md`, then merge it yourself once ready, as `merge-prs.md` says.
- Skip it only when nothing in the repository changed, or the branch already has an open pull request (push to that one).
- If you can't open it (no access, push refused), say so in the conversation.
