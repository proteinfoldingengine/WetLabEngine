"""All-domain interval exclusion. Python with assertions enabled."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from finite import node,cm,conj,plus,base,scale,point,square,add,B,lengths
from itertools import product
from functools import lru_cache
from collections import Counter
@lru_cache(150000)
def link(i,j,x,y,d):
    P=node(i,x,d);Q=node(j,y,d)
    if P is None or Q is None:return None
    z=plus(base,plus(scale(point(3),cm(conj(P[0]),Q[0])),scale(point(5),cm(conj(P[1]),Q[1]))))
    return add(square(z[0]),square(z[1]))
def allowed(i,j,x,y,d):
    z=link(i,j,x,y,d)
    return z is not None and z[0]<=lengths[3-i-j]*B<=z[1]
for i,(lo,hi) in enumerate([(3136,3930),(3582,4854),(3413,4674)]):
    j,k=[h for h in range(3) if h!=i]
    counts=Counter()
    def visit(x,y,z,d):
        counts[d]+=1
        assert d<25
        if not allowed(i,j,x,y,d) or not allowed(i,k,x,z,d):return
        a,b=link(j,k,y,z,d)
        if (lo==3136 or a>=lo*B) and b<=hi*B:return
        for u,v,w in product(range(2),repeat=3):visit(2*x+u,2*y+v,2*z+w,d+1)
    for x,y,z in product(range(4),repeat=3):visit(x,y,z,0)
    print(lengths[i],lo,hi,sum(counts.values()),max(counts),flush=True)
    node.cache_clear()
    link.cache_clear()
