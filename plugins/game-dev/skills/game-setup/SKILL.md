---
name: game-setup
description: Set up or adopt a game repository in any engine, by choosing the engine with the owner, creating the game/ folder and recording and proving the engine contract (build, test, run, capture, package commands). Use when starting a game repo, adding these skills to an existing game, or when a contract command stops working.
argument-hint: "[engine preference] [owner/repo]"
---

# Game setup

Read [the game repo rules](../../references/game-repo.md).

## 1. Choose the engine (skip for an existing game)

Put two to four candidates to the owner (`AskUserQuestion` in Claude Code or `ask_question` in Antigravity). Compare them on the game's needs from `game/pitch.md`: 2D or 3D, targets, the owner's experience, licence terms, and **whether an unattended session can build, test and capture it**. Look up current versions, export targets and licence terms; don't recall them. Use a **private** repo.

## 2. Create

- The `game/` folder from the repo rules, and `game/assets.csv` with its header.
- The smallest engine project that opens and shows something.
- `.claude/settings.json` enabling `game-dev@game-dev` and `aifactory-base@aifactory-base`, so Claude Code ticket sessions load them (Antigravity discovers installed plugins locally or via `gh api` fallback noted in `AGENTS.md`).
- `.gitignore` and large-file handling for the engine.

## 3. Prove the contract

Run every contract line in a clean clone. Record the exact command that worked, or `none` with the reason. `capture` matters most: it is how later sessions show their work, so make one screenshot and look at it. If something needs the owner's machine, list it under `needs a person`.

Add at least one automated test that fails when the game can't start.

## 4. Check assets

`python3 scripts/check_assets.py --root . <asset folders>` must pass. Add it to the contract's test command.
