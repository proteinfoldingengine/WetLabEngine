"""Exact author-side controls; run from any directory in the manuscript tree."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "R25"))
from four_arm import make_writer, marginals, check
from sympy import I, Matrix, Rational as R, diag, eye, kronecker_product, simplify, sqrt, zeros

def p(v):
    return simplify(v*v.H)
def hs(a,b):
    return simplify((a*b).trace())
def center(a):
    return simplify(a-eye(a.rows)*a.trace()/a.rows)
def cs(a,b):
    return center((a-b)**2)
def rank2_center(x,y):
    # Independent construction using the rank-two support projector.
    c = Matrix.hstack(x,y)
    proj = simplify(c*(c.H*c).inv()*c.H)
    return center(proj), simplify(1-abs((x.H*y)[0])**2)

def main():
    V,S,A,B=make_writer()
    weights=[R(8,9), R(1,24), R(5,72)]
    U=Matrix.hstack(*[simplify(P*V/sqrt(w)) for P,w in zip([S,A,B],weights)])
    check("sector factor", U.H*U, eye(9))
    Phi=Matrix.hstack(*[(U[:,3*j:3*j+3]).reshape(81,1)/sqrt(3) for j in range(3)])
    check("probe factor", Phi.H*Phi, eye(3))
    phases=[(1,I),(1,-I),(I,I),(I,-I)]
    vec=[Matrix([sqrt(weights[0]),a*sqrt(weights[1]),b*sqrt(weights[2])]) for a,b in phases]
    pure=[p(x) for x in vec]
    assert Matrix.hstack(*vec).rank()==3
    for (a,b),x in zip(phases,vec):
        W=(S+a*A+b*B)*V
        global_vec=W.reshape(81,1)/sqrt(3)
        check("full pure probe", Phi*x,global_vec)
        check("unread state exact factor", simplify(W*W.H/3), simplify(U*kronecker_product(p(x),eye(3)/3)*U.H))
        token,ptrref=marginals(W)
        base_token,base_pair=marginals(V)
        check("token initial blind", token,base_token)
        check("pointer spectator initial blind",ptrref,base_pair)

    C,D=cs(pure[0],pure[1]),cs(pure[0],pure[2])
    P,s=rank2_center(vec[0],vec[1]); Q,t=rank2_center(vec[0],vec[2])
    check("pair square", C,s*P); check("pair square", D,t*Q)
    check("support projector correlation", hs(P,Q)/hs(P,P),-R(763,1541))
    assert hs(C,C)*hs(D,D)-hs(C,D)**2>0
    print("R27 pure global joint support: 3; centered-square normalized correlation = -763/1541")
    mixed=[kronecker_product(r,eye(3)/3) for r in pure]
    E,F=cs(mixed[0],mixed[1]),cs(mixed[0],mixed[2])
    check("mixed center scale", E,kronecker_product(C,eye(3)/9))
    check("mixed center scale", F,kronecker_product(D,eye(3)/9))
    check("mixed normalized correlation", hs(E,F)**2/(hs(E,E)*hs(F,F)), R(763,1541)**2)
    assert hs(E,F)<0
    print("R27 unread joint support: 9; same noncollinearity; two initial marginal contrast families zero")

    # A common unitary/permutation cannot repair the dimension or collinearity.
    J=Matrix([[0,0,I],[1,0,0],[0,1,0]])
    check("isometry control", J.H*J,eye(3))
    check("conjugated pair square",cs(J*pure[0]*J.H,J*pure[1]*J.H),J*C*J.H)
    check("relabel invariance",cs(pure[1],pure[0]),C)
    # d=4 complementary planes CAN share a centered line if disjoint, never with a shared anchor.
    L=diag(1,1,0,0); M=diag(0,0,1,1)
    check("complementary centered",center(L),-center(M))
    check("complementary intersection",L*M,zeros(4))
    # A genuine pure qubit family has zero centered squares on its own support.
    q=[p(Matrix([1,0])),p(Matrix([0,1])),p(Matrix([1,1])/sqrt(2))]
    for i in range(3):
        for j in range(i+1,3):
            check("qubit zero-centered",cs(q[i],q[j]),zeros(2))
    pad=[diag(x,0) for x in q]
    assert cs(pad[0],pad[1])!=zeros(3)
    print("Controls: common conjugation, label swap, d=4 disjoint complements, qubit zero and ambient padding distinguished")
    # Nonzero common line does occur for mixed states with additional occupied support.
    X=Matrix([[0,1,0],[1,0,0],[0,0,0]]); Z=diag(1,-1,0)
    m=[eye(3)/3,eye(3)/3+X/16,eye(3)/3+Z/16]
    assert all(all(v>0 for v in r.eigenvals()) for r in m)
    check("genuine mixed common line",cs(m[0],m[1]),cs(m[0],m[2]))
    check("third pair same line",cs(m[1],m[2]),2*cs(m[0],m[1]))
    print("Positive control: genuine full-support mixed qutrit admits a nonzero common centered-square line")
    # Reject erroneous claim that the R27 witness contrast squares are proportional.
    assert not (hs(C,C)*hs(D,D)==hs(C,D)**2)
    print("PASS — exact noncollinearity, factorization, controls; no new interaction or empirical observation")
if __name__=="__main__":
    main()
