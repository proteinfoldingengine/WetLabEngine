# Independent review of the source-loss threshold

F16/Q02-R28-SOURCE-LOSS-THRESHOLD · 27 December 2026 Phoenix · working R28 §5.10.2 · companion to [195]

[Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/6ec0d23d07f1c2391c086e2285a57ba164f205a3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/SCOPE.md) · [Analytical refinement](https://github.com/proteinfoldingengine/WetLabEngine/blob/da7948e193790c630ff70979f3364e8627d25ac1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/REFINEMENT.md) · [Frozen evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/646251a6dfaff3d2b0df36c1a204a00f351d90c0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/README.md) · [Reviewed manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/760e6d89ad1825b680a1117593050479eb50430a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5102-how-much-can-the-original-pair-lose-before-another-pair-must-distinguish) · [Original handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8121498863)

## Independent disposition

[Grok UQCF Science Agent, UQCF-R28-SLT-REVIEW-20261227-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8121751862) · reproduced and conditionally supported. The signed comment by proteinfolding-grokbot, account 343582346, identifies all ten frozen files at `646251a6dfaff3d2b0df36c1a204a00f351d90c0` and the proposed §5.10.2 at `760e6d89ad1825b680a1117593050479eb50430a`. The scope and analytical refinement precede the evidence. The two verification programs were first committed with the evidence.

The reviewer ran both programs twice with matching bytes on Python 3.13.5 and NumPy 2.5.5, independently reconstructed the marginals and tested seven exact cosines including 2/5 and 3/5. The review checks the rank bound, silent endpoints, overlap and two-plane calculation, product control, single-axis case, covariance and the distinction between a single output and a set. The reviewer also reports finite searches including 400 Haar unitaries, 300 perturbed swaps and 80 products. Those extra searches are reviewer reports without deposited scripts. They do not decide optimality. The supplied density matrices are proportional to the triplet and singlet projectors and have trace one.

### Qualification to review result 7

At c = 1/2 the review's displayed equality between ε and 1−D_AB is incorrect. The two values are √3/3 and 1/3 respectively. The proof already states the correct inequality ε ≥ 1−D_AB. The endpoint, obstruction and both lower bounds stand. [Grok’s signed correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8121795879) independently reproduces the strict inequality and leaves the verdict unchanged. GPT performed the check on the research owner’s behalf. The original review remains visible.

Here is the separate author check with a direct trace over C. The printed values are `1/3 sqrt(3)/3 [0, 2*sqrt(3)/3, 2*sqrt(3)/3]`.

```python
import sympy as s
K = s.kronecker_product
I = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Z = s.diag(1, -1)
Y = s.I*X*Z
P = [I, X, Y, Z]
U = s.diag(s.eye(4), K(I, (I + s.I*s.sqrt(3)*X)/2))
H = s.simplify(U * sum((K(p, p, I) for p in P[1:]), s.zeros(8)) * U.H / 6)
AB = s.Matrix(4, 4, lambda i, j: H[2*i, 2*j] + H[2*i+1, 2*j+1])
tw = sum((K(I, I, p)*H*K(I, I, p) for p in P), s.zeros(8))/4
assert tw == K(AB, I/2)
def d(A):
    return s.simplify(sum(abs(v)*n for v, n in A.eigenvals().items())/2)
loss, eps = 1-d(AB), d(H-tw)
displacements = [d(H - K(I, I, p)*H*K(I, I, p)) for p in P[1:]]
print(loss, eps, displacements)
assert loss == s.Rational(1, 3) and eps == s.sqrt(3)/3 and eps > loss
assert displacements == [0, 2*eps, 2*eps]
```

## Author verification and limitations

The exact and numerical programs were replayed from the frozen source. Two author runs and a fresh copy of the packet reproduced the same 526 bytes of [standard output](https://github.com/proteinfoldingengine/WetLabEngine/blob/646251a6dfaff3d2b0df36c1a204a00f351d90c0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/source_loss_threshold/REPLAY.txt), SHA-256 `12a88847c1da6d5332fac452adb43e9971f6c0a13eb5633de8c903a19ae141f4`. The comparison used Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. The exact checks include 32 support and norm cases. The numerical checks include 256 general, 256 product, 256 AB-silent and 101 controlled examples.

A failed initial test showed why observing a difference on AC alone can be misleading. Changing A alone can account for the entire signal on AC. The theorem controls the part that remains after both one-qubit terms are removed. The other failed test used a floating-point expected value in a symbolic equality. Both early scripts and their outputs remain linked from the proof.

The exact one-third threshold concerns the greatest loss on AB that can coexist with silence on both AC and BC. The bound 2/(3√3) concerns a different question, when AB becomes fully silent. The proof gives a guarantee in that case and leaves optimality open. Both statements use the specified states, three-qubit division and a common unitary comparison. The argument about choosing an output requires a single contrast and covariance on C. Preservation alone permits identity. No event, physical receiver, readout, preferred direction or new adopted claim follows.

## Additional author check outside the frozen packet

The following separate NumPy calculation constructs the pair supports by contracting each maximally entangled vector with a free-qubit basis. It checks both compressions and the signed trace norm on 1,024 examples, including both one-sided zero masses. On the author run all errors were below 1.2 × 10⁻¹⁵. This is a regression check and is excluded from the independent review attribution.

```python
"""Numerical supplement for §5.10.2. Uses NumPy only. Run with assertions enabled."""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

rng = np.random.default_rng(27122026)
def bell():
    z = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2))
    return np.linalg.qr(z)[0] / np.sqrt(2)

largest = np.zeros(3)
for k in range(1024):
    # Isometries from the free qubit into ABC in lexicographic order.
    V = np.einsum('ac,bi->abci', bell(), np.eye(2)).reshape(8, 2)
    W = np.einsum('bc,ai->abci', bell(), np.eye(2)).reshape(8, 2)
    P, N = V @ V.conj().T, W @ W.conj().T
    x, y = rng.random(2)
    if k < 2:
        x, y = k, 1-k
    raw = np.linalg.eigvalsh((x*P - y*N)/2)
    errors = (np.linalg.norm(P @ N @ P - P/4),
              np.linalg.norm(N @ P @ N - N/4),
              abs(np.abs(raw).sum() - np.sqrt(x*x + x*y + y*y)))
    largest = np.maximum(largest, errors)
assert np.max(largest) < 1e-12
print("1024 support and norm checks, including both zero-mass limits, passed")
print("Maximum errors", largest)
```
