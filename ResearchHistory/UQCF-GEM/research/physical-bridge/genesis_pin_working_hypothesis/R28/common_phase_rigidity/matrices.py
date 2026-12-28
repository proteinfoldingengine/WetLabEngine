"""Independent Gram-factor production and direct finite phase reconstruction for CPR."""
from itertools import permutations, product
from math import sqrt
import numpy as np
from numpy.linalg import cholesky, eigh, eigvalsh, norm, qr
SRC="3f7f3915fd3dd21d41f9777f22122c1746944ac3"
EPS=1e-8
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],
            [1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
GVALS=(1j/3,-1j/3,(3+4j)/15,(3-4j)/15,(-1+1j*sqrt(99))/30,(-1-1j*sqrt(99))/30)
def adj(x): return x.conj().T
def P(x): return np.outer(x,x.conj())
def eq(x,y): assert np.max(abs(x-y))<EPS
def check_psd(x):
    eq(x,adj(x))
    assert eigvalsh(x)[0]>-EPS
def kernel(V,sectors,flags):
    # Gram factors in auxiliary coordinates. Stack five 5 x 2 matrices.
    M=np.vstack([sum(np.outer(R@v,f) for R,f in zip(sectors,flags)) for v in V.T])
    B=M@adj(M)
    check_psd(B)
    return B.reshape(5,5,5,5).transpose(0,2,1,3)
def phase_blocks(V,sectors,profiles):
    C=np.zeros((5,5,5,5),complex)
    for a,b,c in profiles:
        U=a*sectors[0]+b*sectors[1]+c*sectors[2]
        eq(adj(U)@U,np.eye(5))
        Y=U@V
        C+=np.einsum('mi,nj->ijmn',Y,Y.conj())/len(profiles)
    return C
def check(i,o,swap,gauge):
    G=np.sqrt(W).astype(complex)
    G[3,4]=GVALS[i]
    G[4,3]=G[3,4].conjugate()
    eq(abs(G)**2,W)
    assert eigvalsh(G)[0]>EPS
    V=adj(cholesky(G))
    if gauge: V=np.diag([1,-1j,(3+4j)/5,-1,1j])@V
    sel=list(o)+([4,3] if swap else [3,4])
    V=V[:,sel]
    eq(adj(V)@V,G[np.ix_(sel,sel)])
    Q=qr(V[:,:3])[0]
    A=Q@adj(Q)
    H=np.eye(5)-A
    rb=A@V[:,3]
    eq(rb,A@V[:,4])
    q=norm(rb)**2
    r=rb/sqrt(q)
    u,v=(H@V[:,3:]/sqrt(1-q)).T
    s=abs(np.vdot(u,v))
    assert EPS<s<1-EPS
    d=sqrt(1-s*s)
    Z=(P(u)-P(v))/d
    X=(P(u)+P(v)-H)/s
    eq(Z@Z,H); eq(X@X,H); eq(X@Z+Z@X,0)
    _,U=eigh(Z)
    plus,minus=P(U[:,-1]),P(U[:,0])
    eq(plus+minus,H)
    f=np.array([1,0],complex)
    g=np.array([0,1],complex)
    k=(f+1j*g)/sqrt(2)
    h=(f+g)/sqrt(2)
    r2=sqrt(2)
    cases=[
      ('identity',[f,f,f],[(1,1,1)]),
      ('common',[f,g,g],[(1,1,1),(1,-1,-1)]),
      ('pinch',[f,f,g],[(1,1,1),(1,1,-1)]),
      ('complex',[f,g,k],[(1,1,(1+1j)/r2),(1,-1,(1-1j)/r2)]),
      ('four',[f,h,g,k],None)]
    for name,flags,profiles in cases:
        sectors=[A,plus,minus] if profiles else [P(r),A-P(r),plus,minus]
        B=kernel(V,sectors,flags)
        eq(np.trace(B,axis1=2,axis2=3),(adj(V)@V).T)
        D=np.trace(Z@(B[3,3]-B[4,4]))/(2*(1-q))
        N=np.trace(X@(B[3,3]+B[4,4]))/(2*(1-q))
        eq(D,d); eq(N,s if name in ('identity','common') else 0)
        eq(sum(R*np.vdot(f0,f0) for R,f0 in zip(sectors,flags)),np.eye(5))
        eq(sum(R@A@R for R in sectors),A)
        err=[norm(B[j,j]-P(V[:,j])) for j in range(3)]
        if profiles:
            eq(B,phase_blocks(V,sectors,profiles))
            assert max(err)<EPS
        else:
            assert min(err)>EPS
            assert np.linalg.matrix_rank(np.stack([P(z).ravel() for z in flags]),tol=EPS)==4
        yield (SRC,i,tuple(o),swap,gauge,name,round(D.real/d),round(N.real/s),max(err)<EPS)
def validate(rows):
    # Separate inventory, independent of numerical loops or producer results.
    orders=((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0))
    expected={("3f7f3915fd3dd21d41f9777f22122c1746944ac3",i,o,w,t,n,1,b,p)
        for i in range(6) for o in orders for w in (0,1) for t in (0,1)
        for n,b,p in [('four',0,False),('complex',0,True),('pinch',0,True),
                      ('identity',1,True),('common',1,True)]}
    assert len(rows)==len(expected) and set(rows)==expected
def reject(f):
    try: f()
    except AssertionError: return
    raise RuntimeError('invalid fixture accepted')
rows=[row for v in product(range(6),permutations(range(3)),range(2),range(2)) for row in check(*v)]
validate(rows)
for bad in [rows[:-1],rows[:-1]+[rows[0]],rows[1:]+[(SRC,8,*rows[0][2:])],
            rows[1:]+[(*rows[0][:-3],0,1,True)],rows[1:]+[('bad',*rows[0][1:])]]:
    reject(lambda:validate(bad))
reject(lambda:check_psd(np.array([[1.,2.],[2.,1.]])))
print("representations",len(rows)//5,"kernels",len(rows),"shared phase reconstructions",sum(r[-1] for r in rows))
print("blocks matched",25*sum(r[-1] for r in rows),"aggregate-only exceptions",sum(not r[-1] for r in rows))
print("retained decoder",sum(r[-3] for r in rows),"retained both",sum(r[-2] for r in rows))
print("inventory corruptions rejected 5, nonpositive control rejected 1")
