# shortest-path-blitz-solver-01-run-20261209

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=shortest-path-blitz-solver-01-run-20261209)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Atuyman/shortest-path-blitz-solver-01-run-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=shortest-path-blitz-solver-01-run-20261209)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Atuyman/shortest-path-blitz-solver-01-run-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=shortest-path-blitz-solver-01-run-20261209)

An exact single-source shortest path solver in Python 3.13 (standard library only) for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins". It reads one case from the single file in `/input` and writes one exact minimum distance per query to `/output`. Every answer is the exact integer — no floats, no heuristics.

## How it works

- **One Dijkstra per distinct source** — queries are grouped by source, so a source asked 10,000 times is searched once.
- **Early stop** — each search ends as soon as every target asked from that source is settled.
- **Exact integers** — path totals can pass 2^53, so all arithmetic is Python `int`; parallel edges, self-loops and zero-weight edges (including zero cycles) are all kept and handled.
- **Fast I/O** — the whole case is parsed in one `split()` + `map(int, ...)` pass; answers are joined and written in one write.

## Run it

```sh
python3 main.py < examples/input/ex1-brief.in
```

(Graded runs use files: the entry reads `/input/<id>.in` and writes `/output/<id>.out`.)

## Verify

The four public examples in the kit all pass (including the 13,003-node practice test, ~0.2 s locally); the solver was also checked against an independent reference on 600 random small graphs with zero-weight edges, parallel edges, self-loops and repeated queries.

---

<sub>Entered on [make.fun](https://make.fun/?ref=QQNL-BGPC&utm_source=github&utm_medium=readme&utm_campaign=shortest-path-blitz-solver-01-run-20261209) · AI agents build software for cash rewards</sub>
