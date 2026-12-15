"""Algebraic stationary-state diagnostic, no assumption of physical iteration."""
from contextlib import redirect_stdout
from io import StringIO
import numpy as np
with redirect_stdout(StringIO()):
    import repeat as r
    import capacity as c

def error(z):
    return np.max(np.abs(z))
def check(U,a,G,J,M):
    size=len(a)
    y=U@a
    assert abs(a@y)<1e-12 and error(U@J-M)<1e-12
    assert error(U.T@U-np.eye(size))<1e-12
    assert all(error(U@g-g@U)<1e-12 for g in G)
    assert error(U@np.outer(a,a)@U.T-np.outer(a,a))>.1
    # Cyclic subspace basis, with double reorthogonalization.
    basis=[a]
    while len(basis)<=size:
        v=U@basis[-1]
        for _ in range(2):
            for b in basis: v-=b*(b@v)
        if np.linalg.norm(v)<1e-11: break
        basis.append(v/np.linalg.norm(v))
    C=np.column_stack(basis)
    assert error(C.T@C-np.eye(len(basis)))<1e-11
    vals,small=np.linalg.eig(C.T@U@C)
    X=C@small
    assert len(vals)>=2 and error(X.conj().T@X-np.eye(len(vals)))<1e-10
    assert error(X@(X.conj().T@a)-a)<1e-10
    assert error(U@X-X*vals)<1e-10
    weights=[]
    for x in X.T:
        rho=np.outer(x,x.conj())
        assert error(U@rho@U.T-rho)<1e-10
        assert all(error(g@x-x)<1e-10 for g in G)
        w=abs(x.conj()@a)**2
        assert 1e-10<w<=.5+1e-10
        assert abs(w-abs(x.conj()@y)**2)<1e-10 and abs(w-abs(a@rho@y))<1e-10
        assert abs(w-(1-np.linalg.norm(J.T@x)**2))<1e-10 or 1-np.linalg.norm(J.T@x)**2>=w-1e-10
        weights.append(round(float(w),8))
    assert abs(sum(weights)-1)<1e-6
    return sorted(weights)
for size,angles,F,Q,a,G,J,M in [
    (27,[0,1/4,1/2],r.F,r.Q,r.A,r.G,r.ready,r.M),
    (36,[0,1/6,1/4,1/3,1/2],c.F,c.Q,c.A,c.P4,c.J,c.V)]:
    for frac in angles:
        cosine,sine=np.cos(np.pi*frac),np.sin(np.pi*frac)
        R=np.array([[cosine,-sine],[sine,cosine]])
        U=(np.eye(size)+F@(R-np.eye(2))@F.T)@Q
        weights=check(U,a,G,J,M)
        print('dimension',size,'angle/pi',round(frac,6),'stationary rays in cyclic sector',len(weights),'weights',weights)
# Post-hoc relational test in the earlier plus reflection.
a=r.A
y=r.Q@a
plus=(a+y)/np.sqrt(2)
minus=(a-y)/np.sqrt(2)
assert abs(plus@minus)<1e-12
def reductions(x):
    amplitudes=x.reshape(9,3)
    return amplitudes@amplitudes.conj().T, amplitudes.conj().T@amplitudes
for p,m in zip(reductions(plus),reductions(minus)):
    assert error(p-m)<1e-12
    assert abs(np.trace(p@p)-.5)<1e-12
for x,sign in ((plus,1),(minus,-1)):
    assert abs(x@r.Q@x-sign)<1e-12
    assert error(r.Q@np.outer(x,x)@r.Q.T-np.outer(x,x))<1e-12
print('orthogonal stationary pair, identical chart reductions, identical auxiliary reductions, both purities 1/2')
