"""GC18 extension to the pinned GC17 replay. Keep tiny links in high precision."""
import mpmath as m
from fractions import Fraction as F
m.mp.dps=80
assert __debug__
Z=m.mpf(0)
def unit(t):
    return (m.cos(t),m.sin(t),Z)
def dot(a,b):
    return sum(v*w for v,w in zip(a,b))
def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def close(a,b):
    assert abs(a-b)<m.mpf('1e-65')
def segment(n,j,i,ctrl):
    h=1/(m.mpf(100)*n*n)
    B=[1+k*h for k in range(n)]
    x=(10+m.mpf(j)/n)/1000
    y=(13+m.mpf(j)/n)/1000*(1 if j else -1)
    f=lambda b:m.acos((m.cos(b)-x*y)/m.sqrt((1-x*x)*(1-y*y)))
    skip=0 if ctrl and j==1 else j
    idx=[k for k in range(n) if k!=skip]
    t=[f(B[k]) for k in idx]
    steps=[(b-a)/2 for a,b in zip(t,t[1:])]
    order=list(range(n-2))
    if j==1 and not ctrl: order=order[1:]+[0]
    s=[steps[k] for k in order]+[(t[0]+t[-1])/2]
    angles=[Z]
    for k in order:angles.append(angles[-1]+steps[k]*(1 if k<idx.index(i) else -1))
    angles.append(angles[-1]+s[-1])
    close(angles[-1],f(B[i]))
    alpha=[m.mpf('.04')*(1+m.mpf(j*n+k)/(n*n)) for k in range(n-3)]+[1+m.mpf('.04')*j/n]
    H=[x]+[m.sin(m.asin(x)+a) for a in alpha]+[y]
    a=(y-x*m.cos(B[i]))/m.sin(B[i])
    pole=(x,a,m.sqrt(1-x*x-a*a))
    U=tuple((v-x*w)/m.sqrt(1-x*x) for v,w in zip(unit(Z),pole))
    W=cross(pole,U)
    pts=[tuple(d*z+m.sqrt(1-d*d)*(m.cos(b)*u+m.sin(b)*w)
               for z,u,w in zip(pole,U,W)) for d,b in zip(H,angles)]
    return pts+[pole],H,s
def audit(n):
    h=F(1,100*n*n)
    gamma=F(5,10**6)*h*h
    e=gamma/(8*n)
    assert e**2/100 < F(1,10**13)*h**3/n
    assert 4*(n-1)*e+2*gamma/50 < gamma
    eta=m.mpf(e.numerator)/e.denominator
    assert 0 < (1-m.cos(eta))/2 < 1
    cache={}
    def check(cut,kind,ctrl=False):
        vecs=[]
        for j in range(n):
            right=not ctrl and j>cut
            i=1 if ctrl else (cut if right else cut+1)
            key=(j,i,ctrl)
            if key not in cache:cache[key]=segment(n,j,i,ctrl)
            pts,H,s=cache[key]
            t=j*eta+(m.mpf(1)/(100*n*n) if right and kind==0 else Z)
            C,S=m.cos(t),m.sin(t)
            new=[(a*C-b*S,a*S+b*C,-c if right else c) for a,b,c in pts]
            for k,d in enumerate(H):
                close(dot(new[k],new[-1]),d)
                if k<n-1:
                    u=H[k+1]
                    close(dot(new[k],new[k+1]),d*u+m.sqrt((1-u*u)*(1-d*d))*m.cos(s[k]))
            if j:
                for end in [0,n-1]:
                    actual=dot(vecs[-1][end],new[end])
                    if not ctrl and j==cut+1 and end==kind:
                        assert abs(actual-m.cos(eta))>eta*eta
                    else:close(actual,m.cos(eta))
            vecs.append(new)
        allpts=[p for group in vecs for p in group]
        assert len(allpts)==n*(n+1)
        for k,p in enumerate(allpts):
            close(dot(p,p),1)
            assert p[0]>0
            for q in allpts[:k]:assert 1-dot(p,q)>eta**2/4
    for k in range(n-1):
        for end in (0,n-1):check(k,end)
    check(None,None,True)
    print(n,n*(n+1),2*(n-1),"control OK")
print("n labels single_link_cuts result")
for n in range(3,11):audit(n)
