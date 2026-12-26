"""GC21 extends GC20 09f4e71eeb8a71909dc62363f3682078db3c4b77."""
def combine(*pairs):
    return tuple(sum(t*v[i] for t,v in pairs) for i in range(3))
def diamond(U,V,eta,t,loss):
    k=t*m.cos(eta/2)
    D=2*t*t-1
    assert -.5<D<0<k<.5
    L=m.sqrt(2+2*dot(U,V))
    M=combine((1/L,U),(1/L,V))
    Zaxis=(Z,Z,1)
    a=2*k/L
    b=m.sqrt(1-a*a)
    A=combine((a,M),(b,Zaxis))
    B=combine((a,M),(-b,Zaxis))
    if loss in (0,1,2,3):
        # A has both spokes, B only the surviving one, then relabel
        X=(V,U)[loss%2]
        r=(D-k*k)/(1-k*k)
        w=m.sqrt((1-D)*(1+D-2*k*k))/(1-k*k)
        B=combine((k*(1-r),X),(r,A),(w,cross(X,A)))
        if loss<2:A,B=B,A
    for i,v in enumerate([dot(A,U),dot(A,V),dot(B,U),dot(B,V),dot(A,B)]):
        goal=D if i==4 else k
        if i==loss:assert abs(v-goal)>eta**2/100
        else:close(v,goal)
    return [A,B]
import mpmath as m
from fractions import Fraction as F
m.mp.dps=155
assert __debug__
Z=m.mpf(0)
def unit(t):
    return (m.cos(t),m.sin(t),Z)
def dot(a,b):
    return sum(v*w for v,w in zip(a,b))
def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def close(a,b):
    assert abs(a-b)<m.mpf('1e-100')
def segment(n,j,i,ctrl,damage=None):
    h=1/(m.mpf(10**10)*n**5)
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
    if damage is None:
        for k in order:angles.append(angles[-1]+steps[k]*(1 if k<idx.index(i) else -1))
        angles.append(angles[-1]+s[-1])
        close(angles[-1],f(B[i]))
    elif isinstance(damage,tuple):
        k=damage[0]
        sign=-1 if f(B[i])>=s[-1] else 1
        for step in s[:-1]:angles.append(angles[-1]+sign*step)
        angles.append(f(B[i]))
        if 0<k<n-2:
            for l in range(k+1,n-1):
                angles[l]=f(B[i])-s[-1]-sign*sum(s[l:-1])
            assert abs(angles[k+1]-angles[k-1])>sum(s[k-1:k+1])
    elif damage in ('lift','spoke'):
        for v in s[:-1]:angles.append(angles[-1]-v)
        angles.append(f(B[i]))
    else:
        for v in s[:damage]:angles.append(angles[-1]+v)
        angles.extend(f(B[i])-sum(s[k:]) for k in range(damage+1,n))
    alpha=[]
    for k in range(n-3):
        r=m.mpf(j*n+k)/(100*n*n)
        alpha.append(-m.mpf('.76')-r if (n-4-k)%2==0 else m.mpf('.78')+r)
    alpha.append(m.mpf('.80')+m.mpf(j)/(100*n))
    H=[x]+[m.sin(m.asin(x)+a) for a in alpha]+[y]
    def goal(k):
        d,e=H[k:k+2]
        return d*e+m.sqrt((1-d*d)*(1-e*e))*m.cos(s[k])
    X,Y=x,y
    if damage in ((0,),(n-1,)):
        first=damage==(0,)
        u=H[1 if first else -2]
        def endpoint(q):
            a,b=(x+q,y) if first else (x,y+q)
            total=m.acos((m.cos(B[i])-a*b)/m.sqrt((1-a*a)*(1-b*b)))
            angle=total-(s[-1]+sign*sum(s[1:-1]) if first else sign*sum(s[:-1]))
            d=a if first else b
            return total,d*u+m.sqrt((1-d*d)*(1-u*u))*m.cos(angle)-goal(0 if first else n-2)
        q=m.findroot(lambda q:endpoint(q)[1],Z)
        assert 0<abs(q)<10*n*h
        angles[-1]=endpoint(q)[0]
        if first:
            X+=q
            for l in range(1,n-1):angles[l]=angles[-1]-s[-1]-sign*sum(s[l:-1])
        else:Y+=q
    a=(Y-X*m.cos(B[i]))/m.sin(B[i])
    pole=(X,a,m.sqrt(1-X*X-a*a))
    U=tuple((v-X*w)/m.sqrt(1-X*X) for v,w in zip(unit(Z),pole))
    W=cross(pole,U)
    pts=[tuple(d*z+m.sqrt(1-d*d)*(m.cos(b)*u+m.sin(b)*w)
               for z,u,w in zip(pole,U,W)) for d,b in zip([X]+H[1:-1]+[Y],angles)]
    for p,q in zip(pts[-1],unit(B[i])):close(p,q)
    if isinstance(damage,tuple) and 0<damage[0]<n-2:
        k=damage[0]
        A,C=pts[k-1],pts[k+1]
        T,u=goal(k-1),goal(k)
        v=dot(A,C)
        K=combine(((T-v*u)/(1-v*v),A),((u-v*T)/(1-v*v),C))
        w=m.sqrt((1-dot(K,K))/(1-v*v))
        for sign in (1,-1):
            pts[k]=combine((1,K),(sign*w,cross(A,C)))
            assert 0<abs(dot(pts[k],pole)-H[k])<m.mpf('.0001')/n**2
    if damage=='spoke':
        A,R=pts[-3],pts[-1]
        T,u=goal(n-3),goal(n-2)
        v=dot(A,R)
        K=combine(((T-v*u)/(1-v*v),A),((u-v*T)/(1-v*v),R))
        w=m.sqrt((1-dot(K,K))/(1-v*v))
        candidates=[combine((1,K),(sign*w,cross(A,R))) for sign in [1,-1]]
        pts[-2]=max(candidates,key=lambda p:dot(p,pts[-2]))
        assert 0<abs(dot(pts[-2],pole)-H[-2])<m.mpf('.00001')/n**2
    if damage=='lift':
        def spin(z):return m.sqrt((1+z)/2),m.sqrt((1-z)/2)
        a,r=spin(H[-3])
        c,l=spin(H[-2])
        C,L=spin(y)
        g=angles[-1]-angles[-3]
        rho=m.fabs(a*c+r*l*m.exp(1j*s[-2]))
        phi=m.arg(a*c+r*l*m.exp(1j*s[-2]))
        def W(q):return (rho*m.exp(1j*q)-a*c)/(r*l)
        def err(q):return abs(C*c+L*l*m.exp(-1j*g)*W(q))**2-(1+goal(n-2))/2
        lo,hi=-phi,phi
        assert err(lo)<0<err(hi)
        for _ in range(390):
            mid=(lo+hi)/2
            if err(mid)<0:lo=mid
            else:hi=mid
        close(err(mid),0)
        w=W(mid)
        assert abs(w)<1
        close(abs(a*c+r*l*w)**2,(1+goal(n-3))/2)
        close(c*c+l*l*abs(w)**2+(l*m.sqrt(1-abs(w)**2))**2,1)
    for k,d in enumerate(H):
        assert abs(d)<m.mpf('.75')
        if k<n-1:
            assert abs(goal(k))<m.mpf('.75')
            if damage==k:assert abs(dot(pts[k],pts[k+1])-goal(k))>m.mpf('1e-115')
    return pts+[pole],H,s
def audit(n):
    h=F(1,10**10*n**5)
    gamma=F(5,10**6)*h*h
    e=gamma/(8*n)
    assert e**2/100 < F(1,10**13)*h**3/n
    assert 4*(n-1)*e+2*gamma/50 < gamma
    eta=m.mpf(e.numerator)/e.denominator
    assert 0 < (1-m.cos(eta))/2 < 1
    cache={}
    def check(cut,kind,ctrl=False,broken=None):
        vecs=[]
        for j in range(n):
            right=not ctrl and broken is None and j>cut
            i=broken if broken is not None else 1 if ctrl else (cut if right else cut+1)
            damage=kind if j==broken else None
            key=(j,i,ctrl,damage)
            if key not in cache:cache[key]=segment(n,j,i,ctrl,damage)
            pts,H,s=cache[key]
            t=j*eta+(m.mpf(1)/(10**10*n**5) if right and kind==0 else Z)
            C,S=m.cos(t),m.sin(t)
            new=[(a*C-b*S,a*S+b*C,-c if right else c) for a,b,c in pts]
            for k,d in enumerate(H):
                if damage==(k,):assert abs(dot(new[k],new[-1])-d)>m.mpf('1e-110')
                elif k!=n-2 or damage not in ('spoke','lift'):close(dot(new[k],new[-1]),d)
                if k==damage or (damage=='lift' and k in (n-3,n-2)):continue
                if k<n-1:
                    u=H[k+1]
                    close(dot(new[k],new[k+1]),d*u+m.sqrt((1-u*u)*(1-d*d))*m.cos(s[k]))
            if j:
                for end in [0,n-1]:
                    actual=dot(vecs[-1][end],new[end])
                    if not ctrl and broken is None and j==cut+1 and end==kind:
                        assert abs(actual-m.cos(eta))>eta*eta
                    else:close(actual,m.cos(eta))
            vecs.append(new)
        allpts=[p for group in vecs for p in group]
        if kind=='lift':del allpts[(n+1)+n-2] # off-plane V checked separately
        base=allpts[:]
        for loss in ([None] if ctrl or broken is not None else range(5)):
            allpts=base[:]
            for j in range(n-1):
                for l,end in enumerate((0,n-1)):
                    t=m.mpf('.5')+eta**2*(1+2*j+l)/(64*n)
                    bad=not ctrl and broken is None and j==cut and kind==end
                    allpts+=diamond(vecs[j][end],vecs[j+1][end],eta,t,loss if bad else None)
            assert len(allpts)==n*(n+1)+4*(n-1)-(kind=="lift")
            # Sorted projection bounds Euclidean distance from below.
            ordered=sorted(allpts)
            gap=eta/10**8
            for k,p in enumerate(ordered):
                assert abs(dot(p,p)-1)<m.mpf('1e-125')
                for l in range(k-1,-1,-1):
                    q=ordered[l]
                    if p[0]-q[0]>gap:break
                    assert 1-dot(p,q)>gap**2/2,(n,kind,loss,1-dot(p,q))
    for k in range(n-1):
        for end in (0,n-1):check(k,end)
    check(None,None,True)
    check(None,"lift",broken=1)
    for j in range(n):
        for k in [*range(n-1),"spoke",*((l,) for l in range(n) if l!=n-2)]:check(None,k,broken=j)
    return (n,n*(n+1)+4*(n-1),10*(n-1),n*(n-1),n*n,"OK")

for a,b,c,want in [(F(1,3),)*3+(3,),(F(1,2),)*3+(2,),
                    (F(1,5),F(1,3),F(1,2),3),(F(3,5),F(4,5),F(1,2),2),
                    (F(9,10),F(9,10),F(1,10),0)]:
    mid=1-a*a-b*b-c*c
    rad=2*a*b*c
    assert (0 if mid+rad<0 else 3 if mid-rad>0 else 2)==want
if __name__=="__main__":
    print("n labels diamond_cuts path_cuts spoke_cuts lift_and_control")
    from multiprocessing import Pool
    with Pool(4) as pool:
        for row in pool.map(audit,range(9,13)):print(*row)
