# Minimum Spanning Tree Blitz solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bayipanda85-ux/mst-blitz-akun4/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bayipanda85-ux/mst-blitz-akun4/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST total weight (or -1 when disconnected) for graphs up to 50,000
vertices and 100,000 edges with weights below 2^62, in pure Python 3.13
standard library. Reads the single file in the input directory
(`MAKEFUN_INPUT_DIR`, default `/input`) and writes the answer to the output
directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).

Approach: C JSON-scanner parsing of the guaranteed plain-decimal input,
index-sort Kruskal over separate endpoint/weight lists, bucket ordering when
all weights are tiny, and component-label merging for dense few-vertex
graphs. See the docstring in `main.py` for the benchmark rationale.
