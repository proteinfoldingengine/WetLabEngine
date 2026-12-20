# Does the new distinction feed back into its defining relationships?

F16 · proposed Q01-R27-DISTINCTION-CONSISTENCY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay, independent scientific review pending.

**The new sign possibility is subject to compulsory joint constraints. Its existence does not add another constraint to the source geometry.** In the archived radial comparison a distinction invisible in all seven original projector values must appear in at least four of the six pair commutator values. Its difference on triangle 012 must be exactly repeated on 013. Both rules already hold before the new sign possibility appears. Only one sign need reverse.

## Separate what is new from what was already implied

Use the [exclusion and gain result](EXCLUSION_GAIN.md). For each realization define Cᵢⱼ = 72² i[Pᵢ,Pⱼ] and Dᵢⱼₖ = 72² i[Pⱼ−Pᵢ,Pₖ−Pᵢ] on the four originals. The common scale only matches the earlier calculation. The score of A is tr(σA). Write ΔA for the score on one possible state minus that on another **within the same realization**. No dynamical change or readout is assumed.

For the fixed signed list X = 6P₅ + 7200P₁ − (72/2000)(P₀+P₂), at t=1 a negative X score requires a positive D₀₁₂ score. At t=1/2 two full-rank states can agree on every Pᵢ, share a negative X score, and have equal and opposite nonzero D₀₁₂ scores. These are mathematical alternatives. All projector operators can be held fixed at t=1/2 while both alternatives satisfy every requirement.

Along this family D₀₁₂ lies outside the real span of I and all seven projectors. Thus by the previous equivalence, nonexistence of a positive completion X+uD₀₁₂ and existence of that pair are equivalent. Requiring both statements selects exactly the same geometries as requiring the exclusion alone. There is no second restriction on t. The permitted joint signs do differ between the two geometries.

## A general constraint before using R27

Direct expansion gives Dᵢⱼₖ = Cᵢⱼ − Cᵢₖ + Cⱼₖ, hence

    D₀₁₂ − D₀₁₃ + D₀₂₃ − D₁₂₃ = 0.

For any four projectors, if ΔD₀₁₂ is nonzero, at least one other triangle contrast has magnitude at least |ΔD₀₁₂|/3. This holds before imposing any agreement of projector scores.

## Exact R27 compatibility equations

Use the [coefficient frame](INCOMPATIBILITY_IDENTITY.md) F with F†F = Hₜ = S+itK₀. The seven Pᵢ = F Xᵢ F† have Xᵢ spanning all real symmetric matrices. Define W = F†(σ₁−σ₂)F. Equal projector scores imply W is imaginary skew, with upper entries i(x,y,w) in order 01,02,12. Equal trace means tr(W Hₜ⁻¹)=0. The imaginary upper entries of Hₜ⁻¹ are t(1,1,−1)/(262−6t²). For every nonzero admissible t this forces w=x+y. The t=0 endpoint has a different trace constraint and is excluded from the following counts.

Taking trace pairings with the commutators gives the complete tables.

| Pair | ΔC / 2 |
|---|---:|
| 01 | −62x |
| 02 | −69y |
| 03 | −59(x+y) |
| 12 | 59(x+y) |
| 13 | 69y |
| 23 | −62(x+2y) |

| Triangle | ΔD / 2 |
|---|---:|
| 012 | −3x+128y |
| 013 | −3x+128y |
| 023 | −3x−134y |
| 123 | −3x−134y |

The two distinct triangle rows have determinant 786. Thus any nonzero distinction invisible on the seven original projectors has two independently variable coordinates. Two triangle scores, one from each row type, together with the seven scores and normalization determine a state uniquely in this family. This is mathematical identifiability only.

For nonzero (x,y) the only possible nonempty sets of zero pair differences are {01}, {23}, {02,13} or {03,12}. This follows by setting each row to zero and noting that the four resulting lines meet only at the origin. At least four pair scores differ, covering all four rays with at least two incident differences each. The four-edge minimum gives a closed undirected cycle of differences. This is a support statement, separate from the directed phase network of the original rays.

If only triangles 012 and 013 differ, then x=−134y/3. All six pair scores must differ. Conversely a four-edge distinction requires all four triangle scores to differ. At least eight of the ten derived scores differ in every case. There is no new positive lower bound on the size of the contrast.

## Why the equations do not establish feedback

All coefficients in both tables are independent of t. Every (x,y) direction is feasible at sufficiently small scale for each admissible t ≠ 0. Add and subtract a sufficiently small multiple of F⁻† W F⁻¹ around I/3. This gives full-rank unit-trace alternatives with equal projector scores. Thus the directions allowed by the tables are exactly the same at t=1 and t=1/2, even though the extra condition on the signed X score permits both D₀₁₂ signs only at the latter of these two points.

In fact at t=1/2 the previous strict negative-X, zero-D₀₁₂ full-rank center allows the same small perturbations in every direction with −3x+128y ≠ 0. No particular member of the pair needs to be realized. No change to Pᵢ, the common mixture or its determinant is required by either alternative.

## Exact controls

Use T(x,y,w) for the imaginary skew matrix above and H=H₁/₂. With z=(1,0,(−46+i)/√2117)ᵀ define

    B = T(1,1,−7/59)
    W± = zz† + 10⁻⁸ [ H+B ± T(x,y,x+y)/100 ]
    σ± = F⁻† W± F⁻¹ / tr(W± H⁻¹).

The B term has zero pairing with D₀₁₂ in coefficient coordinates. It moves the center off accidental zero pair scores. The verifier checks positivity by exact leading minors, trace and all seven equalities, and the signs of all ten derived values.

| (x,y) | Pair scores differing | Triangle scores differing | Sign reversals among the ten |
|---|---:|---:|---|
| (1,0) | 4 | 4 | 012 only |
| (1,−3/134) | 6 | 2 | 012 only |

Both have common X score about −0.00846145. The ΔD₀₁₂ and ΔD₀₁₃ values are equal even though the individual D₀₁₃ scores both remain negative. The example coefficients establish attainability and are not assumptions of the counting proof.

## Reproduction and limit

Run python distinction_consistency.py alongside exclusion_gain.py and its R27 dependencies with SymPy and assertions enabled. [Verifier](distinction_consistency.py) · [exact replay](DISTINCTION_CONSISTENCY_REPLAY.txt). The two runs matched. The argument applies to the earlier signed completion problem, not arbitrary physical state changes. It establishes simultaneous restrictions on possible values, with no propagation, causal influence, record or interaction inferred.
