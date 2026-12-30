"""Independent coordinator corroboration of the signed [274] review's extra control.
Synthetic fixed split, not an inherited calibrated anchor. No random search."""
import sympy as s
I=s.I
R=s.Rational
t=s.Symbol("t",real=True)
eta=1/s.sqrt(3)
C=s.Matrix([[1,0],[0,1],[0,0]])
E=s.Matrix([[1,1],[0,0],[0,0]])
K=s.Matrix([[0,0],[2*eta,0]])
Z=s.Matrix([[1,1],[0,0]])
X=C*(K-Z)
Y0=s.Matrix([[1,0],[0,0],[0,0]])
V=s.Matrix([[0,0],[R(3,5),4*I/5],[4*I/5,R(3,5)]])
F=s.Matrix([[1,I],[-I,1]])/4
D=s.diag(R(9,14),R(5,14))
Sx=s.Matrix([[0,1],[1,0]])
Qs=[s.eye(2),I*Sx,s.Matrix([[0,1],[-1,0]]),I*s.diag(1,-1)]
simp=lambda a:a.applyfunc(s.simplify)
assert simp(V.H*V)==s.eye(2) and V.H*E==s.zeros(2)
assert C.rank()==2 and E.rank()==1
assert simp(Y0.H*E)==Z and simp(C.H*X+Y0.H*E)==K
S=simp(F.H*F)
assert S==s.Matrix([[1,I],[-I,1]])/8
assert S.eigenvals()=={R(1,4):1,0:1}
d=s.Matrix([-s.re(s.trace(b*X.H*Y0)) for b in (D,Sx)])
assert d==s.Matrix([R(9,14),1])
z=s.Matrix([[s.simplify(s.trace(b*X.H*V*q*F)) for q in Qs] for b in (D,Sx)])
A=z.applyfunc(s.re); B=z.applyfunc(s.im)
P=simp((A-t*B)*(A-t*B).T-(1+t*t)*d*d.T)
assert s.expand(P[0,0]+R(135,392)*(1+t*t))==0
assert s.expand(P[1,1]+R(5,6)*(1+t*t))==0
assert s.expand(P.det()+R(99,784)*(1+t*t)**2)==0
G=simp(B*B.T-d*d.T)
assert G[0,0]==-R(135,392) and G[1,1]==-R(5,6) and G.det()==-R(99,784)
Q=simp(D*X.H*V)
assert sorted(Q.singular_values(),key=lambda x:float(x))==[0,3*s.sqrt(3)/7]
assert F.singular_values()==[R(1,2),0]
assert 3*s.sqrt(3)/14<R(9,14)
# Independent determinant reduction for the two abstract controls.
for a,b,expected in [(R(1,2),R(1,2),-(t*t-1)**2/4),(1/s.sqrt(2),1/s.sqrt(2),-(1+t**4)/2)]:
    v=s.Matrix([a,b]); J=s.diag(1,t*t)-(1+t*t)*v*v.T
    assert s.expand(J.det()-expected)==0
print("Synthetic complex rank-one residual: support, Gram and spectrum PASS")
print("Finite and infinity PSD tests reject: -135/392, -5/6, -99/784 times positive factors")
print("Independent trace inequality 3*sqrt(3)/14 < 9/14 PASS")
print("Both abstract determinant identities PASS; no calibrated anchor or occurrence inferred")
