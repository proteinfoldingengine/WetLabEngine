"""Archived branch update + event-overlap reader; conditional reference audit."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,json,math
import numpy as np
import branch_order as B
import event_geometry as G
PINS={'branch_order.py':'6f089b7ff2e64a78abed41bf78af42c6307a8f82','event_geometry.py':'c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f'}
for name,sha in PINS.items():
    raw=Path(__file__).with_name(name).read_bytes()
    assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
I=np.eye(3,dtype=complex)
Q=[G.projector(v) for v in ((1,0,0),(1,1,0),(1,1,1))];P=[I-q for q in Q]
words=((0,1,2,1,0),(0,1,0,2,0))
old=[B.branch_update(I/3,[P[i] for i in w]) for w in words]
a,b=[r for _,r in old]
assert all(abs(w-25/108)<1e-12 for w,r in old)
assert np.allclose(a,np.diag([0,9/25,16/25])) and np.allclose(b,[[0,0,0],[0,8/25,-2/5],[0,-2/5,17/25]])

def exact_moments(x):
    # density 3/2*(1-t)*[(1+x)+(1-3*x)t]
    c=[F(3,2)*(1+x),-6*x,F(-3,2)*(1-3*x)]
    primitive=lambda t:sum(v*t**(j+1)/F(j+1) for j,v in enumerate(c))
    assert primitive(F(1))==1
    mean=sum(v/F(j+2) for j,v in enumerate(c))
    assert mean==(3-x)/8
    return mean,1-primitive(F(1,3))

def basis(q):
    w,v=np.linalg.eigh(q);return np.column_stack((v[:,-1],v[:,:2]))

def quadrature(q,states):
    # Haar complex ray: t~Beta(1,2), conditional u~Uniform, two independent phases.
    # Split at the exact crossing; Gauss quadrature integrates the marginalized polynomial.
    x,w=np.polynomial.legendre.leggauss(4);u=(x+1)/2;uw=w/2
    U=basis(q);tot=np.zeros((2,3));calls=0
    for low,high in ((0.,1/3),(1/3,1.)):
        for t,tw in zip(low+(x+1)*(high-low)/2,w*(high-low)/2):
            for v,vw in zip(u,uw):
                for i,j in product(range(4),repeat=2):
                    n=U@np.array([math.sqrt(t),math.sqrt((1-t)*v)*1j**i,math.sqrt((1-t)*(1-v))*1j**j]);ref=G.projector(n)
                    z=G.overlap(q,ref);assert abs(z-t)<1e-12
                    mass=tw*vw*2*(1-t)/16
                    for k,r in enumerate(states):
                        prob,out=B.branch_update(r,[I-ref]);calls+=1
                        assert abs(prob-(1-np.trace(ref@r).real))<1e-12
                        assert abs(np.trace(out)-1)<1e-12
                        p=1.5*prob*mass;tot[k]+=[p,p*z,p*int(z>1/3)]
    return tot,calls
rows=[];calls=0
for i,q in enumerate(Q):
    alpha=[F(float(G.overlap(q,r))).limit_denominator(10000) for r in (a,b)]
    expected=[exact_moments(x) for x in alpha]
    ans,n=quadrature(q,(a,b));calls+=n
    assert np.max(abs(ans-np.array([[1,*map(float,v)] for v in expected])))<1e-12
    tv=F(2,9)*abs(alpha[0]-alpha[1]);assert abs(expected[0][1]-expected[1][1])==tv
    rows.append(dict(reference=i,common_prefix=i in (0,1),expectation=[str(x) for x in alpha],mean_overlap=[str(x[0]) for x in expected],upper_tail=[str(x[1]) for x in expected],tv=str(tv),quadrature=ans.tolist()))
assert [r['tv'] for r in rows]==['0','1/225','8/135']
# Shared two-ray stabilizer twirl removes phase contrast on common P0 plane.
# Any reference-invariant effect sees only this twirl. This is a diagnostic bound, not a stock read.
U=np.diag([1,1,-1]);ta=(a+U@a@U.conj().T)/2;tb=(b+U@b@U.conj().T)/2
D=lambda x,y:sum(abs(np.linalg.eigvalsh(x-y)))/2
assert abs(D(ta,tb)-1/25)<1e-12
# Self-selected eigenray isn't a fixed affine instrument. Both states have full rank on the same plane.
def principal(r):
    _,v=np.linalg.eigh(r);return G.projector(v[:,-1])
qa,qb,qm=map(principal,(a,b,(a+b)/2));assert D(qa,qb)>0.1
err=float(np.linalg.norm(qm-(qa+qb)/2));assert err>1e-3
# Simultaneous representation rotations of states and old/new event projectors.
rng=np.random.default_rng(91);rot=0;maxerr=0.
for _ in range(12):
    X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));V,_=np.linalg.qr(X)
    for q,qnext,r in product(Q,Q,(a,b)):
        prob,out=B.branch_update(r,[I-qnext]);p2,o2=B.branch_update(V@r@V.conj().T,[V@(I-qnext)@V.conj().T]);rot+=1
        e=max(abs(prob-p2),np.linalg.norm(o2-V@out@V.conj().T),abs(G.overlap(q,qnext)-G.overlap(V@q@V.conj().T,V@qnext@V.conj().T)))
        maxerr=max(maxerr,float(e));assert e<1e-10
result=dict(pins=PINS,words=words,reference_rows=rows,stock_quadrature_calls=calls,rotation_comparisons=rot,max_covariance_error=maxerr,common_prefix_twirl_trace_distance='1/25',common_prefix_twirl_whole_named_law_tv='1/100',self_reference_affine_residual=err,self_reference_note='Both states full rank on identical plane; any positive effect zero for one has zero for both. No exact unambiguous single-copy state-dependent eigenreference output.',scope='Original branch_update and event_geometry.overlap hash-verified and executed. Haar overlap reduction analytical, quadrature diagnostic; no inherited caller retains past ray or performs this postprocessing. Selected histories and reference access supplied, no separate receiver or native quiet pass.',native_bridge_status='NOT_DERIVED',gemini_called=False)
print(json.dumps(result,indent=2,sort_keys=True))
