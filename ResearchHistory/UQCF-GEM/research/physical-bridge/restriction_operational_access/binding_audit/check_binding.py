"""Independent audit, exact reconstruction plus unchanged archived NumPy source.

Retrospective calculation. The 9D binding and invocation are supplied here.
"""
from __future__ import annotations
import itertools, json, hashlib
from pathlib import Path
import numpy as np
import sympy as s
import predictive_consumer as native

native_bytes=Path(native.__file__).read_bytes()
native_blob_hash=hashlib.sha1(b'blob '+str(len(native_bytes)).encode()+b'\0'+native_bytes).hexdigest()
assert native_blob_hash=='9ecbd92ccde7c8e60b245d5939551ed02e384ae0', native_blob_hash

def simp(m):
    return m.applyfunc(s.simplify)

def assert_eq(a,b):
    assert simp(a-b)==s.zeros(*a.shape), simp(a-b)

def tr(m):
    return s.simplify(s.trace(m))

eye=s.eye(9)
e=[eye[:,i] for i in range(9)]
vs=[]; ws=[]; xs=[]; bs=[]
for j in range(3):
    v=(e[3*((j+1)%3)+j]+e[3*((j+2)%3)+j])/s.sqrt(2)
    w=(e[3*((j+1)%3)+j]-e[3*((j+2)%3)+j])/s.sqrt(2)
    x=e[3*j+j]
    vs.append(v); ws.append(w); xs.append(x)
    bs.append(s.Matrix.hstack(v,w,x))
V=s.Matrix.hstack(*vs); J=s.Matrix.hstack(*ws); X=s.Matrix.hstack(*xs)
S=V*V.T; T=J*J.T; E=X*X.T; Q=S+T
assert_eq(S+T+E,eye)
assert_eq(V.T*V,s.eye(3)); assert_eq(J.T*J,s.eye(3))
assert_eq(V.T*J,s.zeros(3))

# Exact alternative Gram factor of the very same archived defect matrix.
# D=I-M^T M=[[3/4,1/6],[1/6,4/9]], with rows r1,r2 below.
M=s.Matrix([[s.Rational(1,2),-s.Rational(1,3)],[0,s.Rational(2,3)]])
delta=s.eye(2)-M.T*M
rows=s.Matrix([[s.sqrt(3)/2,1/(3*s.sqrt(3))],[0,s.sqrt(11)/s.sqrt(27)]])
assert_eq(rows.T*rows,delta)
k0=s.diag(1,1,1); k0[1:,1:]=M
ks=[k0]
for i in range(2):
    k=s.zeros(3); k[0,1:]=rows[i,:]; ks.append(k)
Ks=[simp(sum((b*k*b.T for b in bs),s.zeros(9))) for k in ks]
assert_eq(sum((k.T*k for k in Ks),s.zeros(9)),eye)
def ch(z,operators=Ks):
    return simp(sum((k*z*k.T for k in operators),s.zeros(9)))
def dephase_R(z):
    out=s.zeros(9)
    for j in range(3):
        p=s.diag(*[int(i//3==j) for i in range(9)])
        out+=p*z*p
    return simp(out)
def ptr_R(z):
    return s.Matrix(3,3,lambda i,j:sum(z[3*k+i,3*k+j] for k in range(3)))
def ptr_C(z):
    return s.Matrix(3,3,lambda i,j:sum(z[3*i+k,3*j+k] for k in range(3)))

A=S+T/2
L=V*J.T
B=s.sqrt(3)*L/2
assert_eq(Ks[0]*Q,A)
assert_eq(sum((Q*k.T*k*Q for k in Ks[1:]),s.zeros(9)),3*T/4)
assert all(simp((eye-Q)*k*Q)==s.zeros(9) for k in Ks)
for a,b in itertools.product(range(3),repeat=2):
    logical=s.zeros(3); logical[a,b]=1
    assert_eq(ch(V*logical*V.T),V*logical*V.T)
for a,b in itertools.product(range(6),repeat=2):
    W=s.Matrix.hstack(V,J)
    inp=W[:,a]*W[:,b].T
    assert_eq(ch(inp),A*inp*A.T+B*inp*B.T)

H=s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
z=V*H*V.T
disturbed=(z+dephase_R(z))/2
out=ch(disturbed)
assert tr(T*disturbed)==s.Rational(1,4)
assert tr(T*out)==s.Rational(1,16)
assert tr(3*T*disturbed/4)==s.Rational(3,16)
assert tr(3*T*z/4)==0

# Resolve the carrier coordinate as part of the channel environment.
resolved=[simp(b*k*b.T) for b in bs for k in ks]
resolved_quiet=ch(z,resolved)
resolved_dist=ch(disturbed,resolved)
assert_eq(ptr_R(resolved_quiet),s.diag(*list(H.diagonal())))
assert tr(T*resolved_dist)==s.Rational(1,16)
qdiff=resolved_quiet-z
quiet_td=sum(abs(ev)*mult for ev,mult in qdiff.eigenvals().items())/2

# Simultaneous permutations. Q-restricted channel remains covariant,
# while the chosen extension to the forbidden E sector is not.
permutation_results=[]
for p in itertools.permutations(range(3)):
    perm=s.zeros(3)
    for old,new in enumerate(p): perm[new,old]=1
    U=s.kronecker_product(perm,perm)
    qerror=0
    W=s.Matrix.hstack(V,J)
    for a,b in itertools.product(range(6),repeat=2):
        inp=W[:,a]*W[:,b].T
        diff=simp(ch(U*inp*U.T)-U*ch(inp)*U.T)
        qerror+=int(diff!=s.zeros(9))
    witness=xs[0]*xs[0].T
    ediff=simp(ch(U*witness*U.T)-U*ch(witness)*U.T)
    ediff_norm_sq=tr(ediff.T*ediff)
    permutation_results.append({'permutation':p,'Q_bad_matrix_units':qerror,'E_witness_Frobenius_sq':str(ediff_norm_sq)})
    assert qerror==0

# Phase choices of the complementary rays leave S,T unchanged but can
# alter the return of off-diagonal T coherences.
D=s.diag(1,1,-1)
L_phase=V*D*J.T
out_phase=simp(A*disturbed*A.T+s.Rational(3,4)*L_phase*disturbed*L_phase.T)
assert tr(T*out_phase)==s.Rational(1,16)
assert_eq(V*V.T,S); assert_eq(J*D*D.T*J.T,T)
phase_difference=simp(ptr_R(out_phase)-ptr_R(out))

# Run the unchanged original source, then compare its full 9D superoperator
# against the independent exact Gram factor. Agreement is Kraus-basis invariant.
bn=[np.array(b.evalf(),dtype=complex) for b in bs]
nk=native.qutrit_absorbing_channel_kraus(native.closure_contraction())
nK=[sum((b@k@b.conj().T for b in bn),np.zeros((9,9),complex)) for k in nk]
numeric_errors=[]
for a,b in itertools.product(range(9),repeat=2):
    inp=s.zeros(9); inp[a,b]=1
    expected=np.array(ch(inp).evalf(),dtype=complex)
    actual=native.apply_channel(tuple(nK),np.array(inp,dtype=complex))
    numeric_errors.append(float(np.max(np.abs(actual-expected))))
maxerr=max(numeric_errors)
assert maxerr<2e-14, maxerr

# Recording j on loss branches only still fixes every quiet input.
# The survival branch is retained coherently, so this differs from routing
# the entire input through classical j as in the failure control above.
jump_resolved=[A,*[s.sqrt(3)*v*w.T/2 for v,w in zip(vs,ws)]]
assert_eq(sum((k.T*k for k in jump_resolved),s.zeros(9)),Q)
full_jump_resolved=[Ks[0],*[simp(b*k*b.T) for b in bs for k in ks[1:]]]
assert_eq(sum((k.T*k for k in full_jump_resolved),s.zeros(9)),eye)
for a,b in itertools.product(range(3),repeat=2):
    logical=s.zeros(3); logical[a,b]=1
    assert_eq(ch(V*logical*V.T,jump_resolved),V*logical*V.T)
jump_resolved_out=ch(disturbed,jump_resolved)
assert_eq(jump_resolved_out,ch(disturbed,full_jump_resolved))
assert tr(T*jump_resolved_out)==s.Rational(1,16)
assert ptr_R(jump_resolved_out)[1,2]==-s.Rational(25,864)
observable=s.Matrix([[0,0,0],[0,s.Rational(1,4),-s.Rational(1,6)],[0,-s.Rational(1,6),s.Rational(5,9)]])

result={
 'source_blob_sha':'9ecbd92ccde7c8e60b245d5939551ed02e384ae0',
 'source_blob_sha_verified_from_local_bytes':native_blob_hash,
 'source_frozen_commit':'33710b92f7d89e6bdc73c31d49f0fe50c6010c38',
 'exact_Q_matrix_units':36,
 'exact_quiet_matrix_units':9,
 'original_source_numeric_full_matrix_units':81,
 'max_original_source_comparison_error':maxerr,
 'deficit_before':str(tr(T*disturbed)),
 'quiet_joint_rank':z.rank(),
 'disturbed_joint_rank':disturbed.rank(),
 'quiet_carrier':str(ptr_R(z)),
 'quiet_record':str(ptr_C(z)),
 'deficit_after':str(tr(T*out)),
 'jump_probability_disturbed':str(tr(3*T*disturbed/4)),
 'carrier_before':str(ptr_R(disturbed)),
 'carrier_after':str(ptr_R(out)),
 'closure_probability_before':str(tr(observable*ptr_R(disturbed))),
 'closure_probability_after':str(tr(observable*ptr_R(out))),
 'record_before':str(ptr_C(disturbed)),
 'record_after':str(ptr_C(out)),
 'route_resolved_quiet_trace_distance':str(quiet_td),
 'route_resolved_disturbed_deficit':str(tr(T*resolved_dist)),
 'permutation_tests':permutation_results,
 'phase_changed_carrier_difference':str(phase_difference),
 'phase_changed_deficit':str(tr(T*out_phase)),
 'phase_changed_closure_probability':str(tr(observable*ptr_R(out_phase))),
 'loss_only_coordinate_resolution_quiet_fixed':True,
 'loss_only_coordinate_resolution_deficit':str(tr(T*jump_resolved_out)),
 'loss_only_coordinate_resolution_carrier':str(ptr_R(jump_resolved_out)),
 'loss_only_coordinate_resolution_closure_probability':str(tr(observable*ptr_R(jump_resolved_out))),
 'common_loss_restricted_Kraus_rank':s.Matrix.hstack(*[k.reshape(81,1) for k in [A,B]]).rank(),
 'resolved_loss_restricted_Kraus_rank':s.Matrix.hstack(*[k.reshape(81,1) for k in jump_resolved]).rank(),
 'resolved_loss_full_Kraus_rank':s.Matrix.hstack(*[k.reshape(81,1) for k in full_jump_resolved]).rank(),
 'all_assertions_passed':True,
}
Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
