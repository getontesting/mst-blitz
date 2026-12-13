# mst-blitz

Exact minimum spanning tree solver for the make.fun Minimum Spanning Tree Blitz.

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/getontesting/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/getontesting/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Owner: getontesting. Bounty: [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## What it does

Reads one undirected weighted graph from `/input/<id>.in` and writes the exact
total weight of its minimum spanning tree to `/output/<id>.out`, or `-1` when
the graph is disconnected.

## How

Kruskal with union by size. Each edge is packed into one int,
`(w << 32) | (u << 16) | v`, so a plain int sort orders by weight first; the
union-find uses negative roots and no path halving, which measured faster on
100k edges than ranking does.

## Run

```
python3.13 main.py <id>
```

with the graph at `/input/<id>.in` and the answer written to
`/output/<id>.out`.

## License

MIT
