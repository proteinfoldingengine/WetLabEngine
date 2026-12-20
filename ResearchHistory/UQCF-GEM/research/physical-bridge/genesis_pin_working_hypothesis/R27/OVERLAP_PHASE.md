# Which reference choices does overlap exclude?

F16 · proposed Q01-R27-OVERLAP-PHASE · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**The quartet can force relative orientations of complex triangles without forcing physical reference selection.** Three meanings of orientation need separate tests.

## 1. Preserving agreement

The [binary agreement](SHARED_PHASE.md) is Rᵢⱼ = sᵢsⱼ with s = (−1,−1,1,1). On any connected group of edges every assignment realizing R equals s multiplied by a common sign, since the ratio is equal at adjacent vertices. If one sign per ray is required across overlapping groups, one shared ray suffices to equate those multipliers. This is uniqueness of a global representation.

If only agreements must agree, use triples 012 and 123. Multiply their local signs by arbitrary u,v = ±1. Both give exactly the same shared agreement R₁₂. Even R₀₃ = R₀₁ R₁₃ survives. Independent conventions are compatible. The translation between them can be recovered by comparing the two signs on any common ray. Requiring literal equality of these signs already identifies the conventions.

## 2. A stronger test on the actual complex rays

Can local complex geometries be independently reflected and still be parts of one quantum Gram matrix? Keep all six archived overlap magnitudes. Scale rays to squared norm 72. Write G for the Gram matrix and Tᵢⱼₖ = Gᵢⱼ Gⱼₖ Gₖᵢ. This quantity is unchanged by ray rephasing. Reversing traversal conjugates it. For background see [Chien and Waldron](https://www.math.auckland.ac.nz/~waldron/Preprints/Tripleprods/tripleprods.html).

The archive gives squared magnitudes 3844 on 01 and 23, 4770 on 02 and 13, and 3490 on 03 and 12. In increasing index order the four triangle products are 252960 ± 1860i with signs (+,−,−,+). For each retained face supply only its real part 252960. The edge data then fix the absolute imaginary part. This preserves a local geometry up to reflection. It is stronger than binary agreement. No signed phase, dimension or operation is needed for the next test.

### Two triangles sharing an edge

Orient both triangles with the same directed edge first. Keep the opposite edge magnitude as part of the quartet. The exact possibilities are

| Shared squared overlap | Same imaginary signs | Opposite imaginary signs |
|---|---|---|
| 3490 | possible | possible |
| 3844 | possible | possible |
| 4770 | possible | impossible in any dimension |

Each possible case already has a rank-three realization. Thus the effect depends on which edge is shared. The sign convention uses the same directed edge, unlike increasing index order.

Proof. Call the shared rays i,j and the others k,l. Put d,e,f equal to squared overlaps ij,ik,il. The opposite edges have the same levels. Choose positive real Gᵢⱼ,Gᵢₖ,Gᵢₗ by rephasing and choose the first triangle positive by common conjugation. With z± = 252960 ± 1860i put

    H = [[72,√d],[√d,72]]
    u = (√e, z+ /√(de))ᵀ,   v = (√f, z± /√(df))ᵀ
    c = u† H⁻¹ v,   r = 72 − u† H⁻¹ u = 72 − v† H⁻¹ v.

The Schur complement gives |Gₖₗ−c| ≤ r, while |Gₖₗ| = √d. For d=4770 and opposite signs the largest allowed magnitude is

    √(642722890/252333) + 1280/69 ≈ 69.019743 < √4770 ≈ 69.065187.

No extra dimension fixes this incompatibility. For all other cases the two circle boundaries intersect, giving rank three. The verifier checks explicit intersections for all six choices of shared edge. Removing the opposite magnitude permits Gₖₗ = c in either orientation.

### Three triangles plus the existing collective dependence

Keep any three unsigned triangle phases. Additionally preserve linear dependence of the four rays, equivalently det G = 0. Their three-ray principal minors are positive for the supplied triangles, so the rank must be three. The missing triangle and all relative orientations are forced. The only freedom after rephasing is simultaneous complex conjugation.

Proof. The permutations given by bitwise XOR of the indices preserve all edge levels and can move any omitted face to 123. Make the first row positive. Put a,b,c equal to the imaginary signs on 012,013,023. Those products determine the remaining entries by division. Direct expansion gives the following exhaustive table including simultaneous reversals.

| Signs with a positive | Scaled Gram determinant | Consequence |
|---|---:|---|
| + + + | −37040/53 | impossible |
| + + − | 127440/349 | independent quartet |
| + − + | −18699200/18497 | impossible |
| + − − | 0 | dependent quartet |

The last row forces T₁₂₃ = 252960 + 1860i. The positive determinant row also satisfies the fourth unsigned face constraint. Thus even all four unsigned faces allow a second relative pattern if dependence is dropped. With only two faces the preceding table always supplies at least two inequivalent completions up to conjugation, through different signs or distinct circle intersections.

Control. With only six magnitudes and unrestricted rank, setting all entries positive real gives a strictly positive definite Gram matrix. By openness, sufficiently small independent phase changes on edges 12,13,23 preserve positivity. The six magnitudes alone cannot replace the unsigned face data in the unrestricted-rank test.

### Free all triangle phase magnitudes while retaining dependence

Exactly **14 of 16** nonzero imaginary sign patterns are possible on 012,013,023,123. This control retains the six magnitudes and minimal dependence, not the full original complex geometry or specified dependence coefficients.

Write the first three principal arguments as α,β,γ. The fourth is α−β+γ modulo 2π by cancellation of edge phases. Every face determinant is

    72³ − 72(3844+4770+3490) + 2√(3844·4770·3490) cos θ.

Nonnegativity forces cos θ > 1/2, so the sum cannot wrap around ±π. This excludes (+,−,+,−) and its reversal.

For attainability start at the positive definite real matrix above. On entries 12,13,23 multiply by (1+it)/(1−it), setting reverse entries by conjugation. Use all eight choices of signs for t, one magnitude 1/25 and the other two 1/1000. Vary the dominant position in all three ways. The 24 endpoint determinants are each below −8000 by exact arithmetic. Scale all t continuously from zero to their endpoint values. Every face angle has absolute value below 0.084 radians since each edge contributes 2 arctan t. All three-ray minors remain strictly positive by the cosine bound 1−0.084²/2. At a determinant zero the Schur complement of a positive definite triple is zero, giving a positive semidefinite rank-three Gram matrix. This parameter is only an existence proof.

The dominant angle exceeds the sum of the two small magnitudes throughout the open path. The fourth sign is therefore the selected member of (sign α, −sign β, sign γ). This realizes all 14 patterns.

**Global exclusion need not force even one pairwise correlation.** All eight patterns with sign product −1 are allowed. A uniform mathematical distribution on them yields independent fair signs on every subset of three, while the fourth is determined by the other three. This distribution is a counterexample to necessity, not a proposed preparation. It concerns triangle orientations, not a distribution of relay references.

## 3. Does this force a physical relay correlation?

No. Keep the exact original complex rays fixed, including every triangle, dependence and agreement. In the [two-relay model](SHARED_PHASE.md) independently choose two reference indices uniformly from those same four rays. Alternatively choose a common uniform class and independent uniform members within it. Both extensions leave all original invariants unchanged. The first gives zero reference correlation and the second gives one. These are logical countermodels, with no claim that either preparation is forced. If the same reference ray is required on both sides, independence has already been excluded by that premise.

In particular, reflection signs of triangle products and the classes of selected relay rays are different variables. The earlier sector formula cannot be applied to the former without a physical identification. The distinction between global consistency and lower-order correlation is particularly important in the control above.

## Replay

Run python overlap_phase.py with SymPy and assertions enabled. [Exact verifier](overlap_phase.py) · [replay](OVERLAP_PHASE_REPLAY.txt). The finite identities were replayed twice by the author. The relay comparison uses the previous symbolic calculation. No experiment or autonomous physical event is inferred.
