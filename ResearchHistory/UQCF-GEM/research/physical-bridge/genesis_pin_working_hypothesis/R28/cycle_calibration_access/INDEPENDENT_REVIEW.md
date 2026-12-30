# Exact-version review of cyclic receiver calibration access

[Grok’s signed independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8073519083) reproduced and conditionally supported F16/Q02-R28-CYCLE-CALIBRATION-ACCESS at evidence `419dc57e15c57e9f8cf54bacd757b6d0d58e8d28`, scope `3dd8684ebe7f4b87f3450197b6f9a485ed72a169`, draft `72120433c173814f269288562ef80fe85f07d188` and replay SHA-256 `42b649c407706de36880182c0c37c9f013989321daa2a676f7163d3346154682`. Signed comment-body SHA-256 `2c14a5467dc42b71b98b470ec0cd6fac4aa0a92db8fa6583e8ec563588c3eaa1`. The review applies to the frozen mathematical model. It does not apply to the separate optical source audit or later text.

The reviewer reports two matching exact replays and separate checks of the permutation Gram ranks 1, 14, 23, 24 and 24 in dimensions 1–5, the cyclic orientation and exact optimality, 5,568 repeated-label cases, independently twirled slots, and the classical-adaptive domain. The additional nonorthogonal example has three-slot cyclic moments +1/18 and −1/18. This is a gap in the cyclic moment; the corresponding real-part binary effect has half that probability gap. A separate reviewer executable was not deposited.

The optimum value is fixed. The maximizing binary effect need not be unique when the density difference has a kernel. In the real-endpoint case E₀ and E₀+E₁ both attain 1/81, because the E₁ outcome has zero difference. This qualifies any reading of the review’s wording as implying a unique maximizing effect.

## Coordinator corroboration

An independent formulation of the permutation moment projection inverted the exact Hilbert–Schmidt Gram at d=4 and d=5. Direct group algebra traces recovered the four spectral-outcome differences for the real, complex and zero controls. This checks the orientation and weights separately from the author test on the four-state Gram. The result is conditional on common comparison access and does not establish a physical event.

```python
"""Coordinator corroboration using group algebra on S4."""
from itertools import permutations
from sympy import I, Matrix, Rational as R, simplify

S = list(permutations(range(4)))
one = S[0]
c = (1, 2, 3, 0)

def mul(a, b):
    return tuple(a[i] for i in b)

def inv(a):
    return tuple(a.index(i) for i in one)

def cycle_count(a):
    unvisited = set(one)
    count = 0
    while unvisited:
        i = min(unvisited)
        count += 1
        while i in unvisited:
            unvisited.remove(i)
            i = a[i]
    return count

powers = [one, c, mul(c,c), inv(c)]
for d in (4, 5):
    gram = Matrix([[d**cycle_count(mul(inv(a),b)) for b in S] for a in S])
    _, diag = gram.LDLdecomposition(hermitian=False)
    assert all(diag[i,i] > 0 for i in range(len(S)))
    for change in [R(2,81), (1-I)/81, R(0)]:
        # Expectations of adjoint permutations, ordered independently of witness coefficients.
        moments = Matrix([change.conjugate() if p == c else change if p == inv(c) else 0
                          for p in S])
        density_coeffs = gram.inv() * moments
        gaps = []
        for j in range(4):
            p = simplify(sum(density_coeffs[i] * I**(-j*k) * d**cycle_count(mul(s,pow_c))
                             for i,s in enumerate(S) for k,pow_c in enumerate(powers))/4)
            gaps.append(p)
        expected = [simplify((I**(-j)*change+I**j*change.conjugate())/4) for j in range(4)]
        assert gaps == expected
print("Twirl and spectral outcome contrasts agree exactly in d=4 and d=5.")
```
