from fractions import Fraction as Q
from itertools import combinations
import sympy as S
X=S.Matrix([[0,1],[1,0]]);Y=S.Matrix([[0,-S.I],[S.I,0]]);Z=S.diag(1,-1)
I=S.eye(2); rho=S.diag(3,3,1,1)/8
z=[[0,1+S.I,1-S.I,2*S.I],[0,2,-1+S.I,1+S.I]]
counts={'edge_formula':0,'anchor':0,'density':0,'mixed':0,'local_words':0}
# Direct spinor projectors, separate from Bloch-frame construction.
def p(k,i):
    v=S.Matrix([1,z[k][i]])
    return ((v*v.conjugate().T)/S.expand((v.conjugate().T*v)[0])).applyfunc(S.expand)
def d(k,i):return 2*p(k,i)-I
def tr(a):return S.expand(S.trace(a))
for i,j in combinations(range(4),2):
    ps=[tr(d(k,i)*d(k,j))/2 for k in range(2)]
    for a,b in [(i,j),(j,i)]:
        A=S.diag(d(0,a),d(1,a)); B=S.diag(d(0,b),d(1,b))
        for t0,t1 in [(0,0),(1,1),(0,1),(1,0)]:
            # half-turn about each anchor: U=A in that block, or identity
            W=S.diag(d(0,a) if t0 else I,d(1,a) if t1 else I)
            M=(W*B*W.H).applyfunc(S.expand)
            assert (W*A*W.H-A).applyfunc(S.expand)==S.zeros(4);counts['anchor']+=1
            assert (W*rho*W.H-rho).applyfunc(S.expand)==S.zeros(4);counts['density']+=1
            expected=[2*ps[k]**2-1 if t else S.Integer(1) for k,t in enumerate([t0,t1])]
            for k in range(2):
                assert tr(B[2*k:2*k+2,2*k:2*k+2]*M[2*k:2*k+2,2*k:2*k+2])/2==expected[k];counts['edge_formula']+=1
            K=B*M-M*B
            assert tr(rho*K.H*K)==4-3*expected[0]**2-expected[1]**2;counts['mixed']+=1
            for T in [B,A*B,B*A,A*B*A*B]:
                assert tr(rho*W*T*W.H)==tr(rho*T);counts['local_words']+=1
print(counts)
