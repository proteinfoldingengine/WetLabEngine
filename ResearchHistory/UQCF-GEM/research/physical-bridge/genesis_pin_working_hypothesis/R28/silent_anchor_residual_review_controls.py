# Supplemental checks of exact signed review 8014568338 (coordinator).
import sympy as s
q=s.Rational; a,b=q(9,14),q(5,14); D=s.diag(a,b); sx=s.Matrix([[0,1],[1,0]]); eta=1/s.sqrt(3)
B0=D-s.sqrt(3)*sx/7;B1=D-3*sx/7
assert s.simplify((q(3,2)+s.sqrt(3)/2)*B0+(-q(1,2)-s.sqrt(3)/2)*B1-D)==s.zeros(2)
assert s.simplify((q(7,2)+7*s.sqrt(3)/6)*(B0-B1)-sx)==s.zeros(2)
assert q(17,28)*q(11,28)-a*b==q(1,112)
assert q(23,28)*q(5,28)==q(115,784)<a*b
I=s.eye(6);g=(1+s.I*s.sqrt(2))/s.sqrt(3); M=I[:,[4,1,0,5,2,3]]*s.diag(1,1,1,g,s.conjugate(g),1)
R=[s.Matrix.hstack(M[j,:3].T,M[j,3:].T) for j in range(6)]
K=2*eta*s.Matrix([[0,0],[1,0]])
actual=s.simplify((R[1]+eta*R[5]).H*R[2]+R[4].H*(R[5]+eta*R[1]))
assert actual==K.H and actual!=K
for B in (B0,B1):assert s.simplify(s.trace(B*s.I*(K-K.H)))==0
print('Exact reviewer controls: two prior decompositions, outside residual cap, rank-two source residual, M0 reverse signed target and two real-prior blind comparisons confirmed.')
