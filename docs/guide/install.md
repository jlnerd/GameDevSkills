# Install

`game-dev` needs [`aifactory-base`](https://github.com/jlnerd/AiFactory-BaseSkills), whose skills it extends. Add `aifactory-base` first: without it, `game-dev` installs but fails to load.

The `jlnerd/GameDevSkills` repository is private, so you need a GitHub account that can read it.

## claude.ai and the Claude desktop app

This adds the plugin to your account, so you have it in chat, Cowork and Claude Code, including cloud sessions.

1. Open [Customize > Plugins](https://claude.ai/customize/plugins).
2. Select **Add > Add marketplace > Add from a repository**, enter `jlnerd/AiFactory-BaseSkills`, and add the `aifactory-base` plugin.
3. Do the same with `jlnerd/GameDevSkills`, and add the `game-dev` plugin. When the dialog asks, connect GitHub and give the Claude GitHub App access to the repository.
4. Start a new session.

## Claude Code

Skip this if you added the plugin on claude.ai and Claude Code is signed in to the same account: it syncs on its own. A plugin installed this way stays on that machine.

In a session (2.1.275 or later):

```text
/plugin install aifactory-base --marketplace jlnerd/AiFactory-BaseSkills
/plugin install game-dev --marketplace jlnerd/GameDevSkills
```

From a shell or setup script (2.1.292 or later):

```bash
claude plugin install aifactory-base --marketplace jlnerd/AiFactory-BaseSkills
claude plugin install game-dev --marketplace jlnerd/GameDevSkills
```

On older versions, add the marketplaces and then install, which brings in `aifactory-base`:

```text
/plugin marketplace add jlnerd/AiFactory-BaseSkills
/plugin marketplace add jlnerd/GameDevSkills
/plugin install game-dev@game-dev
```

In a terminal, Claude Code clones with the git credentials already on your machine and never prompts for them, so sign in first, for example with `gh auth login` or an SSH key.

## Check that it worked

Skills are named after the plugin, for example `/game-dev:game-wayfinder`. Type `/` to see them, or run `claude plugin list` in a shell.

## Requirements

`game-audio`'s sound script and the licence check need only Python 3. Each game also needs its own engine.

## Start

- `/game-dev:game-wayfinder <your idea>` runs a whole game.
- Any craft skill works on its own, for example `/game-dev:level-design` in an existing project (run `game-setup` once first).
