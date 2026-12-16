"""Six-site variant with an actual permutation of tag labels under holder exchange.
Exact with integer sums. Uses the indexing convention of NOSWAP.md.
"""
from collections import Counter,defaultdict
from itertools import product
from pathlib import Path
import runpy
from contextlib import redirect_stdout
from io import StringIO

if not __debug__:
    raise RuntimeError("Run without -O")
with redirect_stdout(StringIO()):
    old=runpy.run_path(str(Path(__file__).with_name("noswap.py")))
sites,sources,outputs,pair,code=[old[k] for k in ("sites","sources","outputs","pair","code")]
def flip(u):
    return tuple(1-x if x<2 else 2 for x in u)
def holder_tag(t):
    subset,b=t
    return subset,1-b if len(subset)==1 else b
def terms(a):
    dup=frozenset(i for i in sites if a[i]==2)
    if len(dup)!=5:
        return [(u,t,1) for u,t in outputs[a]]
    small,(extra,)=pair[dup]
    for_dup=[]
    for i in (1,2):
        for first,word in enumerate(code[i]):
            for tail in (0,1):
                u=list(a)
                u[extra]=tail
                for j,bit in zip(sorted(small),word):
                    u[j]=int(bit)
                sign=1 if i==1 else (-1)**(first+tail)
                for_dup.append((tuple(u),(small,0),sign))
    return for_dup
new={a:terms(a) for a in sources}
assert all(len(r) in (1,2,4,8) for r in new.values())
global_rows=set()
tags=set()
for a,r in new.items():
    assert Counter([(flip(u),holder_tag(t),v) for u,t,v in r])==Counter(new[flip(a)])
    for u,t,v in r:
        assert (u,t) not in global_rows
        assert all(x==2 or x==y for x,y in zip(a,u))
        global_rows.add((u,t))
        tags.add(t)
assert len(tags)==63
print("729 disjoint normalized columns. Holder covariance, legal outputs, 63 tags.")
for j in sites:
    by_row=defaultdict(list)
    for a,terms_a in new.items():
        for u,t,v in terms_a:
            by_row[(u[:j]+u[j+1:],t)].append((a,u[j],v))
    exact=Counter()
    for bucket in by_row.values():
        for (a,i,v),(b,h,w) in product(bucket,repeat=2):
            L=len(new[a])
            assert L==len(new[b])
            exact[a,b,i,h]+=v*w*(8//L)
    expected=Counter()
    for a in sources:
        if a[j]==2:
            expected[a,a,0,0]=expected[a,a,1,1]=4
        else:
            for bit in (0,1):
                b=a[:j]+(bit,)+a[j+1:]
                expected[a,b,a[j],bit]=8
    assert exact==expected
    print("Site",j,"verified all",len(sources)**2,"input matrix units.")
print("PASS")
