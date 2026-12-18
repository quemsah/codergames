def gen(R, i):
    n=R.randint(2,6);a=[R.randint(1,6) for _ in range(n)]
    B=[0]*n
    for _ in range(100): B[R.randrange(n)]+=1
    return "%d\n%s\n%s\n"%(n," ".join(map(str,a))," ".join(map(str,B)))
