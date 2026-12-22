# Internal occupancy, coherence and constant readings

F16 / Q02-R28-INTERNAL-SILENCE · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/c727551be2da1371c7e3558d21dd77101e8bdeba/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/INTERNAL_SILENCE_SCOPE.md) · [Five possibilities and coordinates](https://github.com/proteinfoldingengine/WetLabEngine/blob/38360895b6b1de8a964257e1829c80e7adad116d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/COLLECTIVE_FIVE.md) · [Exact verifier](internal_silence.py) · [Replay](INTERNAL_SILENCE_REPLAY.txt)

## What “same geometry” costs

Work on the archived three-dimensional pointer itself. Write ρ₁,ρ₂,ρ₃ for the pointer states making the corresponding labels impossible and ρ₊,ρ₋ for the images of the logical Pauli Y eigenstates from [234]. These are possibilities in the full logical family. The conclusions below follow from their matrices even without the gap estimates of [234]. No receiver or observable is chosen. We quantify over all effects or cuts in this one space. This is a condition on where the question is asked.

For any family whose pairwise trace distances cannot all be attained in a proper unital *-subalgebra, simultaneous zero expectation of any nonzero positive effect on that same space is impossible. Otherwise positivity puts every state in its kernel, so the kernel and its complement give a proper block algebra attaining all distances. In fact no nontrivial projector can commute with every pair difference, since the same block argument would apply to the optimal spectral tests. This second conclusion also excludes common nonzero off-block entries that cancel in all differences. Full support of a single state already suffices for the first conclusion. The converse fails for commuting full-rank states.

## A sharp occupancy statement

For any E≥0 with Tr E=1, each of Tr(Eρ₊), Tr(Eρ₋) is above 0.05666. More sharply,

    min_E max{Tr(Eρ₊), Tr(Eρ₋)} = λmin(M) ∈ (0.09306,0.09307),
    M = Λ(I₂/2) = (ρ₊+ρ₋)/2.

The maximum dominates the mean. A real unit minimum eigenvector of the real matrix M gives a rank-one projector attaining equality, since the two states are conjugates. Thus this bound applies even when all directions are considered without choosing a preferred one. For arbitrary nonzero positive E multiply the bounds by Tr E. Without a normalization the expectation can scale to zero. These are state weights, not rates or an observed event.

## A difference across every internal split

For the three impossible-label states let D range over the three pair differences, once each. Define the positive operator on matrices K(H)=Σ[D,[D,H]]. Its Hilbert-Schmidt quadratic form is Σ‖[D,H]‖²_HS. The verifier adds the orthogonal projector onto scalars and uses rational principal minors to bound the least eigenvalue on the traceless space between 0.06422 and 0.06423. In detail, K annihilates I. Shifting the scalar eigenvalue to one gives all leading principal minors positive after subtracting 0.06422 I₉ and negative full determinant after subtracting 0.06423 I₉.

For any rank-one or rank-two orthogonal projector P, its centered squared norm is 2/3. For each D, ‖[D,P]‖²_HS=2‖PD(I−P)‖²_HS. Thus

    max_D ‖PD(I−P)‖_HS ≥ √(λgap/9) > 0.0844.

The pair can depend on the split. No single difference could have this property, because its own eigenbasis supplies a commuting split. Three states are minimal for this pair-difference conclusion. The bound is sufficient, with no sharpness claim. For related mathematical context see [Glashoff and Bronstein](https://doi.org/10.1016/j.laa.2013.07.013) on matrix commutators and approximate joint diagonalization. Our calculation fixes a family and ranges over all projectors.

## A constant population can coexist with that coherence

Some proper rank-one P give exactly the same Tr(PΛ(σ)) for every logical density σ. For real h=(a,b,1) use P=hhᵀ/‖h‖². The Y contrast vanishes by reality. The X and Z contrasts vanish precisely when

    12a²−4ab−10a−12b²+10b = 0,
    4a²−68ab+30a+21b²+20b−25 = 0.

In the [234] coordinates a Gröbner basis reduces these to

    28a⁴−60a³+51a²−18a+1 = 0,
    3b = 3−14a³+23a²−13a.

There are exactly two real roots, one in (0.067,0.068) and one in (0.801,0.802). No real solution has third coordinate zero. These are two real rays in the given coordinates. No classification of complex rays is claimed. Their common readings across inputs are positive by the occupancy calculation. Even for either of these splits some pair has an off-block difference above 0.0844. Consequently cross-block variation does not imply a change in the corresponding population.

## Limits

In [232] every pointer state can coexist with a fixed silent carrier z. Neither the pointer comparisons nor these stronger matrix bounds exclude that joint family. Even on the common pointer, the projectors above are blind to all logical contrasts in their scalar readings. Nothing requires a physical response to use the off-block information, or identifies the pointer with the old carrier. These are static finite-dimensional statements. No empirical or priority claim.
