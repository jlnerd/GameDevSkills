---
name: game-balance
description: Balance numbers, economies, difficulty curves and competing options using models, simulation and playtest data. Use when something is too strong, too weak, too grindy, or the difficulty curve is wrong.
argument-hint: "[system or complaint]"
---

# Game balance

Read [the game repo rules](../../references/game-repo.md) and the system's design file.

1. **Say the target** in observable terms: clear time, win rate between options, sessions to an unlock.
2. **Put numbers in data** files the game and the tools both read.
3. **Model** it: a sheet or script for sources, sinks, growth and time-to-goal. Plot curves and look at them.
4. **Simulate** where rules allow: seeded bots, many runs, with spread and not only averages. A bot's result shows what a bot does; say how it differs from a person.
5. **Change one thing**, rerun with the same seeds, compare.
6. **Confirm with people** through `playtest`.

Report a study with `experiment-report` when the decision rests on it.
