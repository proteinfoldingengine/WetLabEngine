# Possible, unavoidable and independently realized component identities

F16 / Q02–Q03 · 19 December 2026 · Proof and exact controls · Independent review pending

## Scope

Follow-up to [PR 412](https://github.com/proteinfoldingengine/WetLabEngine/pull/412) at edeb42e90b2cac3a975c7c46cf541dd04ebf6e1b. For a finite family of distinct density matrices in finite dimension, give a candidate state X the profile

    F(X) = (Tr[X(ρⱼ−ρₖ)]) for all pairs j,k.

These numbers use the existing differences. There is no assumption that a physical device reads them. The standard convex structure of quantum states defines a possible component as a density matrix that could occur with positive weight in a decomposition. No particular decomposition is designated. Compare [Hughston, Jozsa and Wootters](https://doi.org/10.1016/0375-9601(93)90880-9) on the nonuniqueness of ensembles.

Three meanings of new identity must be distinguished. A new profile can differ from every listed profile. A stronger requirement is that it lies outside the convex hull of all listed profiles, so even mixing existing labels cannot reproduce it. Neither mathematical property establishes an independent physical occurrence.

## What follows without choosing an ensemble

For a parent ρ let P project on its support. The possible components are exactly the density matrices on P. Positivity gives necessity. Conversely ρ is strictly positive there, so a sufficiently small positive multiple of any such state can be subtracted while keeping a positive remainder. The image K of this set under F is compact and convex. The parent profile lies in its relative interior. Concretely any supported traceless Hermitian direction H allows both ρ+εH and ρ−εH for sufficiently small ε.

If one possible component has a different profile, K contains a nontrivial segment through F(ρ). This gives a continuum of distinct possible profiles beyond any finite list. It selects no actual decomposition. Even along one fixed visible direction the split can be arbitrarily weak.

F is injective on the affine span of the original labels. A difference in that span is a real combination of the defining differences. If its profile vanishes it is orthogonal to itself and hence zero. Consequently a listed state is a vertex of the listed convex hull precisely when its profile is a vertex of the listed profile hull. This only requires that it cannot be reproduced by mixing the other listed labels. It does not require quantum purity.

**Vertex result.** At a vertex, any decomposition exhibiting a distinct profile contains a profile outside the entire listed hull. Otherwise the average of points inside the hull could equal that vertex only if each were the vertex itself. If a component is distinguishable in principle, some pure component must be outside the hull, since all components are mixtures of pure ones. The hull argument applies to a visible decomposition. It does not say every decomposition is visible.

## Exact criterion for unavoidable distinction

Let r be the rank of ρ. Let k be the real linear dimension of the span on P of the compressed differences after removing their scalar parts,

    P D P − Tr(P D P) P/r,   D = ρⱼ−ρₖ.

This equals the rank of F on the r²−1 dimensional real space of supported traceless Hermitian matrices, by trace duality. It is computed from the family, with no chosen weights.

| Case for a mixed parent | Conclusion |
|---|---|
| k = 0 | Every possible component has the parent profile. |
| 0 < k < r²−1 | Both a visible split and a completely invisible nontrivial split exist. |
| k = r²−1 | Every nontrivial split has a distinct profile. |

For the middle case use ρ±εH once with H in the kernel and once with H outside. In the last case F is injective on the whole support face. Conversely any nonzero kernel direction gives an invisible split, proving necessity. Rank one admits no nontrivial split. At a mixed vertex the last condition is therefore exactly what forces a profile outside the listed hull in every nontrivial decomposition. It does not select the same component across decompositions. Since k ≤ n−1 for n labels, this last condition requires n ≥ r². The bound uses the actual family size and rank, without prescribing either.

## Exact checks

**Six-label control.** Rebuild PR 412's diagonal realization. The six listed states are linearly independent and thus vertices. Each has rank 23, k = 5 and r²−1 = 528. All 28 coordinate profiles lie outside the listed convex hull, with 23 distinct profiles among those 28. The replay solves exact barycentric coordinates with respect to the six listed profiles. Each coordinate has at least one negative coefficient. Each parent has 23 occupied coordinates, and its coordinate decomposition uses only outside profiles.

Yet for each of these very same parents there is a pure-state decomposition whose every profile equals the parent profile. For diagonal weights pₐ on its 23 occupied coordinates take vectors with entries √pₐ exp(2πija/23) for j = 0,…,22. Their equal mixture is the parent by the roots-of-unity sum. Every vector has the same diagonal, so every diagonal difference gives the parent score. The replay verifies all nonzero index cancellations by exact polynomial reduction and checks the profile equalities. The PR 412 mixed ray copies have k = 0 instead.

**Sharp four-label control.** On a three-dimensional space take ρ = diag(I₂/2,0) and three other states diag((I₂+G)/4,1/2) for G = X,Y,Z the Pauli matrices. The parent is a vertex because only it vanishes on the third direction. Its compressed differences give all three traceless directions, so r = 2 and k = 3. Every nontrivial decomposition forces an outside profile. This attains n = r². Several decompositions remain possible.

**Nonvertex boundary.** Include both Z eigenstates and their midpoint I₂/2. The midpoint has distinguishable components, yet every possible profile lies in the segment between the two existing endpoints. Thus even an outside profile is not unconditional.

## Implication for curvature

If each label is a vertex, requiring that every possible component profile be reproducible by mixtures of existing labels is equivalent to k = 0 for every label. This reformulates PR 412's premise. It does not derive it. The diagonal example proves that a finite list of distinct vertices can fail this requirement. A possible extra profile neither adds a physical label automatically nor compels a change in geometry.

Run python component_profiles.py with Python 3 and SymPy and assertions enabled. The adjacent text records the replay. The general argument is analytical and no priority claim is made.
