---
name: level-design
description: Plan, build or critique levels, maps, puzzles and encounters, including how mechanics are taught and difficulty paced. Use when the user asks for a level, stage, map, puzzle set, encounter or tutorial.
argument-hint: "[level or mechanic]"
---

# Level design

Read [the game repo rules](../../references/game-repo.md) and the design files for the mechanics involved.

## Teach through play

A widely used shape, [described as Nintendo's four steps](https://www.nintendolife.com/news/2015/03/video_nintendos_four_step_stage_design_is_why_you_love_super_mario_games_so_much):

1. **Introduce** the idea where failing costs nothing.
2. **Apply** it under some risk.
3. **Twist** it: a new angle or a second demand.
4. **Conclude** with a test of what was learned.

It is a default, not a law.

## Plan before building

For each beat: what is taught or tested, what the player sees first, what draws them on, what happens on failure and how soon they retry. Draw the layout (ASCII, SVG or the engine's blockout) and review it before dressing it.

## Keep levels as data

Prefer text or data formats that diff, with a loader and a validator: the exit is reachable, required items exist, nothing spawns in a wall. Where rules allow, add a solver or bot that proves completion.

## Critique

Walk it as a first-time player. Where could they be stuck, lost or bored? What is learned by dying unfairly? Then run `playtest`.
