# TP-0028 independent review disposition — 22 December 2026 UTC

- Evidence [0f51aa2c93f765522b6cf2aafb657c7d55a50eee](https://github.com/proteinfoldingengine/WetLabEngine/commit/0f51aa2c93f765522b6cf2aafb657c7d55a50eee), [original PR #494](https://github.com/proteinfoldingengine/WetLabEngine/pull/494), merged working-copy note at 6964c977ef1273b93266b1b3192a5e9b33008b42. [Original handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7961328127).
- [Grok exact-version review 7961845552](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7961845552), signed proteinfolding-grokbot identity (profile 343582346), reproduced and conditionally supported, no mathematical objection. All four frozen files opened, proof and script read in full; inherited source fixture and lineage not reopened. Exact coefficient and physical dimensional controls, exact graph integers, exact Gram-level refactorization plus labeled numerical physical marginals. Two passing author runs in Python 3.13.5/NumPy 2.5.5 match each other but not recorded bytes (last-digit differences in four values). Review reports separate exact implementations, not deposited. Explicit four-block link magnitudes not recalculated; exact physical refactorization beyond Gram level and arbitrary whole-state examples not independently exhausted; no empirical or adoption claim.
- Coordinator independently fetched four exact blobs and checked all four file SHA256 values reported by reviewer. Replayed the frozen numerical & integer verifier with recorded Python 3.12.16/NumPy 2.3.5: byte-identical 1,545-byte output SHA256 46ea206eeed2c80a4634fc92ebd5391ca6f9ccc094e442d04753664d11bde161, all 350 tolerance checks (max residual 1.818e-14) and graph output passed. This corroborates the recorded environment without claiming reviewer's differing bytes were identical.
- Separate coordinator exact coefficient checks below confirm characteristic spectrum distinct, 2D weight 1/24 and input compression, ranks and affine weights, positive common interior summand 1/1000 (1/100 too large), signed compression determinant, purity and endpoint overlap. Not a second independent reviewer. No exact physical refactorization replay beyond the frozen numerical check.
- Conditional structure only: full affine endpoint positivity of contributions and remainders with common weights is necessary for the no-silent-contribution claim. The two interior records alone permit a common contribution. Shared hidden dimension, rank-two full-state support and purity are extra premises for common isometry. Distinct physical factorization preserves abstract visible pair (common unitary) and both marginals on the line but silences the original named paired statistic; physical subsystem identities remain undetermined. Separate graph reconstruction is not proved equivalent to quantum model.
- Next: find an independently inherited relationship that excludes the silent refactorization without a designated receiver/partition, or establishes the full affine consistency of contributions, and test approximate stability without assuming the result. No native action, C3 or adoption.

## Separate exact coordinator implementation

SHA256 ec10a9a6bbea482bf292e799dbfbe45a26069dffeb9ef223e618b35de1bcbdb6; UTF-8, final newline.

```python
"""Exact six-dimensional independent coefficient-space TP-0028 checks.
Use source Gram only. No author code imports, numerical sampling or graph rerun in this script."""
import sympy as s
Q=s.Rational
a,b=Q(9,14),Q(5,14)
c0,c1=-s.sqrt(3)/7,-Q(3,7)
d=c0-c1
I=s.eye(3)
G=s.diag(1,1,22,1,1,22)/24
G[2,5]=G[5,2]=7*s.sqrt(3)/24
def B(c): return s.Matrix([[a,c],[c,b]])
def rep(c): return s.kronecker_product(I,B(c))*G
M0,M1=rep(c0),rep(c1); D=M1-M0
l=s.Symbol('lambda')
r=[d/24,d*s.sqrt(22-7*s.sqrt(3))/24,d*s.sqrt(22+7*s.sqrt(3))/24]
assert s.simplify(D.charpoly(l).as_expr()-s.prod(l*l-v*v for v in r))==0
assert all(s.simplify(v*v-w*w)!=0 for i,v in enumerate(r) for w in r[i+1:])
P=s.diag(1,1,0,0,0,0)
assert P*M0==M0*P and P*M1==M1*P
assert s.trace(P*M0)==s.trace(P*M1)==Q(1,24)
for M,c in [(M0,c0),(M1,c1)]: assert 24*M[:2,:2]==B(c)
print('six distinct eigenvalues, common 2D weight 1/24, two recovered inputs')
c=s.sqrt(a*b); L,R=rep(c),rep(-c)
assert L.rank()==R.rank()==3 and (L+R).rank()==6
q0,q1=[s.simplify((1-k/c)/2) for k in (c0,c1)]
assert q0!=q1 and q0>0 and q1<1
assert (M0-((1-q0)*L+q0*R)).applyfunc(s.simplify)==s.zeros(6)
assert (M1-((1-q1)*L+q1*R)).applyfunc(s.simplify)==s.zeros(6)
print('endpoint ranks 3+3, sum rank 6, same positive affine weights')
# For GL coordinates, positivity of M-eps*I is congruent to C-eps*G^-1.
def pos(A): return all(s.simplify(A[:i,:i].det())>0 for i in range(1,7))
for c in (c0,c1):
    assert pos(s.kronecker_product(I,B(c))-G.inv()/1000)
assert not pos(s.kronecker_product(I,B(c0))-G.inv()/100)
print('common interior 1/1000 identity permitted; 1/100 too large')
m=2*s.sqrt(a*b)
GG=s.Matrix([[22,7*s.sqrt(3)],[7*s.sqrt(3),22]])
L=s.diag(s.sqrt(a),s.sqrt(b));N=s.diag(s.sqrt(b),s.sqrt(a))
H=(L*GG*N+N*GG*L-m*(L*GG*L+N*N)).applyfunc(s.simplify)
assert s.simplify(H.det())==Q(4899,98) and H[0,0]>0
assert s.trace(B(c0)**2)==Q(65,98)
assert (a-b)**2==Q(4,49)
print('signed compression determinant 4899/98, purity 65/98, overlap squared 4/49')
```

## Recorded output

SHA256 f97b99c5297b8e4f777cf3d8c3df063fcaa9a671bea6ffea8564b1cd931a0d36.

```text
six distinct eigenvalues, common 2D weight 1/24, two recovered inputs
endpoint ranks 3+3, sum rank 6, same positive affine weights
common interior 1/1000 identity permitted; 1/100 too large
signed compression determinant 4899/98, purity 65/98, overlap squared 4/49
```
