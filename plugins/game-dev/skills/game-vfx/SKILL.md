---
name: game-vfx
description: Make shaders, particles, lighting and visual effects that fit the art direction and the frame budget. Use for shaders, VFX, particles, post-processing, lighting or water, fire and similar effects.
argument-hint: "[effect]"
---

# Shaders and effects

Read [the game repo rules](../../references/game-repo.md) and `game/art-bible.md`.

- State what the effect must communicate, how long it lasts and what may not be hidden behind it.
- Look up the engine version's shader language and particle system; don't write from memory.
- Expose colour, speed and intensity as parameters.
- Build it in a test scene, capture stills and a short clip on light and dark backgrounds, and look at them.
- Measure cost on the weakest target: overdraw, texture reads, particle count. Provide a reduced setting.
- Respect the shake and flash settings from `game-ui`; avoid rapid flashing.
- A GPU may be missing in cloud sessions. Then say "not run on a GPU" and ask the owner to check.
