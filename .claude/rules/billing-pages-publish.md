<!-- Synced from jlnerd/Portfolio:.claude/rules/billing-pages-publish.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Publish GitHub Pages From the gh-pages Branch

This rule applies in every one of John's repositories that has a GitHub Pages site. John has asked that sites be deployed from a `gh-pages` branch by default: build the site in the session and push the output to `gh-pages`, which Pages serves directly. It also works when GitHub billing blocks Actions.

This rule is John's standing permission to push the built site to `gh-pages`. It permits nothing else: no force-push, and no other branch.

## New Sites

- Use the `gh-pages` branch. Don't add an Actions deploy workflow (`actions/deploy-pages`).
- Create a site only when John asks for one. A published site is public even if the repository is private.
- Pushing `gh-pages` may turn Pages on by itself. If no "pages build and deployment" run follows, John sets **Settings > Pages > Source** to **Deploy from a branch**, `gh-pages`, `/ (root)`.

## Sites That Still Deploy Through Actions

Agents can't read or change the Pages source. While a repository has a deploy workflow (`.github/workflows/deploy.yml` or `docs.yml`) and no working `gh-pages` branch, leave the workflow in place. Move it over when John asks or when the deploy is blocked by billing (see `billing-admin-merge.md`): publish to `gh-pages`, give John `https://github.com/jlnerd/<Repo>/settings/pages` to switch the source, and once the branch is being served, remove the workflow in a pull request and update the `ci-health` manifest in `jlnerd/Portfolio`.

A deploy that started and failed a step is a real failure: fix it instead.

## When to Publish

After a change that affects a `gh-pages` site lands on `main`.

## How to Publish

1. Build from a clean checkout of `origin/main` with full history (`git fetch --unshallow` in a shallow clone, or "Last updated" dates come out wrong).
2. Run the repository's site build, including generated parts such as API references, with the site base `/<Repo>/`. If a step can't run in the session, don't publish a site with pieces missing: say what failed.
3. Check out `gh-pages` in a separate folder (create it as an orphan branch if it doesn't exist), replace its contents with the built output, add an empty `.nojekyll`, commit as `Publish site built from main <sha>` and push normally. If the push is rejected, fetch and redo the commit on the new tip.
4. Verify: wait for the "pages build and deployment" run to succeed, then request a page that changed and check the new content is there. A successful push is not proof. If it isn't live, say so.
