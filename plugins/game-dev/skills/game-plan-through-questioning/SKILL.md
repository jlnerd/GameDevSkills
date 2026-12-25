---
name: game-plan-through-questioning
description: Plan a game through relentless questioning, by extending plan-through-questioning, until the owner and Claude share an approved one-page pitch and milestone list. Use when the user has a game idea, wants to brainstorm or stress-test one, says "grill me" about a game, or asks what the first playable version should be.
argument-hint: "[idea, notes or existing pitch]"
---

# Game plan through questioning

This is `plan-through-questioning` from the `aifactory-base` plugin, applied to a game. **Read that skill first and follow all of it**: the design tree, rounds through the question tool (`AskUserQuestion` in Claude Code or `ask_question` in Antigravity) with the recommended answer first, and no acting on decisions until the owner confirms you share an understanding. If the plugin is not loaded, read it with `gh api repos/jlnerd/AiFactory-BaseSkills/contents/plugins/aifactory-base/skills/plan-through-questioning/SKILL.md -H "Accept: application/vnd.github.raw"`.

Also read [the game repo rules](../../references/game-repo.md) and any notes the owner has.

Request: `$ARGUMENTS`

## 1. The design tree

These are the first branches, roughly in order of what depends on what. They are not a fixed form: follow each answer into the decisions that hang off it, until the frontier is empty.

1. **The fantasy:** what the player gets to be or do. Offer a few directions; invite a typed answer. If the owner asks to be pitched, offer three small, clearly different concepts.
2. **The core loop:** the thing done every few seconds, and what makes the next round different.
3. **The player and platform:** who, on what, with what controls, for how long a session.
4. **Pillars:** three or so qualities that win arguments, each with one thing it rules out.
5. **Edges:** what the game will not have.
6. **Constraints:** who works on it, time, money, engine leanings.

Once there are candidate directions (usually after the fantasy and core loop), run `game-concept`, unless the owner already saw or declined mockups while a map was being charted: agree its mockup list and show one rough image per direction, so the owner picks with something to look at. Finish its looks before asking for pitch approval.

The next two sections feed the tree: what they turn up becomes questions for later rounds.

## 2. Test the idea

- Say it in one sentence with a verb the player performs. A theme is not a game.
- Name the aesthetics it aims for and the dynamics that should produce them, using [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf): mechanics, dynamics, aesthetics.
- Search for the closest existing games. List three to five you confirmed exist, what each does well and what this offers that they don't.
- List the three biggest risks. For each, the cheapest test (often paper or a one-screen prototype).

## 3. Cut scope

Write the smallest version that still delivers the fantasy. Put everything else under "Later". Count the unique content (levels, enemies, lines, tracks) since that drives the cost more than systems do.

## 4. Write

`game/pitch.md` (one page: fantasy, loop, player, pillars, edges, risks) and `game/milestones.md` (the ladder from `game-wayfinder`, adapted, with an exit bar each). Show both and ask for approval.
