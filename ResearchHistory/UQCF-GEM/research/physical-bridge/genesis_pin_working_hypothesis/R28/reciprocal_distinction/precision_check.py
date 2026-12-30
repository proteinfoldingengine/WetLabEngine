"""Post-review numerical stress test. Run with Python 3, NumPy and mpmath.

The direct eigensolver deliberately treats absolute eigenvalues below or equal
to 1e-10 as zero. Recompute every discrepancy >= 1e-6 at higher precision.
This is an implementation check, separate from the exact verifier.
"""
if not __debug__:
    raise RuntimeError("Assertions required")

from itertools import combinations
import numpy as np
from numpy.linalg import eigh,solve
rng=np.random.default_rng(582)
def least(xs):
    g=np.einsum('aij,bji->ab',xs,xs).real
    for size in range(len(g),0,-1):
        for c in combinations(range(len(g)),size):
            ix=list(c)
            try:
                a=solve(g[np.ix_(ix,ix)],np.ones(size))
            except np.linalg.LinAlgError:
                continue
            w=np.zeros(len(g))
            w[ix]=a/a.sum()
            if w.min()>=0 and (g@w).min()>=w@g@w-1e-10:
                return w,np.einsum('i,ijk->jk',w,xs)
    raise AssertionError("missing minimum")
def compare(xs):
    w,M=least(xs)
    ds=[]
    for x in xs:
        b=x@x@M-2*x@M@x+M@x@x
        l,u=eigh(b)
        f=(u*np.where(abs(l)>1e-10,np.sign(l),0))@u.T.conj()
        ds.append(np.einsum('aij,ji->a',xs,f).real)
    return w,M,np.array(ds)
def rand(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)

# Rebuild normalized inputs and a unitary at high precision. The original
# vectors and random matrix entries are interpreted as rounded input data.
import mpmath as mp
mp.mp.dps=70
def precise(vectors,T,U,sub):
    def outer(x):
        y=x*x.H
        return y/tr(y)
    def tr(x):
        return sum(x[i,i] for i in range(x.rows))
    def product(x,y):
        return mp.matrix([[x[i//y.rows,j//y.cols]*y[i%y.rows,j%y.cols]
                            for j in range(x.cols*y.cols)] for i in range(x.rows*y.rows)])
    def scores(xs):
        selected=[xs[i] for i in sub]
        G=mp.matrix([[tr(a*b).real for b in selected] for a in selected])
        z=mp.lu_solve(G,mp.ones(len(sub),1))
        M=sum((a*x for a,x in zip(z,selected)),mp.zeros(xs[0].rows))/sum(z)
        assert min(z)>0 and min(tr(a*M).real-tr(M*M).real for a in xs)>-mp.mpf('1e-50')
        row=[]
        for x in xs:
            l,u=mp.eigh(x*x*M-2*x*M*x+M*x*x)
            f=u*mp.diag([mp.sign(q) if abs(q)>mp.mpf('1e-50') else 0 for q in l])*u.H
            row.append([tr(a*f).real for a in xs])
        return mp.matrix(row)
    xs=[outer(mp.matrix(v.tolist())) for v in vectors]
    tau=outer(mp.matrix(T.tolist()))
    rot=mp.qr(mp.matrix(U.tolist()))[0]
    encoded=[rot*product(x,tau)*rot.H for x in xs]
    discrepancy=mp.mnorm(scores(encoded)-scores(xs),mp.inf)
    print("High precision maximum row sum",mp.nstr(discrepancy,8))
    assert discrepancy < mp.mpf('1e-45')

n=partial=0
maxerr=0
for d,m in [(3,3),(3,5),(4,4),(5,5),(6,6)]:
    for k in range(70):
        vectors=rand((m,d))
        vectors/=np.linalg.norm(vectors,axis=1)[:,None]
        xs=np.einsum('ij,ik->ijk',vectors,vectors.conj())
        w,M,D=compare(xs)
        sub=np.flatnonzero(w>1e-8)
        V=np.trace(M@M@M).real-np.trace(M@M).real**2
        assert V>0
        j=np.argmax(D[:,sub],axis=1)
        assert np.all(D[np.arange(m),sub[j]]>0) and np.all(D[sub[j],np.arange(m)]>0)
        G=D[np.ix_(sub,sub)]
        assert np.sqrt(np.max(G.clip(0)*G.T.clip(0)))+1e-8>=2*len(sub)*np.sqrt(V)/(len(sub)-1)
        T=rand((2,2))
        t=T@T.conj().T
        t/=np.trace(t)
        U=rand((d*2,d*2))
        rot=np.linalg.qr(U)[0]
        out=rot@np.kron(xs,t)@rot.conj().T
        _,_,D2=compare(out)
        err=abs(D-D2).max()
        maxerr=max(maxerr,err)
        if err>=1e-6:
            print("Cutoff-sensitive case",d,m,k,err)
            precise(vectors,T,U,sub)
        n+=1
        partial+=len(sub)<m
print("Families, with inactive labels, largest cutoff discrepancy",n,partial,maxerr)
