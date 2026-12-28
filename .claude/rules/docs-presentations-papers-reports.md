<!-- Synced from jlnerd/Portfolio:.claude/rules/docs-presentations-papers-reports.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Presentations, Papers, & Reports on Docs Sites

This rule applies in every one of John's repositories that has a docs site, or that publishes presentations, papers or reports. It is the one shared place for how those pages are listed, narrated and styled.

## One Section, in Three Places

- The section is named **Presentations, Papers, & Reports**. Don't use another name, such as "Presentations & Reports".
- It appears in the site's top menu (the phone menu), in the sidebar, and on the home page, and all three list the same pages.
- Add or update the entry in the same change that adds, renames or removes a presentation, paper or report.

## Match the Main Docs Colors

Every presentation, paper page and report page uses the same color styling as the repository's main docs, in light and dark themes. This also covers the HTML report made for a pull request (`pr-report.md`).

- Take the colors from the docs theme (for VitePress, the `--vp-c-*` values in `.vitepress/theme/`, falling back to the VitePress defaults where the theme sets none). Don't pick a separate palette.
- A page built from markdown in the docs site gets this by default: don't override the theme's colors in it.
- A standalone HTML page (slide deck, poster, report) copies the docs values. For decks made with the `html-presentation` skill, set the colors in `.claude/presentation/template.json` from the docs theme, even if an earlier template or a skill default says otherwise.
- Figures and charts use colors that fit both themes.
- When the docs theme colors change, update the standalone pages and the deck template in the same pull request.
- Check by opening the docs home page and the new page side by side in light and dark themes.

## A Narrated Player at the Top

Every report, study write-up and paper page published on a docs site has a playable audio recording of it at the very top, directly under the title.

- Make it with the `text-to-speech` skill (`aifactory-base`, `--paper`), and record it again when the text changes.
- Keep recordings off `main`: put them in `audio/` on `gh-pages`. Publishing the site replaces that branch's contents (`billing-pages-publish.md`), so copy the existing `audio/` folder into the build output first.
- The page isn't done until the player is on the live page and the audio URL returns 200.

A repository's own rules may add detail (paths, voices, the player component) but don't relax these.

## Existing Pages

A site that doesn't follow this yet is brought in line when you next change its menus, theme, or presentation, paper or report pages, or when John asks.
