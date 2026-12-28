<!-- Synced from jlnerd/Portfolio:.claude/rules/pr-report.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Write an HTML Report for Every Pull Request

When you open a PR or mark a draft ready, make an HTML report John can understand without the diff, often on a phone. Link it under `## Report` in the PR description and in your reply.

## Contents

1. **Problem**: what was wrong or missing, why it matters, the issue link.
2. **What was done**: approach and main changes in plain language, decisions to revisit, deliberate omissions.
3. **Results**: real evidence that fits the change: plots of output produced this session, before/after screenshots (headless Playwright), or diagrams of the actual structure or flow.
4. **Verification and open items**: what passed, what you couldn't verify, follow-ups.

**Real data only**: every number, plot and screenshot comes from something you ran or read this session. Never illustrative or estimated data. Give each plot's numbers and source command beside it. If nothing is measurable, show a screenshot or diagram and say why there's no plot.

## Delivery

- One self-contained page (inline CSS and data; inline SVG or version-pinned CDN), readable in light, dark and phone width.
- Publish as a private Artifact (load `artifact-design` and `dataviz` first if available). Antigravity: standalone `.html` artifact (`UserFacing: true`). Otherwise `SendUserFile`, or save outside the repo and give the path. Never commit reports.
- Republish to the same link after substantial changes. One report may cover a batch (e.g. a rule sync), linked from each PR.
- No secrets, credentials, employer confidential information or unpublished drafts: the link sits in the PR.
