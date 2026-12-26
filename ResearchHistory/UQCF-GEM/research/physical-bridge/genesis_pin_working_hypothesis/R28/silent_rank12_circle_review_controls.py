"""Coordinator corroboration of signed review 8009831569, separate from author verifier.
Synthetic reduced rank-one Gram only, not calibrated anchors or empirical result."""
import sympy as s
I=s.I; R=s.Rational; rt=s.sqrt
e0,e1,e2=[s.eye(3)[:,k] for k in range(3)]
P=s.Matrix([[R(3,5),4*I/5,0],[4*I/5,R(3,5),0],[0,0,I]])
C=P*s.Matrix.hstack(e0,e0)
E=P*s.Matrix.hstack((e0+e1)/rt(2),(e0-e1+2*e2)/rt(6))
U=P*e1; V=P*(e0-e1-e2)/rt(3)
K=s.Matrix([[0,0],[2/rt(3),0]]); T=s.Matrix([[1,0],[1,0]])
D=s.diag(R(9,14),R(5,14)); sx=s.Matrix([[0,1],[1,0]])
F=s.Matrix([[1,I],[-I,1]])/8
S=F.H*F
def simp(x): return s.simplify(s.expand_complex(x))
def eq(x,y=0):
    if isinstance(x,s.MatrixBase):
        assert all(simp(v)==0 for v in x-y), (x,y)
    else: assert simp(x-y)==0,(x,y)
def norm2(x): return simp(s.trace(x.H*x))
eq(P.H*P,s.eye(3)); eq(E.H*E,s.eye(2)); eq(E.H*V,s.zeros(2,1));eq(C.H*U,s.zeros(2,1))
assert C.rank()==1 and E.rank()==2
eq(S,s.Matrix([[1,I],[-I,1]])/32)
assert S.eigenvals()=={0:1,R(1,16):1}
A=C.H*C; B=E.H*E; Z=K-T
X0=(C*A.pinv()*T).applyfunc(simp);Y0=(E*B.pinv()*Z.H).applyfunc(simp)
eq(C.H*X0,T);eq(Y0.H*E,Z)
base=s.Abs(simp(s.re(s.trace(D*X0.H*Y0))))
eq(base,9*rt(2)/28)
alpha=rt(norm2(D*X0.H*V));beta=rt(norm2(U.H*Y0*D));gamma=s.Abs(simp((U.H*V)[0]))
eq(alpha,3*rt(3)/14);eq(beta,rt(R(209,588)-25*rt(3)/294));eq(gamma,rt(3)/3);print("Exact beta",s.simplify(beta), "review stated",9*rt(2)/28,"; actual",beta.evalf(),"review", (9*rt(2)/28).evalf())
# For rows x,y with total squared norm 1/16, use CS and 2||x||||y||<=sum.
lin=simp(rt(alpha**2+beta**2)/4);quad=simp(R(9,14)*gamma/32)
eq(quad,3*rt(3)/448); print("Actual uniform linear bound",lin,"; reviewer linear bound",3*rt(30)/112);assert bool(lin > 3*rt(30)/112);eq(lin,rt(870-150*rt(3))/168)
assert bool(lin+quad<base)
q=s.symbols("q0:4",real=True)
Q=q[0]*s.eye(2)+q[1]*I*sx+q[2]*s.Matrix([[0,1],[-1,0]])+q[3]*I*s.diag(1,-1)
rows=Q*F;x=rows[0,:];y=rows[1,:]
M=[];d=[]
for prior in [D-rt(3)*sx/7,D-3*sx/7]:
    z=s.trace(prior*X0.H*V*y)+s.conjugate(s.trace(prior*x.H*U.H*Y0))
    M.append([simp(s.re(z)),simp(-s.im(z))])
    d.append(simp(-s.re(s.trace(prior*(X0.H*Y0+x.H*U.H*V*y)))))
M=s.Matrix(M);d=s.Matrix(d)
L=M*M.T
G=L-d*d.T
trace=s.Poly(s.expand(s.trace(G)),*q)
det=s.Poly(s.expand(L.det()-(d.T*L.adjugate()*d)[0]),*q)
assert trace.total_degree()==4 and det.total_degree()==6
print("Rank-one complex rotated Gram: eigenvalues 0, 1/16; support and signed target PASS")
print("Exact baseline",base,"; uniform linear",lin,"; quadratic",quad,"; strict rejection PASS")
print("Exact polynomial degrees",trace.total_degree(),det.total_degree())
print("Synthetic reduced kernel only; no calibrated-anchor result.")
