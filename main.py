#!/usr/bin/env python3
"""Exact single-source shortest path solver for the make.fun Shortest Path Blitz bounty.

Reads one case from the single file in /input (<id>.in) and writes one answer
per query to /output/<id>.out. Python 3.13, standard library only.

Method (exact, always):
  * parse all integers at once from the case file
  * build a directed adjacency list (parallel edges and self-loops kept,
    zero-weight edges kept)
  * group the queries by source; run Dijkstra (binary heap, exact Python
    integers) once per distinct source, stopping as soon as every target
    asked from that source is settled
  * a query whose target is never settled is unreachable: -1; s == t is 0
"""
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def dijkstra(adj, n, src, targets):
    """Distances from src to each node in targets (set). Unreached targets
    are absent from the returned dict."""
    dist = [INF] * n
    dist[src] = 0
    heap = [(0, src)]
    remaining = set(targets)
    found = {}
    if src in remaining:
        found[src] = 0
        remaining.discard(src)
    push = heappush
    pop = heappop
    while heap and remaining:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in remaining:
            found[u] = d
            remaining.discard(u)
            if not remaining:
                break
        du = d
        for v, w in adj[u]:
            nd = du + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def solve(nums):
    """nums: all integers of one case. Returns the answer lines."""
    pos = 0
    n = nums[pos]
    m = nums[pos + 1]
    q = nums[pos + 2]
    pos += 3
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))
    # Group queries by source; keep each (source, target) once.
    by_source = {}
    queries = []
    for _ in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        queries.append((s, t))
        by_source.setdefault(s, set()).add(t)
    answers = [None] * q
    # Answer per source, then fill in input order.
    per_source = {}
    for s, targets in by_source.items():
        per_source[s] = dijkstra(adj, n, s, targets)
    for i, (s, t) in enumerate(queries):
        d = per_source[s].get(t)
        answers[i] = str(d) if d is not None else "-1"
    return answers


def find_dirs():
    """Locate the case input/output directories.

    The graded run mounts them at /input and /output; the local process
    driver instead names them in MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.
    Prefer the env vars when they point at real directories, else /input
    and /output, else (local testing) stdin/stdout.
    """
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        if in_dir != "/input":
            in_dir, out_dir = "/input", "/output"
            try:
                names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
            except OSError:
                names = None
        else:
            names = None
    if names:
        return in_dir, out_dir, names[0]
    return None, None, None


def main():
    in_dir, out_dir, name = find_dirs()
    if name is not None:
        in_path = os.path.join(in_dir, name)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        with open(in_path, "rb") as fh:
            data = fh.read()
    else:
        # Local fallback: stdin -> stdout (the graded run always uses files).
        data = sys.stdin.buffer.read()
        out_path = None
    nums = list(map(int, data.split()))
    answers = solve(nums)
    out = ("\n".join(answers) + "\n").encode()
    if out_path is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as fh:
            fh.write(out)
    else:
        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
