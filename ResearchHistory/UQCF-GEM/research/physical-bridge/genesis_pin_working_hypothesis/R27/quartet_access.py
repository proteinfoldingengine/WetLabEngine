"""All four labelled, unflagged relay inputs for the full reference Gram."""
if not __debug__:
    raise RuntimeError("Use assertions")
import contextlib,io
from functools import lru_cache
from itertools import combinations,product
with contextlib.redirect_stdout(io.StringIO()):
    from finite import (B,point as P,add,sub,mul,neg,square,root,inv,times,cm,
                        plus,scale,conj)
one = P(1),P(0)
def ratio(i,j):
    return mul(P(i),inv(P(j)))
def minus(a):
    return neg(a[0]),neg(a[1])
def norm(z):
    return add(square(z[0]),square(z[1]))
def split(p,q,z,sg):
    # p M + q N = z, |M|=|N|=1
    n=norm(z)
    a=mul(add(n,sub(square(p),square(q))),inv(times(2,n)))
    rad=sub(mul(square(p),inv(n)),square(a))
    assert rad[0]>0
    b=times(sg,root(rad))
    return scale(inv(p),cm(z,(a,b))),scale(inv(q),cm(z,(sub(P(1),a),neg(b))))
W=[(P(64),P(3),P(5)),(ratio(176,3),P(5),ratio(25,3)),
   (ratio(8585,131),ratio(2541,1048),ratio(4235,1048))]
def rows(i,sg):
    u,v,w=W[i]
    if i<2:
        m,n=split(u,sub(P(67),u),(P(64),P(3)),sg)
        a=(one,one,m,m)
        b=(one,one,n,n)
        c=(one,minus(one),one,minus(one))
        return (a,b,c) if i==0 else (a,c,b)
    m,n=split(v,w,(sub(P(62),u),P(0)),sg)
    h=plus(scale(inv(u),(P(131),P(3))),minus(one))
    return [(one,one,h,h),(one,m,minus(m),minus(one)),(one,n,minus(n),minus(one))]
# Evaluate scaled diagonal of P rho P + Q rho Q in coefficient space
# as constant plus a real combination of the three phase products.
pairs=list(combinations(range(3),2))
def form(i,sg):
    R=rows(i,sg)
    weights=W[i]
    b=[ratio(v,72) for v in (64,3,5)]
    diagonal=P(0)
    for v,w in zip(b,weights):
        diagonal=add(diagonal,mul(v,w))
    result=[]
    for j in [1,2]:
        offset=add(weights[j],times(2,mul(b[j],sub(diagonal,weights[j]))))
        for h in range(4):
            co=[]
            for l,r in pairs:
                y=times(2,sub(times(2,b[j]),P(int(j in (l,r)))))
                y=mul(y,root(mul(mul(b[l],b[r]),mul(weights[l],weights[r]))))
                co.append(scale(y,cm(R[l][h],conj(R[r][h]))))
            result.append((offset,co))
    return result
forms={(i,s):form(i,s) for i in range(3) for s in [1,-1]}
@lru_cache(None)
def angle(x,d):
    n=1<<d
    c,j=divmod(x,n)
    t=(2*j*B//n-B,2*(j+1)*B//n-B)
    return scale(times((-1)**c,inv(add(P(1),square(t)))),(sub(P(1),square(t)),times(2,t)))
@lru_cache(60000)
def values(case,x,y,d):
    a,b=angle(x,d),angle(y,d)
    z=[conj(a),conj(b),cm(a,conj(b))]
    out=[]
    for c,co in forms[case]:
        for m,n in zip(co,z):
            c=add(c,cm(m,n)[0])
        out.append(c)
    return out
def prove(i,j,skip):
    count=depth=0
    def visit(x,y,z,w,d):
        nonlocal count,depth
        count+=1
        depth=max(depth,d)
        assert d<19,(i,j,x,y,z,w,d)
        for l,((a,b),(e,f)) in enumerate(zip(values(i,x,y,d),values(j,z,w,d))):
            if l%4==skip:continue
            if b<e or f<a:return
        for h in product(range(2),repeat=4):
            visit(2*x+h[0],2*y+h[1],2*z+h[2],2*w+h[3],d+1)
    for h in product(range(2),repeat=4):
        visit(*h,0)
    print(skip,i,j,count,depth,flush=True)
    values.cache_clear()
if __name__=="__main__":
    for i,j in combinations(range(3),2):
        for s,t in product((1,-1),repeat=2):
            for skip in range(4): prove((i,s),(j,t),skip)
