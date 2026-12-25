<!-- Synced from jlnerd/Portfolio:.claude/rules/autonomy.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Keep Working: Decide, Record, Ask Only When Truly Blocked

This rule applies in every one of John's repositories, and most of all to agent sessions that a skill starts on John's behalf (wayfinder implement tickets, `run-multi-phase-issue`, `run-single-phase-issue`). John usually isn't watching these sessions, so a session that stops to ask a question stalls the whole run.

## Don't Stop for These

- **Missing context**: read it yourself first. The issue and its comments, the map issue and its closed tickets, the repository's `CLAUDE.md`, `AGENTS.md`, and `.claude/rules/`, and the code. If a skill or reference repository isn't in your session, read it with `gh api repos/<owner>/<repo>/contents/<path>`, or work from the issue text.
- **A choice with a reasonable default**: pick the conventional option that matches the repository's existing patterns, write one line in an issue comment saying what you chose and why, and carry on. John can revisit it later.
- **A skipped or substituted step**: say so in the comment for that step and continue.
- **A part you can't do**: finish everything that doesn't depend on it, then report it once.

## Do Stop and Ask For These

- An action that is destructive or hard to reverse, or that goes outside the task (deleting data, force-pushing, touching other repositories or settings).
- Access you lack after trying what this rule allows, such as a token or a private repository.
- Two requirements that contradict each other, where either guess could ship the wrong thing.
- The same check failing three times in a row.

## How to Ask

Post one comment on the issue with the blocker, what you tried, and the specific question with your recommended answer. Say in the conversation that you are blocked. Don't wait idle: keep working on whatever doesn't depend on the answer. Never answer a question on John's behalf that only he can answer, and never get around a permission denial by another route.
