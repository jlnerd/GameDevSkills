---
name: game-wayfinder
description: Make a whole game as a map of maps, by extending wayfinder. One game map holds the pitch and milestones; each milestone then gets its own map, one at a time, and the next opens only after the owner signs off a playable build. Use only when the user asks to start, run or continue a game project.
argument-hint: "[game idea | game or milestone map number] [owner/repo]"
disable-model-invocation: true
---

# Game wayfinder

This is `wayfinder` from the `aifactory-base` plugin, used at two levels. **Read that skill first and follow all of it**, except where this file changes it. If the plugin is not loaded, read it with `gh api repos/jlnerd/AiFactory-BaseSkills/contents/plugins/aifactory-base/skills/wayfinder/SKILL.md -H "Accept: application/vnd.github.raw"`.

Also read [the game repo rules](../../references/game-repo.md).

Request: `$ARGUMENTS`

| | Game map | Milestone map |
| --- | --- | --- |
| **How many** | One | One per milestone, one open at a time |
| **Destination** | A released game that keeps its pitch | A build that passes this milestone's exit bar and that the owner signs off |
| **Decides** | Pitch, pillars, engine, targets, milestone list | How this milestone meets its bar |
| **Leaves open** | The detail of milestones not yet reached | Nothing |

Never plan the whole game in detail at once. What a build teaches changes what comes next.

**Concept mockups while charting (optional).** For a new game, wayfinder's charting offers `game-concept` while the destination is being named. Make that offer once. If mockups were made, the pitch and art direction tickets build on them; if the owner declined, don't run `game-concept` from those tickets unless they ask.

## 1. The game map

| Ticket | Type | Runs |
| --- | --- | --- |
| Agree the pitch and milestones | questioning | `game-plan-through-questioning` |
| Choose the engine and set up the repo | questioning, then task | `game-setup` |
| Choose the art direction | prototype | `game-concept`, then `game-art` for the art bible. Close it if pitch planning already got a look approved |
| Milestone 1 | milestone map, after the go | section 2 |

Later milestones are **not** tickets: they stay under "Not yet specified", one line each.

The go allows milestone work to be merged. It does **not** allow opening the next milestone without a sign-off, or publishing anything.

## 2. Milestones and their exit bars

The default ladder. `game-plan-through-questioning` adapts it to the game, and the owner approves it.

| Milestone | Question it answers | Exit bar |
| --- | --- | --- |
| Concept | Is this worth building? | Pitch, pillars and core loop written; art direction chosen; biggest risks listed, each with the cheapest test |
| Prototype | Is the core loop fun? | The loop is playable with rough assets; a `playtest` round with the owner says keep going |
| Vertical slice | What does the finished game look and feel like? | One short stretch at intended quality: art, sound, feel, interface; performance measured on a target |
| Content | Is all of it there? | Every planned level, system and string is in; no placeholder assets; `game-balance` pass done |
| Release | Can a stranger play it? | `game-release` checklist passed; packaged build installs and runs clean |

A prototype that isn't fun is a result, not a failure. Say so plainly and offer: change the loop, or stop.

## 3. A milestone map

A child issue of the game map, titled with its own number: `[wayfinder:map:57:P0] Prototype: <game>`. Its Notes quote the exit bar, the pillars and what the last sign-off changed.

Decision tickets use the craft skills (`game-concept`, `game-design`, `level-design`, `game-art`, `game-audio`, `game-feel`, `game-narrative`, `game-ui`, `game-balance`, `game-vfx`, `game-multiplayer`). Create only the tickets this milestone needs.

**Implement tickets** run `run-multi-phase-issue` or `run-single-phase-issue` as wayfinder says. Such a session sees only the game repo, so its ticket body also carries:

- the path of `game/project.md` and the instruction to use the engine contract's commands;
- the text of each craft skill that applies (quote it, or name the file for `gh api`);
- acceptance criteria that a player could observe, and the capture that proves each;
- for large or risky work, "plan with `game-big-plan`".

The milestone's `qa` ticket runs `playtest`'s agent pass on the real build, plus the exit bar line by line.

## 4. Sign-off

Wayfinder's report, podcast and deck are replaced, per milestone, by a short page: what to play or watch (build link or clip), how each exit-bar line was checked, what was not run, and the part you are least sure of. Then **stop and wait**.

- **Notes** become `run-single-phase-issue` tickets in the same milestone. Ask again after. No round limit.
- **Signed off** means the owner said so, about this build. Silence or a passed test is not a sign-off.
- Don't open the next milestone's map while waiting.

After a sign-off: record it in `game/milestones.md`, offer `integrate-learnings`, update later milestone sketches, and ask before changing the pitch, pillars or milestone list. Then open the next map.

## 5. Finish

After the release milestone is signed off, offer `html-presentation` for a narrated showcase deck, and close the game map with links.
