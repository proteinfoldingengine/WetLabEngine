"""Coordinator corroboration of exact Grok review 7904020150.
SymPy 1.14.0, no RNG. Separate 3x3 marginal derivation, no author verifier imports.
"""
import sympy as s
B=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
x=s.Matrix([1,0,0]);u=s.Matrix([0,1,0]);z=s.Matrix([0,0,1])
W0=s.Matrix.hstack(x,u); grams=s.Matrix([[1,1/s.sqrt(3)],[1/s.sqrt(3),1]])
def pair(q,B=B):
 K=(s.eye(3)+q*q.H)/s.sqrt(2); W=K*W0
 M0=W*B.multiply_elementwise(grams)*W.H
 D=s.simplify(s.trace(M0));return s.simplify(M0/D),D,W,K
def J(a,D,U,B=B):
 return s.simplify(s.Rational(17,108)*B[0,0]/D*abs((z.H*U*a)[0])**2)
q=(u+z)/s.sqrt(2);M,D,W,K=pair(q)
e=(3*u+z)/s.sqrt(10);P=x*x.H+e*e.H
F=s.simplify((2*M-P)/s.sqrt(s.Rational(209,1849))+s.eye(3)-P)
assert s.simplify(F*F.H-s.eye(3))==s.zeros(3)
assert s.simplify(F*M*F.H-M)==s.zeros(3)
assert J(W[:,0],D,s.eye(3))==0
assert J(W[:,0],D,F)==s.Rational(136,26961)
assert ((s.eye(3)-x*x.H)*K*W0).rank()==1
Mx,*_=pair(x);Mu,*_=pair(u)
comm=s.simplify(Mx*Mu-Mu*Mx)
assert comm==s.Matrix([[0,-s.Rational(168,1189),0],[s.Rational(168,1189),0,0],[0,0,0]])
B0=s.diag(s.Rational(5,7),s.Rational(2,7))
Md,Dd,Wd,_=pair(q,B0)
assert s.simplify(Md-P/2)==s.zeros(3) and Dd==s.Rational(5,7)
swap=x*e.H+e*x.H+s.eye(3)-P
assert J(Wd[:,0],Dd,swap,B0)==s.Rational(17,2160)
focus,Df,Wf,_=pair((x+z)/s.sqrt(2));ef=(3*x+z)/s.sqrt(10);Pf=ef*ef.H+u*u.H
Ff=s.simplify((2*focus-Pf)/s.sqrt(s.Rational(277,605))+s.eye(3)-Pf)
assert J(Wf[:,0],Df,s.eye(3))==s.Rational(17,1320)
assert J(Wf[:,0],Df,Ff)==s.Rational(833,73128)
print("quiet rank=1; reflection=136/26961; common commutator magnitude=168/1189; degeneracy=17/2160; focus reflection=833/73128; focus identity=17/1320")
