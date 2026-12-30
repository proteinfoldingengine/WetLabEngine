"""GC22. Run without -O. All numerical checks use double precision."""
import numpy as np
from fractions import Fraction as Q
assert __debug__
def controls():
    for parts,answer in [(['1/3']*3,3),(['1/2']*3,2),
                         (['1/5','1/3','1/2'],3),(['3/5','4/5','1/2'],2),
                         (['9/10','9/10','1/10'],0)]:
        a,b,c=map(Q,parts)
        m=1-a*a-b*b-c*c
        d=2*a*b*c
        assert (0 if m+d<0 else 3 if m-d>0 else 2)==answer
    e=Q(8,100)
    assert 4*(2*(e*3)**2/(1-2*e)) < (2*Q(59,100)-4*e)**2
    print("triples 3 2 3 2 impossible | rational .08 margin OK")

def unit(a):
    return a/np.linalg.norm(a,axis=-1,keepdims=True)

def spin(b):
    # Bloch axes Z,X,Y
    a=np.sqrt((1+b[:,0])/2)
    return np.stack([a,(b[:,1]+1j*b[:,2])/(2*a),0*a],axis=1)

def build(n,cut=None,lift=False):
    i=np.arange(n)
    t=.004+.004*i/n
    t[0]=.08
    r=.59+.02*(i+1)/(n+1)
    A,B=np.eye(3)[:2]
    k=(cut-1)//2 if cut else 0
    j=k%n
    sign=(-1.)**((i-j-1)%n)
    x=t.copy()
    y=-t
    if cut==0:
        s=.0805
        A,B=np.array([[s,np.sqrt(1-s*s),0],[-s,np.sqrt(1-s*s),0]])
        x=t/s
        y=0*t
    elif cut and k<n:
        if cut%2:
            x[j]=-np.sqrt(1-y[j]**2)
        else:
            y[j]=-np.sqrt(1-x[j]**2)
    z=sign*np.sqrt(np.maximum(0,1-x*x-y*y))
    if cut and k<n:
        z[j]=0
    P=np.stack([x,y,z],axis=1)
    if lift:
        V=spin(np.vstack([A,B,P]))
        a=np.sqrt(.54)
        b=np.sqrt(.92)-a
        V[2]=[a,b,np.sqrt(1-a*a-b*b)]
        W=[]
        for l,u in enumerate(V[2:]):
            v=V[2+(l+1)%n]
            d=np.vdot(u,v)
            c=abs(d)
            v=v*d.conjugate()/c
            h=np.sqrt(1-c*c)
            w=(v-c*u)/h
            p,q=np.sqrt((1+r[l])/2),np.sqrt((1-r[l])/2)
            f=(q*q-(c*p)**2-(h*q)**2)/(2*c*p*h*q)
            assert abs(f)<1
            W.append(p*u+q*(f+1j*np.sqrt(1-f*f))*w)
        return np.vstack([V,W])
    R=np.roll(P,-1,axis=0)
    U=P-R
    partial=cut and k>=n
    if partial:
        U[j]=[1,0,0]
        R[j]=[0,1,0]
    D=U*(r/np.sum(U*U,axis=1)*2)[:,None]
    if partial:
        D[j]=0
    W=D+np.sqrt(1-np.sum(D*D,axis=1))[:,None]*unit(np.cross(P,R))
    if partial:
        u,coef=(P[(j+1)%n],-r[j]) if cut%2 else (P[j],r[j])
        W[j]=coef*u+np.sqrt(1-coef**2)*unit(np.cross(u,[1.,0.,0.]))
    return np.vstack([A,B,P,W])

def data(n):
    out=[(0,1,0)]
    for i in range(n):
        t=2/25 if not i else (n+i)/(250*n)
        out.extend([(0,i+2,t),(1,i+2,-t)])
    for i in range(n):
        r=(59*n+61+2*i)/(100*(n+1))
        out.extend([(i+2,n+2+i,r),((i+1)%n+2,n+2+i,-r)])
    return out

def check(n,V,cut=None,lift=False,drop=None):
    assert V.shape==(2*n+2,3)
    if lift:
        G=abs(V@V.conj().T)**2
        assert np.linalg.matrix_rank(V)==3
    else:
        G=(1+V@V.T)/2
    keep=np.arange(len(V))!=drop
    assert np.max(abs(np.diag(G)[keep]-1))<1e-11
    assert np.max((G-np.eye(len(V)))[np.ix_(keep,keep)])<1-1e-12
    for h,(a,b,d) in enumerate(data(n)):
        if drop in (a,b):
            continue
        err=abs(G[a,b]-(1+d)/2)
        assert err>.08 if h==cut else err<1e-10

def run(n):
    if n%2==0:
        check(n,build(n))
        return
    check(n,build(n,lift=True),lift=True)
    remaining=set(range(2*n+2))
    seen=set()
    for k,(a,b,d) in enumerate(data(n)):
        V=build(n,k)
        check(n,V,k)
        seen.add(frozenset((a,b)))
        for v in remaining & {a,b}:
            check(n,V,drop=v)
            remaining.remove(v)
    graph={frozenset((0,1))}
    for v in range(2,n+2):
        for w in (0,1,v+n,n+2+(v-3)%n):
            graph.add(frozenset((v,w)))
    assert seen==graph and len(seen)==4*n+1 and not remaining
    print(n,len(seen),2*n+2,"OK")

controls()
print("n edge-cuts label-cuts")
for n in [*range(3,33),51,101]:
    run(n)
print("15 even controls OK")
V=build(5,0)
bad=V.copy()
bad[2]=V[3]
for W,k in [(bad,0),(V[:-1],0),(V,1),(V*2,0),(V,None)]:
    try:
        check(5,W,k)
    except AssertionError:
        continue
    raise RuntimeError("mutation accepted")
print("duplicate, missing, substituted cut, nonunit, false full fit rejected")
