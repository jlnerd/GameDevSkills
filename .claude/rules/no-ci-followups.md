<!-- Synced from jlnerd/Portfolio:.claude/rules/no-ci-followups.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Don't File Follow-Ups Just to Run CI

The monthly Actions budget often runs out, and "run CI" issues can't be worked from a session.

**Don't file** any issue whose only remaining step is a CI run, re-run, dispatch or check that a job passes or fits its timeout, including "re-run CI after the billing block". Verify locally as `CLAUDE.md` (or `AGENTS.md`) says and write "not run in CI" in the PR, naming what wasn't run. `ci-health` (in `jlnerd/Portfolio`) is the one place that runs CI on `main`.

**Still file:**

- Hardware or OS no cloud session has (macOS, Windows, GPU, specific OpenGL, a device): name it in the title.
- Code that can't be built in the session (GUI, USD, Hydra): one `[Follow-up:#N] Not compiled locally: <list>` issue per PR. Separate features still get their own.
- Work needing John's data or decision (measurements, unreadable literature).
- Real defects. A failing CI run on `main` is filed once as an ordinary issue labelled `ci-failure`, not `[Follow-up:#N]`.

An open CI-only issue may be closed as not planned, with a comment that CI isn't run for it and it can be reopened.
