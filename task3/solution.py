import sys
from collections import deque


def solve(inp):
    nums = list(map(int, inp.split()))
    n, m = nums[0], nums[1]
    adj = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)
    for i in range(m):
        a, b = nums[2 + 2 * i], nums[3 + 2 * i]
        adj[a].append(b)
        indeg[b] += 1
    ways = [0] * (n + 1)
    ways[1] = 1
    q = deque(v for v in range(1, n + 1) if indeg[v] == 0)
    while q:
        u = q.popleft()
        for v in adj[u]:
            ways[v] += ways[u]
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return str(ways[n])


if __name__ == "__main__":
    sys.stdout.write(solve(sys.stdin.read()) + "\n")
