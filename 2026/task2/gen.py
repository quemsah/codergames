def gen(R, i):
    n = R.randint(2, 6)
    hi = R.choice([3, 5, 20])
    a = [R.randint(1, hi) for _ in range(n)]
    b = [0] * n
    for _ in range(100):
        b[R.randrange(n)] += 1
    if R.random() < 0.3:
        b = [0] * n
        b[R.randrange(n)] = 100
    return "%d\n%s\n%s\n" % (n, " ".join(map(str, a)), " ".join(map(str, b)))
