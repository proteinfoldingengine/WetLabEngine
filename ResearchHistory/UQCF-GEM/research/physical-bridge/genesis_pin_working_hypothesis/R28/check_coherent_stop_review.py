"""Coordinator corroborations of Grok 7900734289, separate from frozen replay."""
import sympy as s
r=s.Rational
M=s.Matrix([[r(1,2),-r(1,3)],[0,r(2,3)]])
def T(c,d): return c*(s.eye(2)-M)+d*M
def readings(v): return (0,-s.re(v[0]),-r(2,3)*s.re(v[0]+v[1]))
beta=s.Matrix([r(1,4),0]); ib=s.I*beta
assert T(-r(1,2),r(1,4))*s.Matrix([-2,1])==s.zeros(2,1)
assert readings(T(-r(1,2),r(1,4))*beta)==(0,r(1,32),r(1,48))
assert readings(T(0,s.I)*ib)==(0,r(1,8),r(1,12))
assert readings(T(0,s.I)*beta)==(0,0,0)
assert readings(T(s.I/3,r(1,2))*beta)==(0,-r(1,16),-r(1,24))
assert readings(T(s.I/3,r(1,2))*ib)==(0,r(1,24),r(1,36))
for c,d,rank in [(0,1,4),(r(1,2),r(1,2),4),(0,0,5),(s.I/3,r(1,2),5)]:
    v=s.Matrix([c,c,c,d]); G=s.eye(4).row_join(v.conjugate()).col_join(v.T.row_join(s.ones(1,1)))
    assert G.rank()==rank
B=s.Matrix([[0,r(1,4),0],[r(1,4),0,0],[0,0,0]])
assert set((s.eye(3)/3+B/2).eigenvals())=={r(11,24),r(5,24),r(1,3)}
print('review corroboration: singular kernels/readings; complex imaginary contrast; two complex gaps; Gram boundary/interior rank; density eigenvalues PASS')
