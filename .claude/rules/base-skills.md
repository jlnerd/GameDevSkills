<!-- Synced from jlnerd/Portfolio:.claude/rules/base-skills.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# John's Workflow Skills Live in AiFactory-BaseSkills

The idea-to-merged-code skills live in `jlnerd/AiFactory-BaseSkills`, at `plugins/aifactory-base/skills/<name>/SKILL.md` (the `aifactory-base` plugin). They may not be in your skill list. Read the `SKILL.md` (attach the repo with `add_repo`; in Antigravity use a mounted clone, `~/.gemini/config/plugins/` or `gh api`) and follow it. Never say a skill is missing or work without it.

## Match the Work to a Skill First

Before the first step of every task, ticket or delegated job:

- List the skills directory and check for a match: some (`academic-paper`, `wayfinder`) are user-invoked only and never appear in your skill list.
- Asking for the deliverable is asking for its skill ("report on this experiment" means `experiment-report`; "write an academic paper" or "full academic paper" means `academic-paper`; a ticket naming a method means follow it).
- Follow the whole `SKILL.md`, including its questions and go gate.
- Never skip or swap a skill or a ticket's method on your own. If something lighter seems to fit, ask John and wait. This overrides `autonomy.md`'s "say so and continue" for skills and methods.
- Name the skill when you file a ticket or brief another agent, and name the skills you followed in your final report.

## Main Skills

- `wayfinder`: an effort too big for one session, run as a map issue with child tickets. Only when John asks for wayfinder, a map or wayfinding.
- `run-multi-phase-issue`: one large or risky issue, plan to merged PR, a fresh sub-agent per phase.
- `run-single-phase-issue`: one small, well-scoped issue in one pass.
- `experiment-report`: reports on experiments, benchmarks, ablations, model comparisons, training runs or hyperparameter sweeps ([docs](https://jlnerd.github.io/AiFactory-BaseSkills/skills/experiment-report)).
- `academic-paper`: writing more robust, long, full academic, conference, journal or research-review papers ([docs](https://jlnerd.github.io/AiFactory-BaseSkills/skills/academic-paper)).

List the directory for the others.

## Working Through Issues

"Work through the issues in repo X" means: list open issues, pick a skill for each (wayfinder for a loose idea), and give each its own sub-agent. `run-*` skills merge without asking once CI is green and review is resolved, so start them only on issues John wants shipped unattended. If an issue is empty or vague, ask John first.
