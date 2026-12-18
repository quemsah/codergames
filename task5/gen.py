def gen(R, i):
    r = [0] * 6
    y = [0] * 6
    for side in (r, y):
        for _ in range(R.randint(1, 8)):
            side[R.randrange(6)] += 1
    if i % 10 == 0:
        R.choice((r, y))[R.randrange(6)] += R.randint(12, 21)
    spare = 48 - sum(r) - sum(y)
    rb = R.randint(0, spare)
    commands = "".join(str(R.randrange(6)) for _ in range(R.randint(0, 5)))
    return "{}/{} {}/{} {}\n".format(
        ".".join(map(str, r)), rb, ".".join(map(str, y)), spare - rb, commands
    )
