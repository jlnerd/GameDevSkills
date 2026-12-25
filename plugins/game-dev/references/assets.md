# Assets and licences

## Where assets come from, in order

1. **Made by Claude** as code or data: SVG, sprites drawn by script, shaders, procedural meshes, synthesized sound (`game-audio/scripts/sfx.py`), note data for music. No extra paid service or API key.
2. **Free packs** whose licence you opened and read on the asset's own page.
3. **The owner's files.**

Paid image, music or voice generators are used only if the owner asks.

## Licences

| Licence | Use it? |
| --- | --- |
| CC0 / public domain | Yes. Credit is optional, still nice. |
| CC BY | Yes, with the credit the author asks for, listed in the game's credits. |
| CC BY-SA, GPL art | Ask the owner first: it can oblige sharing your own assets. |
| Any NC (non-commercial), ND, "free for personal use", unclear or missing | No. |

Licences differ per asset on sites that host many authors, so check each item. [Kenney's assets are CC0](https://kenney.nl/support); don't use Kenney's logo.

## The ledger

`game/assets.csv`, header `path,source,license,author,url,notes`. `source` is `claude`, `pack` or `owner`. `path` is relative to the repo root; a path ending in `/` covers a folder. `pack` rows need a `url` and `author`.

Check it with:

```bash
python3 <game-setup skill>/scripts/check_assets.py --root . <asset folders>
```

Rows for generated assets also name the script or prompt in `notes`, so they can be remade.
