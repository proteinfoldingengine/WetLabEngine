# Exact-version review disposition — [255] §5.6.57

F16 / Q02-R28-ONE-TAG-MIXED-RECORD · RAOP 1.2 · 22 Dec 2026 UTC

- Frozen evidence: [df3ed391](https://github.com/proteinfoldingengine/WetLabEngine/commit/df3ed3919f61132b3285de54cb9703d4d7025179); [scope 2a51f676](https://github.com/proteinfoldingengine/WetLabEngine/commit/2a51f6762094909b0d786d22e6c79fc2169b4ca8); reviewed manuscript [7c3c9731](https://github.com/proteinfoldingengine/WetLabEngine/commit/7c3c97318d09b4ce4a1bc4e029ac6cbcc42b35d3).
- Independent reviewer: proteinfolding-grokbot (verified GitHub identity, profile ID 343582346), [signed review 7961166268](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7961166268). Verdict reproduced and conditionally supported, no mathematical correction. Reports two matching 208-assertion author replays, plus two matching independent 54-check runs; separate reviewer script not deposited. Exact review covers proof, scope, §5.6.57, verifier and replay. Upstream [253],[254] transitive, original raw lineage not reopened.
- Coordinator corroboration (not a second independent reviewer): downloaded exact author verifier, SHA256 078aa38b788f5c7d08cfafb54ca08a928372ba80abadd9d5837d6f28727443c7; two independent executions byte-match frozen 279-byte output SHA256 7a4c29a08783920f72dde558c31de8ed45335392b00e1ad8d8ed7f68d68ae3c9. Separate coefficient-Gram checks below corroborate all 36 first-tag block permutations at each of I/2 and original_raw, O1/O2 sharp/nonisometric witnesses, O3/O4 failures, coherent strict weakening and dropped-tag silence. This is not a check of all possible transformations.
- Conclusions unchanged: positive same-input unread floor and quiet equality conditional on supplied fixed source, faithful B, full RO equality at B, first pure old tag and fixed effect/quiet diagnostic. Full channel and second tag not required; global isometry checked independently. Actual physical occurrence, intrinsic tag identity, partition and operation not derived; identity remains viable. No adoption, C3 or security claim.
- Next test: independent invariant implying old-tag purity without prescribing logical input, or intrinsic extremal scalar sufficient for the floor. Check overlap with TP-0028's different visible full-line decomposition and factorization obstruction first.

## Coordinator independent implementation

Python 3 / SymPy; no random inputs. Save the following exactly as a script (UTF-8, final newline). SHA256 1454eb3d43f722adfc29f15dbe918f56a595be80e6205a46e11c899b1ff7eb7c.

```python
"""Independent exact coefficient covariance and scalar controls for [255].
No import from the author's verifier; deterministic named and finite permutation checks.
"""
import itertools
import sympy as s
R=s.Rational
G=s.diag(1,22,1,1,1,22)/24
G[1,5]=G[5,1]=7*s.sqrt(3)/24
F=s.diag(1,22,1,0,0,0)*R(17,2592)
K=s.diag(0,1,0,0,0,0)*R(17,216)
I=s.eye(3)
B0=s.Matrix([[R(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,R(5,14)]])
B1=s.eye(2)/2
assert G.det()>0
def cov(M,B):
    X=s.kronecker_product(B,I)
    return (M*X*M.H-X).applyfunc(s.simplify)==s.zeros(6)
def iso(M):
    N=M.H*G*M
    # inner product from corresponding pointer slices
    return s.Matrix(2,2,lambda i,j:s.simplify(sum(N[3*i+k,3*j+k] for k in range(3))))==s.eye(2)
def scalar(M,B,L):
    P=M[:,[0,3]]
    return s.simplify(s.trace(B*P.H*L*P))
def analyze(M,B):
    J=scalar(M,B,F)
    S=scalar(M,B,K)
    assert J==s.simplify(B[0,0]*R(17,2592)+R(7,4)*S)
    assert J>=B[0,0]*R(17,2592)
    return J,S
for name,B in [('half',B1),('original_raw',B0)]:
    ro=unitary=both=0
    for p in itertools.permutations(range(3)):
        for d in itertools.permutations(range(3,6)):
            M=s.eye(6)[:,[*p,*d]]
            same=cov(M,B); valid=iso(M)
            ro+=same;unitary+=valid;both+=same and valid
            if same and valid: analyze(M,B)
    print(name, 'permutations 36; RO',ro,'isometric',unitary,'both',both)
    assert (ro,unitary,both)==((36,24,24) if name=='half' else (6,24,6))
A=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
D=I; Z=s.zeros(3)
M=A.row_join(Z).col_join(Z.row_join(I))
assert cov(M,B1) and iso(M)
assert analyze(M,B1)==(R(187,2592),R(17,432))
print('O1',analyze(M,B1))
C=B0[0,1]/B0[1,1]*(D-A)
M=A.row_join(C).col_join(Z.row_join(D))
assert cov(M,B0) and not iso(M)
assert analyze(M,B0)==(R(697,10080),R(187,5040))
print('O2',analyze(M,B0))
M=s.diag(1,2,1,1,1,1);assert not cov(M,B0);print('O3 rejected')
D=s.Matrix([[1,0,0],[0,R(891,3341),R(3220,3341)],[0,-R(3220,3341),R(891,3341)]])
M=s.diag(I,D);assert not cov(M,B0) and not iso(M)
print('O4 rejected')
C=B0[0,1]/B0[1,1]*(D-I)
M=I.row_join(C).col_join(Z.row_join(D))
assert cov(M,B0) and iso(M) and not cov(M,B1)
assert analyze(M,B0)==(R(17,4032),0)
print('coherent strict weakening',analyze(M,B0))
P=s.eye(6)[:,[3,1,2,4,0,5]]
assert iso(P) and cov(P,B1) and scalar(P,B1,F)==0
print('dropped first tag silent despite isometry and equal RO')
```

## Recorded output

SHA256 992dae78176416274acbed1a54aba99667f423595be2e5d7f7c6813461b98590 (UTF-8, final newline).

```text
half permutations 36; RO 36 isometric 24 both 24
original_raw permutations 36; RO 6 isometric 24 both 6
O1 (187/2592, 17/432)
O2 (697/10080, 187/5040)
O3 rejected
O4 rejected
coherent strict weakening (17/4032, 0)
dropped first tag silent despite isometry and equal RO
```
