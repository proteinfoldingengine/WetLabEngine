import itertools as it
import sympy as s

def projector(M):
    cols = M.columnspace()
    if not cols:
        return s.zeros(M.rows)
    Q = s.Matrix.hstack(*cols)
    return Q*(Q.H*Q).inv()*Q.H

def check(M, a):
    P = projector(M)
    p, q, d = M[:a,:].rank(), M[a:,:].rank(), M.rank()
    Z = P[a:,:a]
    assert P.H == P and P*P == P and P*M == M
    assert P.rank() == d and Z.rank() == p+q-d
    return P, Z

vectors = [s.Matrix(v) for v in it.product(range(2), repeat=4) if any(v)]
count = 0
for k in (1,2,3):
    for cols in it.combinations(vectors,k):
        M = s.Matrix.hstack(*cols)
        P,Z = check(M,2)
        count += 1
assert count == 575

I=s.I
M=s.Matrix([[1,0],[0,1],[1,0],[0,I]])
P,Z=check(M,2)
assert Z == s.diag(1,I)/2
assert projector(M*s.Matrix([[1,1],[0,I]])) == P
assert projector(s.Matrix.hstack(M, M[:,0], M[:,1]+M[:,0])) == P
assert projector(M*s.diag(2,3)) == P
assert projector(M*s.diag(I,-1)) == P
N=s.Matrix([[1,0],[0,1],[1,0],[0,-I]])
PN,ZN=check(N,2)
assert ZN != Z and ZN.H*ZN == Z.H*Z
F=s.Matrix([[1,0,0,0],[0,1,0,0],[1,0,1,0],[0,1,0,1]])
PF,ZF=check(F,2)
assert PF == s.eye(4) and ZF == s.zeros(2)
assert (F*F.H)[2:,:2] == s.eye(2)
check(s.Matrix([[1,0],[1,0],[0,1]]),1)
check(s.Matrix([[1,0],[0,0],[1,0],[0,1]]),2)
check(s.Matrix([[1],[0],[0],[0]]),2)
check(s.eye(4),2)
assert s.eye(4)*P*s.eye(4) == P
assert projector(M).rank() == 2  # observer-free support, no cut
bad=P+s.eye(4)
assert bad*bad != bad
assert Z.rank() != 1
print("PASS: 575 binary subsets; exact complex, generator, weighting, unequal/deficient, identity and rejection controls.")
