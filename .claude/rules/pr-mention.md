<!-- Synced from jlnerd/Portfolio:.claude/rules/pr-mention.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Mention @jlnerd on Every Pull Request

This rule applies in every one of John's repositories. John is notified of a pull request only when he is mentioned, so every pull request an agent opens must mention `@jlnerd`.

- Put `@jlnerd` in the pull request description, for example in a closing line such as "@jlnerd: ready for your review." Add it when you open the pull request (draft or not), not afterwards.
- Mention him again in a new comment when the pull request needs his attention later: ready for review after a draft, blocked, or changed substantially. Edits to the description don't notify.
- Write the bare handle `@jlnerd`, not in backticks, so GitHub sends the notification.
- This overrides the "mention people with `@` only when you need their attention" guidance in `issue-updates.md` for pull requests. Issue comments still mention him only when you need him.
