# Can one response stay local under repeated composition?

**A conditional result from Batch 51.** If the same linear rule on the archived 7 × 7 cycle space respects all grid symmetries and is more than scalar multiplication, at least one of its first eight powers has a nonzero coefficient at displacement (3,3). This is the maximum possible wrapped Manhattan distance, six. The projector argument below gives nine powers. The [sign argument](locality.md) reduces that to eight. [An exact construction](sharp.md) shows that all eight can be necessary. The nearest-neighbor sum first reaches that corner on its sixth power.

Here support means the support of the unique scalar translation kernel on the entire cycle space, as in v15.35. A nonzero coefficient need not produce an observable change for a particular input. Repeated composition is a mathematical test. It supplies neither physical time nor a reason for a second operation to occur.

## The result for every odd prime side length

Let p be an odd prime and m = (p−1)/2. Take real edge currents on the periodic p × p square grid with zero boundary. Require the rule T to be linear and to commute with translations and the square symmetries, including reflections. Write d = (m+1)(m+2)/2. If T has r distinct eigenvalues and is nonscalar, **some power Tⁿ with 1 ≤ n ≤ r−1 ≤ d−1 has nonzero kernel coefficient at (m,m)**. Thus requiring all these powers to stay within radius p−2 forces T = cI. The converse holds for every real c, including zero.

**Why the scalar kernel is unique.** In the [frequency decomposition](algebra.md) every nonzero frequency has a one-dimensional complex cycle space. The two-dimensional zero frequency admits only a scalar under the square symmetries. The multipliers are therefore scalars, constant on the d frequency orbits indexed by 0 ≤ i ≤ j ≤ m. Every frequency occurs. Inverting the finite Fourier transform gives a unique scalar translation kernel. Composition multiplies the multipliers, so T is diagonalizable even when several orbits have the same value.

**Corner lemma.** Choose a nonempty union S of frequency orbits that excludes the zero frequency. The projector onto these frequencies has nonzero corner coefficient. Indeed, let ζ be a primitive pth root of unity and let n_j count the members (u,v) of S with u+v = j modulo p. Up to multiplication by p², the coefficient is

`∑ n_j (ζᵐ)ʲ`,

using one of the two equivalent Fourier signs. Since ζᵐ is primitive, its minimal polynomial is 1+x+⋯+x^(p−1). This follows by substituting x+1 and applying Eisenstein at p. A zero coefficient would force all p counts equal.

Swapping coordinates pairs all members in the zero-sum class because its only possible fixed point, the origin, is excluded. Thus n₀ is even. If all counts agree, every class has even size. Each class j has at most one swap-fixed point, (j/2,j/2), so none can occur. S contains no diagonal point. Reflecting one coordinate sends the anti-diagonal to the diagonal. Hence n₀ = 0, and equal counts would make S empty. This proves the lemma.

**Power bound.** Choose an eigenvalue λ different from T's value on the zero frequency. Its projector is the product of (T−μI)/(λ−μ) over the other distinct eigenvalues μ. Its support in frequency is a set S as above. Its translation coefficient at (m,m) is nonzero, yet the projector is a linear combination of I,T,…,T^(r−1). The identity contributes zero at the corner. At least one of those positive powers must contribute.

This applies separately to every member of a composition-closed family whose members all omit that corner. No continuity or positivity is needed. Closure alone imposes no such exclusion. A scalar family may still differ in gain, sign or the possibility of zero response.

## Checks and exceptions

- **One use.** The adjacency sum A has radius one. At (3,3) on the side-seven grid the first six positive powers have coefficients 0, 0, 0, 0, 0, 20. There are 20 shortest orderings of three horizontal and three vertical steps.
- **Exact finite check.** All 511 nonempty unions of the nine nonzero side-seven frequency orbits have unequal residue counts. No floating-point threshold is used.
- **Composite side.** On the 9 × 9 grid average the nine translations by pairs from {0,3,6}. The subgroup average is an equivariant nonscalar idempotent. All its positive powers have radius six, below the maximum of eight.
- **Symmetry matters.** Averaging only the horizontal translations on side seven is an idempotent of radius three. It fails covariance under axis exchange.

Run [algebra.py](algebra.py) and compare with [algebra.json](algebra.json). The prime-size argument is a proof independent of the finite enumeration.
