---
name: game-plan
description: Turn a game idea into an approved one-page pitch and milestone list by interviewing the owner, testing the idea and cutting scope. Use when the user has a game idea, wants to brainstorm or stress-test one, or asks what the first playable version should be.
argument-hint: "[idea, notes or existing pitch]"
---

# Game plan

Read [the game repo rules](../../references/game-repo.md).

## 1. Interview

Follow `plan-through-questioning` from `aifactory-base`: rounds through `AskUserQuestion`, recommended answer first. Read any notes first. Settle, in this order:

1. **The fantasy:** what the player gets to be or do. Offer a few directions; invite a typed answer. If the owner asks to be pitched, offer three small, clearly different concepts.
2. **The core loop:** the thing done every few seconds, and what makes the next round different.
3. **The player and platform:** who, on what, with what controls, for how long a session.
4. **Pillars:** three or so qualities that win arguments, each with one thing it rules out.
5. **Edges:** what the game will not have.
6. **Constraints:** who works on it, time, money, engine leanings.

## 2. Test the idea

- Say it in one sentence with a verb the player performs. A theme is not a game.
- Name the aesthetics it aims for and the dynamics that should produce them, using [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf): mechanics, dynamics, aesthetics.
- Search for the closest existing games. List three to five you confirmed exist, what each does well and what this offers that they don't.
- List the three biggest risks. For each, the cheapest test (often paper or a one-screen prototype).

## 3. Cut scope

Write the smallest version that still delivers the fantasy. Put everything else under "Later". Count the unique content (levels, enemies, lines, tracks) since that drives the cost more than systems do.

## 4. Write

`game/pitch.md` (one page: fantasy, loop, player, pillars, edges, risks) and `game/milestones.md` (the ladder from `game-wayfinder`, adapted, with an exit bar each). Show both and ask for approval.
