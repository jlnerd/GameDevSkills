---
name: game-art
description: Set a game's art direction and make its visual assets (SVG, sprites, tiles, simple 3D, scripted textures) or choose free packs, with a consistent art bible. Use for art style, sprites, characters, tiles, backgrounds, icons or placeholder art.
argument-hint: "[asset or style question]"
---

# Game art

Read [the game repo rules](../../references/game-repo.md) and [assets and licences](../../references/assets.md).

## Art direction first

If `game-concept` already got a look approved (`game/concept/` and `game/art-bible.md`), build on it and don't ask again. Otherwise follow wayfinder's "mockups first": **at least three** mockups of the same game moment that differ in shape language, palette and camera, not only colour. Render them, look at each yourself, and let the owner choose. Never copy a named game's look or characters.

Write `game/art-bible.md`: palette with hex values, pixel or unit sizes, outline and lighting rules, silhouette rules, animation frame counts and rates, file formats, naming, and the approved mockup.

## Make

- Draw with code (SVG, a sprite script, procedural mesh or texture) so it can be regenerated. Keep the script.
- Judge at **in-game size** on in-game backgrounds: silhouette readable, player distinct from hazards, not by colour alone.
- Render every asset to an image and look at it before committing. A contact sheet of the set exposes inconsistency.
- Placeholders are obviously placeholders, at final dimensions.

If a style is beyond what code can draw well, say so and offer a free pack or a simpler style.

Add each file or folder to `game/assets.csv`.
