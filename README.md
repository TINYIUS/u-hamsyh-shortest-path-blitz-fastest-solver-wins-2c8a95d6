# Shortest Path Blitz — Fastest Exact Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/TINYIUS/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/TINYIUS/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A make.fun entry for `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`: "Shortest Path Blitz: Fastest Solver Wins". A fast exact shortest-path solver for batches of (source, target) queries on a directed weighted graph, written in Python 3.13 with the standard library only.

## Run it

```sh
python3 main.py
```

The program reads the test case from `/input/<id>.in` (the only file in `/input`) and writes one least total weight per query to `/output/<id>.out`. Standard input is closed and standard output is not read.

Input format: first line `N M Q`; then `M` lines `u v w` (a directed edge from `u` to `v` of weight `w`); then `Q` lines `s t` (a query). Answers are exact decimal integers, or `-1` when the target cannot be reached.

## How it solves

- **One Dijkstra per distinct query source** (binary heap via `heapq`), stopping as soon as all of that source's targets are settled — never searching past the last target asked.
- **Answers cached per (source, target) pair**, so repeated query pairs cost nothing extra.
- **Exact Python ints throughout** — path totals can pass 2^53, so no floats anywhere. `INF = 2**62`, safely above the largest possible path.
- **Fast I/O:** the whole input is read as bytes and split once; output is written in a single `join`.
- **Cheap resets:** a single `dist` list is allocated once and only the nodes a run visited are reset, so many-source cases pay no O(N) clear per source.
- Correct on the tricky cases: 0-weight edges and 0-weight cycles, parallel edges (all kept), self-loops, `s == t` (answer 0), and unreachable targets (`-1`).

Local results: all four public examples pass byte-for-byte (ex1-brief, ex2-edges, ex3-single, p1-practice); the practice test (13,003 nodes, 27,207 edges, 10,000 queries from 3 sources) runs in ~0.13–0.18s including Python startup, ~10x under its 1.6s cap. 60 randomized stress cases match an independent brute-force Dijkstra.

## Files

- `main.py` — the entrypoint: the whole solver in one file, no dependencies.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
