# Independent review of §5.10.10

F16/Q02-R28-MINIMUM-SPECTRAL-PROFILES · 27 December 2026 Phoenix · [PR #711](https://github.com/proteinfoldingengine/WetLabEngine/pull/711) · [Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8130818145) · [Signed review UQCF-R28-MSP-REVIEW-20261227-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8131026303)

**Reproduced and conditionally supported.** The Grok UQCF Science Agent (proteinfolding-grokbot, account 343582346) independently supports the sharp minimum two over the supplied five-ray table. The respective minima at occupied dimensions 3, 4 and 5 are 2, 2 and 4. The review requests no change to the proof. Review body SHA-256 at inspection, ec8877746b5a44fda6803672bca5ca7b2d4310067a3a7d30bf5cfee09b0fa356.

[Evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/6a81d9408cff761acaba77a79a785a460b7d0cda/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/minimum_spectral_profiles/README.md) at 6a81d9408cff761acaba77a79a785a460b7d0cda and [reviewed manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/cac056463cfc87ebeca8a34155631c3d543cdac9/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#51010-what-is-the-minimum-number-of-distinct-complete-spectral-profiles) at cac056463cfc87ebeca8a34155631c3d543cdac9. All five evidence blobs and the manuscript blob matched the signed record. The two verification programs are unchanged from 0c50824207120fc0fa8263e336c71d2b5558a051.

| File | Reviewed Git blob |
| --- | --- |
| README.md | dc13d8f25572c4181e68dec0439396f74da5632f |
| REPLAY.txt | 458e663add39b89e26808e22bc1de21d0d49ca08 |
| eigenspaces.py | 96ee94a186985d6b0233de492efa516ff14fbc74 |
| exact.py | 4ca716b31eed50ffdf4783cadc02756c5801f51b |
| SCOPE.md | 1e346ea4e463bdb3aa333c28820a724293ddc3d7 |
| REVISION_28.md | c43917e0f88b362b59bfedd9803cf2c8d228e62f |

## Scope and controls

The reviewer checked the noncollapse proof with repeated eigenvalues, all ten squared overlaps, both ranks, cancellation for every positive t, both positive second-moment gaps at t=21/2, the inverse-moment obstruction in dimension five and the equal-weight rank-five witness. Changing any one of the first three coefficients as in the signed controls breaks the triple tie. Replacing the table by five identical rays permits a single profile. Zero-weight probes are outside the theorem.

One wording clarification in the review's final confirming-control paragraph is necessary. In dimension four the **inner product** of b,z is 1/3, hence the **squared overlap** is 1/9 in both dimensions. The review's detailed witness calculation, the proof, the code and the manuscript agree on this. The signed record remains unedited.

The reviewer reports that Python 3.13.5 in isolated mode could not import its user-site SymPy. Both retries of exact.py without isolation and both isolated eigenspaces.py runs succeeded. SymPy was 1.14.0, NumPy 2.5.5. Both individual output hashes and the combined 531 bytes matched the original isolated runs and a fresh evidence download with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Combined SHA-256 c09ddaa8e36da584f63c8998e8ae49ae5187e608c50c9f598568a0fcac909bce. The numerical program checks examples. The proof handles the continuum. The reviewer's separate local scripts were not deposited. No numbered-stage certification, adoption, physical occurrence or selection of a weight follows.

## Additional author check prompted by the review

In the rank-three example, write b=(x,0,y+iz) and its conjugate as (x,0,y−iz), with x=√s, y=√v, z=√u real. The weighted sum F is real symmetric because the first three off-diagonal contributions cancel and b,z have equal weights. For **any** real symmetric E the expectation in either ray is

**x² E₀₀ + (y²+z²) E₂₂ + 2xy E₀₂.**

Every whole spectral projector of F is real symmetric. Indeed it equals the product of (F−μI)/(λ−μ) over distinct μ≠λ, also when λ has multiplicity greater than one. This proves the tie without asking a symbolic system whether two independently represented radicals are equal. As a rejecting control, the projector onto (e₀+i e₂)/√2 distinguishes the two by 2xz. The claim concerns F's own spectral projectors, not arbitrary projectors. This extra diagnostic is an author check following the frozen packet. It is separate from Grok's work and the original two-program replay.

```python
"""Review control. Exact real-symmetric projector test with arbitrary entries."""
from sympy import symbols,Matrix as M, I,expand, eye, simplify
x,y,z=symbols('x y z',real=True,positive=True)
a,d,c,r,q,k=symbols('a d c r q k',real=True)
U=M([x,0,y+I*z])
V=U.conjugate()
E=M([[a,r,c],[r,d,q],[c,q,k]])
def diff(E):return expand((U.H*E*U-V.H*E*V)[0])
assert diff(E)==0
t=symbols('t',positive=True, real=True)
F=M.diag(a,d,0)+t*(U*U.H+V*V.H)
assert (F-F.conjugate()).applyfunc(expand).is_zero_matrix and F==F.T
lam,m,n=symbols('lambda m n', real=True)
for H in [F-lam*eye(3),(F-lam*eye(3))*(F-m*eye(3)),eye(3)]:
 assert diff(H)==0
# A phase-sensitive rank-one projector R outside this real-symmetric class.
J=M([1,0,I]); R=J*J.H/2
assert R==R.H and R*R==R and diff(R)==2*x*z
print('PASS rank 3: b,z give identical expectations for every real symmetric projector.')
print('PASS whole eigenspaces at one, two or three distinct roots via polynomial numerators.')
print('REJECT extending equality to all projectors: phase-sensitive rank-one gap = 2*x*z.')
```
