"""Deterministic exact control certificate for stock-token equality on the relative orbit."""
import sympy as s
from itertools import combinations
Q=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
n=(z+x+u)/s.sqrt(3)
K=0
def simp(M): return M.applyfunc(s.simplify)
def eq(A,B):
    global K
    r=A-B
    assert (simp(r)==s.zeros(*r.shape)) if isinstance(r,s.MatrixBase) else s.simplify(r)==0
    K+=1
def chk(p):
    global K
    assert bool(p); K+=1
def pr(v): return v*v.H
def kron(*v): return s.kronecker_product(*v)
basis=[I/s.sqrt(3),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
for i,j in combinations(range(3),2):
    h=I[:,i]*I[:,j].T
    basis.extend([(h+h.H)/s.sqrt(2),s.I*(h-h.H)/s.sqrt(2)])
ks=[s.sqrt(Q(8,3))*basis[0]]+[v/s.sqrt(24) for v in basis[1:]]
W=s.Matrix.hstack(*[s.Matrix([k[p,i] for k in ks]) for i in (1,2) for p in range(3)])
tags=[n]*3+[z]*3
O=s.Matrix(6,6,lambda i,j:(tags[i].H*tags[j])[0])
G=simp((W.H*W).multiply_elementwise(O))
v=s.eye(6)[:,1]+s.eye(6)[:,5]
eq(W.H*W,s.eye(6)/24+Q(7,8)*pr(v))
def H(q):
    t=s.Matrix([s.simplify(s.trace(f.H*(6*pr(q)-I)/(3*s.sqrt(3)))) for f in basis])
    eq((t.H*t)[0],1)
    row=simp(t.H*W)
    op=(I+pr(q))/s.sqrt(2)
    eq(3*row,s.Matrix(1,6,[op[p,i] for i in (1,2) for p in range(3)]))
    return simp(18*(row.H*row).multiply_elementwise(O))
rays=[z,x,u]
F=[H(q) for q in rays]
for i,j in combinations(range(3),2):
    F.append(sum((H((rays[i]+phase*rays[j])/s.sqrt(2)) for phase in [1,-1,s.I,-s.I]),s.zeros(6))/4)
diag_rows=[[0,1,0,0,0,1],[0,4,0,0,0,1],[0,1,0,0,0,4],
           [Q(1,4),Q(9,4),0,0,0,1],[0,1,0,Q(1,4),0,Q(9,4)],
           [0,Q(9,4),Q(1,4),0,Q(1,4),Q(9,4)]]
cross=[1,2,2,Q(3,2),Q(3,2),Q(9,4)]
for M,d,c in zip(F,diag_rows,cross):
    C=s.diag(*d);C[1,5]=C[5,1]=c/s.sqrt(3)
    eq(M,C)
w=[-Q(1009,45),Q(2,5),-Q(2,9),Q(28,9),Q(28,5),4]
Hstar=simp(sum((f*c for f,c in zip(F,w)),s.zeros(6)))
D=s.diag(Q(7,9),Q(5,9),1)
eq(Hstar,s.diag(D,Q(9,5)*D))
a,b=Q(9,14),Q(5,14); c0=-s.sqrt(3)/7;c1=-Q(3,7)
B0=s.Matrix([[a,c0],[c0,b]]);B1=s.Matrix([[a,c1],[c1,b]])
gamma=s.simplify(c0/s.sqrt(a*b))
eq(gamma,-2/s.sqrt(15))
L=s.diag(s.sqrt(a),s.sqrt(b))*s.Matrix([[1,1],[-1,1]])/s.sqrt(2)*s.diag(s.sqrt(1-gamma),s.sqrt(1+gamma))
A=kron(L,I); E=s.diag(1,1,1,0,0,0)
lamplus=s.simplify((1-c1/s.sqrt(a*b))/(1-gamma))
lamminus=s.simplify((1+c1/s.sqrt(a*b))/(1+gamma))
delta=s.simplify(lamplus-lamminus)
chk(delta.is_positive)
C=s.diag(*([lamplus]*3+[lamminus]*3))
eq(A*A.H,kron(B0,I));eq(A*C*A.H,kron(B1,I))
S=simp(A.H*Hstar*A);eq(S,s.diag(a*(1-gamma)*D,a*(1+gamma)*D))
gap=s.simplify(a*((1-gamma)*Q(5,9)-(1+gamma)))
eq(gap,2/s.sqrt(15)-Q(2,7));chk(gap.is_positive)
eq(sum(abs(c) for c in w),Q(1609,45))
eq(s.trace(Hstar*kron(B1,I)),2*a*s.trace(D))
swap=I[:,[1,0,2]]
Urot=s.eye(6);Urot[0,0]=Urot[3,3]=Q(3,5);Urot[0,3]=-Q(4,5);Urot[3,0]=Q(4,5)
for name,U,d in [('identity',s.eye(6),0),('common swap',s.diag(swap,swap),0),('cross rotation',Urot,Q(16,25))]:
    eq(U.H*U,s.eye(6))
    Pp=U*E*U.H
    eq(s.trace(E*(E-Pp)),d)
    deficit=s.simplify(s.trace(S*(E-Pp)))
    if d==0: eq(deficit,0)
    else:
        eq(deficit,s.simplify(2*a*(-gamma)*D[0,0]*d))
        chk(s.simplify(deficit-gap*d).is_positive)
    M=simp(A*U*A.inv())
    eq(M*kron(B0,I)*M.H,kron(B0,I))
    N=simp(M*kron(B1,I)*M.H)
    eq(s.trace(Hstar*(kron(B1,I)-N)),delta*deficit)
    GM=simp(M.H*G*M)
    Gram=s.Matrix(2,2,lambda i,j:s.trace(GM[3*i:3*i+3,3*j:3*j+3]))
    if d==0: eq(Gram,s.eye(2))
    else: chk(simp(Gram-s.eye(2))!=s.zeros(2))
    per=s.eye(6)[:,[2,0,1,5,3,4]]
    eq(s.trace((per*S*per.H)*per*(E-Pp)*per.H),deficit)
# Unrestricted normalized supported states: opposite slot perturbation
# leaves all token expectations invariant by Hermiticity of I+[q].
N0=kron(B1,I);perturb=s.zeros(6);perturb[2,2]=Q(1,100);perturb[4,4]=-Q(1,100)
eq(s.trace(G*N0),1);eq(s.trace(G*perturb),0)
chk((Q(1,2)-s.sqrt(10)/7-Q(1,100)).is_positive)
for f in F: eq(s.trace(f*perturb),0)
eq(s.trace(Hstar*perturb),0);chk(perturb!=s.zeros(6))
# Repeated prior: no relative gap in C; no distinct relative eigenspaces.
eq(A.inv()*kron(B0,I)*A.inv().H,s.eye(6))
print(f'PASS {K} exact assertions; 15 inherited token rays; six averages; gap=2/sqrt(15)-2/7>0.')
print('Identity and common swap physical; cross-sector rotation rejected by global Gram; unrestricted opposite-slot contrast invisible.')
print('Equality-only on first-equality orbit, not unrestricted scalar representation or native occurrence.')
