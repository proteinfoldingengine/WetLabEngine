"""CFR direct coordinate controls. No external inputs. Do not use -O."""
from itertools import permutations, product
from math import sqrt
import numpy as np
from numpy.linalg import cholesky, norm, solve, eigvalsh, eigh
SRC='c8d66c4be6cfa148a57c8104c489d82683200395'
W=np.array([[1,.8,.5,1/3,1/3],[.8,1,.4,1/3,1/3],[.5,.4,1,1/3,1/3],
            [1/3,1/3,1/3,1,1/9],[1/3,1/3,1/3,1/9,1]])
products=(1j/3,-1j/3,(3+4j)/15,(3-4j)/15,(-1+1j*sqrt(99))/30,(-1-1j*sqrt(99))/30)
I=np.eye(5)
def adj(x): return x.conj().T
def P(x): return np.outer(x,x.conj())
def eq(x,y): assert np.max(np.abs(x-y))<1e-8
def psd(x):
    eq(x,adj(x))
    assert eigvalsh(x)[0]>-1e-8
def trial(i,o,sw,gauge):
    G=np.sqrt(W).astype(complex)
    G[3,4]=products[i]
    G[4,3]=G[3,4].conjugate()
    eq(abs(G)**2,W)
    V=adj(cholesky(G))
    if gauge:
        V=np.diag([1j,-1,1,(3+4j)/5,-1j])@V@np.diag([1,1j,-1,1j,-1])
    perm=list(o)+([4,3] if sw else [3,4])
    V=V[:,perm]
    Y=V[:,:3]
    S=Y@adj(Y)
    L=np.linalg.qr(Y)[0]
    A=L@adj(L)
    b,z=V[:,3:].T
    q=norm(A@b)**2
    r=A@b/sqrt(q)
    eq(P(A@z),q*P(r))
    dZ=P((I-A)@b)-P((I-A)@z)
    d=norm(dZ)/sqrt(2)/(1-q)
    assert 0<q<1 and 0<d<1
    Z=dZ/((1-q)*d)
    eq(Z@Z,I-A)
    B=np.column_stack([r,S@r,S@S@r])
    assert np.linalg.matrix_rank(B,tol=1e-8)==3
    # Without a coordinate orthogonalization: moments from the label Gram.
    T=adj(Y)@Y
    c=adj(Y)@b
    moments=[np.vdot(c,np.linalg.matrix_power(T,n-1)@c)/q for n in range(5)]
    eq(adj(B)@B,np.array([[moments[j+k] for j in range(3)] for k in range(3)]))
    # Supplemental sum-of-squares witness. Test matching profiles on the full support.
    Vt=[solve(S+t*I,r) for t in (1,2,3)]
    assert np.linalg.matrix_rank(np.column_stack(Vt),tol=1e-8)==3
    ev=eigh(S)[1][:,-1]
    for tag,Q in [('identity',I),('drop-frame',P(r)),('drop-ray',P(ev))]:
        K=[Q,I-Q]
        def Phi(F): return sum(k@F@adj(k) for k in K)
        eq(sum(adj(k)@k for k in K),I)
        F=np.vstack([np.column_stack([k@v for k in K]) for v in V.T])
        psd(F@adj(F))
        blocks=(F@adj(F)).reshape(5,5,5,5).transpose(0,2,1,3)
        eq(np.trace(blocks,axis1=2,axis2=3),(adj(V)@V).T)
        eq(np.trace(Z@(blocks[3,3]-blocks[4,4])),2*(1-q)*d)
        eq(Phi(A),A)
        if tag!='drop-ray':
            for t,v in enumerate(Vt,1):
                delta=np.vdot(v,(Phi(S)-S)@v)
                rhs=sum(np.vdot(adj(D)@v,S@adj(D)@v)+t*norm(D@v)**2 for D in [Q-I,I-Q])
                eq(delta,rhs)
        flags=tuple(bool(norm(Phi(M)-M)<1e-8) for M in (S,P(r)))
        fixed=all(norm(blocks[j,j]-P(V[:,j]))<1e-8 for j in range(3))
        yield (SRC,i,tuple(o),sw,gauge,tag,*flags,fixed)
def validate(v):
    orders=((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0))
    target={('c8d66c4be6cfa148a57c8104c489d82683200395',i,o,s,g,k,f,r,u)
      for i in range(6) for o in orders for s in range(2) for g in range(2)
      for k,f,r,u in [('identity',True,True,True),('drop-frame',False,True,False),('drop-ray',True,False,False)]}
    assert len(v)==len(target) and set(v)==target
def reject(fn):
    try: fn()
    except AssertionError: return 1
    raise RuntimeError('accepted invalid control')
v=[row for args in product(range(6),permutations(range(3)),range(2),range(2)) for row in trial(*args)]
validate(v)
bad=[v[:-1],v[:-1]+[v[0]],v[1:]+[(SRC,8,*v[0][2:])],v[1:]+[(*v[0][:-1],False)],v[1:]+[('other',*v[0][1:])]]
n=sum(reject(lambda:validate(w)) for w in bad)+reject(lambda:psd(np.array([[1,2],[2,1]])))
print('representations',len(v)//3,'kernels',len(v),'all singletons fixed',sum(x[-1] for x in v))
print('frame-only',sum(x[-3] and not x[-2] for x in v),'ray-only',sum(x[-2] and not x[-3] for x in v),'rejected controls',n)
