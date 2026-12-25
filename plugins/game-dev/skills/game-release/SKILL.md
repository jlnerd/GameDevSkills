---
name: game-release
description: Prepare a game for players (packaging, store page material, credits, ratings, final checks) without publishing it. Use when a game is nearly done, for itch.io, web, desktop, mobile or store release preparation.
argument-hint: "[target platform or store]"
---

# Release

Read [the game repo rules](../../references/game-repo.md). **Publishing is the owner's step.** Prepare; don't upload, submit or make public without their explicit yes.

1. **Requirements:** open the target's current developer documentation for formats, sizes, age rating, privacy and fees. Link what you read. Never recall them.
2. **Build:** the contract's `package` command from a clean clone, with a version number. Install and play it from the package, not the project.
3. **Checks:** `playtest` agent pass, save and load across restart, offline, no debug keys or test content, crash-free soak, `check_assets.py` passes.
4. **Credits and licences:** every CC BY credit, engine and library notices.
5. **Store material:** capsule art, screenshots from the real build, a short trailer, honest description. No invented quotes, awards or features.
6. **Hand over:** a checklist of what the owner must do, in order, with links.

Where a target can't be built or tested in the session (consoles, mobile devices, signing), say so.
