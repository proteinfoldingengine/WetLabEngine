# Which subsystem boundaries are intrinsic to the R27 relationships?

F16 · proposed Q01-R27-FACTORIZATION · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**The four writer ranges determine a pair of commuting matrix algebras on their occupied span. They do not determine the fresh token and pointer split.** Keeping even the old encoding and all its records fixed, there is a second fresh factorization in which all seven exterior contributions vanish. Within the sector-compatible class there is an exact criterion for this to happen.

## Data and scope

Use the [seven-cut test](JOINT_CONFINEMENT.md), with old spectator R, old token A, fresh token B and pointer C. The old pointer L is wired into W. Keep the old R,A,L coordinates fixed. On the fresh 27-dimensional space keep the abstract maps Jᵢ, their four combinations Wⱼ, the three sector projectors, H = JJ† and Q = I − H. The abstract state is fixed. Test even the restricted class of 9 by 3 factorizations where the sector projectors are token-local of ranks 1,3,5 on B. Nonuniqueness within this class suffices to refute uniqueness without these restrictions.

We do not require the fresh reduced channel or its Kraus slots to stay fixed. Specifying those slots as physical token coordinates would already impose subsystem data. The distinction between abstract and subsystem-specific information matters here. See [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) for general algebraic context.

## Positive result inside the occupied span

In J coordinates the range projectors restrict to |wⱼ⟩⟨wⱼ| ⊗ I₃. Their products span M₃ ⊗ I₃ because the four coefficient vectors span three dimensions and every pair has nonzero overlap. Their commutant on H is I₃ ⊗ M₃. This determines coefficient and logical factors up to local bases on H. It does not extend uniquely to a token and pointer on the ambient space.

## Counterexample with no change to the abstract encoding

Choose a token unit vector bᵢ inside each sector. Each orthonormal triple Jᵢ can be expressed as bᵢ ⊗ I in suitable joint coordinates on its sector by extending a frame to an orthonormal basis. The coordinate unitary is block diagonal across sectors. The verifier constructs it by reflection for the archived matrices. This is a passive refactorization. All abstract maps, states and projectors are expressed together in the new coordinates. Keeping the old subsystem algebras as well under a passive basis change would instead leave all answers invariant.

Write K for the span of the bᵢ. In these coordinates H projects onto K ⊗ C. The state has fresh token support in K. Any lifted marginal containing B has range there, and any marginal omitting B preserves it. Hence every exterior term vanishes for every old arm. The fresh token rank for the maximally mixed input drops from nine to one despite identical abstract overlaps. This is an inequivalent subsystem assignment, not a pair of local basis rotations. If one insists on identical coordinates for both instances of the writer, applying this construction to both also gives zero, though then the old marginal data change.

## Exact test with the archived old encoding fixed

Write W = Σ wᵢ Jᵢ for the fresh writer, with all coefficients nonzero and scalar weight 8/9. Let rᵢ be the rank of Tr_C(Jᵢ Jᵢ†), the number of token directions used by that stack. Then

    all seven exterior terms vanish
        ⇔ the RC term vanishes
        ⇔ r₀ = r₁ = r₂ = 1.

Proof. For each original old arm the RL marginal is ρ = (7/8)p + I₉/72 with p the Bell projector, by the [old slot identity](NATIVE_LINK.md). Phases on the old token cancel. Thus ρ has full rank and its nine spectator blocks span M₃. Let Φ(X) = Tr_B(W X W†). The scalar sector has one token direction, so Φ is 8/9 times a unitary channel plus 1/9 times a channel. On Hermitian inputs trace norm contraction and the reverse triangle inequality give ‖Φ(X)‖₁ ≥ (7/9)‖X‖₁. Thus Φ is invertible as a linear map, also on complex matrices. No physical inverse is required.

The RC marginal is (id ⊗ Φ)(ρ). Its nine spectator blocks still span M₃. The RC exterior vector is obtained by applying

    (I_R ⊗ Q) [ρ_RC lifted over B] (I_R ⊗ W)

to the old pure input with A untouched. Since ρ is full rank, zero on this purification implies the displayed map is zero. Taking all spectator blocks gives Q(I_B ⊗ M)W = 0 for every three-by-three M. These are matrix identities, not available operations.

Project onto sector i. Its projector commutes with H and with I_B ⊗ M. Since wᵢ is nonzero, the span of (I_B ⊗ M)Jᵢ over M and all input vectors lies in the three-dimensional range of Jᵢ. But this span is the token support of Jᵢ tensored with all of C, by using pointer matrix units. Its dimension is 3rᵢ. Thus every rᵢ equals one. Conversely each rank-one sector has Jᵢ = bᵢ ⊗ Uᵢ for a pointer unitary Uᵢ, so H again projects onto K ⊗ C. The preceding support argument proves simultaneous vanishing. This proves the criterion.

## Consequences and controls

The archived sector ranks are 1,3,5. Even one sector with a second independent token direction forces a nonzero RC term under the stated hypotheses. Total token rank above three suffices. At total rank three both outcomes are possible. With cyclic shift X and distinct token slots, the three stacks b₀ ⊗ I, b₁ ⊗ X, b₂ ⊗ X² confine. Splitting the middle stack into (b₁ ⊗ I + b₁′ ⊗ X)/√2 with b₁′ orthogonal in that sector retains total rank three but violates confinement. Each construction extends by sectorwise frame completion.

The criterion does not derive the token ranks from abstract overlaps. It also does not establish compulsory physical transfer. The question left open is whether additional inherited relations independently single out a token algebra or exclude the rank-one assignment without already specifying a subsystem.

Run [factorization.py](factorization.py) in this directory with Python, SymPy and assertions enabled. The [replay](FACTORIZATION_REPLAY.txt) verifies the frame change, overlaps, dimensions, seven cuts of a representative arm and two equal-total-rank controls. The general equivalence follows from the proof.
