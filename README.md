# Tiny checkers engine

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/YUYU20061107/tiny-checkers-engine./rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/YUYU20061107/tiny-checkers-engine./reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A single-file English draughts engine for the make.fun tiny-checkers-01 run.
`main.py` is the whole program: under 4 KB, Python standard library only.
It searches with negamax and alpha-beta under a fixed node budget, and uses
no wall clock and no randomness, so every move is deterministic.

## Run

Set `MAKEFUN_ENV_URL` to the env service from the competition kit (for
example the kit's `program/env/server.mjs` on loopback), then run:

    python main.py

The engine requests `/game`, answers each `your_move` with `/move`, then prints
each game's outcome and a final won/drawn/lost tally to stderr.

## License

MIT — see [LICENSE](LICENSE).

---

Referral link: https://make.fun/r/8gq98fh4
