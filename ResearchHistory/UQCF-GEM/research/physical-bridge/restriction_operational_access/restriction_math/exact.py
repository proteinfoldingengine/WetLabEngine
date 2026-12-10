import sympy as s
import json
I2=s.eye(2); I3=s.eye(3); I4=s.eye(4)
e0=s.Matrix([1,0]); e1=s.Matrix([0,1]); Z0=e0*e0.T; Z1=e1*e1.T
kron=s.kronecker_product
H=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
# AB basis 00,01,10,11. B controls a flip on A.
CNOT_BA=s.Matrix([[1,0,0,0],[0,0,0,1],[0,0,1,0],[0,1,0,0]])
U=kron(I2,H)*CNOT_BA
psi=(kron(e0,e0)+kron(e1,e1))/s.sqrt(2)
rho=psi*psi.T
P=kron(Z0,I2)
sigma=s.simplify(P*rho*P+(I4-P)*rho*(I4-P))
F=kron(I2,Z1)
tr=lambda x:s.simplify(s.trace(x))
ptr_A=lambda x:s.Matrix(2,2,lambda i,j:sum(x[2*a+i,2*a+j] for a in range(2)))
assert s.simplify(U.T*U-I4)==s.zeros(4)
assert ptr_A(rho)==ptr_A(sigma)==I2/2
out0=s.simplify(U*rho*U.T)
out1=s.simplify(U*sigma*U.T)
assert tr(F*out0)==0 and tr(F*out1)==s.Rational(1,2)
E=s.simplify(U.T*F*U)
assert E*rho==s.zeros(4)
assert tr(E*sigma)==2*tr(E*P*rho*P)==s.Rational(1,2)
assert tr(E*P*rho*P)==tr(E*(I4-P)*rho*(I4-P))==s.Rational(1,4)
# Receiver-only read before joint channel is invariant. Every local branch
# has its unnormalized receiver state bounded by original receiver state.
for Q in [P,I4-P]:
    reduced=ptr_A(Q*rho*Q)
    assert all(v>=0 for v in (I2/2-reduced).eigenvals())
# Noncommuting qutrit rank restriction can rotate support; actual subset cannot.
v0=s.Matrix([1,0,0]); v1=s.Matrix([1,1,0])/s.sqrt(2)
A=I3-v0*v0.T; B=I3-v1*v1.T
z=v0*v0.T
bz=B*z*B; cz=(I3-B)*z*(I3-B)
assert z.rank()==bz.rank()==1
assert tr(A*z)==0 and tr(A*bz)==s.Rational(1,4)
assert tr(A*cz)==s.Rational(1,4)
assert tr(A*(bz+cz))==s.Rational(1,2)
assert (s.eye(3)-z)*bz!=s.zeros(3)
# Commuting sharp restriction is an actual support reduction and cannot awaken A.
zwide=s.diag(1,1,0)/2
zsmall=s.diag(1,0,0)
Adark=s.diag(0,0,1)
assert tr(Adark*zwide)==tr(Adark*zsmall)==0
results={
 'joint_decoder':{'baseline_probability':str(tr(F*out0)),'after_nonselective_local_projection':str(tr(F*out1)), 'conditional_receiver_initial':str(ptr_A(rho)), 'receiver_marginal_unchanged_before_decoder':ptr_A(rho)==ptr_A(sigma),'baseline_joint_rank':rho.rank(),'after_joint_rank':sigma.rank(),'unnormalized_branch_flag_weights':['1/4','1/4'],'joint_unitary_supplied':True},
 'qutrit_projection':{'initial_rank':z.rank(),'selected_rank':bz.rank(),'initial_flag_probability':str(tr(A*z)),'selected_branch_weight':str(tr(bz)),'selected_flag_probability':str(tr(A*bz)/tr(bz)),'unread_flag_probability':str(tr(A*(bz+cz))),'selected_support_is_subset':False},
 'all_assertions_passed':True
}
print(json.dumps(results,indent=2))
# Archive coordinate writer reconstruction. R first, carrier second.
E3=[I3[:,i]*I3[:,i].T for i in range(3)]
V=s.zeros(9,3); J=s.zeros(9,3)
for j in range(3):
    others=[i for i in range(3) if i!=j]
    V[3*others[0]+j,j]=1/s.sqrt(2); V[3*others[1]+j,j]=1/s.sqrt(2)
    J[3*others[0]+j,j]=1/s.sqrt(2); J[3*others[1]+j,j]=-1/s.sqrt(2)
S=V*V.T; T=J*J.T; Q=S+T
Hc=s.Matrix([[79,0,0],[0,13,-8],[0,-8,16]])/108
zc=V*Hc*V.T
Ri=[kron(E,I3) for E in E3]
branches=[s.simplify(R*zc*R) for R in Ri]
tau=sum(branches,s.zeros(9))
assert zc.rank()==3 and tau.rank()==6
assert tr(T*zc)==0 and tr(T*tau)==s.Rational(1,2)
for b in branches:
    assert b.rank()==2 and tr(T*b)/tr(b)==s.Rational(1,2)
    assert (s.eye(9)-S)*b!=s.zeros(9)
stockbranches=[s.simplify((s.eye(9)-R)*zc*(s.eye(9)-R)/2) for R in Ri]
stock=sum(stockbranches,s.zeros(9))
assert s.simplify(stock-(zc+tau)/2)==s.zeros(9)
assert stock.rank()==6 and tr(T*stock)==s.Rational(1,4)
assert [b.rank() for b in stockbranches]==[3,3,3]
for i,b in enumerate(stockbranches):
    assert tr(b)==(1+Hc[i,i])/4
    assert tr(T*b)==(1-Hc[i,i])/8
print(json.dumps({'archive_writer_reconstruction':{'coherent_rank':3,'sharp_pointer_branch_ranks':[2,2,2],'sharp_pointer_unread_rank':6,'sharp_pointer_dark_sector_after':'1/2','stock_coordinate_branch_ranks':[3,3,3],'stock_coordinate_unread_rank':6,'stock_coordinate_dark_sector_after':'1/4','stock_branch_probabilities':[str(tr(b)) for b in stockbranches],'stock_joint_flag_conditional':[str(tr(T*b)/tr(b)) for b in stockbranches]},'additional_assertions_passed':True},indent=2))
# Explicit complete CP future with three selected one-Kraus branches.
# The support-restriction theorem applies separately to every selected branch.
U3=s.Matrix([[1,0,0],[0,0,1],[0,1,0]])
D1=s.diag(s.Rational(1,2),s.Rational(1,3),s.Rational(1,4))
D2=s.diag(s.Rational(1,3),s.Rational(1,4),s.Rational(1,5))
D3=s.diag(*[s.sqrt(1-(D1.T*D1+D2.T*D2)[i,i]) for i in range(3)])
Kfuture=[U3*D for D in [D1,D2,D3]]
assert s.simplify(sum([K.T*K for K in Kfuture],s.zeros(3))-I3)==s.zeros(3)
Fdark=E3[1]
assert all(x>=0 for x in (2*zwide-zsmall).eigenvals())
for K in Kfuture:
    future_r=K*zwide*K.T; future_s=K*zsmall*K.T
    assert tr(Fdark*future_r)==tr(Fdark*future_s)==0
    assert all(x>=0 for x in s.simplify(2*future_r-future_s).eigenvals())
# Remote conditional support proof instantiated on a full local projective instrument.
for Qr in [P,I4-P]:
    sigmaB=ptr_A(Qr*rho*Qr)
    assert all(x>=0 for x in sigmaB.eigenvals())
    assert all(x>=0 for x in (ptr_A(rho)-sigmaB).eigenvals())
assert ptr_A(P*rho*P)+ptr_A((I4-P)*rho*(I4-P))==ptr_A(rho)
# Exact archived one-factor marginal certificates. Faithful marginals forbid
# any nonzero local positive flag that is completely dark on this quiet state.
ptr_C9=lambda x:s.Matrix(3,3,lambda i,j:sum(x[3*i+c,3*j+c] for c in range(3)))
ptr_R9=lambda x:s.Matrix(3,3,lambda i,j:sum(x[3*r+i,3*r+j] for r in range(3)))
zR=ptr_C9(zc); zC=ptr_R9(zc)
assert zR==s.Matrix([[29,16,13],[16,95,79],[13,79,92]])/216
assert zC==s.Matrix([[79,0,0],[0,13,-4],[0,-4,16]])/108
for marginal in [zR,zC]:
    assert all(s.simplify(marginal[:j,:j].det())>0 for j in [1,2,3])
assert ptr_R9(tau)==zC and ptr_R9(stock)==zC
print(json.dumps({'support_certificate':{'future_complete_instrument_branches':3,'branchwise_dominance_and_exact_darkness':True},'archive_local_flags':{'record_marginal_rank':zR.rank(),'carrier_marginal_rank':zC.rank(),'record_leading_principal_minors':[str(zR[:j,:j].det()) for j in [1,2,3]],'carrier_leading_principal_minors':[str(zC[:j,:j].det()) for j in [1,2,3]],'all_assertions_passed':True}},indent=2))
