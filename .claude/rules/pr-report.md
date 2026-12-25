<!-- Synced from jlnerd/Portfolio:.claude/rules/pr-report.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# Write an HTML Report for Every Pull Request

This rule applies in every one of John's repositories. Whenever you open a pull request, or mark a draft ready for review, also make an HTML report that lets John understand the change without reading the diff, often from a phone. Link the report from the pull request description and from your reply in the conversation.

## What the Report Covers

1. **Problem**: what was wrong or missing, and why it matters. Link the issue it addresses.
2. **What was done**: the approach and the main changes in plain language, including any decision John might want to revisit and anything deliberately left out.
3. **Results**: evidence that the change works, shown with real plots and visuals. Choose what fits the repository:
   - plots of output you produced in this session, such as test, benchmark or simulation results, or before/after metrics;
   - screenshots of the real UI or rendered pages, before and after (headless Playwright works in most environments);
   - diagrams of the actual structure or flow, drawn from the code, when the change is about process or architecture.
4. **Verification and open items**: what you ran and what passed, what you could not verify (say so plainly), and the follow-up items.

## Real Data Only

- Every number, plot and screenshot must come from something you ran or read in this session: command output, test results, files in the repository, or the GitHub API. Never plot illustrative, estimated or made-up data.
- Next to each plot, give the numbers behind it (in a table or caption) and the command or source that produced them.
- If the change has nothing measurable, show a screenshot or a diagram of the actual change and say why there is no data plot.

## Format and Delivery

- Make it one self-contained HTML page: inline CSS and data, with charts as inline SVG or from a version-pinned CDN library. It must read well in light and dark themes and at phone width.
- When the Artifact tool is available in Claude Code, publish the page as a private Artifact; load the `artifact-design` and `dataviz` skills first if they are available. In Antigravity, write a standalone `.html` artifact in the artifact directory (`UserFacing: true`). Otherwise send the file with `SendUserFile`, or save it outside the repository and give John the path. Don't commit reports to the repository.
- Put the link under a `## Report` heading in the pull request description. When the pull request changes substantially, republish to the same link.
- One report may cover a batch of pull requests from the same task, such as a rule sync that opens one per repository. Link it from each of them.
- Keep the same privacy bar as issues: no secrets, credentials, confidential employer information, or unpublished drafts. The Artifact is private, but its link sits in the pull request, and the report may be shared.
