"""Post-plan diagnostics. Exact minor lower bounds and prefix checks."""
from itertools import product
from pathlib import Path
import hashlib,json
import numpy as np
for f,s in [('predictive_consumer.py','9ecbd92ccde7c8e60b245d5939551ed02e384ae0'),('atomic_actualization.py','3861dcad6b21d5f29a2888603fa94bb32e6d3c2c'),('record_dilation.py','2b722dc944b0c36361265fcdc6e37bc2d841067b')]:
    data=Path(f).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==s
from predictive_consumer import active_event_projectors
from atomic_actualization import minimal_face_path
from record_dilation import isometry_from_kraus
# Gaussian integers reduced mod 101 with i -> 10. Build conjugates BEFORE
# reduction. A nonzero minor here lifts to a nonzero complex minor.
def lower(rows):
    piv={}
    for row in rows:
        v=row%101
        for j in sorted(piv):
            v=(v-v[j]*piv[j])%101
        if v.any():
            j=int(np.flatnonzero(v)[0])
            piv[j]=v*pow(int(v[j]),-1,101)%101
    return len(piv)
I=np.eye(3,dtype=np.int64);x,u,z=I
vectors=[];system=[];free=[]
def wedge(v):
    a,b,c=v
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
for w in product([(0,0),(1,0),(0,1),(-1,0)],repeat=3):
    if not any(a or b for a,b in w):continue
    q,qstar=[np.array([a+s*10*b for a,b in w]) for s in (1,-1)]
    token=(6*np.outer(q,qstar)-(q@qstar)*I).ravel()
    for v in I:free.append(np.kron(token,v))
    # q in S permits carrier x,q and their superposition. When q
    # is orthogonal to x the output carrier can be arbitrary.
    ys=[x,q,q+x]
    if w[0]==(0,0):ys += [u,z,u+z,x+u,x+z]
    for v in ys:
        joint=np.kron(token,v)
        vectors.append(joint);system.extend(np.kron(wedge(v),joint))
ranks=[lower(t) for t in [vectors,system,free]]
assert ranks==[26,69,27],ranks
# Use the stock closure projections on the carrier. For q orthogonal
# to x a non-scalar prefix effect violates universal quiet preservation.
H=np.eye(3,dtype=complex);T=np.eye(27)
F=[H/np.sqrt(3),np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    E=np.outer(I[i],I[j]);F.extend([(E+E.T)/np.sqrt(2),1j*(E-E.T)/np.sqrt(2)])
F=np.asarray(F)
A=np.kron(np.diag([1.]+[0.]*8),H)
q=(u+1j*z)/np.sqrt(2);Q=np.outer(q,q.conj())
v=np.einsum('aij,ij->a',F.conj(),np.sqrt(4/3)*(Q-H/3)+H/(3*np.sqrt(3)))
init=np.kron(v[:,None],H)
N=scalar=carchecks=0;err=0.
for eta in (.25,.5,.75):
    k=(np.sqrt(1+2*eta)-np.sqrt(1-eta))**2/12
    V=isometry_from_kraus(tuple([np.sqrt(3*(1-3*k)+k)*F[0]]+[np.sqrt(k)*f for f in F[1:]]))
    B=V@V.conj().T
    for a,b in [(1,1),(1,0),(0,1),(.25,1),(1,.25),(.5,.75)]:
        start=(a*A+b*(T-A))@init
        c=a*np.sqrt(1-3*k+k/3)/3
        d=b*np.sqrt(4*k/3)
        for s in (.25,.5,1.):
            K,L=minimal_face_path(B,s)
            fx=(K@start).conj().T@(K@start)
            gap=np.vdot(q,fx@q).real-np.vdot(x,fx@x).real
            err=max(err,abs(gap-(2*s-s*s)*d*(2*c+d/3)))
            if b:assert gap>1e-10;N+=1
            else:assert np.ptp(np.linalg.eigvalsh(fx))<1e-12;scalar+=1
            for P in active_event_projectors():
                O=minimal_face_path(np.kron(np.eye(9),P),s)[0]@start
                assert np.ptp(np.linalg.eigvalsh(O.conj().T@O))>1e-10
                carchecks+=1
assert err<1e-12
print(json.dumps(dict(mod101_minor_lower_bounds=ranks,quiet_columns=len(vectors),constraint_rows=len(system),
    writer_nonscalar=N,writer_scalar=scalar,carrier_nonscalar=carchecks,max_gap_error=err),indent=2,sort_keys=True))
