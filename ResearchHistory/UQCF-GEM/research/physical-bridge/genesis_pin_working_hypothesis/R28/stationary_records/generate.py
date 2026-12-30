"""Generate ordered partitions of four named rows, decoding by lookup."""
from itertools import permutations, product

def extend(p):
    if len(p)==4:
        yield p
    else:
        for a in range(max(p)+2):
            yield from extend(p+(a,))

def rec(a,b):
    table={}
    return all(table.setdefault(y,x)==x for x,y in zip(a,b))

def record(t):
    n=tuple(len(set(x)) for x in t)
    ok=len(set(zip(*t)))==4
    r={(i,j):rec(t[i],t[j]) for i,j in permutations(range(3),2)}
    chain="-"
    for perm in permutations(range(3)):
        if ok and min(n)>1 and all(r[i,j] and not r[j,i]
               for h,i in enumerate(perm) for j in perm[h+1:]):
            assert chain=="-"
            chain="".join("ABC"[i] for i in perm)
    digits=lambda z:"".join(str(int(i)) for i in z)
    return "|".join([*(digits(p) for p in t),str(int(ok)),digits(n),
                     digits(r[i,j] for i,j in ((0,1),(1,0),(0,2),(2,0),(1,2),(2,1))),chain])

print("stationary-records-v1|A|B|C|distinct|sizes|AB,BA,AC,CA,BC,CB|coarse-to-fine")
for triple in product(extend((0,)),repeat=3):
    print(record(triple))
