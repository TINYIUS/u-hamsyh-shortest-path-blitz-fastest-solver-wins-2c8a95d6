#!/usr/bin/env python3
"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
One search per distinct query source, stopping as soon as all of that
source's targets are settled; answers cached per (source, target) pair and
written the moment a target settles. Exact Python ints throughout (answers
can exceed 2**53). The search is Dijkstra over a binary heap, except when
every edge weight is at most 64, where Dial's algorithm over circular
buckets is used instead (same distances, O(1) pops).

Fast paths: with no edges every query is 0 iff s == t else -1 (no Dijkstra
at all); a source whose only distinct target is itself answers 0 directly.
"""
import os
import sys
from collections import defaultdict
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

    answers = [-1] * q

    if m == 0:
        # No edges: a query is 0 iff s == t, else -1. No graph, no Dijkstra.
        i = 3
        for qi in range(q):
            if nums[i] == nums[i + 1]:
                answers[qi] = 0
            i += 2
    else:
        adj = [[] for _ in range(n)]
        i = 3
        max_w = 0
        for _ in range(m):
            u = nums[i]
            v = nums[i + 1]
            w = nums[i + 2]
            i += 3
            if w > max_w:
                max_w = w
            adj[u].append((v, w))

        # Group queries by source, then by target (repeated pairs share one
        # answer). defaultdict keeps the hot path to two C-level lookups
        # plus one append per query.
        by_src = defaultdict(lambda: defaultdict(list))
        for qi in range(q):
            by_src[nums[i]][nums[i + 1]].append(qi)
            i += 2

        dist = [INF] * n
        touched = []
        tappend = touched.append
        hpop = heappop
        hpush = heappush
        # Dial's buckets, used only when every edge weight is small (see below).
        nb = max_w + 1 if max_w <= 64 else 0
        buckets = [[] for _ in range(nb)] if nb else None

        for s, targets in by_src.items():
            if len(targets) == 1 and s in targets:
                # The source's only distinct target is itself: answer 0,
                # no Dijkstra needed (a zero-length path is optimal since
                # all weights are >= 0).
                for qi in targets[s]:
                    answers[qi] = 0
                continue
            remaining = len(targets)
            if nb:
                # Dial's algorithm on circular buckets: with every weight
                # <= 64, each unsettled node lies within [cur, cur + 64] of
                # the last settled distance, so all live entries in one
                # bucket share that bucket's distance and pops are O(1)
                # (a popped node whose dist != cur is a stale entry).
                cur = 0
                pending = 1
                buckets[0].append(s)
                dist[s] = 0
                tappend(s)
                while pending and remaining:
                    while True:
                        b = buckets[cur % nb]
                        if b:
                            break
                        cur += 1
                    while b:
                        u = b.pop()
                        pending -= 1
                        if dist[u] != cur:
                            continue
                        if u in targets:
                            for qi in targets[u]:
                                answers[qi] = cur
                            remaining -= 1
                            if remaining == 0:
                                break
                        for v, w in adj[u]:
                            nd = cur + w
                            if nd < dist[v]:
                                if dist[v] == INF:
                                    tappend(v)
                                dist[v] = nd
                                buckets[nd % nb].append(v)
                                pending += 1
                    if remaining == 0:
                        break
                # Stale entries may remain in the buckets (early stop):
                # clear them before the next source reuses the buckets.
                for bk in buckets:
                    if bk:
                        del bk[:]
            else:
                # Dijkstra from s; stop once every distinct target is settled.
                # Each target's answers are written the moment it settles, so
                # no per-source settled dict is needed.
                heap = [(0, s)]
                dist[s] = 0
                tappend(s)
                while heap:
                    d, u = hpop(heap)
                    if d != dist[u]:
                        continue
                    if u in targets:
                        for qi in targets[u]:
                            answers[qi] = d
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            if dist[v] == INF:
                                tappend(v)
                            dist[v] = nd
                            hpush(heap, (nd, v))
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
