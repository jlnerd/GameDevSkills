# Install

In Claude Code (2.1.275 or later):

```
/plugin install game-dev --marketplace jlnerd/GameDevSkills
```

It brings in [`aifactory-base`](https://github.com/jlnerd/AiFactory-BaseSkills), whose skills it extends. If the dependency doesn't install on its own, add it first:

```
/plugin marketplace add jlnerd/AiFactory-BaseSkills
```

The repository is private, so the machine or session needs GitHub access to it. `game-audio`'s sound script and the licence check need only Python 3. Each game also needs its own engine.

## Start

- `/game-dev:game-wayfinder <your idea>` runs a whole game.
- Any craft skill works on its own, for example `/game-dev:level-design` in an existing project (run `game-setup` once first).
