---
name: game-concept
description: Mock up what a game could look like, in looks and screens, while its pitch is being planned or whenever asked, with 3D renders, flat drawings or image prompts to fit the game. Use for concept mockups, concept art, "what would it look like", style frames, screen mockups, HUD or menu concepts, or comparing visual directions.
argument-hint: "[game idea, direction or screen]"
---

# Game concept

Pre-production pictures, for the owner to choose from. Read [the game repo rules](../../references/game-repo.md), [assets and licences](../../references/assets.md), and `game/pitch.md` if it exists.

Request: `$ARGUMENTS`

A concept shows look and screens. It does not show that a game is fun: that is the prototype's job. Say so if a mockup is being read as proof.

## 1. Agree the list

Every game gets its own list. Propose it, with one line on what each mockup decides, and let the owner approve or change it before making anything. A small puzzle game may need two (the board and the menu); a 3D adventure may need a main play view, a character, a key place and the HUD.

## 2. Rough, one per direction

While the pitch is open, make **one quick image per candidate direction**, of the same game moment, so dropped ideas cost little. Directions differ in camera, shape language and mood, not only colour. No polishing.

## 3. Looks for the chosen direction

Make **at least three** looks of the same moment for the direction the owner picked. They choose.

## 4. Finish and record

Finish the listed mockups in the chosen look. Write the look into `game/art-bible.md` (palette, camera, lighting, shape rules, the approved images). `game-art` and `game-ui` start from these.

Everything lives in `game/concept/`: images, the script or source that made each one, and `prompts.md`. Keep downloaded packs out of git (ignore `game/concept/cache/`); the script fetches them again. List each image in `game/assets.csv`.

Later requests skip to the step they need.

## Choose the method

| The game | Method |
| --- | --- |
| 3D | Blender renders with CC0 models, textures and skies |
| 2D or simple | SVG or HTML drawn by hand-written code, then screenshot |
| Screens and HUD | SVG or HTML at the target resolution, over a render for 3D games |
| Painterly art, characters, creatures | An image prompt for the owner's own tool |

Say plainly what a method can't do. Free libraries have few characters and few stylised sets, and code draws organic shapes poorly. Don't pass off a stand-in as the intended character.

### 3D renders

`scripts/render_kit.py` fetches [Poly Haven](https://polyhaven.com/license) assets (CC0) and wraps the Blender calls. It needs the `bpy` package on the Python version that its wheel supports:

```bash
python3 -m venv .venv && .venv/bin/pip install bpy
.venv/bin/python <this skill>/scripts/render_kit.py search models barrel
.venv/bin/python <this skill>/scripts/render_kit.py fetch --out game/concept/cache --models wooden_lantern_01 --textures rock_tile_floor --hdris belfast_sunset_puresky
```

A scene script imports the kit; its docstrings give each call. Render previews first, then the finals with `--final`:

```bash
PYTHONPATH=<this skill>/scripts .venv/bin/python game/concept/scene.py --final
```

On four CPU cores with no GPU, a 960x540 preview of a courtyard scene took about 24 seconds and a 1920x1080 final about 7 minutes. Look at every preview yourself before showing it: framing, scale, floating or clipped objects, and lighting.

Poly Haven asks anything built on its live API to credit it: keep "Powered by Poly Haven" in the mockup notes you show. If Blender or the download can't run, say so and offer drawings or prompts.

### Image prompts

Write each to `game/concept/prompts.md`: subject, camera, composition, lighting, palette, mood, aspect ratio, and what to avoid. Plain words that work in any tool. Never name a living artist, a studio, a game or a character to copy.

Images from the owner's tool are **reference only**. They ship in a game only if the owner says so and the tool's terms, which they checked, allow it; record that in `game/assets.csv` with source `owner`.

## Show

Send the images themselves (`SendUserFile` in Claude Code, or user-facing artifacts / HTML page in Antigravity), side by side, each labelled with what differs, with your recommendation. Then ask. Never pick the look for the owner.
