def gen(R, i):
    n=R.randint(2,8);perm=[1]+R.sample(range(2,n),n-2)+[n] if n>2 else [1,2]
    e=set([(1,n)]) if R.random()<0.3 else set()
    for _ in range(R.randint(1,20)):
        a,b=sorted(R.sample(range(n),2));e.add((perm[a],perm[b]))
    e.add((perm[0],perm[-1])) if not e else None
    e=list(e)
    return "%d %d\n"%(n,len(e))+"".join("%d %d\n"%x for x in e)
