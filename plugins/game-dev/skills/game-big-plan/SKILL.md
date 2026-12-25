---
name: game-big-plan
description: Write a full implementation plan for a large game feature or system, by extending big-plan with game concerns (player-facing acceptance, frame budget, assets, saves, playtest). Use when a game task is too large or risky to start without a plan.
argument-hint: "[task | issue number or URL | file path]"
---

# Game big plan

This is `big-plan` from the `aifactory-base` plugin. **Read that skill and follow all of it**, except for what this file adds. If the plugin is not loaded, read it with `gh api repos/jlnerd/AiFactory-BaseSkills/contents/plugins/aifactory-base/skills/big-plan/SKILL.md -H "Accept: application/vnd.github.raw"` (its plan template is in `references/plan-template.md` beside it).

Request: `$ARGUMENTS`

Also give the planner `game/project.md`, `game/pitch.md`, the design files for this task, and these requirements. The plan must cover:

1. **The player's view:** what they see, do and hear when it works, and which pillar it serves.
2. **Tunables:** every number worth tuning is data, not code, with its starting value and safe range.
3. **Frame and memory budget** on the weakest target, and how it is measured. The performance part uses `performance-review-and-fix`.
4. **Time:** behaviour under variable frame rate, pause and slow motion; fixed step where physics or replay needs it.
5. **Saves and versions:** what persists and how old saves load.
6. **Assets:** list, sizes, formats, source and licence; what placeholder unblocks code.
7. **Tests:** rules tested headless; a scripted or seeded playthrough for the loop.
8. **Live check:** the engine contract's `build`, `run` and `capture`, then `playtest`'s agent pass.

The plan stays out of the repository, as `big-plan` says.
