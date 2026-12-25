---
name: game-design
description: Design or fix a game's mechanics, core loop, progression and rules, and write them as a testable design file. Use when the user asks about mechanics, systems, progression, difficulty, or why a game isn't fun.
argument-hint: "[system or problem]"
---

# Game design

Read [the game repo rules](../../references/game-repo.md), `game/pitch.md` and the existing design files. Taste choices go to the owner.

## Work from the feeling to the rules

The [MDA paper](https://users.cs.northwestern.edu/~hunicke/MDA.pdf) splits a game into mechanics, dynamics and aesthetics: the designer builds mechanics, the player meets the feeling first. So start from the pillar, name the behaviour you want to see in play, then choose rules that produce it.

## Check a loop

- What does the player decide, and can they tell a good choice from a bad one?
- What feedback arrives, and how fast?
- What changes between the tenth round and the first: new verbs, new combinations, or only bigger numbers?
- Is there a dominant strategy? Name it, then try it.
- What happens at the edges: zero, maximum, stalling, quitting mid-way, losing repeatedly?

## Diagnose "not fun"

State the symptom from a playtest, then separate: unclear goal, no real decision, weak feedback, difficulty, or pacing. Change one thing per test.

## Deliverable

`game/design/<system>.md`: intent (pillar served), rules precise enough to implement, tunables with starting values and ranges, edge cases, how a playtest would show it works or fails. Offer two or three alternatives for big choices, with a recommendation.
