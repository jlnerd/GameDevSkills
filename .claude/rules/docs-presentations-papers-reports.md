<!-- Synced from jlnerd/Portfolio:.claude/rules/docs-presentations-papers-reports.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Presentations, Papers, & Reports on Docs Sites

For repositories with a docs site or published presentations, papers or reports. A repository's own rules may add detail but not relax these.

## One Section, in Three Places

- Name it exactly **Presentations, Papers, & Reports**.
- The top (phone) menu, the sidebar and the home page all list the same pages.
- Update them in the same change that adds, renames or removes a page.

## Match the Main Docs Colors

Presentations, paper and report pages, and PR reports (`pr-report.md`) use the docs theme colors in light and dark.

- Take them from the theme (VitePress: `--vp-c-*` in `.vitepress/theme/`, else VitePress defaults). No separate palette.
- Markdown pages in the docs site get this already: don't override theme colors.
- Standalone HTML (deck, poster, report) copies the values. For `html-presentation` decks set them in `.claude/presentation/template.json`, even over an earlier template or skill default.
- Figures and charts must work in both themes.
- When theme colors change, update standalone pages and the deck template in the same PR.
- Check the docs home and the new page side by side in both themes.

## A Narrated Player at the Top

Every report, study write-up and paper page on a docs site has a playable recording directly under the title.

- Make it with the `text-to-speech` skill (`--paper`); re-record when the text changes.
- Keep audio off `main`, in `audio/` on `gh-pages`. Publishing replaces that branch, so first copy the existing `audio/` into the build output.
- Not done until the player is live and the audio URL returns 200.

Bring a site that doesn't comply into line when you next change its menus, theme or these pages, or when John asks.
