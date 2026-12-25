<!-- Synced from jlnerd/Portfolio:.claude/rules/manual-ci.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Keep CI Manual-Only

This rule applies in every one of John's repositories. To keep GitHub Actions cost down, CI runs only when someone starts it. The weekly `ci-health` routine in `jlnerd/Portfolio` dispatches each repository's CI on `main` once a week while the monthly Actions budget lasts (it stops for the month at the first billing-blocked run).

- CI, test, lint, validate, fuzz, link-check and build-only docs workflows trigger on `workflow_dispatch` only: no `pull_request`, `pull_request_target`, `push`, `schedule`, `merge_group` or other automatic trigger. When you remove a trigger, comment it out with a one-line note so it is easy to restore.
- Workflows that publish may still run by themselves: a GitHub Pages deploy on push to `main`, a release build on a version tag, a dependency artifact rebuilt when its build script changes on `main`. Keep their path filters, and don't give them a `pull_request` trigger.
- When you add a workflow or change its triggers, also update the `ci-health` skill's `manifest.json` in `jlnerd/Portfolio` (`dispatch` for what the weekly run starts, `auto` for publish workflows, `manual` for on-demand ones it never starts), in a Portfolio pull request.
- With no CI on pull requests, run the repository's build and tests locally before merging, and say in the pull request what you ran. To check a change on a runner, dispatch the workflow once on your branch; a workflow file has to be on the default branch before it can be dispatched.
- Ask John before adding any automatic trigger to a CI workflow.
