# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cokhiardika-rgb/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cokhiardika-rgb/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the [make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201) — $250 in USDC.

Negamax alpha-beta with principal variation search, iterative deepening
to depth 8 under a fixed 10,000-node budget per depth, transposition
table, one killer per ply and a history table. Quiescence extends
forced captures. Transposition-table mate scores are stored
ply-adjusted (as the house stores them), so a mate found at one
depth reads back at the correct distance when the same position is
reached at another depth. Evaluation is the house one: man 100, king 130,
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
- trial-0, shipped file before the mate-score fix: 7 won, 12 drawn,
  5 lost, Elo 941, wall 127.5s.
- trial-0 and trial-1, revised file (ply-adjusted mate scores):
  trial-0 9 won, 8 drawn, 7 lost, Elo 941; trial-1 7 won, 11 drawn,
  6 lost, Elo 984, wall 92.0s; mean Elo 962.5. Both trials replayed
  byte for byte, no timeouts. Unit-checked: a mate-in-1 position
  scores 99998 at ply 1 and 99996 at ply 3 whether computed cold or
  read back from the transposition table (the unrevised file read
  back 99998 at ply 3); start-position depth 1-8 scores are
  unchanged from the unrevised file.

`main.py` is 4,060 bytes (limit 4,096), Python 3.13 stdlib only.
