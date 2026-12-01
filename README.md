# Tiny checkers engine

Negamax alpha-beta with principal variation search, iterative deepening
to depth 8 under a fixed 10,000-node budget per depth, transposition
table, one killer per ply and a history table. Quiescence extends
forced captures. Evaluation is the house one: man 100, king 130,
piece-square tables, and a trade term that favours trading up.
Deterministic: moves depend only on the position, the game moves and
the trial seed. No clock, no randomness, no other files, no network
except the env at `MAKEFUN_ENV_URL`.

## Lifecycle

1. `POST /game {}` serves the game in play.
2. While its `status` is `your_move`, send one of its `legal_moves`
   with `POST /move {"game": n, "move": "c3d4"}`.
3. When `/game` answers `{"status": "done"}`, the trial is over.

## Measured locally (practice trials, official scorer)

- trial-2, non-PVS prototype, 8,000 nodes: Elo 956-1014 (see below).
- trial-2, this file (PVS, 10,000 nodes): 7 won, 10 drawn, 7 lost,
  Elo 1127, wall 128s of a 360s trial clock.
- trial-3, this file: 7 won, 7 drawn, 10 lost, Elo 980, wall 107s.
- trial-0, prototype 8,000 nodes: Elo 956; 15,000 nodes timed out
  (Elo 927, 3 losses on time) and was rejected.

`main.py` is 4,080 bytes (limit 4,096), Python 3.13 stdlib only.
