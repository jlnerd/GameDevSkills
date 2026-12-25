<!-- Synced from jlnerd/Portfolio:.claude/rules/auto-open-pr.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Open a Pull Request Automatically for Every Change

This rule applies in every one of John's repositories. When you finish a change that is committed on a working branch, open a pull request yourself, without waiting to be asked. John reviews and merges from the pull request, so work that sits only on a pushed branch is easy to miss.

- Push the branch, then open the pull request against the default branch as the last step of the task. Open it as a draft while placeholders, failing checks or unanswered questions remain, and ready for review otherwise.
- Follow the repository's PR template if it has one, and mirror its headings. Link the issue it addresses.
- Also do what `pr-mention.md` (mention `@jlnerd`) and `pr-report.md` (HTML report under `## Report`) require.
- Merge it yourself once it is ready, without asking, as `merge-prs.md` says.
- Skip the pull request only for changes that don't touch the repository (a question, a read-only investigation), or when the change is already on a branch with an open pull request: push to that branch instead.
- If you can't open it (no GitHub access, or the branch can't be pushed), say so in the conversation rather than leaving the change unannounced.
