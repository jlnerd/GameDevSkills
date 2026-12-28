<!-- Synced from jlnerd/Portfolio:.claude/rules/billing-pages-publish.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Publish GitHub Pages From the gh-pages Branch

For repositories with a Pages site. John's default is to build in the session and push the output to `gh-pages`, which Pages serves directly (this also works when billing blocks Actions). This rule is standing permission to push the built site to `gh-pages`, and nothing else: no force-push, no other branch.

## New Sites

- Create one only when John asks. A published site is public even if the repo is private.
- Use `gh-pages`, not an Actions deploy workflow (`actions/deploy-pages`).
- If pushing doesn't trigger "pages build and deployment", John sets **Settings > Pages > Source** to **Deploy from a branch**, `gh-pages`, `/ (root)`.

## Sites That Still Deploy Through Actions

Agents can't read or change the Pages source. While there is a deploy workflow (`deploy.yml` or `docs.yml`) and no working `gh-pages` branch, leave it. Move over when John asks or billing blocks the deploy: publish to `gh-pages`, give John `https://github.com/jlnerd/<Repo>/settings/pages` to switch the source, and once the branch is served, remove the workflow in a PR and update the `ci-health` manifest in `jlnerd/Portfolio`. A deploy that ran and failed a step is a real failure: fix it.

## How to Publish

After a change affecting the site lands on `main`:

1. Build from a clean checkout of `origin/main` with full history (`git fetch --unshallow`, or "Last updated" dates are wrong).
2. Run the full site build, including generated parts such as API references, with base `/<Repo>/`. If a step can't run, don't publish a partial site: say what failed.
3. In a separate folder, check out `gh-pages` (orphan branch if new), replace its contents with the output, add an empty `.nojekyll`, commit `Publish site built from main <sha>` and push normally. If rejected, fetch and redo on the new tip.
4. Wait for "pages build and deployment" to succeed, then request a changed page and check the new content. A push is not proof. If it isn't live, say so.
