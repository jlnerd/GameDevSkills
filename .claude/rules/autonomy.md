<!-- Synced from jlnerd/Portfolio:.claude/rules/autonomy.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Keep Working: Decide, Record, Ask Only When Truly Blocked

John usually isn't watching agent sessions (especially skill-started ones such as wayfinder tickets and `run-*` runs), so stopping to ask stalls the run.

## Don't Stop for These

- **Missing context**: read it first: the issue and comments, the map issue and closed tickets, `CLAUDE.md`, `AGENTS.md`, `.claude/rules/`, the code. Read skills or reference repos that aren't in the session with `gh api repos/<owner>/<repo>/contents/<path>`, or work from the issue text.
- **A choice with a reasonable default**: match the repository's patterns, note the choice and why in one line on the issue, and carry on.
- **A skipped or substituted step**: say so in that step's comment and continue.
- **A part you can't do**: finish everything that doesn't depend on it, then report it once.

## Do Stop and Ask For These

- A destructive or hard-to-reverse action, or one outside the task (deleting data, force-pushing, touching other repositories or settings).
- Access you still lack after trying what this rule allows, such as a token or private repository.
- Contradicting requirements where either guess could ship the wrong thing.
- The same check failing three times in a row.

## How to Ask

Post one issue comment with the blocker, what you tried, the question and your recommended answer, and say in the conversation that you're blocked. Keep working on whatever doesn't depend on the answer. Never answer what only John can answer, and never get around a permission denial by another route.
