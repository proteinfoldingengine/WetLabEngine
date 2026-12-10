"""Independent exact controls for the full coherent-code SEP rigidity proof.

This is a source-specific mathematical review, not an exhaustive channel search.
The proof is in SEPARABLE_RIGIDITY_REVIEW.md. No scientific source is modified.
"""
from pathlib import Path
import hashlib
import json
import sympy as s

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'quantum_audit/source/record_dilation.py'
data = SOURCE.read_bytes()
blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
assert blob == '2b722dc944b0c36361265fcdc6e37bc2d841067b'

I3=s.eye(3); I9=s.eye(9); z=s.zeros
R=(s.ones(3)-I3)/s.sqrt(2)
V=z(9,3)
for j in range(3):
    V[:,j]=s.kronecker_product(R[:,j],I3[:,j])
assert V.T*V==I3
G=R.T*R
assert G==s.Matrix([[1,s.Rational(1,2),s.Rational(1,2)],
                    [s.Rational(1,2),1,s.Rational(1,2)],
                    [s.Rational(1,2),s.Rational(1,2),1]])
assert s.simplify(R.det())==1/s.sqrt(2)

# A nonscalar product operator fixes the code, but cannot be completed with
# positive Kraus contributions to a TP channel having the same quiet code.
A=s.simplify(R*s.diag(2,1,1)*R.inv())
B=s.diag(s.Rational(1,2),1,1)
K=s.kronecker_product(A,B)
assert K*V==V
assert K != I9
assert K.det()==1
assert s.trace(K.T*K)==s.Rational(117,8)>9

# A nonzero product branch annihilates the code. It alone is a valid trace-
# decreasing quiet detector. The theorem requires a COMPLETE TP channel.
P0=I3[:,0]*I3[:,0].T
J=s.kronecker_product(P0,P0)
assert J*V==z(9,3)
assert J!=z(9)
assert J*J==J

# Full coherent quietness is essential. Carrier-only dephasing is separable,
# TP, fixes the three individual code-basis states, and preserves code support,
# yet destroys a code superposition.
dephase=[s.kronecker_product(I3,I3[:,j]*I3[:,j].T) for j in range(3)]
assert sum((D.T*D for D in dephase),z(9))==I9
S=V*V.T
for j in range(3):
    rho=V[:,j]*V[:,j].T
    assert sum((D*rho*D.T for D in dephase),z(9))==rho
psi=V*(I3[:,0]+I3[:,1])/s.sqrt(2)
rho=s.simplify(psi*psi.T)
out=sum((D*rho*D.T for D in dephase),z(9))
assert out!=rho
assert S*out*S==out

# Full-rank spanning nonorthogonal records are essential. Orthogonal record
# basis permits a nonidentity local unitary which fixes its code pointwise.
Vorth=z(9,3)
for j in range(3): Vorth[:,j]=s.kronecker_product(I3[:,j],I3[:,j])
U=s.diag(1,-1,1)
W=s.kronecker_product(U,U)
assert W.T*W==I9
assert W*Vorth==Vorth
assert W!=I9

# Nonseparable joint channels are allowed by the theorem and can fix S while
# changing outside. Pinching by S and I-S is TP and fixes every code operator.
T=I9-S
assert S*S+T*T==I9
for j in range(3):
    for k in range(3):
        X=V[:,j]*V[:,k].T
        assert S*X*S+T*X*T==X
q=I9[:,0]
assert T*q==q
mixed=(V[:,0]+q)/s.sqrt(2)
mixedrho=s.simplify(mixed*mixed.T)
assert S*mixedrho*S+T*mixedrho*T != mixedrho

answer={
  'status':'PASS',
  'review_scope':'exact controls plus independent symbolic proof; no exhaustive channel search',
  'source_blob':blob,
  'record_gram':[[str(x) for x in row] for row in G.tolist()],
  'record_basis_determinant':str(s.simplify(R.det())),
  'nonscalar_product_code_fixer':{'K_V_equals_V':True,'trace_KdaggerK':str(s.trace(K.T*K)),'TP_trace_budget':9},
  'nonzero_product_code_annihilator_exists':True,
  'carrier_dephasing_fixes_basis_and_support_but_not_all_coherent_states':True,
  'orthogonal_record_counterexample_to_overbroad_claim':True,
  'joint_pinching_is_nonidentity_and_fixes_every_code_operator':True,
  'separable_full_domain_CPTP_exact_coherent_quietness_theorem':'accepted by independent proof review',
  'physical_connection_derived':False,
}
(ROOT/'separable_review_results.json').write_text(json.dumps(answer,indent=2,sort_keys=True)+'\n')
print(json.dumps(answer,indent=2,sort_keys=True))
