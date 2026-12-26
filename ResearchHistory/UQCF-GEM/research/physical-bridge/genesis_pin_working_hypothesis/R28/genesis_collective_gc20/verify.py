"""GC20 from GC19 919af895a0e78f7add3b4420b949e501c3518118."""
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
m.mp.dps=100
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
def segment(n,j,i,ctrl,damage=None):
    h=1/(m.mpf(100000)*n*n)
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
    a=(y-x*m.cos(B[i]))/m.sin(B[i])
    pole=(x,a,m.sqrt(1-x*x-a*a))
    U=tuple((v-x*w)/m.sqrt(1-x*x) for v,w in zip(unit(Z),pole))
    W=cross(pole,U)
    pts=[tuple(d*z+m.sqrt(1-d*d)*(m.cos(b)*u+m.sin(b)*w)
               for z,u,w in zip(pole,U,W)) for d,b in zip(H,angles)]
    def goal(k):
        d,e=H[k:k+2]
        return d*e+m.sqrt((1-d*d)*(1-e*e))*m.cos(s[k])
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
        for _ in range(260):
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
            if damage==k:assert abs(dot(pts[k],pts[k+1])-goal(k))>m.mpf('1e-60')
    return pts+[pole],H,s
def audit(n):
    h=F(1,100000*n*n)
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
            t=j*eta+(m.mpf(1)/(100000*n*n) if right and kind==0 else Z)
            C,S=m.cos(t),m.sin(t)
            new=[(a*C-b*S,a*S+b*C,-c if right else c) for a,b,c in pts]
            for k,d in enumerate(H):
                if k!=n-2 or damage not in ('spoke','lift'):close(dot(new[k],new[-1]),d)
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
            for k,p in enumerate(allpts):
                close(dot(p,p),1)
                for q in allpts[:k]:
                    if k>=len(base):assert 1-dot(p,q)>m.mpf('1e-60')
        allpts=base
        for k,p in enumerate(allpts):
            close(dot(p,p),1)
            assert p[0]>0
            for q in allpts[:k]:assert 1-dot(p,q)>eta**2/4
    for k in range(n-1):
        for end in (0,n-1):check(k,end)
    check(None,None,True)
    check(None,"lift",broken=1)
    for j in range(n):
        for k in [*range(n-1),"spoke"]:check(None,k,broken=j)
    print(n,n*(n+1)+4*(n-1),10*(n-1),n*(n-1),n,"OK")
print("n labels diamond_cuts path_cuts spoke_cuts lift_and_control")
for a,b,c,want in [(F(1,3),)*3+(3,),(F(1,2),)*3+(2,),
                    (F(1,5),F(1,3),F(1,2),3),(F(3,5),F(4,5),F(1,2),2),
                    (F(9,10),F(9,10),F(1,10),0)]:
    mid=1-a*a-b*b-c*c
    rad=2*a*b*c
    assert (0 if mid+rad<0 else 3 if mid-rad>0 else 2)==want
for n in range(3,11):audit(n)
