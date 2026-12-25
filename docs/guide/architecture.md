# Architecture

## Layers

```
game-dev (this repository)
  Pipeline: 4 skills
  Craft: 13 skills
  Shared rules and licences
        │ extends and calls
        ▼
aifactory-base
  wayfinder, big-plan, run skills
  and other base skills
        │ reads and writes
        ▼
a game repository
  game/  pitch, designs, assets.csv
  the engine's project
  GitHub issues: maps and tickets
```

## What wraps what

| game-dev | Base skill | How |
| --- | --- | --- |
| `game-wayfinder` | `wayfinder` | Reads it and follows it, except: two levels of maps, milestone exit bars, sign-off; optional concept mockups while charting a new game |
| `game-big-plan` | `big-plan` | Same process, with game requirements added for the planner |
| `game-plan-through-questioning` | `plan-through-questioning` | A fixed order of game questions, then scope cutting |
| Build tickets | `run-single-phase-issue`, `run-multi-phase-issue` | Used unchanged; the ticket body carries the game context |
| Performance | `performance-review-and-fix` | Called for frame and memory budgets |
| After a sign-off | `integrate-learnings` | Offered, never automatic |
| Balance studies | `experiment-report` | When a decision rests on measurements |
| End of the game | `html-presentation` | Offered as a showcase deck |

The base skills are read, not copied, so a fix there reaches games too. The cost: a change to a base skill can break a wrapper, and nothing checks that yet.

## Design decisions

Chosen by the owner:

- **Any engine.** No skill assumes one. Each game writes an [engine contract](https://github.com/jlnerd/GameDevSkills/blob/main/plugins/game-dev/references/game-repo.md#the-engine-contract).
- **Pipeline and craft skills together**, with all twelve craft skills in the first release. `game-concept` came next.
- **Concept mockups** happen while the pitch is planned, cover looks and screens for the owner only, and each game gets its own list.
- **Images fit the game**: 3D renders or drawings, plus prompts for the owner's own image tool.
- **Sign-off at every milestone.**
- **Art and sound** are made by Claude or come from free packs, with no extra paid service.
- **Build first, review this page, then test on a real game.**

Chosen by Claude, open to change:

- **One plugin**, not a plugin per engine or per craft. Simpler to install; engine-specific helpers can be added later.
- **Craft skills are short.** They set checks and limits and leave engine detail to current documentation.
- **Three small scripts only:** a sound effect synthesizer, an asset licence check and a render kit for mockups.
- **Prompted images are reference only** unless the owner says they ship.
- **No closing podcast** per milestone, unlike plain `wayfinder`; a short sign-off page instead.

## Known limits

- **Nothing has been used on a real game yet.** Every skill is untested in practice.
- "Any engine" means no engine-specific automation. Some engines can't be built or captured in a cloud session.
- Claude can't hear audio, and can't judge fun. Both come to you.
- Cloud sessions may have no GPU.

## Questions for your review

1. Is the five-milestone ladder right?
2. Should engine adapters (for example Godot or web) come next?
3. Is thirteen craft skills too many to keep good?
4. Should the repository and this site be public?
