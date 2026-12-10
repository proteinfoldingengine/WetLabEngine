"""Original-source one-use consumers and source-interface limits.

The joint retained projector and calls are supplied. This verifies a smaller
response target, not a native caller or compulsory interaction.
"""
from pathlib import Path
import hashlib
import itertools
import json
import sys
import numpy as np
import sympy as sp

HERE=Path(__file__).resolve().parent
inventory=json.loads((HERE/'source_inventory.json').read_text())
for row in inventory:
    data=(HERE/'source'/row['name']).read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert blob==row['sha'],(row['name'],blob)
sys.path.insert(0,str(HERE/'source'))
import record_dilation as rd
import atomic_actualization as aa
import julia_recurrence as jr
import defect_handoff as dh
import primitive_systemhood as ps

I3=sp.eye(3); I9=sp.eye(9)
zero=sp.zeros(9)
def simp(x): return x.applyfunc(sp.simplify)
def same(a,b):
    assert simp(a-b)==sp.zeros(*a.shape),(a,b)
def tr(x): return sp.simplify(sp.trace(x))
def partial_record(x):
    return sp.Matrix(3,3,lambda j,k:sum(x[3*r+j,3*r+k] for r in range(3)))
def npmat(x):return np.array(x.evalf(),dtype=complex)

V=sp.zeros(9,3); J=sp.zeros(9,3); E=sp.zeros(9)
for j in range(3):
    V[3*((j+1)%3)+j,j]=1/sp.sqrt(2)
    V[3*((j+2)%3)+j,j]=1/sp.sqrt(2)
    J[3*((j+1)%3)+j,j]=1/sp.sqrt(2)
    J[3*((j+2)%3)+j,j]=-1/sp.sqrt(2)
    E[3*j+j,3*j+j]=1
S=V*V.T; T=J*J.T; Q=S+T; P=S+E
same(S+T+E,I9)
H=sp.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
z=V*H*V.T
record_projections=[sp.kronecker_product(I3[:,i]*I3[:,i].T,I3) for i in range(3)]
tau=sum((r*z*r for r in record_projections),zero)
Z=(z+tau)/2
O=sp.Matrix([[0,0,0],[0,sp.Rational(1,4),-sp.Rational(1,6)],[0,-sp.Rational(1,6),sp.Rational(5,9)]])
def reading(x):return tr(O*partial_record(x))
assert reading(Z)==sp.Rational(485,3888)
assert tr(T*Z)==sp.Rational(1,4)
assert np.max(np.abs(npmat(V)-rd.isometry_from_kraus(rd.coordinate_plane_instrument())))<1e-14

strength=sp.symbols('s',real=True)
A=I9-strength*T
B_effect=(2*strength-strength**2)*T
same(A.T*A+B_effect,I9)
same(A*S,S)
# The unread native instrument preserves T weight and only dephases its boundary.
def native_formula(y,s):
    a=I9-s*T
    return simp(a*y*a+(2*s-s*s)*T*y*T)
expected_symbolic=simp(native_formula(Z,strength))
same(partial_record(expected_symbolic),sp.Matrix([
    [H[0,0],0,0],
    [0,H[1,1],(4-strength)*H[1,2]/8],
    [0,(4-strength)*H[2,1]/8,H[2,2]],
]))
assert tr(T*expected_symbolic)==sp.Rational(1,4)
assert reading(expected_symbolic)==(485-12*strength)/3888
same(native_formula(z,strength),z)

units=[]
for i,j in itertools.product(range(9),repeat=2):
    y=sp.zeros(9);y[i,j]=1;units.append(y)
quiet_units=[V[:,i]*V[:,j].T for i,j in itertools.product(range(3),repeat=2)]
perms=[]
for order in itertools.permutations(range(3)):
    p=sp.zeros(3)
    for old,new in enumerate(order):p[new,old]=1
    perms.append((order,sp.kronecker_product(p,p)))

face_results=[]
for s in [sp.Integer(0),sp.Rational(1,2),sp.Integer(1)]:
    native_ops=aa.minimal_face_path(npmat(P),float(s))
    error=0.0
    for unit in units:
        actual=rd.instrument_channel(native_ops,npmat(unit))
        error=max(error,float(np.max(np.abs(actual-npmat(native_formula(unit,s))))))
    assert error<2e-14,error
    for quiet in quiet_units:same(native_formula(quiet,s),quiet)
    for order,u in perms:
        same(u*T*u.T,T)
        # Exact invariant amplitudes imply full covariance on every input.
        same(u*(I9-s*T)*u.T,I9-s*T)
    out=native_formula(Z,s)
    kraus_rank=1 if s==0 else 2
    face_results.append({
        's':str(s),'g_equivalent_branch_weight_parameter':str(2*s-s*s),
        'source_matrix_units':81,'source_max_absolute_error':error,
        'quiet_logical_units_fixed':9,'simultaneous_permutations':6,
        'input_T_weight':'1/4','output_T_weight':str(tr(T*out)),
        'return_to_S_claimed':False,'flag_probability':str((2*s-s*s)/4),
        'carrier_offdiagonal':str(partial_record(out)[1,2]),
        'closure_readout':str(reading(out)),'minimal_kraus_rank':kraus_rank,
        'environment_available_or_call_derived':False,
    })

# The rank-six retained projector P factors into three corank-one projectors.
W=[J[:,j]*J[:,j].T for j in range(3)]
primitives=[I9-w for w in W]
for w in W:
    assert w.rank()==1
    same(w*w,w)
for p in primitives:
    assert p.rank()==8
    same(p*p,p)
for a,b in itertools.product(primitives,repeat=2):same(a*b,b*a)

def pinched(y): return simp(P*y*P+sum((w*y*w for w in W),zero))
pinch_out=pinched(Z)
assert reading(pinch_out)==sp.Rational(467,3888)
assert partial_record(pinch_out)[1,2]==-sp.Rational(5,216)
assert tr(T*pinch_out)==sp.Rational(1,4)
for quiet in quiet_units:same(pinched(quiet),quiet)
for order,u in perms:same(u*pinch_out*u.T,pinched(u*Z*u.T))

sequence_checks=[]
for order in itertools.permutations(range(3)):
    kept=I9
    for j in order:kept=primitives[j]*kept
    same(kept,P)
    max_error=0.0
    for unit in units:
        actual=np.zeros((9,9),complex)
        for bits in itertools.product([0,1],repeat=3):
            history=[primitives[j] if bit==0 else W[j] for j,bit in zip(order,bits)]
            # Original helper executes the supplied history. No branch is discarded.
            actual+=ps.sequential_unnormalized(npmat(unit),[npmat(p) for p in history])
        max_error=max(max_error,float(np.max(np.abs(actual-npmat(pinched(unit))))))
    assert max_error<2e-14,max_error
    sequence_checks.append({'order':list(order),'all_outcome_histories':8,
                            'matrix_units':81,'source_max_absolute_error':max_error})

# This is the full unnormalized retained branch, kept distinct from the unread map.
retained=P*Z*P
assert tr(retained)==sp.Rational(3,4)
assert reading(retained/tr(retained))==sp.Rational(53,432)

# Literal original API checks. These reject a rectangular reverse-writer input,
# but the square projection S is accepted by the Julia constructor.
rejections=[]
def reject(name,fn):
    try:fn()
    except (ValueError,np.linalg.LinAlgError) as exc:
        rejections.append({'input':name,'exception_type':type(exc).__name__,'message':str(exc)})
    else:raise AssertionError('Expected interface/domain rejection '+name)
reject('julia_unitary(V_dagger)',lambda:jr.julia_unitary(npmat(V.T)))
reject('common_transport_complement(S)',lambda:dh.common_transport_complement(npmat(S)))
julia=jr.julia_unitary(npmat(S))
assert julia.shape==(18,18)
assert np.max(np.abs(julia.conj().T@julia-np.eye(18)))<2e-13
first=julia[:9,:9];second=julia[9:,:9]
assert np.max(np.abs(first-npmat(S)))<2e-13
assert np.max(np.abs(second-npmat(I9-S)))<2e-8
flag_on_Q=simp(Q*(I9-S)*Q)
same(flag_on_Q,T)
assert tr(flag_on_Q*Z)==sp.Rational(1,4)

# If a definite labelled exclusion state is also quiet, all these positive
# consumers fail that broader requirement. The first projector shows it.
label=sp.zeros(9);label[3,3]=1 # |record1,carrier0><...|
assert tr(T*label)==sp.Rational(1,2)
assert native_formula(label,sp.Integer(1))!=label
assert pinched(label)!=label

result={
 'all_assertions_passed':True,
 'source_files_verified':len(inventory),
 'source_commit':'33710b92f7d89e6bdc73c31d49f0fe50c6010c38',
 'symbolic_original_instrument_channel':'Lambda_s(Y)=(I-sT)Y(I-sT)+(2s-s^2)TYT',
 'symbolic_carrier_offdiagonal':'(4-s) H_12 / 8',
 'symbolic_closure_readout':'(485-12s)/3888',
 'symbolic_T_weight':'1/4',
 'face_path_controls':face_results,
 'corank_one_retained_projectors':3,
 'each_retained_rank':8,
 'composite_retained_rank':6,
 'all_outcome_sequence_checks':sequence_checks,
 'all_outcome_sequence_T_weight':'1/4',
 'all_outcome_sequence_carrier_offdiagonal':'-5/216',
 'all_outcome_sequence_closure':'467/3888',
 'retained_branch_success_probability':'3/4',
 'retained_branch_normalized_closure':'53/432',
 'unread_and_selected_channels_distinguished':True,
 'original_interface_rejections':rejections,
 'square_projection_Julia_dimension':18,
 'square_projection_Julia_flag_effect_on_Q':'T',
 'square_projection_Julia_T_weight_changed':False,
 'larger_definite_labelled_quiet_family_preserved':False,
 'projector_acquisition_derived':False,
 'native_caller_found':False,
 'scope':'New supplied diagnostic composition of unchanged constructors; no autonomous rule claimed',
}
(HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
