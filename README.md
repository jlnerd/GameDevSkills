# GameDevSkills

A [Claude Code](https://code.claude.com) plugin for making games with Claude, in any engine. A milestone pipeline with your sign-off at each step, and thirteen craft skills. It builds on [`aifactory-base`](https://github.com/jlnerd/AiFactory-BaseSkills).

> **Status:** early. The skills are written and validated, and have not yet been used on a real game.

## Install

```
/plugin install game-dev --marketplace jlnerd/GameDevSkills
```

## Skills

- Pipeline: `game-wayfinder`, `game-plan-through-questioning`, `game-setup`, `game-big-plan`.
- Craft: `game-concept`, `game-design`, `level-design`, `game-art`, `game-audio`, `game-feel`, `playtest`, `game-narrative`, `game-ui`, `game-balance`, `game-vfx`, `game-multiplayer`, `game-release`.

## Docs

The VitePress site in [`docs/`](docs/) covers how it works, the [architecture](docs/guide/architecture.md) and every skill. Run it with `npm ci && npm run docs:dev`.

## Development

```bash
claude plugin validate --strict .
claude plugin validate --strict plugins/game-dev
python3 tests/test_pack.py
npm run docs:build
```

## License

[Apache License 2.0](LICENSE)

## About the author

Learn more about John Leonard on his [Portfolio page](https://jlnerd.github.io/Portfolio/).
