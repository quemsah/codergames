import sys


def solve(inp):
    nums = list(map(int, inp.split()))
    n = nums[0]
    a = nums[1:1 + n]
    B = nums[1 + n:1 + 2 * n]
    cands = sorted(set([v for v in a] + [v - 1 for v in a if v > 1]))
    best = None
    for L in range(1, n):
        row = a[:L] + [None] + a[L:]
        for P in cands:
            tot = 0
            for d in (row, row[::-1]):
                p = d.index(None)
                before = min(d[:p])
                if P > before:
                    continue
                after = None
                for K in range(p + 1, n + 1):
                    # stalls seen after the new one are closer to the stop point: must be strictly more expensive
                    if K - 1 > p:
                        v = d[K - 1]
                        after = v if after is None else min(after, v)
                    if after is not None and P >= after:
                        break
                    tot += B[K - 1]
            r = P * tot
            if best is None or r > best[0]:
                best = (r, L, P)
    return "%d %d" % (best[1], best[2])


if __name__ == "__main__":
    sys.setrecursionlimit(1 << 20)
    sys.stdout.write(solve(sys.stdin.read()) + "\n")
