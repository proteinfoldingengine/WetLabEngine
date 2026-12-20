# Overlapping phase completions without a chosen initial sign

F16 · proposed Q01-R27-COMPLETION-OVERLAP · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay, independent scientific review pending.

**Every admissible quartet contains linked conditional determinations. The constraints alone do not select an absolute orientation or initiate a sequence.** This result uses the six R27 magnitudes and minimal dependence, with no signed phases supplied. The exact archived quartet is a special case. The sharper conclusion comes from including its geometric intersection lines.

## What the four original signs can do

The [14-pattern result](OVERLAP_PHASE.md) leaves every triple of original triangle signs unrestricted. In any one pattern at most one of the four signs is forced by the other three. After the [sign convention change](PHASE_ORDER.md), a 3-to-1 split forces its minority sign and a 2-to-2 split forces none. The eight conditional completions in the previous calculation are spread across alternatives. They cannot themselves form a two-step deduction inside one quartet.

Even imposing the same alternating exclusion on every four-element subset of a larger finite labelled set cannot by itself fix a pair of distinct triangle signs. Assign arbitrary real numbers xᵢⱼ to ordered edges with xⱼᵢ = −xᵢⱼ. Use signs of xᵢⱼ+xⱼₖ+xₖᵢ. The alternating sum of four face values cancels identically. Any two distinct face forms are independent because each has an edge missing from the other. Their desired strict signs define a nonempty open set, in which one can avoid the finitely many remaining zero hyperplanes. This is a test of the sign constraints alone, with no claim of a joint quantum realization.

## Six additional triangle relationships already defined by the quartet

Use rays q₀,…,q₃ of squared norm 72 with squared overlap levels 3844 on 01,23, 4770 on 02,13 and 3490 on 03,12. Keep a minimal linear dependence. Choose its coefficients cᵢ and put vᵢ = cᵢqᵢ, so Σvᵢ = 0. For the opposite pairs ij and kl, w = vᵢ+vⱼ = −vₖ−vₗ spans their [intersection line](ALIGNMENT.md). No preparation of w is needed. Define

    Jᵢⱼ = Im ⟨vᵢ,vⱼ⟩,    Jⱼᵢ = −Jᵢⱼ,    Σⱼ Jᵢⱼ = 0.

The last equality is the imaginary part of the dependence. Rephasing the qᵢ changes all vᵢ by at most a common complex factor, so all J scale by one positive number. Each sign is a triangle orientation on two originals and their intersection. Indeed with u = ⟨vᵢ,vⱼ⟩, a = ‖vᵢ‖² and b = ‖vⱼ‖²,

    Im (⟨vᵢ,vⱼ⟩⟨vⱼ,w⟩⟨w,vᵢ⟩) = (ab − |u|²) Jᵢⱼ.

Expand u(b+u*)(a+u*) to verify this. The factor is positive by independence of each pair. Normalizing the rays preserves the sign. For context on such triangle products see [Oszmaniec, Brod and Galvão](https://arxiv.org/abs/2109.10006).

Some J must be nonzero. Otherwise the Gram matrix in the v representatives would be real. Rescale to norm √72 and change signs to make the first row positive. All eight choices of remaining real signs have nonzero determinant, as checked exactly in the replay. This contradicts dependence. This step does not require excluding zero imaginary parts on individual triangles.

## What is forced in every realization

At any original ray read the three incident entries in outward order Jᵢⱼ. If two have the same weak sign and at least one is nonzero, the third has strictly opposite sign by the zero sum. Count this as one local completion. Count a linked pair when a completion at i determines ij and the completion at j uses ji as one of its two premises to determine a different edge. Both statements hold simultaneously. The order describes logical substitution.

| Nonzero edges | Distinct nonzero edges locally forced | Ordered linked pairs | Sign patterns passing local balance |
|---:|---:|---:|---:|
| 3 | 3 | 6 | 8 |
| 4 | 4 | 8 | 6 |
| 5 | 4 | 4 | 24 |
| 5 | 5 | 4 | 12 |
| 6 | 3 | 2 | 24 |

The exact enumeration examines all 729 ternary edge assignments. Drop the all-zero case and require both signs at every nonisolated vertex. The 74 survivors are a relaxation. The proof does not assume all 74 have realizations with these quantum magnitudes. Thus **at least three distinct signs are locally forced and at least two ordered linked deductions exist** in each realization. This is an existence claim inside each complete geometry. It does not assert three particular assigned values common to all solutions.

There is a further uniqueness statement. For any fixed feasible unsigned J magnitudes, two nonzero entries at a vertex must oppose. For three, the unique largest equals the sum of the other two and opposes both. The nonzero support is connected after removing isolated vertices, since each component needs at least three vertices. Hence all relative signs are determined up to simultaneous reversal. This holds for arbitrary feasible magnitudes, without selecting their values. Dropping their values can leave different relative patterns.

## Archive and sharpness

With the archived coefficients (1,−1,−1,1), the six J in order 01,02,03,12,13,23 are (0,−3,3,3,−3,0). There are four forced nonzero edges and eight ordered linked pairs. Even retaining only the two zeros, the balance equations force

    J₀₂ = J₁₃ = −J₀₃ = −J₁₂ ≠ 0.

For example J₀₃ is the opposite of J₀₂ at vertex 0 and J₁₃ is the opposite of J₀₃ at vertex 3. Eliminating the shared entry gives equality without choosing either sign. The zeros belong to the archived example and do not follow from the six magnitudes alone.

To prove both lower bounds sharp, work with the archived Gram H of the v columns. Multiply upper entries 01,23,02 by exp(iθ) with separate real angles and conjugate the lower entries. At zero the adjugate is 7680 times the all-ones matrix. The determinant derivatives in those three angles are 7680 times (0,0,6). By the implicit function theorem adjust angle 02 to retain determinant zero. Its first derivatives vanish. All triple principal blocks remain positive definite nearby, giving positive semidefinite rank three by the Schur complement.

Normalize the new kernel vector k by k₃ = 1. For either free angle derivative D of H, solve H k′ = −D1 with k′₃ = 0. Differentiate Im(diag(k)† H diag(k)). The Jacobian of (J₀₁,J₂₃) in the two free angles is

    [[58435/96, 1922/3], [1922/3, 58435/96]],   determinant −40899199/1024.

Thus both small entries vary independently by the inverse function theorem. The other four signs and all four original triangle signs remain unchanged by continuity. Nonzero choices attain the six-edge row of the table. This control shows that even the original four signed triangle orientations do not by themselves specify the extended pattern.

## Boundary and reproduction

Complex conjugation reverses every nonzero J while preserving the supplied data. No absolute sign, physical use of a line, change, order in time or onset has been derived. A linked deduction is a static identity and can be checked in either description. The next question is whether the full six magnitudes and dependence force a particular relative sign or a disjunction of relative signs common to every realization, beyond the local balance identities.

Run python completion_overlap.py with SymPy and assertions enabled. [Verifier](completion_overlap.py) · [exact replay](COMPLETION_OVERLAP_REPLAY.txt). The code checks the determinant exclusions, triangle identity, finite enumeration, archived signs and differential certificates. The existence arguments use the stated analytical theorems.
