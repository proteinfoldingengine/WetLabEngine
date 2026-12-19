# Exact differences, zero common support and participation

F16 / Q02–Q03 · 19 December 2026 · Proof and exact examples · Independent review pending

## Scope

Follow-up to [PR 402](https://github.com/proteinfoldingengine/WetLabEngine/pull/402) at 5dd7f385a91fd33761f088837086df07dec08d7a. Take a finite family of density matrices in a common finite-dimensional space of unspecified size. A direction v activates i when v†ρᵢv > 0. A minimal pattern is a nonempty attainable active set with no smaller nonempty attainable subset. No common direction means the intersection of all support subspaces is zero. This does not say that no vector has positive expectation in every state. Such vectors always exist for finite nonzero families.

Preserving differences means σᵢ − σⱼ = ρᵢ − ρⱼ as operators in the same coordinates. This implies equality for every difference of normalized mixtures. It is stronger than equality of trace distances. No common support is stronger than merely lacking a block on which all states agree.

## Static counterexample

Use qubit density matrices (I + xX + yY + zZ)/2 in Pauli coordinates. Compare the following vectors with the vectors obtained by subtracting (0,0,4/5) from every row.

| Label | x | y | z |
|---|---:|---:|---:|
| 1 | 3/5 | 0 | 4/5 |
| 2 | −3/5 | 0 | 4/5 |
| 3 | 0 | 3/5 | 0 |
| 4 | 0 | −3/5 | 0 |
| 5 | 9/25 | 12/25 | 0 |

All are valid since every length is at most one. The first family has two distinct pure states 1,2 and three full-rank states. The second has three distinct pure states 3,4,5 and two full-rank states. In both, the pure-state lines have zero common intersection. The differences span the full traceless Hermitian qubit space. Every pairwise difference stays identical since the offset is common. The offset is traceless and indefinite. No common positive component has to be removed.

Each pure state can be the unique silent label. No two labels can be silent together on a nonzero direction. Thus the minima are the complements of 1 and 2 initially, and the complements of 3,4,5 in the comparison. None survives and even the count differs. Replacing 4/5 by any h in (0,1) and using transverse radius √(1−h²) at the same azimuths gives arbitrarily small shifts. These are comparisons of admissible families. No physical map between them is posited.

Three labeled states suffice for a change. The replay checks vectors (3/5,0,4/5), (−4/5,0,3/5), (0,3/5,2/5) translated by (0,0,−6/5). Only one of two old minima survives. Two states with zero common support always have both singleton minima since neither support contains the other. Qubits thus suffice at the smallest possible label count for any such labeled change.

## Conditional channel theorem

Suppose a single completely positive trace-preserving map Φ takes every ρᵢ to σᵢ and fixes every difference. If the output supports intersect trivially, then **all participation patterns coincide**. No assumption on input intersection is needed. The channel is an extra consistency assumption. No specific channel, symmetry, dimension value or interaction is selected.

Write Φ(X) = Σₐ Kₐ X Kₐ†. For any difference D, its positive and negative parts are individually fixed. Indeed their images are positive with the same respective traces and difference D. Testing against the positive spectral projector of D saturates the trace of the first image, forcing its support into the positive subspace and the other image into its complement. The decomposition is therefore the original one.

Set R = Σᵢ<ⱼ |ρᵢ − ρⱼ|. It is fixed and supports every difference. Write R⁺ for its pseudoinverse. Define Mₐ = R⁺ Kₐ R. For Eₐ = Kₐ D − D Mₐ, expansion gives

    Σₐ Eₐ R⁺ Eₐ† = Φ(D R⁺ D) − D R⁺ D.

Here the cross terms use Φ(D)=D and the last term uses Φ(R)=R. The right side has trace zero by trace preservation. Every summand on the left is positive. Since Eₐ vanishes off the support of R, each Eₐ is zero. This includes singular R.

Consequently Kₐρᵢ − σᵢMₐ is independent of i. Its range lies in every output support because ran(Kₐρᵢ) lies in ran(σᵢ) by the Kraus sum. The zero intersection forces this residual to vanish, giving

    Kₐρᵢ = σᵢMₐ   for all a,i.

Write Uᵢ and Vᵢ for input and output supports. The Kraus formula gives Vᵢ = spanₐ KₐUᵢ. Taking adjoints gives ρᵢ Kₐ† = Mₐ† σᵢ. Since Σₐ Kₐ† Kₐ = I, it follows that Uᵢ = spanₐ Mₐ†Vᵢ. Thus every inclusion of one support in the span of a subset holds in both families or neither. A silent set S is exact precisely when no outside support lies in the span of S. Indeed the additional unwanted silences form finitely many proper subspaces of its orthogonal complement. This proves the claim. The reverse span formula does not assert a trace-preserving recovery channel.

The sum-of-squares method is related to [Rahaman's multiplicative-domain background](https://arxiv.org/abs/1701.06205). The proof here is self-contained and makes no literature priority claim.

## Controls

Input-only zero intersection is insufficient even with a channel. Dephasing the first two states in the X basis retains their X difference but removes the common Z component. Both outputs have full rank and both singleton minima vanish. Conversely conjugating those two states by X fixes their difference, changes both states and preserves their minima. The replay also checks a singular R example. The five-state counterexample cannot be connected by a common channel in either direction.

Run python zero_common_support.py with Python 3 and SymPy. The adjacent text records exact example checks. The general statement rests on the proof. Its boundary is finite-dimensional exact operator equality. Approximate stability, a compulsory physical map and a reason for zero output intersection remain open.
