# Local access with one fixed generator

Revision 27 · 17 December 2026 · Author calculations pending independent review

**Yes while the original token remains present. No for the isolated pointer after the token has been discarded.** This tests a coherent alternative to the [relay](RELAY.md), not an operation following that relay.

## Test and scope

Use the [existing qutrit writer](../R25/four_arm.py), token sectors S (scalar), A (antisymmetric), B (symmetric traceless), range P = VV† and Q = I − P. Start from the same α = 0, β = ±π/2 pair. With the spectator traced out from the start, the states are W± W±†/3 for W± = (S + A ± iB)V. Both token marginals agree, both pointer marginals are I/3 and the alternatives differ jointly. Evolve with only H = aP − bA, constant throughout. No intermediate test, selection, new system, reference access, outcome flag or switching schedule enters the calculation. The tensor split, sector convention, state and generator remain inputs. Local means the entire nine-level token or the three-level pointer. A local response is a difference in predicted statistics. No measurement apparatus is needed for the states to differ.

Let Δ denote plus minus minus in expectation. The original joint click effect is D = Q(I − S)Q. All comparisons use alternative final reads on the same preparations. Never first measure D and then measure the token.

## Exact match in the balanced case

For a = b = 1 the single fixed token effect M = A + S/24 satisfies

**ΔM(s) = −ΔD(s) for every real evolution parameter s.**

M is a valid binary effect with eigenvalues 1, 1/24 and 0. It is an analysis choice found for this model. The sector probabilities alone suffice to calculate its expectation. It matches the contrast magnitude, not necessarily the absolute probabilities. At s = π/(2√(23/24)), the two gaps are ±40√138/42849, about 1.09663 percentage points in magnitude. A specific endpoint is unnecessary since the initial slope of ΔM is 85/3888. This result applies to the stated alternatives. It does not establish general local simulation of a joint measurement.

## A control requiring both terms

M can also respond to P alone. To isolate a local response requiring both terms, use the token score L = A − (3/64)S. The coefficient is the ratio of the intact sector weights. Under P alone both sectors have the same amplitude multiplier starting from these preparations, so the score cancels. Under A alone both populations are constant. At a = b = 1, writing r = √(23/24),

ΔL(s) = −5 sin(rs)[1 − cos(rs)]/(432 r³).

More generally, derivatives of order 0, 1 and 2 at zero vanish. The third is −5ab(2a+b)/432. At b = −2a the fifth is −5a⁵/288. Thus the score becomes sensitive for every sufficiently small positive s exactly when ab is nonzero. This is a score rather than a probability. The local binary effect (I+L)/2 gives half its signed gap. Even the unweighted A population alone has slope 5a/432. The joint detector slope is −85b/3888. These separate controls rule out inferring that one detector triggers the other. Both terms are necessary only for the chosen score. Conservation of H gives aΔP = bΔA since their initial gaps vanish.

## Proof and checks

The invariant basis is SV, AV, BV with metric G = diag(8/9,1/24,5/72). Each basis element is a three-column map. Their cross Gram matrices vanish and their squared norms are the respective weights times I. P maps a coefficient triple to its G-weighted sum repeated three times. A keeps only the middle entry. The initial triples are (1,1,±i). For a coefficient vector z the token probabilities are Gii |zi|². Orthogonality in the writer's operator basis removes token off-diagonals. The pointer remains I/3 because each sector separately contributes a multiple of the identity and cross terms disappear under token trace.

For H = P − A on this span, H³ = r²H. Substitute U = I − i sin(rs)H/r + [cos(rs)−1]H²/r² in z†U†GEUz for each effect E. The [exact script](local.py) checks the identities by rational parametrization of the circle and continuity. It uses repeated i[H,E] for derivatives. Development checks caught a wrong provisional fifth-derivative sign and metric placement in the propagator calculation. The corrected identities also passed a [direct full-space cross-check](local_numeric.py) at 155 parameter combinations with maximum residual below 1.1 × 10⁻¹⁵ in the author run. This is a computational cross-check, not independent peer review.

Run from the hypothesis folder with Python, SymPy, NumPy and SciPy.

```
python -B R27/local.py
OPENBLAS_NUM_THREADS=1 python -B R27/local_numeric.py
```

## Boundary

After the old token is discarded and the spectator is inaccessible, the isolated pointer is identical for both signs. Any common channel applied solely to this identical input gives identical outputs. In the earlier relay the isolated final blank is blind as well. The present construction neither recovers a discarded distinction from the pointer nor demonstrates autonomous downstream use. It establishes local sensitivity on an existing participant before discard. The next question is whether an already specified term responds differently to that token-local component when the joint correlation contribution is separately controlled.
