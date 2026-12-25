---
name: game-narrative
description: Write and structure a game's story, characters, dialogue, quests and barks so they fit how the game is played. Use for story, lore, dialogue trees, quest design or in-game text.
argument-hint: "[scene, character or system]"
---

# Game narrative

Read [the game repo rules](../../references/game-repo.md) and `game/pitch.md`. Story choices are the owner's.

- The player's actions are the story first. Don't write a plot the mechanics contradict.
- Show through play and places before cut-scenes; keep required reading short and skippable.
- Keep a bible in `game/design/story.md`: premise, characters (want, fear, voice), timeline, rules, names.
- Branches: list the state each choice sets and where it is read. Cut branches no one can reach and choices that change nothing.
- Store lines as data with stable ids, ready for translation; never build sentences from fragments.
- Validate dialogue graphs: every node reachable, every path ends, every variable defined.
- Original characters and worlds only.
