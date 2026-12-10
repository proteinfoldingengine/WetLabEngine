"""Exact independent checks of the faithful-stationary obstruction and its scope.

The general result is proved in REPORT.md; finite controls test the hypotheses
and counterexamples. No parent or other-agent implementation is imported.
"""
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parent
checks = {}

def clean(x):
    return x.applyfunc(s.simplify)

def require(name, condition):
    assert condition, name
    checks[name] = True

def same(a, b):
    return clean(a-b) == s.zeros(*a.shape)

def channel(ops, x):
    return clean(sum((k*x*k.H for k in ops), s.zeros(x.rows)))

def dual(ops, x):
    return clean(sum((k.H*x*k for k in ops), s.zeros(x.rows)))

def tr(x):
    return s.simplify(s.trace(x))

def trace_distance(a, b):
    return s.simplify(sum(abs(v)*m for v,m in clean(a-b).eigenvals().items())/2)

def units(n):
    for i in range(n):
        for j in range(n):
            x=s.zeros(n);x[i,j]=1
            yield x

# Original nine-dimensional writer geometry, independently reconstructed.
I3=s.eye(3); I9=s.eye(9)
V=s.zeros(9,3)
for j in range(3):
    for i in range(3):
        if i!=j: V[3*i+j,j]=1/s.sqrt(2)
S=clean(V*V.H)
E=s.diag(*[1 if k//3==k%3 else 0 for k in range(9)])
Q=I9-E
T=Q-S
Bs=[clean(V*s.kronecker_product(I3[:,i].T,I3)*T) for i in range(3)]
require("writer_isometry",same(V.H*V,I3))
require("sector_partition",S+T+E==I9 and S*T==s.zeros(9))
require("sector_ranks",S.rank()==T.rank()==E.rank()==3)
require("loss_completeness",same(sum((b.H*b for b in Bs),s.zeros(9)),T))
require("loss_output_sum",same(sum((b*b.H for b in Bs),s.zeros(9)),S))
require("all_loss_products_zero",all(same(a*b,s.zeros(9)) for a in Bs for b in Bs))

candidate=[]
for g in [s.Rational(0),s.Rational(1,4),s.Rational(3,4),s.Rational(1)]:
    A=S+s.sqrt(1-g)*T+E
    K=[A]+[s.sqrt(g)*b for b in Bs]
    label=str(g)
    require("candidate_CPTP_"+label,same(dual(K,I9),I9))
    require("candidate_Heisenberg_flux_"+label,same(dual(K,S)-S,g*T))
    require("candidate_nonunitality_"+label,same(channel(K,I9)-I9,g*(S-T)))
    require("candidate_quiet_reference_fixed_"+label,same(channel(K,S/3),S/3))
    omega=I9/9
    delta=trace_distance(channel(K,omega),omega)
    require("candidate_stationary_drift_"+label,delta==g/3)
    require("candidate_flux_bound_saturated_"+label,tr(omega*(dual(K,S)-S))==delta)
    require("candidate_maximally_mixed_fixed_iff_idle_"+label,(same(channel(K,omega),omega))==(g==0))
    if g==1:
        require("full_return_channel_idempotent",all(same(channel(K,channel(K,x)),channel(K,x)) for x in units(9)))
    candidate.append({"g":label,"positive_inflow_effect":str(clean(dual(K,S)-S)),
                      "maximally_mixed_reference_drift":str(delta),
                      "rank_of_quiet_fixed_reference":(S/3).rank(),
                      "faithful_stationary_reference_available_by_theorem":g==0})

# The archived face path used in PR270 is a control, not a primitive corank-one
# repeatable branch at its chosen strength.
P=S+E
Khalf=P+T/2
require("guard_projector_rank_six",P.rank()==6)
require("guard_projector_corank_three",9-P.rank()==3)
require("interior_face_path_not_idempotent",same(Khalf*Khalf-Khalf,-T/4))
require("identity_endpoint_idempotent",same(I9*I9,I9))
require("projector_endpoint_idempotent",same(P*P,P))
quiet_state=S/3
return_effect=dual([Bs[0]],I9)
require("nonzero_return_branch",tr(return_effect)>0)
require("return_branch_annihilates_quiet",same(channel([Bs[0]],quiet_state),s.zeros(9)))
require("return_branch_not_repeatable",not same(channel([Bs[0]],channel([Bs[0]],T/3)),channel([Bs[0]],T/3)))

# Non-tracial state-preserving conditional expectation, expressed by its
# Schrödinger adjoint. It is non-unital, fixes a faithful state, preserves S0,
# and has exactly zero complement-to-S0 flow.
I=s.eye(3); S0=s.diag(1,0,0); T0=I-S0
beta=[s.Rational(2,3),s.Rational(1,3)]
ops=[S0]
for a in range(2):
    for b in range(2):
        k=s.zeros(3);k[a+1,b+1]=s.sqrt(beta[a]);ops.append(k)
omega0=s.diag(s.Rational(1,2),s.Rational(1,3),s.Rational(1,6))
require("nontracial_CE_trace_preserving",same(dual(ops,I),I))
require("nontracial_CE_nonunital",not same(channel(ops,I),I))
require("nontracial_CE_faithful_pin",min(omega0.eigenvals())>0)
require("nontracial_CE_stationarity",same(channel(ops,omega0),omega0))
require("nontracial_CE_quiet",same(channel(ops,S0),S0))
require("nontracial_CE_no_inflow",same(dual(ops,S0)-S0,s.zeros(3)))
require("nontracial_CE_idempotent",all(same(dual(ops,dual(ops,x)),dual(ops,x)) for x in units(3)))
require("nontracial_CE_range_algebra",all(
    dual(ops,x)[0,1]==0 and dual(ops,x)[0,2]==0
    and dual(ops,x)[1,0]==0 and dual(ops,x)[2,0]==0
    and dual(ops,x)[1,2]==0 and dual(ops,x)[2,1]==0
    and dual(ops,x)[1,1]==dual(ops,x)[2,2] for x in units(3)))
require("nontracial_CE_bimodule",all(
    same(dual(ops,a*x*b),a*dual(ops,x)*b)
    for a in [S0,T0] for b in [S0,T0] for x in units(3)))

# Scope controls on a qubit.
I2=s.eye(2); P0=s.diag(1,0); P1=I2-P0; g=s.Rational(3,4)
K0=s.diag(1,s.sqrt(1-g)); K1=s.Matrix([[0,s.sqrt(g)],[0,0]])
damp=[K0,K1]
require("drop_faithfulness_allows_inflow",same(channel(damp,P0),P0) and tr(P0*channel(damp,P1))==g)
require("drop_stationarity_allows_inflow",not same(channel(damp,I2/2),I2/2) and same(channel(damp,P0),P0))
swap=s.Matrix([[0,1],[1,0]])
require("drop_S_invariance_allows_inflow",same(channel([swap],I2/2),I2/2) and tr(P0*channel([swap],P1))==1 and not same(channel([swap],P0),P0))
U=s.diag(1,s.I)
rho_plus=s.ones(2)/2
X=s.Matrix([[0,1],[1,0]])
require("nontrivial_response_survives_no_inflow",same(channel([U],I2/2),I2/2) and same(channel([U],P0),P0) and not same(channel([U],rho_plus),rho_plus))
require("unitary_no_inflow_but_readout_change",tr(P0*channel([U],P1))==0 and tr(X*rho_plus)==1 and tr(X*channel([U],rho_plus))==0)

result={
 "scope":"Exact controls for a proved faithful-stationary no-inflow theorem and axiom typing",
 "all_assertions_passed":True,"assertion_count":len(checks),"checks":checks,
 "general_theorem":"CPTP + S-invariance + faithful stationary omega on same domain implies Phi†(S)=S and no complement-to-S transfer.",
 "quantitative_bound":"lambda_min(omega) Tr(Phi†(S)-S) <= trace_distance(Phi(omega),omega)",
 "candidate_controls":candidate,
 "nontracial_CE_control":{"omega":"diag(1/2,1/3,1/6)","Phi_I":"diag(1,4/3,2/3)","inflow":0,"nonunital":True,"idempotent":True},
 "scope_counterexamples":{"without_faithfulness":"amplitude damping with pure fixed point",
                         "without_stationarity":"amplitude damping with full-rank test reference",
                         "without_invariance":"swap with maximally mixed fixed state",
                         "not_a_no_interaction_theorem":"diag(1,i) fixes P0 and full-rank reference but changes coherent readout"},
 "source_atom_type":{"retained_rank":6,"ambient_dimension":9,"corank":3,
                     "minimal_face_path_strength":"1/2","unnormalized_repeatable":False,
                     "corrective_branch_square_zero":True,"whole_g1_channel_idempotent":True},
 "native_rule_found":False,
 "archive_wide_impossibility_claimed":False
}
(ROOT/"results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
