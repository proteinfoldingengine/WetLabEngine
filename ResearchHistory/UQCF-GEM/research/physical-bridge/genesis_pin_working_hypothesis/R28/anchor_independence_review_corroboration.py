"""Coordinator corroboration of Grok #284 comment 7991054711; exact point checks.
Uses the frozen author reconstruction of G and 15 H(q), not reviewer code.
Not an independent second review or arbitrary feasibility proof.
Run beside anchor_independence.py; deterministic SymPy, no search.
"""
from anchor_independence import *
from hashlib import sha256
def extension():
    t=Q(3,44); c=S.sqrt(1-t); s=S.sqrt(t); A=S.sqrt(a/b); B=S.sqrt(b/a)
    beta=eta*c+ii*A*s; gamma=eta*c+ii*B*s
    zz=5087*S.sqrt(3)/11880+ii*S.sqrt(Q(171311,47044800))
    g0=S.simplify(S.expand_complex(zz/S.conjugate(beta)))
    h0=S.simplify(S.expand_complex(S.conjugate((2*eta-zz)/gamma)))
    eq(S.expand_complex(g0*S.conjugate(g0)),Q(23,18))
    eq(S.expand_complex(h0*S.conjugate(h0)),Q(1,2))
    eq(a*Q(23,18)+b*Q(1,2),1)
    Lx=Q(25,18); Lu=Q(3,10); c0=S.sqrt(Q(15,22)); s0=S.sqrt(Q(7,22)); zero=S.zeros(1,3)
    rows=[(c0*S.sqrt(Lx)*z.T,ii*s0*S.sqrt(Lu)*z.T),
          (c*x.T,ii*s*A*u.T),(g0*u.T,zero),
          (ii*s0*S.sqrt(Lx)*z.T,c0*S.sqrt(Lu)*z.T),
          (zero,h0*x.T),(ii*s*B*x.T,c*u.T)]
    return S.Matrix.vstack(*[r.row_join(q) for r,q in rows])
def check_point(M, t, det2, rank):
    actual(M); harmonics(M); eq(pull(M,G),S.eye(2))
    eq(response(M,P[1]-P[5],px),1-Q(14,9)*t)
    eq(S.simplify(S.expand_complex(M.det()*S.conjugate(M.det()))),det2)
    ck(M.rank()==rank)
    C=simp(S.Matrix.hstack(*[S.Matrix.hstack(M[i,:3].T,M[i,3:].T) for i in range(3)]))
    ck(C.rank()==3)
    for B in (B0,B1):eq(diagnostic(M,B,z),Q(17,4032))
t=Q(1,25)
check_point(anchor_family(t),t,(1+Q(88,9)*t)*(1-Q(88,5)*t),6)
print("t=1/25: stocks, signed phases, Gram, full rank, J=17/4032; witness=211/225")
t=Q(5,88)
check_point(anchor_family(t),t,0,5)
print("t=5/88: stocks, signed phases, Gram, rank 5, J=17/4032; witness=361/396")
M=extension()
check_point(M,Q(3,44),Q(115,432),6)
eq(response(M,P[1]-P[5],px),Q(59,66))
print("Reviewer extension t=3/44: stocks, signed phases, Gram, full rank, determinant squared=115/432, J=17/4032; witness=59/66")
print("All three point checks preserve non-silent tag0 rank 3; no arbitrary-M conclusion.")
