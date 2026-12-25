<!-- Synced from jlnerd/Portfolio:.claude/rules/imgui-ui-standards.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Follow the Dear ImGui UI Design Standard

This rule applies in every one of John's repositories that has a Dear ImGui UI (today: AiFactory, CoFoldBench, CrystallographySim, VCSELSim, investing). The default ImGui look (ProggyClean font, stock colours, tight padding) is not acceptable for John's apps. They should look like modern, clean, well-designed desktop apps.

## The Standard

The standard lives in `jlnerd/Portfolio` at `.claude/standards/imgui-ui-design.md`. Read it with:

```bash
gh api repos/jlnerd/Portfolio/contents/.claude/standards/imgui-ui-design.md -H "Accept: application/vnd.github.raw"
```

(Attach Portfolio with `add_repo` in Claude Code if the session lacks it; in Antigravity, read a mounted clone or use the `gh api` command above.) It covers typography, colour tokens, spacing, layout, controls, plots, icons, accessibility, a reference theme snippet, a screenshot review checklist and per-repo findings.

## When to Read It

Read it before you do any of the following, and follow it:

- add or change a window, panel, widget, font, colour, style value, icon or plot in an ImGui UI;
- review or plan work on a GUI (including `run-*` skill plan and review phases for GUI issues);
- touch the theme, font loading or DPI handling.

## What to Do

- Build UI from the standard's tokens and reference theme, not ad hoc `ImVec4` literals or `PushStyleVar` values scattered through panel code.
- Check the result visually: capture headless screenshots (light and dark, 1x and 2x) as the standard's checklist says, look at them, and put them in the PR report. If the GUI cannot be built in the session, say "not run locally" rather than "verified".
- Keep each repo's architecture rules (for example, ImGui stays out of model and core libraries).
- If the standard is wrong or missing something, change it in `jlnerd/Portfolio` through a pull request there, and then run the rule sync. Don't diverge silently in one repo.
