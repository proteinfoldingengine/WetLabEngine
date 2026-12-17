"""SIGNATURES.md. Run with NumPy. No state vector of size 2**33 is needed."""
import numpy as np
from itertools import product, permutations
from functools import reduce
from math import sqrt

rng = np.random.default_rng(2026121717)
tol = 2e-10


def check(a,b,tag):
    err = np.max(abs(np.asarray(a)-b))
    if not err < tol:
        raise AssertionError((tag,err))


def ket(v):
    return np.outer(v,v.conj())


def trace_norm(H):
    return np.abs(np.linalg.eigvalsh(H)).sum()


def dist(A,B):
    return trace_norm(A-B)/2


def omit(H,i,dims):
    n=len(dims)
    t=H.reshape(dims+dims).trace(axis1=i,axis2=n+i)
    d=len(H)//dims[i]
    return t.reshape(d,d)


def latin():
    funcs = [lambda i,j:(i+j)%4,lambda i,j:i^j^1]
    matrices=[]
    for f in funcs:
        p=np.zeros((4,4,4))
        for i,j in product(range(4),repeat=2):
            p[i,j,f(i,j)]=1/16
        H=np.diag(p.ravel())
        for i in range(3):
            check(omit(H,i,[4]*3),np.eye(16)/16,'pair')
        matrices.append(H)
    A,B=matrices
    check(A@B,0,'orthogonal')
    check(np.linalg.eigvalsh(A),np.linalg.eigvalsh(B),'spectra')
    check(dist(A,B),1,'distance')
    U=reduce(np.kron,[np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
                      for _ in range(3)])
    for f,H,expect in zip(funcs,matrices,[32,64]):
        count=sum(f(a,b)==f(c,d) and f(a,d)==f(c,b)
                  for a,b,c,d in product(range(4),repeat=4))
        check(count,expect,'count')
        # Hilbert-Schmidt coordinates in a local orthonormal operator basis.
        # Use a Hermitian basis so the transformation is real orthogonal.
        basis=[]
        for i in range(4):
            for j in range(i+1):
                E=np.outer(np.eye(4)[i],np.eye(4)[j])
                if i==j:
                    basis.append(E)
                else:
                    basis.extend([(E+E.T)/sqrt(2),1j*(E-E.T)/sqrt(2)])
        C=(U@H@U.conj().T).reshape([4]*6)
        T=np.einsum('ijkabc,pai,qbj,rck->pqr',C,basis,basis,basis,optimize=True)
        check(T.imag,0,'real coordinates')
        for perm in permutations(range(3)):
            v=T.real.transpose(perm)
            inv=np.einsum('ijk,ilm,njm,nlk->',v,v,v,v,optimize=True)
            check(inv*16**4,count,'invariant')
    print('Latin controls: distance 1, invariant numerators 32 and 64, all permutations PASS')


def spin():
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    for n in range(2,6):
        dim=2**n
        R=reduce(np.kron,[Y]*n)
        for _ in range(12):
            H=sum(rng.normal()*reduce(np.kron,seq) for seq in product([X,Y,Z],repeat=n))
            H/=trace_norm(H)
            check(R@H.conj()@R,(-1)**n*H,'spin')
            val,U=np.linalg.eigh(H)
            M=(U*abs(val))@U.conj().T
            v=rng.normal(size=dim)+1j*rng.normal(size=dim)
            t=rng.random()
            P=t*M+(1-t)*ket(v/np.linalg.norm(v))
            A,B=P+t*H,P-t*H
            if min(np.linalg.eigvalsh(A).min(),np.linalg.eigvalsh(B).min()) < -tol:
                raise AssertionError('positivity')
            for i in range(n):
                check(omit(A,i,[2]*n),omit(B,i,[2]*n),'proper signatures')
            if dist(A,B)**2+dist(P,R@P.conj()@R)**2>1+tol:
                raise AssertionError('bound')
        for p in (.5,8/67,.01):
            v=np.zeros(dim)
            v[0],v[-1]=sqrt(1-p),sqrt(p)
            A=ket(v)
            v[-1]*=-1
            B=ket(v)
            for i in range(n):
                check(omit(A,i,[2]*n),omit(B,i,[2]*n),'proper')
            check(dist(A,B)**2+(1-2*p)**2,1,'attainment')
    print('Spin bound: 48 mixed controls and 12 pure equality cases PASS')


def leakage():
    for i in range(180):
        m=2+i%4
        d=5*m
        U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        for bias in (0.,.995):
            if bias:
                V=U.copy()
                V[5:]*=1-bias
                V=np.linalg.qr(V)[0]
            else:
                V=U
            A,B=[(W*rng.dirichlet(np.ones(2)))@W.conj().T for W in [V[:,:2],V[:,2:4]]]
            check(A@B,0,'orthogonal support')
            p,q=[np.trace(M[5:,5:]).real for M in [A,B]]
            if dist(omit(A,0,[m,5]),omit(B,0,[m,5]))+tol < 1-p-q-sqrt(p*q):
                raise AssertionError('leakage')
    print('360 orthogonal mixed controls for retained distance PASS')


def sites():
    n=np.arange(1,34)**2/12529
    check(n.sum(),1,'weights')
    a,b,c=n[:22].sum(),n[22:28].sum(),n[28:].sum()
    theta=np.arccos((c*c-a*a-b*b)/(2*a*b))
    phases=np.repeat([1,np.exp(1j*theta),-(a+b*np.exp(1j*theta))/c],[22,6,5])
    check(abs(phases),1,'phases')
    v=np.sqrt(n)
    w=v*phases
    check(np.vdot(v,w),0,'orthogonal W pair')
    check(abs(w)**2,n,'single-site marginal')
    for k in (1,16,22):
        reduced=dist(ket(v[k:]),ket(w[k:]))
        lower=1-3*n[:k].sum()
        if reduced<lower-tol:
            raise AssertionError('retained bound')
        print(f'Omit first {k}: universal orthogonal bound {lower:.9f}, example {reduced:.9f}')
    print(f'All proper signatures equal, distance at most {2*sqrt(n[0]*(1-n[0])):.9f}')
    print(f'Exact two-group model, max distance {2*sqrt(8*59)/67:.9f}')


if __name__=='__main__':
    latin()
    spin()
    leakage()
    sites()
    print('PASS')
