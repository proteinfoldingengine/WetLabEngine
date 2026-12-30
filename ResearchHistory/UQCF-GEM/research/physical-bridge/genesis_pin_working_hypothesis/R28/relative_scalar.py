"""Exact finite controls for relative visible scalar; no random trials."""
import sympy as s
Q=s.Rational
I=s.eye(3); Z=s.zeros(3)
a,b=Q(9,14),Q(5,14); c0=-s.sqrt(3)/7; c1=-Q(3,7)
B0=s.Matrix([[a,c0],[c0,b]]); B1=s.Matrix([[a,c1],[c1,b]])
H=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
D=s.diag(s.sqrt(a),s.sqrt(b))
L=D*H*s.diag(s.sqrt(1+c0/s.sqrt(a*b)),s.sqrt(1-c0/s.sqrt(a*b)))
lam=[s.simplify((1+c1/s.sqrt(a*b))/(1+c0/s.sqrt(a*b))),s.simplify((1-c1/s.sqrt(a*b))/(1-c0/s.sqrt(a*b)))]
# Put the larger eigenvalue first, independent of source-label convention.
if float(lam[0])<float(lam[1]):
    L=L[:,::-1];lam=lam[::-1]
A=s.kronecker_product(L,I); C=s.diag(*([lam[0]]*3+[lam[1]]*3))
P=s.diag(1,1,1,0,0,0); delta=s.simplify(lam[0]-lam[1])
k=0
def eq(lhs,rhs):
    global k
    diff=lhs-rhs
    if isinstance(diff,s.MatrixBase): assert diff.applyfunc(s.simplify)==s.zeros(*diff.shape)
    else: assert s.simplify(diff)==0
    k+=1
def tr(x): return s.trace(x)
def norm2(x): return tr(x.H*x)
eq(L*L.H,B0);eq(L*s.diag(*lam)*L.H,B1)
eq(C,lam[1]*s.eye(6)+delta*P)
# Identity, sector-preserving swap, two cross-sector rotations
swap=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
def rotation(co,si):
    U=s.eye(6);U[0,0]=U[3,3]=co;U[0,3]=-si;U[3,0]=si
    return U
z=s.Matrix([1,0,0]); E=s.kronecker_product(s.eye(2),z)
h=Q(17,108); x=s.Matrix([0,1,0]); u=s.Matrix([0,0,1])
G00=I/24+Q(7,8)*x*x.H;G11=I/24+Q(7,8)*u*u.H
G01=Q(7,8)/s.sqrt(3)*x*u.H
G=G00.row_join(G01).col_join(G01.H.row_join(G11))
K=G00.row_join(Z).col_join(Z.row_join(Z))
for label,U,d in [('identity',s.eye(6),0),('common swap',s.diag(swap,swap),0),
                  ('rotation large',rotation(Q(3,5),Q(4,5)),Q(16,25)),
                  ('rotation small',rotation(Q(99,101),Q(20,101)),Q(400,10201))]:
    eq(U.H*U,s.eye(6))
    Cp=U*C*U.H
    eq(tr(P*(C-Cp)),delta*d)
    eq(norm2(C-Cp),2*delta**2*d)
    eq(norm2((s.eye(6)-P)*U*P),d)
    eq(tr(Cp**2),tr(C**2)) # spectrum alone cannot distinguish
    eq(tr(Cp),tr(C))
    # Alternative first equality holds by unitary congruence.
    M=A*U*A.inv()
    eq(M*s.kronecker_product(B0,I)*M.H,s.kronecker_product(B0,I))
    # Co-permute both whitened states and projection.
    perm=s.eye(6)[:,[3,1,2,0,4,5]]
    eq(tr((perm*P*perm.H)*perm*(C-Cp)*perm.H),delta*d)
    N=A*U*E*E.H*U.H*A.H
    j=s.simplify(h*tr(K*N)); wt=s.simplify(tr(N[:3,:3]))
    eq(j-h*wt/24,h*Q(7,8)*N[1,1])
    # Lower-bound certificate for B0; compare norm to block identity or swap.
    # B0 is the first relative identity, so closest block rotation is identity here.
    UD=U if d==0 else s.eye(6)
    f=s.simplify(norm2(U-UD))
    if d==0: eq(wt,a);eq(f,0)
    else:
        eq(f,4*(1-U[0,0]))
        assert f <= 4*d;k+=1
    # Exact B0 lower bound for the small rotation, where the threshold is nontrivial.
    if label=='rotation small':
        bound=a*(1-2*s.sqrt(d))**2
        assert s.simplify(wt-bound).is_positive;k+=1
    if label=='identity':eq(j,h*a/24)
    # Global isometry is a separate control.
    Gram=s.Matrix(2,2,lambda i,j:tr((M.H*G*M)[3*i:3*i+3,3*j:3*j+3]))
    if d==0: eq(Gram,s.eye(2))
    else:
        assert (Gram-s.eye(2)).applyfunc(s.simplify)!=s.zeros(2);k+=1
# Repeated prior: no distinct relative projection and every unitary commutes.
eq(rotation(Q(3,5),Q(4,5))*s.eye(6)*rotation(Q(3,5),Q(4,5)).H,s.eye(6))
print(f'{k} exact controls passed; identity and common swap physical, rotations rejected by Gram; same spectrum not sufficient.')
print('deficit small=400/10201; B0 threshold deficit<1/4; no native occurrence.')
