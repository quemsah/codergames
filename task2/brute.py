def solve(inp):
    t = inp.split()
    n = int(t[0])
    a = [int(x) for x in t[1:1 + n]]
    b = [int(x) for x in t[1 + n:1 + 2 * n]]
    best = None
    for L in range(1, n):
        for P in range(1, max(a) + 2):
            arr = a[:L] + [P] + a[L:]
            rev = 0
            for seq, newpos in ((arr, L), (arr[::-1], n - L)):
                for K in range(1, n + 1):
                    bi = 0
                    for i in range(K):
                        if seq[i] <= seq[bi]:
                            bi = i
                    if bi == newpos:
                        rev += P * b[K - 1]
            if best is None or rev > best[0]:
                best = (rev, L, P)
    return "%d %d" % (best[1], best[2])
