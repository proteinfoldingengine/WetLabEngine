from fractions import Fraction as F
from itertools import combinations, product
import json, sys, copy

def compositions(n):
    for k in range(1,n+1):
        for xs in combinations(range(1,n),k-1):
            ends=(0,)+xs+(n,)
            yield tuple(b-a for a,b in zip(ends,ends[1:]))

def vertex_cost(d,m,a):
    n=len(d); w=tuple(F(x,m) for x in a); v=[]
    # Reconstruct all possible hyperplane-box vertices, including every
    # endpoint-only solution and fractional coordinate with nonzero weight.
    for free in range(-1,n):
        if free>=0 and not w[free]: continue
        fixed=[i for i in range(n) if i!=free]
        for bits in product((F(0),F(1)),repeat=len(fixed)):
            sol=[F(0)]*n
            for i,b in zip(fixed,bits): sol[i]=b
            rem=F(1,2)-sum(x*y for x,y in zip(sol,w))
            if free==-1:
                if rem: continue
            else:
                sol[free]=rem/w[free]
                if not 0<=sol[free]<=1: continue
            assert sum(x*y for x,y in zip(sol,w))==F(1,2)
            v.append(sum(di for di,x in zip(d,sol) if 0<x<1))
    assert v
    return min(v)

def reconstruct():
    out=[]
    for n in range(1,5):
        for d in sorted(compositions(n)):
            for m in (4,5):
                for a in product(range(m+1),repeat=len(d)):
                    if sum(a)==m:
                        out.append([list(d),m,list(a),vertex_cost(d,m,a)])
    return {"scope":"ACSC-20261228-n1-4-m4-5","rows":out}

def validate(doc):
    assert doc==reconstruct()

def reject(doc):
    try: validate(doc)
    except AssertionError: return
    raise AssertionError("damaged universe accepted")

def main():
    doc=json.load(open(sys.argv[1]));validate(doc)
    for transform in (lambda x:x["rows"].pop(),lambda x:x["rows"].append(x["rows"][0]),lambda x:x["rows"].__setitem__(1,x["rows"][0]),lambda x:x["rows"][0].__setitem__(3,99), lambda x:x.__setitem__("scope","WRONG")):
        bad=copy.deepcopy(doc); transform(bad);reject(bad)
    print("PASS independent vertex universe",len(doc["rows"]),"rows; five corrupt universes rejected")
if __name__=="__main__": main()
