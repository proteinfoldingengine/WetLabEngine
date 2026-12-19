# Which participation patterns survive without choosing an orientation?

F16 / Q02–Q03 · 19 December 2026 · Conditional result and exact computation · Independent review pending

## Finding

The six states themselves define a subspace A realizing all 18 original nonempty participation patterns. No participant, basis, dimension or target rank enters its definition. Its dimension comes out to nine. Keeping A available suffices. Under a separate requirement of invariance under all unitaries fixing each state, keeping A available is also necessary for the common additions studied here. The original relationships do not force a change or select a unique outcome.

## Construction from the states

Use the six density matrices from [PR 400](https://github.com/proteinfoldingengine/WetLabEngine/pull/400) at 425f198a9303d08af9371e2d58dcf7f1bdda9941. H denotes the occupied span. A direction v activates exactly the labels i with positive v†ρᵢv. For every subset S form the common kernel inside H of the states in S. Keep every such kernel having the smallest strictly positive dimension, and take their span A. This works equally after a permutation, unitary change of basis, complex conjugation or embedding into unused dimensions. It uses the whole collection of kernels, including ties.

The exact calculation gives nine such kernels of dimension three, each corresponding to a distinct pair of silent states. Their span has dimension nine. Compressing the states to A gives exactly the original 18 nonempty patterns. The check uses each of the 63 nonempty subset sums. A silence set is exact if every outside label raises its sum rank upon inclusion. Indeed the unwanted additional silences then form a finite union of proper subspaces of the common kernel and cannot cover it over the complex numbers. The empty silence set is also tested.

## Two choices that respect every symmetry of the family

Write P for the common occupied block on which all states agree, B for H orthogonal to P, and Q for B orthogonal to A. Dimensions are respectively 9, 56 and 47. Use the same symbols for orthogonal projectors when operating on states. As in PR 400, compare consistent alternatives

    σᵢ = ρᵢ − εP/405 + ετ/45,     0 < ε < 1,

where τ is a density supported in B. This is a test family. The common weight carries no label information. The states remain normalized and positive since ρᵢP=P/405. Every matrix difference stays fixed. Every partial pattern needs a witness in B perpendicular to the range of τ, because both the retained common block and the added positive term must vanish on any silent direction. The all-active pattern remains on P.

| Choice of τ | Rank | Surviving patterns |
|---|---:|---:|
| Normalized projector onto Q | 47 | All 18 |
| Normalized projector onto A | 9 | 9, losing exactly the nine four-active patterns |

Both constructions are intrinsic functions of the unordered family. Neither is a required physical event. More generally any density supported on Q preserves all patterns. Even the uniform choice is unnecessary for this sufficiency result. These two examples compare equal transferred mass at different ranks.

## Sharp conditional criterion

Suppose the destination support is invariant under every unitary fixing each input state. This is automatic for a unique support selected covariantly from the states alone. It is an extra restriction if the geometry admits several equivalent choices.

**All 18 patterns survive exactly when the destination is perpendicular to A.**

For necessity, the script certifies a simultaneous tensor representation on A. Start with any one of the computed smallest kernels used by the script, with basis matrix X and Gram matrix G. The script extends X by two blocks of the form FᵢX, where Fᵢ=87480ρᵢ, to a basis Z of A. It verifies A reduces each state and that every three-by-three block of Z†Z and Z†FᵢZ is a scalar multiple of G. Thus after orthonormalizing the two positive Gram factors, the states on A have form Cᵢ ⊗ I₃. Every rotation on the second factor extended by identity off A fixes each state. This multiplicity follows from the matrices. No rotation group was assumed to obtain the example.

Each smallest kernel is inside A and has dimension three. Thus it is a line tensored with the full three-dimensional second factor. For its corresponding four-active pattern to survive, the perpendicular complement of the destination must contain a nonzero vector in that kernel. Invariance then places the vector's entire rotation orbit there, spanning the whole kernel. Applying this to all nine kernels gives A. Sufficiency follows from the compression check. This proves the bound even for invariant supports with nonuniform weights.

Consequently the largest preserving destination rank in B drops from 53 with free orientation (PR 400) to 47 with invariant support. At 47 the preserving invariant support is unique, namely Q. No rank or invariance requirement follows from the mere existence of the six states. The sharper bound only tests what is possible without selecting among equivalent directions.

## Scope and replay

Run python intrinsic_patterns.py with Python 3 and SymPy, assertions enabled. The accompanying text records exact checks over Gaussian rationals. The argument establishes a static constraint for this family and exact zero weights. It does not establish a general quantum law, finite resolution, physical access or initiation. 

For background on commutants and multiplicity spaces see [Choi and Kribs, 2006](https://doi.org/10.1103/PhysRevLett.96.050501). The numerical ranks and support criterion above are derived here.

## Control and a dimension-free construction

The 18 patterns alone do not guarantee the smallest-dimension construction works. Use one coordinate per inclusion-minimal nonempty active pattern (11 in total), duplicating one such coordinate. For each label take the normalized diagonal projector onto the coordinates carrying that label. A vector activates the union of the patterns on its nonzero coordinates. Exact enumeration gives all 18. The smallest nonzero common kernels are the ten unduplicated coordinate lines. Their span realizes 17 patterns, missing the duplicated minimal pattern.

A stronger construction avoids dimension comparisons altogether. Keep the entire common kernel inside H for the complement of each inclusion-minimal active pattern, then take their span. For this list, in every realization, that span realizes all 18. Indeed each minimal pattern has its original witness there. The union of any finite list of witnessed patterns can be realized by a linear combination of their witnesses, since accidental cancellations lie in finitely many proper subspaces. Enumeration verifies every one of these 18 is such a union. The argument extends to any finite list generated by unions of its minimal patterns. It gives no guarantee that the resulting span is proper or that there is any room left for redistribution.
