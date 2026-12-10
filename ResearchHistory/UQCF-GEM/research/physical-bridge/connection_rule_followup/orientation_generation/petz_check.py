"""Exact Petz recovery audit on the inherited exclusion pair.

This constructs a mathematical recovery map from N and sigma. No source
function computing or physically invoking this Petz map is asserted.
The prior orientation-generation files are not modified by this script.
"""
from pathlib import Path
import itertools
import json
import sympy as s

HERE=Path(__file__).resolve().parent

def clean(m):
    return m.applyfunc(s.simplify)

def same(a,b):
    d=clean(a-b)
    assert d==s.zeros(*a.shape), d

def tr(m):
    return s.simplify(s.trace(m))

I3=s.eye(3); I9=s.eye(9)
e=[I9[:,j] for j in range(9)]
vs=[]; ws=[]
for j in range(3):
    vs.append((e[3*((j+1)%3)+j]+e[3*((j+2)%3)+j])/s.sqrt(2))
    ws.append((e[3*((j+1)%3)+j]-e[3*((j+2)%3)+j])/s.sqrt(2))
V=s.Matrix.hstack(*vs)
J=s.Matrix.hstack(*ws)
W=s.Matrix.hstack(V,J)
S=V*V.T; T=J*J.T; Q=S+T
same(W.T*W,s.eye(6))
Rproj=[s.kronecker_product(I3[:,j]*I3[:,j].T,I3) for j in range(3)]
noise_kraus=[(I9-r)/s.sqrt(2) for r in Rproj]

def dephase_R(y):
    return clean(sum((r*y*r for r in Rproj),s.zeros(9)))

def noise(y):
    return clean((y+dephase_R(y))/2)

def partial_R(y):
    return s.Matrix(3,3,lambda i,j:sum(y[3*r+i,3*r+j] for r in range(3)))

def delta(y):
    return s.diag(*list(y.diagonal()))

sigma=S/3
n_sigma=noise(sigma)
same(n_sigma,(3*S+T)/12)
D=2*S+2*s.sqrt(3)*T
same(D*n_sigma*D,Q)
same(D*(I9-Q),s.zeros(9))

def petz(y):
    return clean(S*noise(D*y*D)*S/3)

petz_kraus=[clean(S*k*D/s.sqrt(3)) for k in noise_kraus]
same(sum((k.T*k for k in petz_kraus),s.zeros(9)),Q)
same(petz(n_sigma),sigma)
same(petz(I9-Q),s.zeros(9))

unit_records=[]
for i,j in itertools.product(range(6),repeat=2):
    y=W[:,i]*W[:,j].T
    out=petz(y)
    k_out=clean(sum((k*y*k.T for k in petz_kraus),s.zeros(9)))
    same(out,k_out)
    same(S*out*S,out)
    assert tr(out)==tr(y)
    # This identity is asserted on every unit of the entire Q operator space.
    same(petz(T*y*T),V*partial_R(T*y*T)*V.T)
    unit_records.append({'unit':[i,j], 'trace_preserved':True,
                         'Kraus_formula_matches':True,
                         'T_restriction_partial_trace_identity':True})

quiet_records=[]
for i,j in itertools.product(range(3),repeat=2):
    rho=s.zeros(3); rho[i,j]=1
    expected=V*(5*rho+delta(rho))*V.T/6
    same(petz(V*rho*V.T),expected)
    # Logical T coordinates explicitly give the Schur return c=-1/2.
    expected_T=V*(3*delta(rho)-rho)*V.T/2
    same(petz(J*rho*J.T),expected_T)
    quiet_records.append({'logical_unit':[i,j], 'quiet_fixed':i==j,
                          'off_diagonal_factor':'1' if i==j else '5/6'})

H=s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
z=V*H*V.T
quiet_out=petz(z)
quiet_difference=quiet_out-z
quiet_td=s.simplify(sum(abs(value)*mult for value,mult in quiet_difference.eigenvals().items())/2)
assert quiet_td==s.Rational(1,81)
disturbed=noise(z)
assert tr(T*disturbed)==s.Rational(1,4)

# Separate composition: retain an identity survival on S, and use only the
# Petz T-to-S restriction on the return. This gluing is an added choice.
glued_results=[]
for g in [s.Rational(0),s.Rational(1,4),s.Rational(3,4),s.Rational(1)]:
    a=S+s.sqrt(1-g)*T
    jumps=[s.sqrt(g)*k*T for k in petz_kraus]
    same(a.T*a+sum((k.T*k for k in jumps),s.zeros(9)),Q)
    for i,j in itertools.product(range(6),repeat=2):
        y=W[:,i]*W[:,j].T
        out=clean(a*y*a.T+g*petz(T*y*T))
        assert tr(out)==tr(y)
        assert tr(T*out)==s.simplify((1-g)*tr(T*y))
    for i,j in itertools.product(range(3),repeat=2):
        rho=s.zeros(3); rho[i,j]=1
        quiet=V*rho*V.T
        same(a*quiet*a.T+g*petz(T*quiet*T),quiet)
    out=clean(a*disturbed*a.T+g*petz(T*disturbed*T))
    loss_weight=s.simplify(g*tr(petz(T*disturbed*T)))
    assert loss_weight==g/4
    assert tr(T*out)==(1-g)/4
    glued_results.append({'g':str(g),'every_S_state_fixed':True,
                          'trace_preserving_on_Q':True,
                          'disturbed_deficit':str(tr(T*out)),
                          'disturbed_jump_probability':str(loss_weight)})

result={
 'scope':'mathematical Petz map and separately glued quiet-return diagnostic',
 'reference':'sigma=S/3',
 'noise':'N=(id+Delta_R)/2',
 'reference_noise_image':'(3S+T)/12',
 'inverse_sqrt_on_Q':'2S+2sqrt(3)T',
 'Petz_formula':'R(Y)=S N(D Y D) S/3',
 'Petz_completeness':'sum_i R_i_dagger R_i=Q',
 'Petz_trace_preserving_domain':'Q-supported input operators',
 'Petz_global_9D_behavior':'trace decreases on E=I-Q; no full TP extension chosen',
 'reference_recovered_exactly':True,
 'Q_matrix_unit_checks':unit_records,
 'quiet_logical_matrix_unit_checks':quiet_records,
 'T_restriction':'R(TYT)=V Tr_R(TYT) V_dagger',
 'T_logical_return':'tau -> (3 Delta(tau)-tau)/2',
 'quiet_action':'rho -> (5 rho+Delta(rho))/6',
 'quiet_actual_H_joint_trace_distance':str(quiet_td),
 'quiet_actual_H_logical_output':str(clean(V.T*quiet_out*V)),
 'separately_glued_channel_controls':glued_results,
 'gluing_and_strength_derived_from_Petz':False,
 'physical_invocation_derived':False,
 'all_assertions_passed':True,
}
(HERE/'petz_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
