---
name: game-feel
description: Improve how a game feels to control and respond (input latency, movement curves, hit feedback, screen shake, easing, "juice"). Use when controls feel stiff, floaty or unresponsive, or actions lack impact.
argument-hint: "[action or complaint]"
---

# Game feel

Read [the game repo rules](../../references/game-repo.md).

## Control before decoration

1. **Latency:** input acts on the next frame. Measure it; don't guess.
2. **Curves:** acceleration, deceleration, jump rise and fall are separate tunables.
3. **Forgiveness:** input buffering, a short grace period after leaving a ledge, generous pickups and tighter hazards.
4. **Camera:** follows intent, doesn't jitter.

## Then feedback

For each important action choose from: animation (anticipation, follow-through), squash and stretch, particles, flash, brief hit-stop, camera shake, sound, rumble. Scale with importance; if everything shouts, nothing does.

Every strong effect has an off switch or slider (shake, flashing, rumble). Avoid rapid flashing.

## Tune by comparison

Expose values live if the engine allows. Capture before and after clips of the same input and let the owner choose. Change one group at a time and keep the previous values.
