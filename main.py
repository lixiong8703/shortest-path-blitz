"""Shortest Path Blitz — fastest exact single-source shortest path solver.

Reads one case from /input/<id>.in, writes Q answers to /output/<id>.out.
Python 3.13, standard library only. Exact integers throughout (answers can
exceed 2**53, so no floats anywhere).

Method: group queries by source; run Dijkstra (heapq) once per distinct
source and stop as soon as every target of that source is settled. The
distance array is allocated once and reused across sources with a generation
stamp, so a many-source case never pays an O(N) re-initialisation per source.
Parallel edges, self-loops and zero-weight edges/cycles are all handled by
plain Dijkstra (non-negative weights); nothing is filtered at build time.
Input is parsed in one C-level pass (bytes.split + map(int, ...)) into a flat
int list, then walked by index — measurably faster than a next() iterator on
the practice case.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[nums[i]].append((nums[i + 1], nums[i + 2]))
        i += 3

    # Group queries by source: src -> {target: [query indices]}
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    gen = 0

    for s, tgt_map in by_src.items():
        gen += 1
        dist[s] = 0
        seen[s] = gen
        heap = [(0, s)]
        remaining = len(tgt_map)
        push = heappush
        pop = heappop
        while heap and remaining:
            du, u = pop(heap)
            if dist[u] != du:
                continue
            lst = tgt_map.get(u)
            if lst is not None:
                for qi in lst:
                    ans[qi] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != gen or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = gen
                    push(heap, (nd, v))

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
