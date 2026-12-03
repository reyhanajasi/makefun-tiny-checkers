# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/reyhanajasi/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reyhanajasi/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single Python file of under
4 KB, written for make.fun's "The strongest checkers engine in 4 KB of
Python" bounty. `main.py` is the whole engine: a negamax alpha-beta search
with iterative deepening under a fixed node budget (never a clock, so a
replay plays the same moves), a transposition table, capture quiescence —
a leaf is never a position with a capture to make — and a material plus
piece-square evaluation (man 100, king 285, advancement and centre terms).
It plays a whole trial against the env at `MAKEFUN_ENV_URL`: it asks for
the game in play, answers each served position with its move, and exits
when the trial is done.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---
<sub>Entered on [make.fun](https://make.fun/?ref=h3rbjk1c&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
