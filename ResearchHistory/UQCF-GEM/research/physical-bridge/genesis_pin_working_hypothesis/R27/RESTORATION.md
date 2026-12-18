# What survives restoration?

Revision 27 · 17 December 2026 · Author calculation, pending independent review

**Exact restoration of the original signed relationship restores both preparations in this model. No record of completed cycles survives in the modeled system. A reset of local sensitivity alone can leave a large common change.**

## Which relationship?

Use the [closure test](CLOSURE.md) without changing its definitions. Δ(s) is the difference of the two token–pointer densities, R = Δ(0), and the original signed phase projection is Φ(Z) = Tr(RZ). Normalize it as C(s) = Φ(Δ(s))/Φ(R). This tests the orientation of the original distinction. Its magnitude as a quantum distinguishability measure is already conserved throughout evolution. No reference, intermediate read, extra interaction, storage or schedule enters the test. The parameter s indexes solutions of the same fixed generator.

Common unitary evolution preserves the Hilbert–Schmidt norm. Hence

    ||Δ(s) − R||²_HS = 2 ||R||²_HS [1 − C(s)].

Restoring the original projection to its initial value is equivalent to restoring the entire signed difference. In general two states could move together while retaining their difference. The following model-specific argument rules that out here.

## Exact return for unequal strengths as well

On each copy of the writer's three-sector span use coordinates SV, AV, BV and metric W = diag(8/9,1/24,5/72). The intact writer direction is e = (1,1,1). Set n = (5,0,−64). For K = aP − bA, Kn = 0, so U = exp(−isK) always fixes n. In this representation Rn = (80i/27)e. Therefore Δ(s) = R implies UR = RU, which forces Ue = e. Since U commutes with K it also fixes Ke. The determinant of the columns n,e,Ke is 69b. For b ≠ 0 these span the entire occupied dynamical space, so U is identity there. Both alternatives individually return, including their encodings. This conclusion does not assume that a nonzero exact return exists. For b = 0, fixing e also suffices since U is identity on its orthogonal complement.

The two potentially nonzero eigenvalues solve λ² − (a−b)λ − 23ab/24 = 0. For two nonzero frequencies a nontrivial exact return requires a rational ratio. Incommensurate frequencies lack such a return. They can approach one arbitrarily closely by simultaneous phase approximation. Compactness and the same fixed-vector proof exclude a finite residual as C approaches one for any fixed generator here.

An identical returned state under identical further dynamics yields identical future probabilities. No observable internal to this model can distinguish the initial state from that same preparation after one or more full returns. The two initial alternatives themselves remain distinct. This does not imply destruction of global information.

## Balanced case and partial resets

Put a = b = 1, θ = √(23/24)s. From the propagator in [local access](LOCAL.md),

    C = (1536 cos θ + 5 cos 2θ)/1541.

Only θ = 2πk restores the signed original relationship. The local A contrast already vanishes at π/2, while other token statistics distinguish the alternatives. At π **every** token-only test gives equal probabilities for the two signs, and the pointer remains I/3. Nonetheless C = −1531/1541. The difference is nearly reversed. The half-turn propagator is I − 2K²/(23/24), and its square is identity.

At that half turn both signs show the same changes relative to their own initial token:

| Sector | Change in probability |
|---|---:|
| Scalar S | −9440/42849 |
| Antisymmetric A | 0 |
| Symmetric traceless B | +9440/42849 |

The token trace distance to its start is 9440/42849 ≈ 0.22031. The original sign is unnecessary to predict this shift. It offers a statistical distinction between the starting and half-turn states, but disappears at the full turn. It cannot count completed cycles or establish a unique history.

## Near restoration

For each preparation let d be the trace distance between its current and initial token–pointer state. Three identical orthogonal writer copies give the same distance as the normalized pure coefficient vector. Put c = cos θ. The zero-frequency weight is p₀ = 80/621 and the product of the other weights is q = 6170881/592344576. Expansion gives

    d² = 2(1−c)[p₀(1−p₀) + 2q(1+c)]
    1−C = (1−c)[1536 + 10(1+c)]/1541.

The ratio increases with c. Taking its limit at one gives the sharp bound

    d² ≤ (66389429/217790208)(1−C).

Thus if C ≥ 0.9999, no event probability for either alternative can differ from its own initial value by more than 0.553 percentage points. This is a bound on probabilities, not a likelihood that a loop occurred.

## Checks and limits

[Symbolic checks](restoration.py) · [Direct 27-dimensional replay](restoration_numeric.py). From the working hypothesis directory with SymPy, NumPy and SciPy installed, run

    python -B R27/restoration.py
    OPENBLAS_NUM_THREADS=1 python -B R27/restoration_numeric.py

The symbolic check corrected a provisional determinant sign to +69b. The direct replay tested 257 balanced phases and the spanning and fixed-vector argument at four other coefficient pairs with five parameters each. Maximum numerical residual was below 1.4 × 10⁻¹³. The general conclusion follows from the proof rather than finite sampling. The conclusion is limited to the specified source family, signed restoration criterion and dynamics. Other states and generators need their own test of whether a common change can survive.
