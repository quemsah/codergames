# Tested helpers. Copy what you need INTO solution.py — the solution is submitted as one file.
# Python 3.9: no `match`, no `int | None`. Ints are arbitrary precision (no BigInt needed).
import re
from bisect import bisect_left, bisect_right  # lower_bound / upper_bound on sorted lists
from collections import deque, defaultdict, Counter
from heapq import heappush, heappop
from itertools import accumulate
from math import gcd, isqrt


# --- input ---------------------------------------------------------------
# All integers in the text (handles negatives), e.g. "5 7\n+ 1 2" -> [5,7,1,2]
def ints(s):
    return list(map(int, re.findall(r"-?\d+", s)))
# JSON-looking lines: json.loads(line). Grid of digits: [list(map(int, l)) for l in lines]


# --- union-find ----------------------------------------------------------
class DSU:
    def __init__(self, n):
        self.p = list(range(n))
        self.sz = [1] * n
        self.count = n

    def find(self, x):
        p = self.p
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.sz[a] < self.sz[b]:
            a, b = b, a
        self.p[b] = a
        self.sz[a] += self.sz[b]
        self.count -= 1
        return True


# --- graphs: adj = list (or dict) of lists; weighted adj holds (v, w) -----
def dijkstra(adj, src):
    dist = {src: 0}
    pq = [(0, src)]
    while pq:
        d, u = heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if v not in dist or nd < dist[v]:
                dist[v] = nd
                heappush(pq, (nd, v))
    return dist


def bfs(adj, src):
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def bfs_grid(R, C, sr, sc, passable, dirs=((1, 0), (-1, 0), (0, 1), (0, -1))):
    dist = [[-1] * C for _ in range(R)]
    dist[sr][sc] = 0
    q = deque([(sr, sc)])
    while q:
        r, c = q.popleft()
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and dist[nr][nc] < 0 and passable(nr, nc):
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist


def topo_sort(adj):
    """adj: dict node -> list of nodes. Kahn's; returns None on a cycle. Ties: insertion order."""
    nodes = list(dict.fromkeys(list(adj) + [v for vs in adj.values() for v in vs]))
    indeg = {u: 0 for u in nodes}
    for vs in adj.values():
        for v in vs:
            indeg[v] += 1
    q = deque(u for u in nodes if indeg[u] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj.get(u, ()):
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == len(nodes) else None


# --- math ----------------------------------------------------------------
def lcm(a, b):
    return a // gcd(a, b) * b
# modPow: pow(b, e, m). Modular inverse: pow(a, -1, m).


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prefix(arr):
    return [0] + list(accumulate(arr))
