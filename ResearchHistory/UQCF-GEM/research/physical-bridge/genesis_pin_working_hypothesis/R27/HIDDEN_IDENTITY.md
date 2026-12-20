# Can the complete derived distinction coexist with unchanged original relationships?

F16 · proposed Q01-R27-HIDDEN-IDENTITY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Yes. Even keeping the entire density-matrix difference intact permits unchanged original projectors and unchanged values on all seven.** In the R27 radial family the hidden distinction is entirely a coherence between one original intersection line and its complementary plane. The eight differing values can describe one rank-two contrast. They are not eight independent quantum identities.

## What is being compared

Use the [preceding definitions and contrast tables](DISTINCTION_CONSISTENCY.md) at fixed admissible t ≠ 0. Put Δ = σ₁ − σ₂. Assume the two possible density matrices agree on all seven original projector scores. No individual derived scores are fixed. The support of the contrast means which of the ten derived values differ. Its full operator identity means Δ itself in a common occupied space. Preserving Δ retains the whole linear contrast, including its eigenvectors and magnitude. It need not fix the two states separately.

There is no specified second occurrence. We test necessity by constructing simultaneous alternatives and distinct pairs with identical Δ. The constructions are existence proofs, not proposed physical changes.

## One coherence accounts for the distinction

Let F be the [coefficient frame](INCOMPATIBILITY_IDENTITY.md), Hₜ = F†F. The trace and original-score conditions give

    F†ΔF = T(x,y) = i [[0,x,y],[−x,0,x+y],[−y,−x−y,0]].

Write w₄ = v₀+v₁, w₅ = v₀+v₂, w₆ = v₀+v₃ for the unnormalized intersection columns, and let W contain them. Direct substitution gives

    W†W = [[20,0,0],[0,6,6it],[0,−6it,262]],
    W†ΔW = i [[0,2y,−2(x+y)],[−2y,0,0],[2(x+y),0,0]].

Thus w₄ is perpendicular to the plane spanned by w₅,w₆. Both diagonal blocks of Δ vanish in this intrinsic splitting. With P₄ the unit projector of w₄ and Q = I−P₄,

    Δ = P₄ΔQ + QΔP₄.

The states have identical restrictions to the line and plane separately. Only the off-diagonal connection differs. This relationship is determined by the intersection geometry in the stated family. No tensor factorization or measurement is required.

For nonzero Δ the spectrum is (+d,0,−d), where d is the trace distance of the two states. The exact formula is

    d² = tr(Δ²)/2 = [3(x+y)² + 131y²] / [30(131−3t²)].

The null ray is F(x+y,−y,x)ᵀ. The positive and negative eigenprojectors are orthogonal pure states with difference Δ/d. They agree on the seven original scores because Δ does. They realize the same pattern of nonzero contrasts at trace distance one. In fact each has half its weight on the line and half in the plane, with opposite relative sign. This spectral construction changes the common scores in general. It does not prove perfect separation under the additional negative-X sign condition below.

## How much identity does the count retain?

The ten contrast rows have rank two. Exactly eight are nonzero only in the following four directions for (x,y), up to a common nonzero factor.

| Direction | Two derived contrasts that vanish |
|---|---|
| (1,0) | C₀₂, C₁₃ |
| (1,−1) | C₀₃, C₁₂ |
| (1,−3/134) | D₀₂₃, D₁₂₃ |
| (1,3/128) | D₀₁₂, D₀₁₃ |

Every other nonzero direction gives nine or ten differing scores. If D₀₁₂ differs, the last row is excluded. At fixed geometry the identities of the two vanishing contrasts determine the line of Δ. The magnitude d then fixes Δ up to exchanging the states. Counting eight alone does not specify the collective distinction.

## Stronger control with the original exclusion condition

Retain the [signed expression](EXCLUSION_GAIN.md) X and the [newly permissible condition](DISTINCTION_CONSISTENCY.md) of common negative X and opposite D₀₁₂. At t=1/2 let H=H₁/₂ and put

    q = (1,0,131(−46+i)/6164)ᵀ,
    T₀ = T(−1,3/134),   ε = 10⁻⁹,
    A± = qq† + ε(H ± T₀),
    σ± = F⁻† A± F⁻¹ / tr(H⁻¹ A±).

Both are positive definite and have identical characteristic polynomials. Their normalizations agree. The verifier checks this exactly, as well as q†H⁻¹T₀H⁻¹q = 0. Geometrically, the latter equality gives equal squared projections of F⁻†q onto the positive and negative eigenvectors of F⁻†T₀F⁻¹. An involution swapping those eigenvectors with appropriate phases can therefore fix F⁻†q and interchange the two density matrices. This proves spectral equivalence without assuming it as a law.

| Quantity | Result |
|---|---:|
| Common signed X value | approximately −0.0003347302 |
| Two D₀₁₂ values | approximately ±2.18263 × 10⁻⁷ |
| Different pair scores | 6 of 6 |
| Different triangle scores | 2 of 4 |
| Different original scores | 0 of 7 |
| Trace distance | approximately 1.01943 × 10⁻⁹ |

This exact sign example is small. It establishes logical possibility without a detectability or robustness claim. The seven projectors and their [common density operator](COLLECTIVE_IDENTITY.md) are held fixed throughout. That common operator is distinct from the two candidate states being compared.

## Preserve the entire contrast across distinct pairs

Replace both A± by A± + s ε T(1,3/128), with the same s in [−1,1]. Both endpoints are positive definite by exact leading minors, so the full interval is positive definite by convexity. The added matrix has zero pairing with H⁻¹, all seven projector coefficients, X and D₀₁₂. Normalizations, all original scores, the negative X value and the opposite D₀₁₂ values persist. Subtraction cancels the common term exactly. Hence Δ is identical across this continuum of distinct pairs. Isospectrality of the pair was checked at s=0 only.

This directly rules out forced alteration of the original relationships under the stated collective-contrast criterion. A stronger requirement that the entire state including every derived score be identical would exclude a distinction by definition. No self-activation, propagation, physical preservation procedure or chronological sequence follows here.

## Reproduction

Run python hidden_identity.py with SymPy and assertions enabled beside exclusion_gain.py, cycle_weakening.py, incompatibility_identity.py and their dependencies. [Verifier](hidden_identity.py) · [replay](HIDDEN_IDENTITY_REPLAY.txt). Both runs matched. The block argument and convex interval proof are analytical.
