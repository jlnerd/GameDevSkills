<!-- Synced from jlnerd/Portfolio:.claude/rules/base-skills.md by the rule-sync skill. Edit it there: the next sync overwrites changes made here. -->

# John's Workflow Skills Live in AiFactory-BaseSkills

This rule applies in every one of John's repositories. The skills for taking work from an idea to merged code are not in the repository you are working in. They live in `jlnerd/AiFactory-BaseSkills` (the `aifactory-base` plugin, which the rule sync enables in each repo's `.claude/settings.json` and indexes in `AGENTS.md`), under `plugins/aifactory-base/skills/<name>/SKILL.md`, and may not appear in your skill list. When John names one of them, or asks to work through issues, read its `SKILL.md` from that repository (attach it with `add_repo` in Claude Code; in Antigravity, read a mounted clone, `~/.gemini/config/plugins/`, or fetch it via `gh api`) and follow it. Don't say the skill is missing or work without it.

## Match the Work to a Skill Before Starting

Do this before the first step of every task, ticket or delegated job:

- Check whether a skill covers what is being asked for. List the skills directory: several (`academic-paper`, `wayfinder`) are user-invoked only and never appear in your skill list.
- Asking for the deliverable counts as asking for its skill. "Write an academic paper" means `academic-paper`. A ticket that names a method ("wayfinder map") means follow that method.
- Read the `SKILL.md` and follow it, including its questions and go gate.
- Never skip or swap a skill or a ticket's method on your own. If something lighter seems to fit, ask John first and wait. This overrides the "say so and continue" line in `autonomy.md` for skills and methods.
- When you file a ticket or brief another session or agent, name the skill it must follow.
- In your final report, name the skills you followed.

## Main Skills

- `wayfinder`: take an effort too big for one session from a loose idea to a verified result, as a map issue with child tickets. It runs implement tickets through `run-multi-phase-issue`. Use it only when John asks for wayfinder, a map, or wayfinding.
- `run-multi-phase-issue`: take one issue from plan to merged pull request, with a fresh sub-agent per SDLC phase. Use it for large or risky issues.
- `run-single-phase-issue`: take a small, well-scoped issue to a merged pull request in one pass. Use it when the full pipeline is overkill.
- `academic-paper`: take a research idea to a submission-ready paper, on top of wayfinder. Use it whenever the work is an academic, conference or journal paper.

The directory also holds others (`big-plan`, `plan-through-questioning`, `performance-review-and-fix`, `integrate-learnings`). List it for the current set.

## How to Use Them

- "Work through the issues in repo X" means: list the open issues, pick the skill per issue (single-phase for small ones, multi-phase for large ones, wayfinder for a loose idea), and delegate each issue to its own sub-agent.
- `run-*` skills merge to the default branch without asking once CI is green and review is resolved. Only start them on issues John wants shipped unattended; if an issue is empty or vague, ask John first.
