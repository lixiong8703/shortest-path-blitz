# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/lixiong8703/shortest-path-blitz/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/lixiong8703/shortest-path-blitz/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

The fastest exact single-source shortest path solver for the
[Shortest Path Blitz](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty: one Python 3.13 program, standard library only, that answers every
`(s, t)` query of a case with the exact minimum total weight (or `-1` when
unreachable).

## Run

The harness runs `main.py` once per case. It reads the case from
`/input/<id>.in` and writes one answer per line to `/output/<id>.out`
(standard input is closed; standard output is not read).

Input: first line `N M Q`, then `M` lines `u v w` (directed edge `u → v`,
weight `w`), then `Q` lines `s t` (a query). Nodes are numbered `0` to
`N-1`; weights are non-negative integers up to `10^12`.

## Method

- **One Dijkstra per distinct source.** Queries are grouped by source; each
  source runs Dijkstra (binary heap) exactly once, and the run stops as soon
  as every target of that source is settled — never past the last target.
- **Generation-stamped distance array.** The distance table is allocated
  once and reused across sources with a generation stamp, so a case with
  hundreds of sources never pays an O(N) re-initialisation per source.
- **Exact integers throughout.** Answers can exceed 2^53 (up to ~10^16), so
  no floats are used anywhere.
- **One-pass parsing.** The whole input is split and converted with a single
  C-level `map(int, data.split())`, then walked by index.
- Parallel edges, self-loops and zero-weight edges/cycles are all handled by
  plain Dijkstra; nothing is filtered at build time. `s == t` answers `0`.

Complexity per source: O((V_s + E_s) log V_s) over the source's reachable
subgraph; memory O(N + M + Q).

## Verified

- All 4 public examples pass byte-for-byte against the kit references
  (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`).
- 19 self-built cases harder than the practice set (empty graph, single
  node, parallel edges, zero-weight cycles, greedy traps, disconnected
  graphs, answers past 2^53, 25,000-node / 60,000-edge / 50,000-query
  max-scale, 291 sources, 50,000 repeated query pairs, dense graph,
  0/1/2-weight grid, 20,000-node chain) all pass against an independent
  oracle (Bellman-Ford on small cases, a separately written Dijkstra on
  large ones), with two runs byte-identical.
- On this machine the practice case runs in ~0.12 s (median), faster than
  a reference clone written by us from the kit's description (~0.16 s
  median, interleaved). The clone is not the kit's actual reference program
  (the kit ships no reference code): the p1 gap (~21%) and the t10 gap
  (~9%) both fall inside the ±30% shared-CPU noise on this machine, so only
  the t12 gap (~41%, from (s,t) caching) is a credible speed advantage.

## Files

- `main.py` — the entry (Python 3.13, standard library only)
- `REQ.md` — requirements distilled from the kit (rules, scoring, hard gates)
- `RULES.md` — kit file-hash check (19/19) and hard-requirement trace
- `SHORT-REVIEW.md` — self-review and completeness score
