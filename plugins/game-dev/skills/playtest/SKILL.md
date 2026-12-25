---
name: playtest
description: Playtest a game build, as an agent pass that drives the real game and as a human session with a script and notes, then turn findings into prioritized changes. Use to test fun, clarity, difficulty or bugs, or before a milestone sign-off.
argument-hint: "[build, level or question]"
---

# Playtest

Read [the game repo rules](../../references/game-repo.md). Decide the **question** this round answers before anyone plays.

## Agent pass (bugs and reachability, not fun)

Build and run with the engine contract. Drive the game by script, seed or bot; capture frames and look at them. Try: finish it, fail on purpose, pause, quit mid-action, restart, resize, rebind, mash input. Log each finding with steps and a capture. An agent pass can't tell you the game is fun; never report that it is.

## Human session

Valve's [approach](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf): test early and often, observe directly, and weigh what players do over what they say.

- Give a build and no instructions beyond what the shipped game gives.
- Watch; don't help or explain. Note hesitations, deaths, wrong guesses, unprompted reactions.
- Ask neutral questions afterwards ("What were you trying to do there?"), not "Did you like it?".
- Get consent before recording, and keep testers' names and personal details out of the repo.

Send the owner a one-page script to run it. Never invent testers or their reactions.

## Findings

`game/playtests/<date>-<build>.md`: question, who (a role, such as "owner" or "new player"), what happened, then changes ranked by how many it affected and how badly. Separate what was observed from your guess about the cause. Small fixes go to `run-single-phase-issue`; where numbers decide, use `experiment-report`.
