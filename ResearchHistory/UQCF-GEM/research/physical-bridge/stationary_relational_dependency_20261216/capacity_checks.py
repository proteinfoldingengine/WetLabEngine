"""CAPACITY.md. Numeric checks with NumPy, exact classical checks with SymPy."""
import numpy as np
import sympy as sp
from itertools import product
from math import log
TOL = 1e-9


def need(c, name):
    if not c:
        raise AssertionError(name)


def near(x, y, name):
    need(np.max(abs(np.asarray(x)-y)) < TOL, name)


def entropy(H):
    v = np.linalg.eigvalsh(H)
    need(min(v) > -TOL and abs(sum(v)-1)<TOL, 'density')
    return -sum(x*log(x,2) for x in v if x>1e-13)


def herm(d):
    e = np.eye(d)
    for i in range(d):
        yield np.outer(e[i], e[i])
        for j in range(i):
            X = np.outer(e[i], e[j])
            yield X+X.T
            yield 1j*(X-X.T)


def kernel(H,a,b):
    # Work on the actual B support, even for padded matrices.
    B = H.reshape(a,b,a,b).trace(axis1=0,axis2=2)
    v,U = np.linalg.eigh(B)
    V = U[:,v>1e-11]
    d = V.shape[1]
    W = np.kron(np.eye(a),V)
    D = np.diag(1/np.sqrt(v[v>1e-11]))
    s,Q = np.linalg.eigh(W.conj().T@H@W)
    root = (Q*np.sqrt(np.where(s>1e-12,s,0)))@Q.conj().T

    def recover(X):
        return root@np.kron(np.eye(a),D@X@D)@root

    def column(X):
        T = recover(X).reshape(a,d,a,d)
        Y = T.trace(axis1=0,axis2=2)-X
        Z = T.trace(axis1=1,axis2=3)
        r = np.r_[Y.ravel(),Z.ravel()]
        return np.r_[r.real,r.imag]
    basis = np.array(list(herm(d)))
    M = np.stack([column(X) for X in basis],axis=1)
    _,values,rows = np.linalg.svd(M,full_matrices=False)
    core = np.einsum("ij,jkl->ikl",rows[values<TOL],basis)
    return V@core@V.conj().T, lambda X: W@recover(V.conj().T@X@V)@W.conj().T


def classical():
    x = sp.Matrix([-3,-1,1,3])
    y = sp.Matrix([-1,3,-3,1])
    need(x.dot(y)==0, 'orthogonal')
    for z in (y,x):
        T = sp.Matrix([[sp.Rational(1,2)+i*t/8 for t in x] for i in (-1,1)])
        S = sp.Matrix([[sp.Rational(1,2)+j*t/10 for t in z] for j in (-1,1)])
        need(T.rank()==2 and S.rank()==2, 'response ranks')
        need(len(set(T.row(0)))==4 and len(set(S.row(0)))==4,'distinct')
        need(sorted(S.row(0))==sorted([sp.Rational(1,2)+t/10 for t in x]), 'same list')
        P = T*S.T/4
        diff = sum(abs(i-sp.Rational(1,4)) for i in P)
        need(diff==(0 if z==y else sp.Rational(1,4)), 'outer')
        H = np.diag(np.array(T,dtype=float).ravel()/4)
        need(len(kernel(H,2,4)[0])==2,'quantum extension rank')
        print('four values, outer distance in trace norm',diff,'J lower bound',float(diff**2)/(4*log(2)))
    for d in range(2,9):
        T = sp.eye(d)/3+sp.ones(d,d)*sp.Rational(2,3*d)
        need(T.rank()==d,'full rank')
        H = np.diag(np.array(T,dtype=float).ravel()/d)
        need(len(kernel(H,d,d)[0])==0,'zero free directions')
    print('full rank classical channels d=2..8: PASS')


def tests():
    classical()
    rng=np.random.default_rng(2026121715)
    for d in range(2,6):
        H = np.eye(2*d)/(2*d)
        need(len(kernel(H,2,d)[0])==d*d-1,'product')
        for _ in range(8):
            M=rng.normal(size=H.shape)+1j*rng.normal(size=H.shape)
            F=M@M.conj().T
            need(len(kernel(F/np.trace(F),2,d)[0])==0,'random')
    print('4 products and 32 complex full rank controls: PASS')
    # Correlated AB1, independent B2, random change of B coordinates.
    H1 = np.diag([.4,.1,.1,.4])
    for d in (2,3):
        b=2*d
        j=d*d-1
        V=np.linalg.qr(rng.normal(size=(b,b))+1j*rng.normal(size=(b,b)))[0]
        W=np.kron(np.eye(2),V)
        H=W@np.kron(H1,np.eye(d)/d)@W.conj().T
        free, rec = kernel(H,2,b)
        need(len(free)==2*j,'factor count')
        pad=np.kron(np.eye(2),np.eye(b+2)[:,:b])
        need(len(kernel(pad@H@pad.T,2,b+2)[0])==2*j,'padding')
        for c in (2,3,4):
            Y=np.array(list(herm(c)))[1:]
            Y=Y-Y.trace(axis1=1,axis2=2)[:,None,None]*np.eye(c)/c
            n=min(2*j,c*c-1)
            D=sum(np.kron(x,y) for x,y in zip(free,Y))
            scale=.4/(b*c*np.linalg.norm(D))
            BC=np.eye(b*c)/(b*c)+scale*D
            G=np.kron(H,np.eye(c)/c)+scale*sum(np.kron(rec(x),y) for x,y in zip(free,Y))
            parts=G.reshape(2,b,c,2,b,c)
            near(parts.trace(axis1=0,axis2=3).reshape(b*c,b*c),BC,'BC')
            near(parts.trace(axis1=1,axis2=4).reshape(2*c,2*c),np.eye(2*c)/(2*c),'AC')
            near(parts.trace(axis1=2,axis2=5).reshape(2*b,2*b),H,'AB')
            near(entropy(H)+entropy(BC)-log(b,2)-entropy(G),0,'CMI')
            rank=np.linalg.matrix_rank(D.reshape(b,c,b,c).transpose(0,2,1,3).reshape(b*b,c*c),tol=TOL)
            need(rank==n,'attainment')
        print('hidden factor dimension',d,'free directions',2*j,'padding, rotations and attainment: PASS')
    print('PASS')


if __name__=='__main__':
    tests()
