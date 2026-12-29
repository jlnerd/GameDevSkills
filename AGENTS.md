# AGENTS.md

<!-- rule-sync:start -->
<!-- Synced from jlnerd/Portfolio by the rule-sync skill. Edit shared rules there; keep repo-local notes outside these markers. -->

## Shared Rules & Conventions

Read `CLAUDE.md` (if present) for repository-specific build, test, and architecture instructions.
Shared rules apply across John's repositories and live in `.claude/rules/` (read the relevant file before acting):

- [`autonomy.md`](.claude/rules/autonomy.md): Keep Working: Decide, Record, Ask Only When Truly Blocked
- [`base-skills.md`](.claude/rules/base-skills.md): John's Workflow Skills Live in AiFactory-BaseSkills
- [`follow-up-issues.md`](.claude/rules/follow-up-issues.md): File Follow-Up Items as GitHub Issues
- [`pr-mention.md`](.claude/rules/pr-mention.md): Mention @jlnerd on Every Pull Request
- [`issue-updates.md`](.claude/rules/issue-updates.md): Post Progress Updates on GitHub Issues
- [`pr-report.md`](.claude/rules/pr-report.md): Write an HTML Report for Every Pull Request
- [`auto-open-pr.md`](.claude/rules/auto-open-pr.md): Open a Pull Request Automatically for Every Change
- [`merge-prs.md`](.claude/rules/merge-prs.md): Merge Pull Requests Without Asking
- [`billing-admin-merge.md`](.claude/rules/billing-admin-merge.md): Admin-Merge When CI Is Blocked by Billing
- [`billing-pages-publish.md`](.claude/rules/billing-pages-publish.md): Publish GitHub Pages From the gh-pages Branch
- [`manual-ci.md`](.claude/rules/manual-ci.md): Keep CI Manual-Only
- [`no-ci-followups.md`](.claude/rules/no-ci-followups.md): Don't File Follow-Ups Just to Run CI
- [`network-access.md`](.claude/rules/network-access.md): Unblock Network Access Instead of Reporting "Could Not Verify"
- [`imgui-ui-standards.md`](.claude/rules/imgui-ui-standards.md): Follow the Dear ImGui UI Design Standard
- [`no-asking-for-sources-and-docs.md`](.claude/rules/no-asking-for-sources-and-docs.md): Don't Ask Before Fetching Sources or Publishing Docs
- [`gpu-jobs.md`](.claude/rules/gpu-jobs.md): Paid GPU Jobs on Hugging Face: Tight Budget, CPU First
- [`docs-presentations-papers-reports.md`](.claude/rules/docs-presentations-papers-reports.md): Presentations, Papers, & Reports on Docs Sites
- [`no-ai-callouts.md`](.claude/rules/no-ai-callouts.md): Don't Call Out Agent-Written Work

Workflow skills (`wayfinder`, `run-multi-phase-issue`, `run-single-phase-issue`, `big-plan`, `plan-through-questioning`, `integrate-learnings`) live in `jlnerd/AiFactory-BaseSkills` (`plugins/aifactory-base/skills/<name>/SKILL.md`). In Antigravity, read a mounted clone, `~/.gemini/config/plugins/`, or fetch via `gh api`.
<!-- rule-sync:end -->
