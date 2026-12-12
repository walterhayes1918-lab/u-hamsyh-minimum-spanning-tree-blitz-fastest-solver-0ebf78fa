# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/walterhayes1918-lab/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/walterhayes1918-lab/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest
Solver Wins". `main.py` reads one graph from standard input — vertex
count and edge count, then one `u v w` line per edge (0-based
endpoints) — and prints the exact total weight of the minimum
spanning tree, or `-1` when the graph is not connected.

Kruskal over edges packed into single integers (weight, then endpoints
in fixed-width fields) so sorting is a fast integer sort, with
union-find by size and path halving, stopping as soon as the tree is
complete. Large inputs take a NumPy path for C-speed parsing, packing
and sorting; small inputs stay pure Python to avoid import cost. A
file-based fallback (`/input/<id>.in` -> `/output/<id>.out`) runs when
standard input is empty. Verified against a Prim reference on
randomized graphs (sparse, dense, equal-weight, negative-weight and
disconnected) and benchmarked on large sparse/dense inputs.
