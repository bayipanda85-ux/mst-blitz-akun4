"""Exact minimum-spanning-tree weight, tuned for CPU time.

Input (the only file in the input directory): "n m" then m lines "u v w",
0-based vertices, 0 <= w < 2**62, loops and repeated edges allowed.
Output: the exact MST total (it can pass 2**63), or -1 if disconnected.

Strategy, from local benchmarks on practice-sized and hidden-shaped graphs
(dense few-vertex, many repeated small weights, long chain, star, sparse):
  * Parse with the standard library's C JSON scanner: the input format is
    guaranteed plain decimals separated by single spaces and LFs, so turning
    separators into commas makes it a JSON integer array. That was 30-50%
    faster than map(int, data.split()) and avoids importing all of json.
  * Keep endpoints and weights in separate lists and sort edge *indices* by
    weight (sorted(range(m), key=ws.__getitem__)): no tuple or packed-int
    construction, and the comparisons stay in C. This beat tuple-sort and
    packed-int Kruskal on every shape tried.
  * If a cheap sample suggests every weight is tiny, verify with max() and
    bucket the indices instead of comparison-sorting (repeated-weight case).
  * Kruskal with union by size and path halving; for few vertices (the dense
    case, where almost every edge is scanned before the tree closes) use
    component labels with small-to-large relabelling so each scanned edge is
    just two list lookups.
"""

from gc import disable as _gc_disable
from os import environ, listdir

from _json import make_scanner, scanstring

# No reference cycles need collecting before this short-lived process exits;
# skipping the collector avoids pauses while the big lists are built.
_gc_disable()


class _ScannerContext:
    # The attributes json.JSONDecoder gives the C scanner; only integer
    # arrays are ever scanned here, so the rest are inert placeholders.
    object_hook = None
    object_pairs_hook = None
    parse_int = int
    parse_float = float
    parse_constant = float
    strict = True
    memo = {}
    scanstring = staticmethod(scanstring)


_SCAN = make_scanner(_ScannerContext())
_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    body = data.translate(_SEPARATORS)
    if body[-1:] == b",":
        body = body[:-1]
    vals = _SCAN((b"[" + body + b"]").decode(), 0)[0]
    n = vals[0]
    if n == 1:
        return 0
    ws = vals[4::3]
    us = vals[2::3]
    vs = vals[3::3]
    del vals
    m = len(ws)
    if m < n - 1:
        return -1

    # Bucket order when all weights are tiny; the sample keeps the max()
    # scan off the common path.
    if m > 4096 and max(ws[::997]) <= 64 and max(ws) <= 64:
        buckets = [[] for _ in range(65)]
        for i, w in enumerate(ws):
            buckets[w].append(i)
        order = []
        for bucket in buckets:
            order += bucket
    else:
        order = sorted(range(m), key=ws.__getitem__)

    total = 0
    need = n - 1

    if n <= 2000:
        # Dense shape: labels + small-to-large member relabelling.
        comp = list(range(n))
        members = [[i] for i in range(n)]
        for i in order:
            cu = comp[us[i]]
            cv = comp[vs[i]]
            if cu != cv:
                if len(members[cu]) < len(members[cv]):
                    cu, cv = cv, cu
                for x in members[cv]:
                    comp[x] = cu
                members[cu] += members[cv]
                members[cv] = []
                total += ws[i]
                need -= 1
                if not need:
                    break
        return total if not need else -1

    parent = list(range(n))
    size = [1] * n
    for i in order:
        u = us[i]
        v = vs[i]
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
        else:
            ru = u
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
        else:
            rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            need -= 1
            if not need:
                break
    return total if not need else -1


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as fh:
        data = fh.read()
    answer = solve(data)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
