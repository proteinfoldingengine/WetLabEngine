"""Interpose an archived binary event between two coordinate writers.

Retrospective exact audit and original-module comparison. The sequence, tensor
placement, retained two record slots, and invocation are supplied by this test.
No autonomous coupling or native sign-sector reader is claimed.
"""
from pathlib import Path
import hashlib
import itertools
import json
import numpy as np
import sympy as s
import record_dilation as writer
import predictive_consumer as consumer

HERE = Path(__file__).resolve().parent
PINS = {
    'record_dilation.py': '2b722dc944b0c36361265fcdc6e37bc2d841067b',
    'predictive_consumer.py': '9ecbd92ccde7c8e60b245d5939551ed02e384ae0',
}
for filename, sha in PINS.items():
    b = (HERE/filename).read_bytes()
    actual = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert actual == sha, (filename, actual)

def clean(x):
    return x.applyfunc(s.simplify)

def same(a,b):
    assert clean(a-b) == s.zeros(*a.shape), clean(a-b)

def tr(x):
    return s.simplify(s.trace(x))

I=s.eye(3)
E=[I[:,i]*I[:,i].T for i in range(3)]
K=[(I-e)/s.sqrt(2) for e in E]
V=s.Matrix.vstack(*K)
u=s.ones(3,1)/s.sqrt(3)
normals=[I[:,0],(I[:,0]+I[:,1])/s.sqrt(2),u]
P=[I-n*n.T for n in normals]
C=s.Matrix([[0,1,-1],[-1,0,1],[1,-1,0]])
a=C.reshape(9,1)/s.sqrt(6)
sign_projector=a*a.T
extract=s.kronecker_product(a.T,I)
same(a.T*a,s.ones(1))

def sequential(mid):
    # Basis order R1,R2,C. This equals vstack(K_k mid K_i) in i,k order.
    return clean(s.kronecker_product(I,V)*s.kronecker_product(I,mid)*V)

def sign_amplitude(mid):
    return clean(extract*sequential(mid))

H=s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
states={'unbiased':I/3,'archived_H':H}
native_V=writer.isometry_from_kraus(writer.coordinate_plane_instrument())
native_P=consumer.active_event_projectors()
native_I=np.eye(3,dtype=complex)

def native_seq(mid):
    return np.kron(native_I,native_V) @ np.kron(native_I,mid) @ native_V

no_event=sequential(I)
same(sign_amplitude(I),s.zeros(3))
swap=s.zeros(27)
for i,k,j in itertools.product(range(3),repeat=3):
    swap[9*k+3*i+j,9*i+3*k+j]=1
same(swap*no_event,no_event)

expected_probs = [
    {'unbiased':s.Rational(0),'archived_H':s.Rational(0)},
    {'unbiased':s.Rational(1,72),'archived_H':s.Rational(23,1296)},
    {'unbiased':s.Rational(1,54),'archived_H':s.Rational(29,1458)},
]
first_match=sum((s.kronecker_product(e,I,e) for e in E),s.zeros(27))
second_match=sum((s.kronecker_product(I,e,e) for e in E),s.zeros(27))
expected_first_matches=[
    {'unbiased':s.Rational(0),'archived_H':s.Rational(0)},
    {'unbiased':s.Rational(1,6),'archived_H':s.Rational(23,108)},
    {'unbiased':s.Rational(2,9),'archived_H':s.Rational(50,243)},
]
cases=[]
for index,p in enumerate(P):
    q=I-p
    wp,wq=sequential(p),sequential(q)
    fp,fq=sign_amplitude(p),sign_amplitude(q)
    same(fp,-fq)
    same(wp.T*wp+wq.T*wq,I)
    effect=clean(fp.T*fp+fq.T*fq)
    nz=native_seq(native_P[index]); na=native_seq(native_I-native_P[index])
    unit_errors=[]
    sign_errors=[]
    for i,j in itertools.product(range(3),repeat=2):
        unit=s.zeros(3); unit[i,j]=1
        exact=wp*unit*wp.T+wq*unit*wq.T
        numeric=nz@np.array(unit,dtype=complex)@nz.conj().T+na@np.array(unit,dtype=complex)@na.conj().T
        unit_errors.append({'unit':[i,j], 'max_absolute_error':float(np.max(np.abs(numeric-np.array(exact.evalf(),dtype=complex))))})
        nextract=np.array(extract.evalf(),dtype=complex)
        actual_sign=nextract@numeric@nextract.conj().T
        exact_sign=fp*unit*fp.T+fq*unit*fq.T
        sign_errors.append(float(np.max(np.abs(actual_sign-np.array(exact_sign.evalf(),dtype=complex)))))
    assert max(x['max_absolute_error'] for x in unit_errors)<2e-14
    assert max(sign_errors)<2e-14
    populations={}
    for name,rho in states.items():
        pp,pq=tr(fp*rho*fp.T),tr(fq*rho*fq.T)
        assert pp==pq
        assert pp+pq==expected_probs[index][name]
        output=wp*rho*wp.T+wq*rho*wq.T
        assert tr(output)==1
        assert tr(s.kronecker_product(sign_projector,I)*output)==pp+pq
        match1=tr(first_match*output)
        match2=tr(second_match*output)
        assert match1==expected_first_matches[index][name]
        assert match2==0
        populations[name]={
            'sign_probability':str(pp+pq),
            'unnormalized_branch_sign_weights':[str(pp),str(pq)],
            'middle_branch_weights':[str(tr(wp*rho*wp.T)),str(tr(wq*rho*wq.T))],
            'output_trace':str(tr(output)),
            'old_record_carrier_matching_weight':str(match1),
            'new_record_carrier_matching_weight':str(match2),
        }
    cases.append({'middle_event':'P'+str(index),
        'sign_effect':str(effect),'sign_amplitude_P':str(fp),
        'sign_amplitude_complement':str(fq),'sign_amplitude_rank':fp.rank(),
        'populations':populations,
        'original_source_matrix_unit_comparisons':unit_errors,
        'max_sign_state_comparison_error':max(sign_errors)})

# Full binary uniform event has the exact effect P2/36.
fp=sign_amplitude(P[2]); fq=sign_amplitude(I-P[2])
same(fq,C.T/(6*s.sqrt(6)))
same(fp,-fq)
same(fp.T*fp+fq.T*fq,P[2]/36)
same(fp*u,s.zeros(3,1))

# All-six-label test. Uniform-axis event intertwines the simultaneous action
# without changing its axis. The other events are tested with their axes
# transported by the same permutation, so an axis selection is not concealed.
perm_results=[]
for perm in itertools.permutations(range(3)):
    U=s.zeros(3)
    for old,new in enumerate(perm): U[new,old]=1
    parity=int(U.det())
    Urec=s.kronecker_product(U,U)
    Uout=s.kronecker_product(U,U,U)
    same(Urec*a,parity*a)
    same(Urec*sign_projector*Urec.T,sign_projector)
    same(s.kronecker_product(U,U)*V,V*U)
    for p in P:
        for b in [p,I-p]:
            same(sequential(U*b*U.T)*U,Uout*sequential(b))
    for b in [P[2],I-P[2]]:
        same(U*b*U.T,b)
        same(Uout*sequential(b),sequential(b)*U)
    perm_results.append({'permutation':list(perm),'parity':parity,
                         'uniform_event_fixed_axis_covariance':True,
                         'all_event_covariance_with_transported_axis':True})

# Algebraic formula for any middle operator, checked on all nine matrix units.
for i,j in itertools.product(range(3),repeat=2):
    op=s.zeros(3); op[i,j]=1
    expression=sum((C[i,k]*E[k]*op*E[i] for i in range(3) for k in range(3)),s.zeros(3))/(2*s.sqrt(6))
    same(sign_amplitude(op),expression)

# Analytic general-rank-one-axis formula, including a complex axis.
general_vectors=[s.Matrix([1,2,3]),s.Matrix([1,s.I,0]),s.Matrix([1,s.I,2]),s.Matrix([0,0,1])]
general_checks=[]
for raw in general_vectors:
    n=raw/s.sqrt((raw.conjugate().T*raw)[0])
    axis=n*n.conjugate().T
    D=s.diag(*list(n))
    # Above sequential uses the operator itself, while conjugate transpose is
    # required in the effect for complex axes.
    f=clean(extract*sequential(axis))
    form=clean(D*C.T*D.conjugate().T/(2*s.sqrt(6)))
    same(f,form)
    same(sign_amplitude(I-axis),-f)
    eff=clean(2*f.conjugate().T*f)
    concentration=sum((s.simplify(abs(z)**4) for z in n),s.Rational(0))
    prob=s.simplify(tr(eff)/3)
    assert prob==s.simplify((1-concentration)/36)
    occupied=sum(z!=0 for z in n)
    assert f.rank()==(0 if occupied==1 else 2)
    general_checks.append({'raw_axis':str(raw),'rank':f.rank(),
                           'unbiased_sign_probability':str(prob)})

result={
    'scope':'supplied sequence of original modules, retrospective exact audit',
    'source_commit':'33710b92f7d89e6bdc73c31d49f0fe50c6010c38',
    'verified_source_blob_hashes':PINS,
    'basis_order':'R1,R2,C',
    'no_middle_event_sign_amplitude_zero':True,
    'no_middle_event_record_exchange_symmetric':True,
    'cases':cases,
    'uniform_binary_sign_effect':'P2/36',
    'permutation_checks':perm_results,
    'general_axis_formula_checks':general_checks,
    'general_axis_unbiased_probability':'(1-sum_i |n_i|^4)/36',
    'direct_matrix_units_checked_per_event':9,
    'all_outcomes_included':True,
    'native_schedule_or_invocation_derived':False,
    'native_sign_sector_consumer_derived':False,
    'prepopulated_sign_reference_required_claim':False,
    'all_assertions_passed':True,
}
(HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
