# Can the relationships supply their own comparison reference?

F16/Q02-R28-INTERNAL-COMPARISON-REFERENCE · Working R28 §5.10.14.11 · 29 December 2026

**Yes for an internal comparison in the existing four-state family.** Three unordered members give an explicit direction against which to test the fourth. There is no need to add a calibration state, label the three inputs, choose a tensor split or give a basis. This does not provide a reference that stays fixed when the whole description changes coordinates. It does not require an event.

## What must be unique?

Let A be a finite unordered set of Hermitian matrices on the supplied finite complex space. Consider a second presentation A′ known, for the purpose of the comparison, to be a simultaneous unitary conjugate of A. An alignment is any V satisfying VAV†=A′ as sets. For a specified operator B, **all alignments transport B to the same operator if and only if every setwise symmetry of A fixes B**.

Indeed, choose one alignment V₀. All alignments are V₀S with SAS†=A. Cancelling V₀ gives the equivalence. It also gives a well-defined covariant rule on that orbit once B is specified at the base point. The criterion alone need not tell us which B to use. An explicit formula independent of the target is stronger. This is a criterion for unique transport of a given operator, not uniqueness of the unitary, a basis or a rule of nature. The existence of two presentations to compare is conditional.

## A reference from the other three matrices

Use exactly [§4.11](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bdbd76a597c48d3865dc10742535301ffb0819c/ResearchHistory/UQCF-GEM/research/physical-bridge/internal-complement/internal_complement.md). In proof coordinates ρᵥ=(I+σᵥ⊗T)/4, T=diag(p,−q), 0<q≤p<1, with x,y,z orthonormal Pauli axes and h=−(2x+3y+6z)/7. Write Bᵥ=4ρᵥ−I. Then

    Tr(Bᵥ B𝓌) = 2(p²+q²) v·w.

The construction uses only the matrices, the identity and the trace. All four centered matrices have the same squared norm N. On the unordered set, H=Bₕ alone has nonzero overlap with all three others. The other three are mutually orthogonal, with absolute overlaps with H divided by N equal to 2/7, 3/7, 6/7. This distinguishes their roles without names. There is no reason to privilege one test, so perform all three.

Omit any one of these three orthogonal members. From the other three alone find the unique orthogonal pair A,C. The remaining member H is then identifiable even without the omitted matrix. Form

    R = H − Tr(HA) A/N − Tr(HC) C/N,
    F = √(N/Tr(R²)) R.

R is the unique orthogonal residual of H relative to the other two. Its orientation is that of the residual itself. For the omitted Bᵢ with coefficient aᵢ ∈ {2,3,6}, R=−aᵢBᵢ/7. In particular, **F=−Bᵢ**. The construction does not use aᵢ, p, q or Bᵢ. At the full quartet, using the overlaps to identify roles uses all four matrices. Once a member is omitted, calibration uses just the triple. The all-leaf test avoids picking one externally. An isolated triple of three mutually orthogonal leaves has no such distinguished H and is outside this formula.

For example the normalized score Tr(FBᵧ)/N is −1, whereas replacing Bᵧ alone by −Bᵧ gives +1. This is a static comparison. The latter is an adverse control, not an alternative satisfying all the original data. It changes Tr(HBᵧ)/N from −3/7 to +3/7. H by itself already distinguishes those two promised signs. Three inputs are needed for the stronger reconstruction task below, not for that binary discrimination.

## Minimum for exact oriented reconstruction

Require a covariant reconstruction of the exact oriented centered matrix Bᵢ (equivalently −F) from an unordered subset of the other three. Each two-element subset admits a π rotation about the bisector of its unit vectors v,w. In proof coordinates this is conjugation by σ_{(v+w)/‖v+w‖}⊗I. The rotation interchanges the two and fixes only their common sum direction in the real Pauli space. The omitted axis is never parallel to this sum. For a pair of leaves the omitted axis is perpendicular to both. For a pair containing h there is a nonzero component along the other unselected leaf. Therefore the symmetry moves the target. With a single anchor, rotation about it moves the omitted axis, and without anchors arbitrary rotations are allowed. By the criterion, three unordered anchors are necessary and sufficient for each omitted leaf. The coordinates exhibit the symmetries and do not enter the reconstruction.

**Why order and balance matter.** With X and Z roles supplied in order, write Bₓ=X⊗T and B_z=Z⊗T. For p>q their squared matrix has distinct eigenvalues p² and q². Recover E=I⊗T by assigning +p to the larger eigenspace value and −q to the smaller. Then

    Bᵧ = (i/2) [Bₓ,B_z] E⁻¹.

This uses a handed Pauli convention and an ordered pair. At p=q the unitary Y⊗X fixes both ordered anchors and reverses Bᵧ. A third internal relationship removes the ambiguity even at that boundary. The two-anchor formula is a diagnostic of the extra ordering premise.

## What survives a common change of coordinates?

The triple formula obeys F(VAV†)=VF(A)V†. Thus all exact alignments between presentations of the triple agree on F, even if the alignment itself is not unique. Under [the previous comparison](https://github.com/proteinfoldingengine/WetLabEngine/blob/6fe39d1b172645bdc8cd0c5afb1fccc8079621cc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/state_preserving_relations/README.md), U=sign(Bₓ)=X⊗Z fixes ρₓ and reverses Bᵧ. It also reverses F computed from the moved triple. The score remains −1. Holding the original F fixed instead gives +1. Only the latter calculation imports a fixed identification. More generally every covariant internal reference paired by trace with a co-transformed target has invariant score. Even an exact internal reference cannot turn a common change of coordinates into evidence of a physical event.

The [commuting signs](https://github.com/proteinfoldingengine/WetLabEngine/blob/4e4452495c359e407365c407f0a4d1b1d1760318/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stasis_defect/README.md) show why no universal positive claim follows. Exchanging two sign coordinates permutes equal-rank sectors, preserves the unordered triple and τ, and exchanges two individual generators. No individual generator is selected covariantly by those unordered data. All their products act as identity on the occupied sector. Aggregate quantities can still be defined.

**Scope.** Standard finite quantum matrices, the given family and unitary coordinate equivalence are supplied. Orthogonal projection defines the diagnostic. The existence of the relation does not prescribe its use. Comparing presentations posits two mathematical inputs, with no history or time inferred. Identity remains an exact stationary realization. No extra state, external reference, measurement, dynamics or compulsory change has been derived or postulated as a physical occurrence.

**Next test.** Can two disjoint subsets of an existing unordered family independently reconstruct a common direction, without sharing the operator whose orientation is checked? An apparent agreement manufactured by reusing a common member would fail that test.

[Scope](SCOPE.md) · [Exact checks](verify.py) · [Replay](REPLAY.txt). Run `python verify.py` with assertions enabled on Python 3.12.16 and SymPy 1.14.0. The 576 cases cover two parameter pairs, two coordinate systems, three held-out leaves, two signs and 24 input permutations. Five rejecting controls accompany the matrix checks. The general assertions use the proofs above.
