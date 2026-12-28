<!-- Synced from jlnerd/Portfolio:.claude/rules/imgui-ui-standards.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Follow the Dear ImGui UI Design Standard

For repositories with a Dear ImGui UI (AiFactory, CoFoldBench, CrystallographySim, VCSELSim, investing). The default ImGui look is not acceptable: these should look like modern, well-designed desktop apps.

Before adding or changing any UI (window, widget, font, colour, style, icon, plot, theme, DPI), or reviewing or planning GUI work, read and follow the standard:

```bash
gh api repos/jlnerd/Portfolio/contents/.claude/standards/imgui-ui-design.md -H "Accept: application/vnd.github.raw"
```

- Use its tokens and reference theme, not ad hoc `ImVec4` literals or scattered `PushStyleVar`.
- Capture headless screenshots (light and dark, 1x and 2x), look at them and put them in the PR report. If the GUI can't be built, say "not run locally", not "verified".
- Keep each repo's architecture rules (e.g. ImGui stays out of model and core libraries).
- If the standard is wrong or incomplete, change it by PR in `jlnerd/Portfolio` and run the rule sync. Don't diverge in one repo.
