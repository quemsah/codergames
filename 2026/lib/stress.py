# Used by `./cg stress`: solution.py vs brute.py on gen.py inputs, in one process.
import importlib.util, os, random, sys, traceback

d, iters = sys.argv[1], int(sys.argv[2])
sys.setrecursionlimit(1 << 20)


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(d, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


norm = lambda s: "\n".join(l.rstrip() for l in str(s).replace("\r", "").split("\n")).strip()
sol, brute, gen = load("solution").solve, load("brute").solve, load("gen").gen
R = random.Random(12345)


def save(inp, want=None):
    open(os.path.join(d, "tests/fail.in"), "w").write(inp)
    if want is not None:
        open(os.path.join(d, "tests/fail.out"), "w").write(want + "\n")


for i in range(1, iters + 1):
    inp = gen(R, i)
    try:
        want, got = norm(brute(inp)), norm(sol(inp))
    except Exception:
        save(inp)
        print(f"FAIL: threw on iter {i}:\n{traceback.format_exc()}\ninput (saved tests/fail.in):\n{inp[:2000]}")
        sys.exit(1)
    if want != got:
        save(inp, want)
        a, b = want.split("\n"), got.split("\n")
        k = next(k for k in range(max(len(a), len(b))) if (a[k:k + 1] or [None]) != (b[k:k + 1] or [None]))
        print(f"FAIL: iter {i}: line {k + 1}: expected {a[k:k + 1]}, got {b[k:k + 1]}\n--- input (saved tests/fail.in/.out):\n{inp[:2000]}\n--- brute:\n{want[:1000]}\n--- solution:\n{got[:1000]}")
        sys.exit(1)
print(f"PASS stress {iters} iters")
