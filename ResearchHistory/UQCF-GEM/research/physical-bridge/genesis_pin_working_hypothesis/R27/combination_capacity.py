"""R27 hidden mixtures: minimum complementary dimension and forced records."""
import contextlib,io
import sympy as s
if not __debug__:
    raise RuntimeError("Use assertions")
with contextlib.redirect_stdout(io.StringIO()):
    from availability import M,N,P,x,y,z,S,E,T,Q,norm,outer,e2,zero,R,a
    from writer_strength import S as Fs,A as Fa,B as Fb
U,V=M-3*P,N-3*P
for A in (U,V):
    assert A.trace().expand()==69 and A.det().expand()==0 and e2(A)>0
t=(U*V).trace().expand()
p=e2(U*V)
assert p>0 and t>59**2
assert zero(P-outer(x)/norm(x))
print("Residual ranks 2, traces 69. tr(UV) =",t,"> 59^2")
for A in (U,V):
    dist2=s.expand(4*norm(y)*(P*A).trace()/72**2)
    assert dist2==R(256,3537)
    assert s.expand((P*A).trace())==R(8192,131)
    assert 0<dist2<R(414,5184)
    print("Complement distance squared",dist2,"distance",s.sqrt(dist2).evalf(12))
# Original writer space and inherited projector invariance.
def sector(start,basis):
    blocks=[s.zeros(3) for _ in range(9)]
    for i,f in enumerate(basis):
        blocks[start+i]=f*s.sqrt(R(3,len(basis)))
    return s.Matrix.vstack(*blocks)
J=s.Matrix.hstack(sector(0,Fs),sector(1,Fa),sector(4,Fb))
assert J.shape==(27,9) and zero(J.H*J-s.eye(9))
Q0=J*J.H
for q in Q:
    L=J*s.kronecker_product(q,s.eye(3))/s.sqrt(72)
    assert zero((s.eye(27)-Q0)*L*L.H*Q0)
for i,j in [(0,1),(1,4),(4,9)]:
    Z=s.diag(*[int(i<=k//3<j) for k in range(27)])
    assert zero((s.eye(27)-Q0)*Z*Q0)
print("Occupied dimension 9. Full dimension 27. All seven projectors preserve occupied space.")
# Numerical construction check only. Use both signs of a real rotation inside
# a singular-vector basis to realize target overlap 59.
import numpy as np
def arr(A):return np.array(A.evalf(),complex)
def factor(A):
    d,W=np.linalg.eigh(arr(A))
    assert abs(d[0])<1e-10 and d[1]>0
    return W[:,1:]*np.sqrt(d[1:])
F,G=factor(U),factor(V)
L,d,Rh=np.linalg.svd(F.conj().T@G)
c=59/d.sum()
assert 0<c<1
def check(A,B):assert np.max(np.abs(A-B))<1e-10
def mat(X):return X.reshape(3,3)
def red(X):return X@X.conj().T
def env(X):return X.T@X.conj()
def stack(X):return np.column_stack([np.zeros(3),X])
channels=[]
for r in [1,-1]:
    b=r*np.sqrt(1-c*c)
    H=Rh.conj().T@np.array([[c,-b],[b,c]])@L.conj().T
    plus,minus=stack(F),stack(G@H)
    axis=np.zeros((3,3),complex)
    axis[:,0]=arr(x).ravel()/np.sqrt(65.5)
    W=np.stack([(plus+minus)/16,axis,(plus-minus)/(2*np.sqrt(5))],axis=2).reshape(9,3)
    check(W.conj().T@W,np.eye(3))
    outs=[mat(W@arr(q)) for q in Q]
    for o,target in zip(outs,[M,N,M,N]):check(red(o),arr(target))
    for i,A in enumerate((U,V)):
        h=env(outs[i])-env(outs[i+2])
        check(np.linalg.eigvalsh(h),np.array([-1,0,1])*np.sqrt(6*float((P*A).trace().expand())))
    channels.append(plus@minus.conj().T)
assert np.linalg.norm(channels[0]-channels[1])>1e-3
print("Numerical cross-check: two different 9 by 3 isometries, all outputs and complementary gaps verified.")
