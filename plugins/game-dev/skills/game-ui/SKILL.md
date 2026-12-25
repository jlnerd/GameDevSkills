---
name: game-ui
description: Design and build menus, HUD, controls, onboarding and accessibility options for a game. Use for any game screen, HUD element, control scheme, tutorial prompt, settings menu or accessibility pass.
argument-hint: "[screen or problem]"
---

# Game UI

Read [the game repo rules](../../references/game-repo.md). Start from any approved `game-concept` screens in `game/concept/`. For a new screen or HUD, follow wayfinder's "mockups first": rendered choices at target resolutions, owner picks.

- Show what the player needs for the next decision; hide the rest.
- Every screen works with each supported input, with visible focus and a way back.
- Check the smallest target screen, safe areas and long translated strings.

## Accessibility floor

From the [basic Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/basic/): remappable controls, readable default text size and strong contrast, nothing essential by colour or sound alone, subtitles, separate volume controls, text at the player's pace, no flickering, saved settings, difficulty options. Read the list itself for the rest, and record what is skipped and why.

For Dear ImGui interfaces in John's repos, also follow `.claude/rules/imgui-ui-standards.md` (indexed in `AGENTS.md`).
