from fractions import Fraction as Q
from itertools import product
import json

def comps(n):
    if n==0:
        yield ()
    for a in range(1,n+1):
        for tail in comps(n-a): yield (a,)+tail

def weights(m,k):
    if k==1:
        yield (m,); return
    for a in range(m+1):
        for tail in weights(m-a,k-1): yield (a,)+tail

def cost(d,a,m):
    w=[Q(x,m) for x in a]; k=len(d); target=Q(1,2)
    best=sum(d)+1
    for mask in range(1<<k):
        t=sum((w[i] for i in range(k) if mask>>i&1),Q(0))
        if t==target: return 0
        for j in range(k):
            if not mask>>j&1 and t<target<t+w[j]:
                best=min(best,d[j])
    assert best<=sum(d)
    return best

def universe():
    rows=[]
    for n in range(1,5):
        for d in sorted(comps(n)):
            for m in (4,5):
                for a in weights(m,len(d)):
                    rows.append([list(d),m,list(a),cost(d,a,m)])
    return {"scope":"ACSC-20261228-n1-4-m4-5","rows":rows}

if __name__=="__main__":
    print(json.dumps(universe(),separators=(",",":"),sort_keys=True))
