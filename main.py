#!/usr/bin/env python3
"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Dijkstra (heapq) once per distinct query source, stopping as soon as all
of that source's targets are settled; answers cached per (source, target)
pair. Exact Python ints throughout (answers can exceed 2**53).
"""
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: <= 24999 * 10**12 < 2.5e16


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))

    # Group queries by source, then by target (repeated pairs share one answer).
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

    answers = [-1] * q
    dist = [INF] * n
    touched = []

    for s, targets in by_src.items():
        # Dijkstra from s; stop once every distinct target is settled.
        remaining = len(targets)
        settled = {}
        heap = [(0, s)]
        dist[s] = 0
        touched.append(s)
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                settled[u] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, idxs in targets.items():
            a = settled.get(t, -1)
            for qi in idxs:
                answers[qi] = a
        # Reset only the nodes this run touched (no O(N) clear per source).
        for u in touched:
            dist[u] = INF
        touched.clear()

    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
