# Do the informational relationships select the generator?

Revision 27 · 17 December 2026 · Author calculation pending independent review

**No under the current static premises.** The same writer, sector projectors, preparation pair and state overlaps admit both exact recurrence and exact nonrecurrence. Even a complete curve of one signed local probability difference is insufficient. This conclusion leaves open selection by an additional physical law.

## What is held fixed

Use the [four preparations](../R25/four_arm.py) and the [occupied three-sector reduction](LOCAL.md). The two projectors obey PAP = P/24. A common change of basis carries P and A to the corresponding new projectors. Both P−A and P+A transform consistently under every such change. Both use just the given projectors with equal magnitude and preserve all global inner products. Both have nonzero initial slopes for the joint detector and local A contrast. No extra participant, start pulse or ordering distinguishes these choices.

The family H = aP−bA is used as a set of counterexamples. If the static premises forced one relative coefficient without prescribing a generator, every member compatible with those premises would have to agree. The coefficients are real with ab nonzero unless stated. A common scaling changes the parameter scale, and negating both reverses its orientation. Neither changes b/a. We use the occupied space throughout, without promoting these trial generators to a physical law.

## Recurrence classification

Write k = b/a and take a = 1 by choice of parameter scale and orientation. In addition to the zero mode, the eigenvalues are (1−k ± Ω)/2 with Ω² = 1 + 11k/6 + k². By the [signed restoration proof](RESTORATION.md), a positive exact full return exists precisely when the two nonzero eigenvalues have rational ratio. Equivalently η = (1−k)/Ω must be rational. The rationality test is equivalent because the frequency ratio is (η+1)/(η−1).

| H | η | Exact return |
|---|---|---|
| P−A | 0 | Yes |
| P+A | 2√6 | No |
| P+(17/6)A | √138/6 | No |
| P+(11/6)A | 17/6 | Yes |
| P−2A | −√78/26 | No |
| P−(35/18)A | −17/52 | Yes |

Thus specifying equal magnitude alone or either relative sign alone does not settle the issue. In fact dη/dk = −23(1+k)/(12 Ω³). Every open coefficient interval contains a subinterval on which η varies strictly. Since rationals and irrationals are both dense, every such interval permits both outcomes. Exact recurrence occurs for a countable dense set. No probability distribution on coefficients is assumed. A finite-precision interval cannot by itself certify exact nonrecurrence. Both classes admit arbitrarily close returns here.

## A stronger ambiguity even with local response data

Let ΔA and ΔP denote plus minus minus expectation differences for the A and P projectors, starting with α = 0 and β = ±π/2. The [reset calculation](RECURRENCE.md) gives

    ΔA(s) = (5/432) sin(Ωs)/Ω.

Replacing k by −11/6−k leaves Ω unchanged. In particular P−A and P+(17/6)A predict identical signed A contrasts for all s. The first returns at T = 2π/√(23/24). The other has no positive exact return. At T the Frobenius distance of its signed joint difference from the initial one is approximately 0.109337. This degeneracy concerns one signed contrast. It does not assert equality of both raw probabilities or of the entire local density.

## What additional data suffice without a time order?

A fixed generator preserves its own expectation. For these matched starting states both contrasts vanish initially. Consequently aΔP = bΔA at every point on their common orbit. If ΔA is nonzero, the ratio ΔP/ΔA gives k from a single matched pair of states. Swapping plus and minus flips both signs and preserves the ratio. This requires no ordering of snapshots or known elapsed duration. It **does** assume the two-projector generator family, the original zero contrasts and a genuine evolved pair. P is a joint property. Inferring a coefficient from a resulting state differs from deriving why the source selects it. When both contrasts vanish this particular test is inconclusive.

The original α = π/2 preparations do not supply that missing pair. They have ΔA = 0 and ΔP = 5/432. Indeed the individual P changes from α = 0 are −2uv ± 2vw with (u,v,w) = (8/9,1/24,5/72), while neither A probability changes. These preparations cannot be endpoints of that initial pair under any fixed H with a nonzero, even allowing distinct durations for the two signs. Pure A rotation (a = 0) does connect them and is periodic. Revision 27 correctly treats the four preparations as comparisons. Treating them as a demonstrated trajectory of both terms would add an inconsistent premise.

The [balanced feedback coefficients](CLOSURE.md) also follow from a selected generator. Requiring them as initial laws would feed a dynamical result back into the premises.

## Verification

[Symbolic checks](selection.py) · [Direct 27-dimensional replay](selection_numeric.py). From the hypothesis directory with SymPy, NumPy and SciPy installed, run

    python -B R27/selection.py
    OPENBLAS_NUM_THREADS=1 python -B R27/selection_numeric.py

The author replay checked 129 parameter values for each of six coefficient choices, 774 full-space points. Maximum residual was below 7.8 × 10⁻¹⁶. The irrationality and all-parameter claims follow from algebra, not the sample. This result gives no arrow of time, loss of global information or irreversible operational barrier.
