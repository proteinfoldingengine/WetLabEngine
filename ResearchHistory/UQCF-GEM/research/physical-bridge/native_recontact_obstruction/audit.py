"""Recontact tests from pinned Genesis writer equations; no stock runtime claim."""
import json
import numpy as np
from math import sqrt
rng=np.random.default_rng(20261213)
checks=0; residual=0.
def ck(a,b,tol=2e-10):
    global checks,residual
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    checks+=1; residual=max(residual,err); assert err<tol,err

def dag(a): return a.conj().T
# Equations from event_commutant_handoff.py at 33710b92..., blob 69d7dda...
def psqrt(a):
    vals,vecs=np.linalg.eigh((a+dag(a))/2)
    assert min(vals)>-1e-12
    return (vecs*np.sqrt(np.maximum(vals,0)))@dag(vecs)
M=np.array([[.5,-1/3],[0.,2/3]],complex); I=np.eye(2)
Q=M@np.linalg.inv(psqrt(dag(M)@M))
W=np.block([[psqrt(I-M@dag(M)), M],[-Q@dag(M), Q@psqrt(I-dag(M)@M)]])
ck(dag(W)@W,np.eye(4)); B=W[:2,2:]; C=W[2:,:2]; ck(B,M)
lo,hi=(29-sqrt(265))/72,(29+sqrt(265))/72
ck(np.linalg.eigvalsh(dag(B)@B),[lo,hi]); ck(np.linalg.eigvalsh(dag(C)@C),[lo,hi])
F=sqrt(lo)*np.linalg.inv(C); ck(F@C,sqrt(lo)*I); ck(np.linalg.norm(F,2),1)
P=np.diag([1,1,0,0]); comm=float(np.linalg.norm(W@P-P@W)); ck(comm,sqrt(29/18))
# A single common local writer on two record blocks, with supplied target.
def global_writer(j):
    G=np.eye(6,dtype=complex); idx=[2*j,2*j+1,4,5]; G[np.ix_(idx,idx)]=W; return G
W0,W1=global_writer(0),global_writer(1); P0=np.diag([1,1,0,0,0,0]); P1=np.diag([0,0,1,1,0,0]); PA=np.diag([0,0,0,0,1,1]); ck(W1@P0,P0); ck(W0@P1,P1)
S=np.eye(6)[[2,3,0,1,4,5]]; ck(S@W0@S.T,W1)
# Previous first record stays intact with fresh-target call, but can feed active under same-target call.
for _ in range(256):
    v=rng.normal(size=2)+1j*rng.normal(size=2); v/=np.linalg.norm(v)
    a=np.r_[v,np.zeros(4)]; out=W0@a; p=float(np.linalg.norm(out[4:])**2)
    assert lo-1e-12<=p<=hi+1e-12
    ck(F@out[4:],sqrt(lo)*v); ck(W1@a,a)
    # prior genuine first write from active; target is the only changed input in second call
    init=np.r_[np.zeros(4),v]; first=W0@init
    ck((W1@first)[:2],first[:2]); ck((W0@first)[2:4],0)
# Stopped receiver coherent isometry from explicit archived equations (PR365).
z,x,u=np.eye(3); Pj=lambda a: np.outer(a,a)/np.dot(a,a)
I3=np.eye(3); p0,p1,p2=[I3-Pj(v) for v in (z,z+x,z+x+u)]
ks=[I3-p0,(I3-p1)@p0,(I3-p2)@p1@p0,(I3-p0)@p2@p1@p0,p0@p2@p1@p0]
V=np.vstack(ks); J=np.vstack([I3,np.zeros((12,3))]); ck(dag(V)@V,I3); ck(dag(J)@V,Pj(z))
E=J[:,1:]; H=V[:,1:]; ck(dag(E)@H,np.zeros((2,2))); ck(dag(E)@E,np.eye(2)); ck(dag(H)@H,np.eye(2))
U2=np.eye(15)-E@dag(E)-H@dag(H)+E@dag(H)+H@dag(E)
ck(dag(U2)@U2,np.eye(15)); ck(U2@J,V); ck(U2@U2,np.eye(15))
# A second completion keeps x/u's information in the record on the second call.
# Select two record modes with carrier z orthogonal to all of J and V.
Z=np.kron(np.eye(5),z[:,None]); _,s,vh=np.linalg.svd(np.vstack([dag(J)@Z,dag(V)@Z]),full_matrices=True)
G=Z@dag(vh)[ :,np.count_nonzero(s>1e-12):][:,:2]
ck(dag(G)@G,np.eye(2)); ck(dag(G)@J,np.zeros((2,3))); ck(dag(G)@V,np.zeros((2,3)))
U3=np.eye(15)-E@dag(E)-H@dag(H)-G@dag(G)+H@dag(E)+G@dag(H)+E@dag(G)
ck(dag(U3)@U3,np.eye(15)); ck(U3@J,V); ck(np.linalg.matrix_power(U3,3),np.eye(15))

def tr_carrier(v):
    a=v.reshape(5,3); return a.T@a.conj()
def td(a,b):return float(np.sum(abs(np.linalg.eigvalsh(a-b)))/2)
plus=(z+x)/sqrt(2); minus=(z-x)/sqrt(2)
def trace_curve(U,n):
    a,b=J@plus,J@minus; r=[]
    for _ in range(n+1):
        r.append(td(tr_carrier(a),tr_carrier(b))); a,b=U@a,U@b
    return r
c2=trace_curve(U2,4); c3=trace_curve(U3,4); ck(c2,[1,0,1,0,1]); ck(c3,[1,0,0,1,0])
for _ in range(256):
    # Unknown qutrit and untouched reference, including entanglement.
    v=rng.normal(size=9)+1j*rng.normal(size=9); v/=np.linalg.norm(v)
    a=np.kron(J,np.eye(3))@v; b=np.kron(V,np.eye(3))@v
    ck(np.kron(U2,np.eye(3))@a,b); ck(np.kron(U3,np.eye(3))@a,b)
    ck(np.kron(U2@U2,np.eye(3))@a,a); ck(np.kron(np.linalg.matrix_power(U3,3),np.eye(3))@a,a)
    # complete first-call instrument incl every labelled branch, not just reduced state
    ck((np.kron(U2,np.eye(3))@a).reshape(5,9),(np.kron(U3,np.eye(3))@a).reshape(5,9))
# finite recurrence of the *unchanged* W, not a newly authored inverse
best=(1,float('inf')); curr=np.eye(4,dtype=complex)
for n in range(1,100001):
    curr=W@curr; err=float(np.linalg.norm(curr-np.eye(4),2))
    if err<best[1]: best=(n,err)
print(json.dumps(dict(checks=checks,max_residual=residual,record_to_active_probability_bounds=[lo,hi],forward_reverse_transfer_singular_values=np.sqrt([lo,hi]).tolist(),uniform_exact_recovery_success=lo,commutator_frobenius=comm,record_fresh_target_commutator=float(np.linalg.norm(W1@P0-P0@W1)),same_writer_best_recurrence={'max_calls':100000,'calls':best[0],'operator_norm_error':best[1]},stopped_completion_two_call_carrier_phase_distance=c2,stopped_completion_three_call_carrier_phase_distance=c3,stopped_first_call_matches_full_isometry=True,random_trials_each_family=256,source_scope='reconstructed pinned equations, not original runtime'),indent=2,sort_keys=True))
