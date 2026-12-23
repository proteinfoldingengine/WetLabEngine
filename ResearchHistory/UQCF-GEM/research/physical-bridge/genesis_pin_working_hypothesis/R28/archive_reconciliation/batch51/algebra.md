# What the ten weights can and cannot specify

**Scope.** This reconstruction concerns linear maps from cycle currents to cycle currents on the given grid. It uses every translation, reflection and quarter turn, with the sign of a reversed edge included. It does not convert a vertex imbalance into a preferred current. See the [pinned sources](sources.json), rows 3241–3247.

## Why there are ten parameters

On an odd periodic L × L square grid, use edge coordinates pointing right and up. Complex frequency (u,v) has two edge amplitudes. The boundary condition gives the row (ζᵘ−1, ζᵛ−1), up to Fourier sign, for ζ a primitive Lth root of unity. The row has rank one except at zero. The cycle dimension is therefore L²+1.

A translation-equivariant operation preserves each frequency. It is scalar on each nonzero cycle line. On the two constant flows, commuting with coordinate reflection and exchange forces a scalar as well. Square symmetries permute the nonzero lines by signed permutations of (u,v). The multipliers must agree on each orbit, and this suffices. Since inversion is a symmetry, conjugate frequencies have identical multipliers, which must be real for a real map. Conversely each choice of real orbit weights gives a real map. Every frequency occurs, so the scalar translation kernel representing this map is unique.

For L = 7, the unordered pairs drawn with repetition from 0,1,2,3 give ten orbits. The constant sector has dimension two. Three axis sectors and three diagonal sectors have dimension four each. Three remaining sectors have dimension eight each. Thus the real commuting algebra is ten copies of the real field with componentwise multiplication. A nonzero law modulo a common scale has dimension nine. Dividing by **positive** scales alone still distinguishes T from −T.

## What changes over the rationals

Let A sum the four unit translations. Write cᵢ = ζⁱ + ζ⁻ⁱ for i = 1,2,3. The three numbers solve x³+x²−2x−1 = 0 by summing all seven roots of unity. The four kinds of adjacency eigenvalue are 4, 2+cᵢ, 2cᵢ and −1−cᵢ. In the last case two distinct c values sum to −1 minus the third. Their minimal factors are

```text
x − 4
x³ − 5x² + 6x − 1
x³ + 2x² − 8x − 8
x³ + 2x² − x − 1
```

The cubics have no rational roots and are distinct. Their product with x−4 is the minimal polynomial. The first ten powers starting at I span the full algebra. This holds over the rationals too because the commuting equations have rational coefficients and their rank does not change on extending scalars.

The Chinese remainder theorem gives one rational field and three cubic fields. Each cubic groups three conjugate sectors, giving rational block dimensions 2,12,12,24. The algebra still has dimension ten over the rationals. For a rational operator the weights in a triple must be conjugate. In particular, a triple of individually rational weights must be constant.

**Qualification for v15.33 and v15.36.** Exact rational arithmetic on a list of weights does not guarantee a rational matrix in the original edge coordinates. For example, the weights 1 through 10 cannot satisfy the conjugacy requirement in any ordering. The v15.33 count of 1,024 idempotents is correct for independently assignable real or split weights. For rational operators there are only **16**, since each field has just two idempotents. Excluding zero gives 1,023 and 15 respectively. Neither restriction selects a unique map.

## Composition, positivity and admissibility

For a continuous real family on t ≥ 0 with T(0) = I and T(s+t) = T(s)T(t), every scalar weight satisfies w(t) = w(t/2)². Repeated halving and continuity at zero exclude vanishing. Taking logarithms gives the continuous additive equation, hence wᵢ(t) = exp(bᵢt). This leaves ten real rates. Normalizing by a common positive factor at each t removes one common rate, an additive shift of all bᵢ. Multiplying all rates by the same factor instead changes the parameter scale. Contractivity for the usual Euclidean norm requires bᵢ ≤ 0 and leaves a full-dimensional family.

Even **two rational, normalized, radius-one contractions** satisfy stronger illustrative conditions. Take (4I+A)/8 and (6I+A)/10. Their kernels are nonnegative and sum to one. Their spectra lie in [0,1] since adjacency eigenvalues lie in [−4,4]. Both preserve constant flows. They differ on nonconstant frequencies, so they are not proportional. Each generates a discrete family by powers. This uses a mathematical notion of positivity and does not supply a physical order or a quantum channel. Requiring a **common strict radius bound on every power** is a different assumption with a [stronger consequence](persistence.md).

The v15.37 inventory classifies 14 families. Its zero constraint rank refers to equations admitted by that audit. Missing maps or unadopted assumptions are exclusions from the test. No exhaustive impossibility follows. In v15.38, the controls A, I+A² and A−A³/16 respect the symmetries and preserve cycles because translations commute with boundary and the four directions form one orbit. Our independent kernel check finds rank three at each of L = 5,7,9. Thus even a size-independent formula and the specified symmetry tests permit distinct rules. The archival distinction between admissibility and selection survives.

## Reproduce

Run `python -B algebra.py` with standard Python 3.10 or later, assertions enabled. Compare with [algebra.json](algebra.json). The [script](algebra.py) uses exact circular convolution, rational elimination and finite orbit enumeration. The scope is algebraic. It does not independently certify the completeness of the 14 historical families, their original timing or any physical interpretation.
