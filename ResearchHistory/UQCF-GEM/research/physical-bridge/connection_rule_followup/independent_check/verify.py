"""Independent exact reconstruction. Imports no archive or other-agent code."""
import itertools
import json
from pathlib import Path
import sympy as s

I=s.eye(3); I9=s.eye(9); O9=s.zeros(9)
kron=s.kronecker_product
tr=lambda x:s.simplify(s.trace(x))
clean=lambda x:x.applyfunc(s.simplify)
checks={}
def check(name, cond):
    assert cond, name
    checks[name]=True

def bra(i):
    return kron(I[:,i].T,I)

def ptr_r(x):
    return s.Matrix(3,3,lambda j,k:sum(x[3*i+j,3*i+k] for i in range(3)))

V=s.zeros(9,3); J=s.zeros(9,3); eta=s.zeros(3)
for j in range(3):
    eta[(j+1)%3,j]=1/s.sqrt(2)
    eta[(j+2)%3,j]=-1/s.sqrt(2)
    for i in range(3):
        if i!=j:
            V[3*i+j,j]=1/s.sqrt(2)
        J[3*i+j,j]=eta[i,j]
S=clean(V*V.T)
E=s.zeros(9)
for j in range(3): E[3*j+j,3*j+j]=1
Q=I9-E
T=Q-S
B=[clean(V*bra(i)*T) for i in range(3)]
check('V_isometry',clean(V.T*V)==I)
check('J_isometry',clean(J.T*J)==I)
check('T_equals_JJstar',clean(J*J.T)==T)
check('S_T_E_orthogonal_partition',S+T+E==I9 and S*T==O9 and S*E==O9 and T*E==O9)
check('B_completeness',clean(sum((b.T*b for b in B),O9))==T)
check('B_sum_zero',clean(sum(B,O9))==O9)
check('loss_gram_standard',clean(eta.T*eta)==s.Matrix([[1,-s.Rational(1,2),-s.Rational(1,2)],[-s.Rational(1,2),1,-s.Rational(1,2)],[-s.Rational(1,2),-s.Rational(1,2),1]]))
check('B_loss_rank_two',s.Matrix.hstack(*[b.reshape(81,1) for b in B]).rank()==2)

# Symbolic completeness and quietness for all admissible g.
g=s.symbols('g',real=True)
a=s.symbols('a',nonnegative=True,real=True)
A_sym=S+a*T+E
check('symbolic_survival_product',clean(A_sym.T*A_sym)==I9-(1-a*a)*T)
for i,b in enumerate(B):
    check('loss_annihilates_S_E_'+str(i),clean(b*S)==O9 and clean(b*E)==O9)
    check('loss_returns_S_'+str(i),clean(S*b)==b)
check('survival_quiet_S_E',clean(A_sym*S)==S and clean(A_sym*E)==E)
Pcs=[kron(I,I[:,j]*I[:,j].T) for j in range(3)]
for j,p in enumerate(Pcs):
    check('survival_carrier_block_'+str(j),clean(A_sym*p-p*A_sym)==O9)
    for i,b in enumerate(B):
        check('loss_carrier_block_'+str(i)+'_'+str(j),clean(b*p-p*b)==O9)

# Independent numerical-strength specialization remains exact rational/radical.
g0=s.Rational(3,4)
r0=s.Rational(1,2)
A=S+r0*T+E
C=[s.sqrt(g0)*b for b in B]
K=[A]+C
check('full_nineD_CPTP',clean(sum((k.T*k for k in K),O9))==I9)
check('total_Choi_rank_three',s.Matrix.hstack(*[k.reshape(81,1) for k in K]).rank()==3)

def phi(x):
    return clean(A*x*A.T+g0*V*ptr_r(T*x*T)*V.T)

def phi_kraus(x):
    return clean(sum((k*x*k.T for k in K),O9))

units=[]
for j in range(9):
    for k in range(9):
        z=s.zeros(9); z[j,k]=1
        units.append(z)
for n,zunit in enumerate(units):
    check('partial_trace_equals_kraus_'+str(n),phi(zunit)==phi_kraus(zunit))
    check('trace_preserving_unit_'+str(n),tr(phi(zunit))==tr(zunit))

permutation_rows=[]
for pi in itertools.permutations(range(3)):
    P=s.zeros(3)
    for j in range(3): P[pi[j],j]=1
    U=kron(P,P)
    sign=int(P.det())
    check('V_equivariance_'+str(pi),clean(U*V-V*P)==s.zeros(9,3))
    check('T_invariance_'+str(pi),clean(U*T*U.T)==T)
    check('A_invariance_'+str(pi),clean(U*A*U.T)==A)
    for i in range(3):
        check('loss_ordinary_covariance_'+str(pi)+'_'+str(i),clean(U*B[i]*U.T)==B[pi[i]])
    for j in range(3):
        Lj=V[:,j]*J[:,j].T
        Lpj=V[:,pi[j]]*J[:,pi[j]].T
        check('signed_coordinate_return_'+str(pi)+'_'+str(j),clean(U*Lj*U.T)==sign*Lpj)
    for n,zunit in enumerate(units):
        check('full_covariance_'+str(pi)+'_'+str(n),phi(U*zunit*U.T)==clean(U*phi(zunit)*U.T))
    permutation_rows.append({'pi':pi,'sign':sign,'matrix_units_checked':81})

H=s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
Zquiet=clean(V*H*V.T)
Ris=[kron(I[:,i]*I[:,i].T,I) for i in range(3)]
tau=clean(sum((p*Zquiet*p for p in Ris),O9))
Z=clean((Zquiet+tau)/2)
out=phi(Z)
carrier=ptr_r(out)
expected=s.Matrix([[s.Rational(79,108),0,0],[0,s.Rational(13,108),-s.Rational(53,1728)],[0,-s.Rational(53,1728),s.Rational(4,27)]])
check('carrier_exact',carrier==expected)
check('jump_total',g0*tr(T*Z)==s.Rational(3,16))
check('residual_T',tr(T*out)==s.Rational(1,16))
check('output_S',tr(S*out)==s.Rational(15,16))
check('output_no_exclusion_violation',tr(E*out)==0)
check('output_rank_six',out.rank()==6)
check('quiet_input_unchanged',phi(Zquiet)==Zquiet)
# All 9 logical matrix units are fixed, proving all S-supported states fixed.
for j in range(3):
    for k in range(3):
        logic=V[:,j]*V[:,k].T
        check('quiet_logical_unit_'+str(j)+'_'+str(k),phi(logic)==logic)
X=s.Matrix([[0,0,0],[0,s.Rational(1,4),-s.Rational(1,6)],[0,-s.Rational(1,6),s.Rational(5,9)]])
closure_before=tr(X*ptr_r(Z))
closure_after=tr(X*carrier)
check('closure_before',closure_before==s.Rational(485,3888))
check('closure_after',closure_after==s.Rational(1907,15552))
check('closure_decrease',closure_before-closure_after==s.Rational(11,5184))

# Realize all four written Kraus operators in the ordinary 3-dimensional
# environment by using its invariant blank and orthogonal standard plane.
u=s.ones(3,1)/s.sqrt(3)
M=[clean(A/s.sqrt(3)+c) for c in C]
F=s.Matrix.vstack(*M) # Environment first, system second.
check('ordinary_pointer_isometry',clean(F.T*F)==I9)
check('quiet_blank_unchanged',clean(F*S)==kron(u,S))
for j in range(3):
    expectedF=r0*kron(u,J[:,j])+s.sqrt(g0)*kron(eta[:,j],V[:,j])
    check('isometry_T_column_'+str(j),clean(F*J[:,j]-expectedF)==s.zeros(27,1))
for pi in itertools.permutations(range(3)):
    P=s.zeros(3)
    for j in range(3):P[pi[j],j]=1
    U=kron(P,P)
    check('isometry_covariance_'+str(pi),clean(kron(P,U)*F-F*U)==s.zeros(27,9))
# Gram parameter classification eigenvalues, and environment ranks.
c=s.symbols('c',real=True)
Gamma=(1-c)*I+c*s.ones(3)
check('Gram_invariant_trivial_eigenvector',clean(Gamma*s.ones(3,1))==(1+2*c)*s.ones(3,1))
check('Gram_standard_eigenvectors',clean(Gamma*eta-(1-c)*eta)==s.zeros(3))
rank_data=[]
for c0,lr,er in [(s.Integer(1),1,2),(-s.Rational(1,2),2,3),(s.Integer(0),3,4)]:
    check('Gram_rank_'+str(c0),Gamma.subs(c,c0).rank()==lr)
    rank_data.append({'c':str(c0),'loss_rank':lr,'total_Kraus_rank_g_positive':er})
# g=0 is identity, where the unused return Gram and representation are not selected.
check('g_zero_identity',S+T+E==I9)

results={'all_assertions_passed':True,'assertion_count':len(checks),'independent_reconstruction':True,
         'imports_other_agent_or_archive_code':False,'g':'3/4','joint_dimension':9,
         'full_covariance':permutation_rows,'jump_probability':'3/16','residual_T_weight':'1/16',
         'S_weight':'15/16','E_weight':'0','output_rank':6,'carrier_matrix':str(carrier),
         'carrier_coherence_relative_to_H':'53/128',
         'closure_before':str(closure_before),'closure_after':str(closure_after),
         'closure_drop':str(closure_before-closure_after),'loss_Kraus_rank':2,'total_Kraus_rank':3,
         'ordinary_environment_dimension':3,'full_dilation_output_dimension':27,
         'Gram_rank_examples':rank_data,'g_zero_total_Kraus_rank':1,
         'resource_condition':'The 3-dimensional pointer environment and its invariant pure blank must actually be available. Neither resource availability nor g nor the call is derived.'}
path=Path(__file__).resolve().parent
(path/'results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
