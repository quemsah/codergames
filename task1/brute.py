def best(a,B,mode):
    N=len(a); res=None
    cands=sorted(set([v for v in a]+[v-1 for v in a if v>1]))
    for L in range(1,N):
        row=a[:L]+[None]+a[L:]
        for P in cands:
            tot=0
            for d in (row, row[::-1]):
                for K in range(1,N+1):
                    seen=d[:K]
                    if None not in seen: continue
                    vals=[P if x is None else x for x in seen]
                    m=min(vals)
                    idx=[i for i,v in enumerate(vals) if v==m]
                    ch=idx[-1] if mode==0 else idx[0]
                    if seen[ch] is None: tot+=B[K-1]
            r=P*tot
            if res is None or r>res[0]: res=(r,L,P)
    return res
def solve(inp):
    s=list(map(int,inp.split()));n=s[0];a=s[1:n+1];B=s[n+1:2*n+1]
    r=best(a,B,0);return "%d %d"%(r[1],r[2])
