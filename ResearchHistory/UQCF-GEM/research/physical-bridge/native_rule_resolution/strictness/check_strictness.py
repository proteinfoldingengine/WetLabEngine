"""Exact non-idle countermodels. Uses the unchanged source pinching routine.

These are supplied countermodels to logical necessity, not candidate native
consumers. They separate global strict pruning from response at this receiver.
"""
from pathlib import Path
import hashlib
import importlib.util
import itertools
import json
import numpy as np
import sympy as s

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "source_expansion/source_cache/ResearchHistory/UQCF-GEM/v15/v15.11/ontology_continuity_audit.py"
raw = SOURCE.read_bytes()
blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
assert blob == "8871e50f19322adbb62f34ea3837ba8e6cb16c8b"
spec = importlib.util.spec_from_file_location("original_ontology", SOURCE)
original = importlib.util.module_from_spec(spec)
spec.loader.exec_module(original)

I = s.eye(9)
O = s.zeros(9)
e = [I[:, i] for i in range(9)]
Ejs = [e[3*j+j] * e[3*j+j].T for j in range(3)]
E = sum(Ejs, O)
Q = I - E
V = s.Matrix.hstack(*[
    (e[3*((j+1)%3)+j] + e[3*((j+2)%3)+j]) / s.sqrt(2)
    for j in range(3)
])
S = V * V.T
T = Q - S
H = s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]]) / 108
z = V * H * V.T
Rps = [s.kronecker_product(s.eye(3)[:,j]*s.eye(3)[:,j].T,s.eye(3)) for j in range(3)]
Z = (z + sum((p*z*p for p in Rps),O)) / 2
omega = (3*S + T + 4*E) / 24
# This witness is faithful on the actual A0=M6+3C algebra as well as B(C9).
# The archived Z alone is not faithful on A0 because its E-owner weights vanish.
faithful_fixture = (Z + omega) / 2
checks = {}

def clean(x):
    return x.applyfunc(s.simplify)

def check(name, condition):
    assert condition, name
    checks[name] = True

def eq(name, a, b):
    check(name, clean(a-b) == s.zeros(*a.shape))

def trace(x):
    return s.simplify(s.trace(x))

def lam(x):
    return clean(Q*x*Q + sum((p*x*p for p in Ejs),O))

def merge(x):
    return clean(Q*x*Q + trace(E*x)*E/3)

def ptr(x):
    return s.Matrix(3,3,lambda j,k:sum(x[3*r+j,3*r+k] for r in range(3)))

asnp = lambda x: np.array(x.evalf(),dtype=complex)
K1 = [Q,*Ejs]
K2 = [Q,*[e[3*i+i]*e[3*j+j].T/s.sqrt(3) for i,j in itertools.product(range(3),repeat=2)]]
eq("pinch_CPTP",sum((k.T*k for k in K1),O),I)
eq("merge_CPTP",sum((k.T*k for k in K2),O),I)
eq("pinch_unital",lam(I),I)
eq("merge_unital",merge(I),I)
check("faithful_nontracial_reference", omega.is_positive_definite is True and omega != I/9)
check("reference_normalized",trace(omega)==1)
eq("pinch_reference_stationary",lam(omega),omega)
eq("merge_reference_stationary",merge(omega),omega)
check("reference_nontracial_on_actual_A0", omega*e[3]*e[6].T != e[3]*e[6].T*omega)
check("faithful_fixture_positive",faithful_fixture.is_positive_definite is True)
check("faithful_fixture_normalized",trace(faithful_fixture)==1)
eq("pinch_faithful_fixture",lam(faithful_fixture),faithful_fixture)
eq("merge_faithful_fixture",merge(faithful_fixture),faithful_fixture)

units = [e[i]*e[j].T for i,j in itertools.product(range(9),repeat=2)]
Qunits = [u for u in units if Q*u*Q==u]
check("Q_operator_universe_size",len(Qunits)==36)
errors = []
merge_errors = []
root = np.exp(2j*np.pi/3)
Fourier = []
for a in range(3):
    v = sum((root**(a*j)*asnp(e[3*j+j]) for j in range(3)),np.zeros((9,1),complex))/np.sqrt(3)
    Fourier.append(v@v.conj().T)
native_blocks = [asnp(k) for k in K1]
native_fourier_blocks = [asnp(Q),*Fourier]

for n,u in enumerate(units):
    eq("pinch_Kraus_"+str(n),lam(u),sum((k*u*k.T for k in K1),O))
    eq("merge_Kraus_"+str(n),merge(u),sum((k*u*k.T for k in K2),O))
    eq("pinch_idempotent_"+str(n),lam(lam(u)),lam(u))
    eq("merge_idempotent_"+str(n),merge(merge(u)),merge(u))
    check("pinch_trace_"+str(n),trace(lam(u))==trace(u))
    check("merge_trace_"+str(n),trace(merge(u))==trace(u))
    got = original.pinch(asnp(u),native_blocks)
    errors.append(float(np.max(np.abs(got-asnp(lam(u))))))
    got_merge = original.pinch(got,native_fourier_blocks)
    merge_errors.append(float(np.max(np.abs(got_merge-asnp(merge(u))))))
    # Three commuting binary measurements give the first pinching in any order.
    for order in itertools.permutations(range(3)):
        out = u
        for j in order:
            out = clean((I-Ejs[j])*out*(I-Ejs[j])+Ejs[j]*out*Ejs[j])
        eq("binary_order_"+str(order)+"_"+str(n),out,lam(u))

for n,u in enumerate(Qunits):
    eq("pinch_fixes_Q_"+str(n),lam(u),u)
    eq("merge_fixes_Q_"+str(n),merge(u),u)
for n,pi in enumerate(itertools.permutations(range(3))):
    p = s.zeros(3)
    for j in range(3):p[pi[j],j]=1
    U = s.kronecker_product(p,p)
    for m,u in enumerate(units):
        eq("pinch_covariance_"+str(n)+"_"+str(m),lam(U*u*U.T),U*lam(u)*U.T)
        eq("merge_covariance_"+str(n)+"_"+str(m),merge(U*u*U.T),U*merge(u)*U.T)

# Reconstruct the entire image, not just an asserted dimension.
Limage = s.Matrix.hstack(*(lam(u).reshape(81,1) for u in units))
Mimage = s.Matrix.hstack(*(merge(u).reshape(81,1) for u in units))
Lbasis = [*Qunits,*Ejs]
Mbasis = [*Qunits,E]
Lb = s.Matrix.hstack(*(u.reshape(81,1) for u in Lbasis))
Mb = s.Matrix.hstack(*(u.reshape(81,1) for u in Mbasis))
check("pinch_image_rank_39",Limage.rank()==39)
check("merge_image_rank_37",Mimage.rank()==37)
check("pinch_exact_image_identity",Lb.rank()==39 and Limage.row_join(Lb).rank()==39)
check("merge_exact_image_identity",Mb.rank()==37 and Mimage.row_join(Mb).rank()==37)
check("strict_nested_images",Lb.row_join(Mb).rank()==39 and 37<39<81)
for p in [Q,*Ejs]:
    check("old_center_commutes_"+str(Lbasis.index(p) if p in Lbasis else 99),
          all(p*x==x*p for x in Lbasis))
check("new_centers_old_central",all(p*x==x*p for p in [Q,E] for x in Lbasis))
eq("new_E_owner_is_old_owner_sum",E,sum(Ejs,O))

eq("pinch_quiet_fixture",lam(z),z)
eq("pinch_disturbed_fixture",lam(Z),Z)
eq("merge_quiet_fixture",merge(z),z)
eq("merge_disturbed_fixture",merge(Z),Z)
closure=s.Matrix([[0,0,0],[0,s.Rational(1,4),-s.Rational(1,6)],[0,-s.Rational(1,6),s.Rational(5,9)]])
check("unchanged_receiver_readout",trace(closure*ptr(lam(Z)))==s.Rational(485,3888))
check("unchanged_faithful_fixture_readout",trace(closure*ptr(merge(faithful_fixture)))==s.Rational(1529,7776))
check("faithful_fixture_retains_carrier_coherence",ptr(faithful_fixture)[1,2]==-s.Rational(1,54))
eq("pinch_changes_real_operator",lam(e[0]*e[4].T),O)
eq("merge_changes_old_owner",merge(Ejs[0]),E/3)
check("new_owner_grade_adds",trace(omega*E)==sum(trace(omega*p) for p in Ejs)==s.Rational(1,2))
for j in range(3):
    pj=s.kronecker_product(s.eye(3),s.eye(3)[:,j]*s.eye(3)[:,j].T)
    eq("pinch_all_carrier_populations_"+str(j),lam(pj),pj)
# The merger only promises preservation on Q, not on arbitrary E inputs.
check("merger_changes_E_carrier_population",ptr(merge(Ejs[0]))!=ptr(Ejs[0]))
check("native_pinch_error_bound",max(errors)<2e-13)
check("native_two_pinch_merge_error_bound",max(merge_errors)<2e-13)

result={
    "all_assertions_passed":True,
    "assertion_count":len(checks),
    "original_source_blob":blob,
    "full_operator_basis":81,
    "Q_operator_basis":36,
    "permutations":6,
    "pinch_image":"M6 direct_sum C direct_sum C direct_sum C",
    "pinch_image_dimension":39,
    "merge_image":"M6 direct_sum C I3",
    "merge_image_dimension":37,
    "center_preserving_strict_inclusion":"M6+3C -> M6+C I3",
    "old_center_dimension":4,
    "new_center_dimension":2,
    "reference":"(3S+T+4E)/24, faithful, nontracial on actual A0 and stationary",
    "archived_Z_faithful_on_A0":False,
    "faithful_actual_fixture":"(Z+omega)/2; positive definite, stationary for both maps",
    "faithful_actual_fixture_readout":"1529/7776",
    "faithful_actual_fixture_carrier_12":"-1/54",
    "quiet_fixture_fixed":True,
    "disturbed_fixture_fixed":True,
    "disturbed_T_weight":"1/4",
    "receiver_readout":"485/3888",
    "matching_old_owner_grades":["1/6","1/6","1/6"],
    "matching_new_owner_grade":"1/2",
    "native_pinch_max_error":max(errors),
    "native_two_pinch_merge_max_error":max(merge_errors),
    "global_pinch_carrier_populations_preserved":True,
    "merger_carrier_populations_preserved_on_Q":True,
    "merger_carrier_populations_preserved_on_full_domain":False,
    "interpretation":"Actual strict algebra reduction does not force a response at the tested Q receiver. Countermodel to necessity, not a native-launch construction.",
    "scope":"The B9-to-M6+3C step creates central sectors. The subsequent M6+3C-to-M6+C step preserves the central-owner condition by merging the three E owners. These are separate typed claims.",
}
(HERE/"results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
