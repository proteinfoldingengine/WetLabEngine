import sympy as s
R=s.Rational;k=s.kronecker_product
I=s.eye(4); basis=[I[:,i] for i in range(4)]
o,p,u,v=basis
psi=s.Matrix([0,s.sqrt(2)/2,R(1,2),R(1,2)])
P=psi*psi.T
X=k(s.Matrix([[0,1],[1,0]]),s.eye(2))
V=s.diag(s.eye(4),s.eye(4),X,s.eye(4))
F=s.simplify(V*k(P,I)*V.T)
assert F*F==F
for j,z in enumerate([0,R(1,2),R(1,4),R(1,4)]): assert F[4*j:4*j+4,4*j:4*j+4]==z*I
assert F[4:8,8:12]==s.sqrt(2)/4*X.T
assert F[4:8,8:12]!=s.sqrt(2)/4*I
dr=s.diag(0,0,R(1,5),-R(1,5))
e0=basis[0]; eq=basis[1]; ee=basis[2]
pre=k(dr,e0*e0.T)
assert s.trace(F*pre)==0
for eu in (eq,ee,R(3,5)*eq+R(4,5)*ee,R(4,5)*eq+R(3,5)*ee):
 W=s.Matrix.hstack(k(o,e0),k(p,e0),k(p,eu),k(v,e0))
 assert W.T*W==I
 assert s.trace(F*W*dr*W.T)==R(1,20)
print('T242: F projection, pre=0, post=1/20 in all four exact realizations. Non-scalar p,u block proves only scalar source-only elements of span(I,F).')
for Wflag in (eq,ee): 
 W=s.Matrix.hstack(k(o,e0),k(p,e0),k(p,Wflag),k(v,e0))
 ff=k(I,eq*eq.T)
 print('Fixed complement effect contrast:',s.trace(ff*W*dr*W.T))
print('Fixed-C full owner impossibility: complementary p and v states both |00><00|, owner indicator 1 vs 0.')
