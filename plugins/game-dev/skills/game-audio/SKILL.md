---
name: game-audio
description: Plan and make a game's sound effects and music, synthesizing effects by script or choosing free packs, and hook them to events. Use for sound effects, music, ambience, mixing or "it feels silent".
argument-hint: "[event, mood or problem]"
---

# Game audio

Read [the game repo rules](../../references/game-repo.md) and [assets and licences](../../references/assets.md).

## Plan

Write `game/audio-bible.md`: mood and references in words, a table of events (player action, feedback, warning, interface, ambience, music states), priority, variation and formats.

## Make

`python3 scripts/sfx.py <preset> out.wav [--seed N]` synthesizes a starting effect with the Python standard library (`jump`, `pickup`, `hit`, `laser`, `explosion`, `blip`). Change the seed for variants. For richer sound, extend the script or use a checked free pack. Music can be written as note data and rendered, or taken from a pack.

**You cannot hear.** Check length, peak level and that the file isn't silent or clipped, then give the files to the owner to listen to. Offer several per important event and let them choose.

## Wire up

Vary pitch or sample on repeated sounds, limit how many play at once, and give separate music, effects and voice volumes. No essential information by sound alone.

Add files to `game/assets.csv`.
