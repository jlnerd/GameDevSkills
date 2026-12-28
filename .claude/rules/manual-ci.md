<!-- Synced from jlnerd/Portfolio:.claude/rules/manual-ci.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Keep CI Manual-Only

To save Actions cost, CI runs only when started. The weekly `ci-health` routine in `jlnerd/Portfolio` dispatches each repo's CI on `main` while the monthly budget lasts (it stops for the month at the first billing block).

- CI, test, lint, validate, fuzz, link-check and build-only docs workflows use `workflow_dispatch` only: no `pull_request`, `pull_request_target`, `push`, `schedule`, `merge_group` or other automatic trigger. Comment out a removed trigger with a one-line note. Ask John before adding any automatic trigger to CI.
- Publish workflows may run themselves (Pages deploy on push to `main`, release on tag, dependency artifact when its build script changes on `main`). Keep their path filters and give them no `pull_request` trigger.
- When you add a workflow or change triggers, update the `ci-health` `manifest.json` in Portfolio by PR (`dispatch`: weekly run starts it; `auto`: publish; `manual`: on demand only).
- Run build and tests locally before merging and say what you ran. To check on a runner, dispatch once on your branch (the workflow file must already be on the default branch).
