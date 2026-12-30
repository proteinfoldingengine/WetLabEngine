"""Second CFR test. Python 3.12 NumPy 2.3.5. No randomness or input."""
import numpy as np
from itertools import product, permutations
from numpy.linalg import cholesky, eigh, norm, pinv, qr
from math import sqrt
origin='201c551c684b94c894dc1625a65f19ba9c940385'
I=np.eye(5)
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],
            [1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
def adj(X): return X.conj().T
def P(x): return np.outer(x,x.conj())
def eq(a,b): assert np.max(abs(a-b))<1e-8
def geometry(i):
    G=np.sqrt(W).astype(complex)
    g=[1j/3,-1j/3,(3+4j)/15,(3-4j)/15,(-1+1j*sqrt(99))/30,
       (-1-1j*sqrt(99))/30,(99+1j*sqrt(199))/300][i]
    if i==6:
        n=eigh(G[:3,:3].real)[1][:,0]
        n*=np.sign(n[0])
        m,h,k=abs(n)
        x=(m*m+h*h-k*k)/(2*m*h)
        y=x+1j*sqrt(1-x*x)
        u=np.array([1,y,(m-h*y)/k])
        eq(abs(u),1)
        eq(np.vdot(n,u),0)
        G[:3,3:]=u[:,None]/sqrt(3)
        G[3:,:3]=adj(G[:3,3:])
    G[3,4]=g
    G[4,3]=g.conjugate()
    eq(abs(G)**2,W)
    return adj(cholesky(G))
def measure(X,K):
    eq(sum(adj(k)@k for k in K),I)
    def phi(M): return sum(k@M@adj(k) for k in K)
    F=[P(x) for x in X.T]
    S=sum(F)
    w=[np.trace(S@p).real for p in F]
    T=sum(a*p for a,p in zip(w,F))
    R=pinv(S,hermitian=True,rcond=1e-10)
    L=T@R
    eq(L@X,X@np.diag(w))
    score=np.trace(adj(L)@L@phi(S)+T@R@T).real-2*np.trace(L@phi(T)).real
    # Separate readout using only the basis and a left inverse, no aggregate score.
    B=X@np.diag(np.sum(abs(adj(X)@X)**2,axis=1))@np.linalg.lstsq(X,I,rcond=None)[0]
    residual=sum(norm(B@k@x-k@B@x)**2 for k in K for x in X.T)
    eq(score,residual)
    return bool(abs(score)<1e-8),all(norm(phi(p)-p)<1e-8 for p in F)
def check(i,o,gauge,sw):
    V=geometry(i)[:,list(o)+([4,3] if sw else [3,4])]
    if gauge: V=np.diag([1j,-1,1j,(3+4j)/5,1])@V@np.diag([1,-1j,-1,1j,1])
    X=V[:,:3]
    Y=qr(X)[0]
    A=Y@adj(Y)
    S=X@adj(X)
    r=A@V[:,3]
    r=r/norm(r)
    B=np.column_stack([r,S@r,S@S@r])
    rank=np.linalg.matrix_rank(B,tol=1e-8)
    assert rank==(2 if i==6 else 3)
    a=Y[:,0]
    h=(I-A)@V[:,3]
    h=h/norm(h)
    L=P(eigh(S)[1][:,-1])
    for name,K in [('id',[I]),('ray',[P(r),I-P(r)]),('frame',[L,I-L]),
                   ('leak',[I-P(a-h)]),('reset',[np.outer(h,e) for e in I]),('H',[2*A-I])]:
        yield (origin,i,tuple(o),gauge,sw,name,rank,*measure(X,K))
def validate(rows):
    orders=((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0))
    expected={('201c551c684b94c894dc1625a65f19ba9c940385',i,o,g,s,n,2 if i==6 else 3,f,f)
              for i in range(7) for o in orders for g in (0,1) for s in (0,1)
              for n,f in [('id',True),('H',True),('frame',False),('ray',False),
                           ('leak',False),('reset',False)]}
    assert len(rows)==len(expected) and set(rows)==expected
def reject(fn):
    try: fn()
    except AssertionError: return 1
    raise RuntimeError('bad input accepted')
rows=[r for v in product(range(7),permutations(range(3)),range(2),range(2)) for r in check(*v)]
validate(rows)
bad=[rows[1:],rows[:-1]+[rows[0]],rows[1:]+[(origin,8,*rows[0][2:])],
     rows[1:]+[(*rows[0][:-1],False)],rows[1:]+[('bad',*rows[0][1:])]]
n=sum(reject(lambda:validate(z)) for z in bad)
n+=reject(lambda:measure(I[:,:3],[2*I]))
# Tied rows, distinct nonorthogonal rays. The reflection flips the symmetric line.
X=adj(cholesky((np.eye(3)+np.ones((3,3)))/2))
X=np.vstack([X,np.zeros((2,3))])
v=X.sum(axis=1)
assert measure(X,[I-2*P(v/norm(v))])==(True,False)
print('representations',len(rows)//6,'tests',len(rows),'zero scores',sum(z[-2] for z in rows))
print('noncyclic representations',sum(z[-3]==2 for z in rows)//6,'rejections',n,'tie exception confirmed')
