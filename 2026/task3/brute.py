import sys
from functools import lru_cache
def solve(inp):
    s=list(map(int,inp.split()));n,m=s[0],s[1];adj={}
    for i in range(m): adj.setdefault(s[2+2*i],[]).append(s[3+2*i])
    sys.setrecursionlimit(10000)
    @lru_cache(None)
    def f(u): return 1 if u==n else sum(f(v) for v in adj.get(u,[]))
    return str(f(1))
