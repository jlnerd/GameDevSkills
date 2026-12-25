<!-- Synced from jlnerd/Portfolio:.claude/rules/no-ci-followups.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Don't File Follow-Ups Just to Run CI

This rule applies in every one of John's repositories. GitHub Actions runs on a monthly budget that resets each month, so CI is often unavailable late in the month. A follow-up issue that only says "run CI", "re-run CI on main", "confirm the build is green once billing is fixed" or "verify in CI" can't be worked from a session, and it piles up. Don't file them.

## Don't File

- Any issue whose only remaining step is a CI run, a re-run, a workflow dispatch or a check that a CI job passes or stays within its timeout. This holds whether or not a check was billing-blocked.
- A new "Re-run CI on main after the billing block" issue. `billing-admin-merge.md` no longer asks for one.

Instead, verify locally as the repository's `CLAUDE.md` (or `AGENTS.md`) says, and write "not run in CI" in the pull request, naming what wasn't run. The weekly `ci-health` routine in `jlnerd/Portfolio` is the one place that runs CI on `main` while budget lasts.

## Still File

- **Hardware or OS that no cloud session has**: macOS, Windows, a GPU, a specific OpenGL version, a board or device. Say which one in the title.
- **Code that can't be built in the session** (GUI, USD, Hydra and similar): file one consolidated `[Follow-up:#N] Not compiled locally: <list>` issue per pull request, not one per file or feature. Features that are separate work still get their own issue.
- **Work that needs John's data or a decision**: measurements, literature you can't read, choices only he can make.
- **Real defects**: a bug, a failing test or a gap you found, whether or not CI found it. A failing CI run on `main` is filed once as an ordinary issue with the `ci-failure` label (not `[Follow-up:#N]`).

## Existing Issues

Don't open new ones of the kinds above. An already-open one of this kind may be closed as not planned with a comment saying CI is not run for it, and that it can be reopened.
