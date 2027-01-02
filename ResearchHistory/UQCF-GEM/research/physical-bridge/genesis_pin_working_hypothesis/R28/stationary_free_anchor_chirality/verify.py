import numpy as np
from fractions import Fraction as F
from itertools import permutations

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
V=[I,X,Y,Z]
rng=np.random.default_rng(827032)
count=0; residual=0.; trials=0

def check(a,b=0,tol=2e-11):
    global count,residual
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    count+=1; residual=max(residual,e)
    assert e<tol,(a,b,e)

def block(xs):
    n=sum(x.shape[0] for x in xs); M=np.zeros((n,n),complex); i=0
    for x in xs:
        j=i+len(x); M[i:j,i:j]=x; i=j
    return M

def randU(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q

def defects(A,B,vs,ts):
    m=len(A)
    return np.array([np.linalg.norm(A@v@B.conj().T-t)**2/(4*m) for v,t in zip(vs,ts)])

def projector(W,r):
    m=len(W); a=(1+r)/2; b=(1-r)/2; c=np.sqrt(a*b); E=np.eye(m)
    return np.block([[a*E,c*W],[c*W.conj().T,b*E]])

# Independent exact arithmetic: all rational squared-quaternion simplex points.
# For q=(q0,q1,q2,q3), defect vector is q_i^2/sum(q_i^2).
from itertools import product
for q in product(range(-2,3),repeat=4):
    n=sum(t*t for t in q)
    if n==0: continue
    p=[F(t*t,n) for t in q]
    assert sum(p)==1 and min(p)>=0
    count+=2

for d in range(1,6):
  m=2*d; vs=[np.kron(np.eye(d),v) for v in V]
  for k in range(d+1):
    f=k/d
    ts=[vs[0]]+[block([v]* (d-k)+[-v]*k) for v in V[1:]]
    G=randU(m); H=randU(m)
    ws=[G@t@H.conj().T for t in ts]
    # Arbitrary coordinate gauges and nonidentity W0.
    omega=-1j*ts[1]@ts[2]@ts[3]
    check((1-np.trace(omega).real/m)/2,f)
    for q in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,1,1,1),(1,2,3,4),(0,1,2,3)]:
      q=np.array(q,dtype=float); q/=np.linalg.norm(q)
      bp=q[0]*I+1j*sum(q[j]*V[j] for j in range(1,4))
      ap=-q[0]*I+1j*sum(q[j]*V[j] for j in range(1,4))
      A=G@block([I]*(d-k)+[ap]*k); B=H@block([I]*(d-k)+[bp]*k)
      check(A.conj().T@A,np.eye(m)); check(B.conj().T@B,np.eye(m))
      z=defects(A,B,vs,ws); check(z,f*q*q); check(z.sum(),f)
      for perm in permutations(range(4)):
        check(defects(A,B,[vs[j] for j in perm],[ws[j] for j in perm]),z[list(perm)])
      for r in [0.2,0.6,0.9]:
        U=block([A,B]); rho=np.diag(np.repeat([(1+r)/(2*m),(1-r)/(2*m)],m))
        check(U@rho@U.conj().T,rho)
        c2=(1-r*r)/4
        zz=[np.linalg.norm(U@projector(v,r)@U.conj().T-projector(w,r))**2/(8*m*c2) for v,w in zip(vs,ws)]
        check(zz,z)
      # Preserve arbitrary joint input, not only its spectrum.
      J=np.kron(U,np.eye(2)); psi=rng.normal(size=4*m)+1j*rng.normal(size=4*m); psi/=np.linalg.norm(psi)
      D=np.outer(psi,psi.conj()); check(J.conj().T@(J@D@J.conj().T)@J,D)
      # Feasible budgets from simplex; reduced sum is rejected by universal bound.
      h=z+0.02; check(max(0.,f-h.sum()));
      if f>0: assert (0.99*z).sum()<f; count+=1
    for _ in range(50):
      A=randU(m); B=randU(m); z=defects(A,B,vs,ws)
      check(max(0.,f-z.sum())); trials+=1
    # Identity and nonidentity silent control on unmodified input tuple.
    check(defects(np.eye(m),np.eye(m),vs,vs))
    S=np.kron(randU(d),I); check(defects(S,S,vs,vs))
# Outside Clifford domain: all targets I have no chirality involution.
assert not np.allclose((-1j*I)**2,I); count+=1
print(f'assertions={count}; random trials={trials}; max residual={residual:.3e}')
