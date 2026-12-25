---
name: game-multiplayer
description: Design and build local or online multiplayer (authority, synchronization, prediction, lag, matchmaking, cheating). Use for multiplayer, co-op, netcode, lobbies or "it lags".
argument-hint: "[mode or problem]"
---

# Multiplayer

Read [the game repo rules](../../references/game-repo.md). **Challenge the need first:** online play multiplies the work. Offer local or asynchronous play as alternatives, and prototype networking early if it stays.

- Choose the model for the genre and say why: server-authoritative with prediction and reconciliation, rollback, deterministic lockstep, or turn-based. Read current engine and library docs before choosing. [Gambetta's articles](https://www.gabrielgambetta.com/client-server-game-architecture.html) explain the client-server techniques.
- The server or host validates what clients send; never trust a client's result.
- Test with injected latency, jitter, loss, disconnects, late joins and mismatched versions, using two or more real instances.
- Collect as little player data as possible. Chat, accounts and players who may be children bring legal duties: tell the owner to check them.
- Servers cost money and are public: never deploy one without the owner's yes.
