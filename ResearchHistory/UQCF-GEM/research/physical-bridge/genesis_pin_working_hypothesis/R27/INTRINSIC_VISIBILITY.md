# Can every internal description be blind to phase?

F16 · proposed Q01-R27-INTRINSIC-VISIBILITY · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**The archived geometry contains a phase-sensitive scalar without assuming a nonzero output. Both sides of a full bipartite isometry cannot be insensitive to every phase across the intrinsic lines. Yet both sides can hide the four original alternatives.** A physical consequence still needs an account of which descriptions can actually be used.

## An intrinsic contrast on the four original rays

In coordinates write q = (x ± y ± z)/√72 for all four signs, with

    x = (8,√3(1+i)/2,0),   y = (0,√3(i−1)/2,0),   z = (0,0,√5).

In the archived order the signs are −+, −−, ++, +−. The [intersection lines](ALIGNMENT.md) 4,5,6 are z,y,x. Line 4 is perpendicular to the other two. Their pairings have distinct within-pair squared overlaps 3844,4770,3490 divided by 5184, so they can be identified without labelling the rays. Write A and B for the projectors on lines 5 and 6. Put c² = tr(AB) = 3/131 and d² = 1−c². The normalized Hermitian commutator

    C = i(AB−BA)/(cd)

is determined by the two lines. Its square projects onto their span. The four values of tr(C |q⟩⟨q|) are −√6/9, −√6/9, +√6/9, +√6/9. Exchanging the projector order or complex conjugating the geometry flips the sign. The partition and absolute gap are unaffected. This construction uses products of the geometric projectors as mathematics. No physical observable is assumed to be available.

The [previous phase test](PHASE_PROTECTION.md) shows that comparisons 02 and 13 differ solely by a relative phase across line 5, and 03 and 12 across line 6. The scalar separates all four of these comparisons. It does not distinguish 01 or 23. This conclusion uses the archived complex configuration, not the distance magnitudes alone.

## Neither output has to be selected in advance

Consider every isometry of the occupied span into two finite factors, with complementary marginal maps N and E. There is no other discarded system. This is a quantified test of descriptions, not a derivation that nature supplies a particular factorization. Complete blindness across a line means a marginal kills all matrices from that line to its perpendicular space. Equivalently all relative phases across that split give identical outputs at fixed components.

If one side is blind across both 5 and 6, every pulled-back Hermitian matrix commutes with both projectors. Because the lines are neither parallel nor orthogonal it must be scalar on their plane. That side is constant on the entire plane. Its complement then retains the entire plane by the [recovery argument](DIRECTION_RECOVERY.md). Thus both sides cannot be blind there. This specializes the [no-masking principle](https://arxiv.org/abs/1608.01695).

### A nonzero bound without a signal premise

In that plane take orthonormal vectors e,f with e on line 5. Rephase to put line 6 along u = ce + df, and let v = de − cf. For either basis take the two opposite-phase comparisons (e ± f)/√2 and (e ± i f)/√2, replacing e,f by u,v for the second basis. Let δ be the largest output trace distance over the two sides and these four comparisons. They are mathematical directions in the plane, not a claim of actual preparation.

With Pauli matrices X,Y,Z in the first basis, the second real contrast is X′ = (d²−c²)X + 2cd Z. The triangle inequality gives ‖N(Z)‖₁/2 ≤ δ d/c. Also ‖E(|e⟩⟨f|)‖₁ ≤ 2δ by expanding in X,Y. This last norm equals the root fidelity of N's e,f outputs by the [amplitude-matrix identity](HIDDEN_PAIRS.md). Using [the trace-distance and fidelity inequality](https://arxiv.org/abs/quant-ph/9712042), D + F ≥ 1, gives

    δ ≥ 1/(2 + √(128/3)) = 0.117206189…

No sharpness claim is made for this bound. It is a bound on a maximum over descriptions and comparisons, not on every phase or on the four original inputs.

## Stronger finite-set control if both sides hide the quartet

Suppose all four original states have the same marginal on each side, allowing different fixed marginals on the two sides. Then **each side** distinguishes the normalized line 4 state z/√5 from its common quartet state by trace distance at least 1/24. This is a support difference. It is not by itself a phase comparison.

Proof. Represent the isometric images of x,y,z by amplitude matrices X,Y,Z in this paragraph. Equality of the four left marginals forces every pair of different matrices U,V to satisfy UV†+VU† = 0 by equating the three sign coefficients. The right marginals similarly give U†V+V†U = 0. Choose singular-vector bases with Z equal to a positive diagonal block D padded by zeros. Applying both identities with Z makes X and Y block diagonal between its occupied and kernel sectors, including for rectangular matrices.

Write the occupied blocks as X₁ = D L and Y₁ = D M. The left identities with Z make L,M anti-Hermitian. The right identities imply both commute with D². The left identity between X and Y then gives LM+ML = 0. Hence tr(X₁†Y₁) = −tr(D²LM) = 0 by cyclicity. All of the overlap ⟨x,y⟩ = 3i/2 must lie in the remaining blocks X₀,Y₀. Therefore

    ‖X₀‖²_HS + ‖Y₀‖²_HS ≥ 2 |tr(X₀†Y₀)| = 3.

Averaging the equal quartet marginals cancels the sign terms. On either side the common state has at least 3/72 of its weight outside the corresponding support of Z. The normalized z state has none. The variational trace-distance bound gives 1/24. This conclusion concerns a derived line even if it cannot be prepared.

### Equality example and limits

For coordinates (a,b,g) choose the isometric amplitude matrix diag((a+ig)/√2,(a−ig)/√2,b). Both original marginals are diag(69/144,69/144,1/24) for every sign. The normalized z marginal is diag(1/2,1/2,0). Both distances equal 1/24. This also disproves any assertion that either side must distinguish the original quartet.

A different boundary arises if only separate single parts are counted. The [three-qutrit sharing construction](https://arxiv.org/abs/quant-ph/9901025) maps |j⟩ to the sum of |k,k+j,k+2j⟩/√3 over k modulo three. Every one-part marginal is I/3 for every input. Any single part's complete complement includes the other two together. Thus restricted descriptions can all be blind without contradicting the two-side theorem.

## Verification and scope

Run [intrinsic_visibility.py](intrinsic_visibility.py) with Python and SymPy and assertions enabled. The [exact replay](INTRINSIC_VISIBILITY_REPLAY.txt) checks the six phase contrasts, intrinsic scores, two-basis identity, equality isometry and all 27 one-part matrix-unit cases. The bounds for arbitrary isometries are analytic. These results establish structural sensitivity under explicit definitions of description. They supply no physical access rule, nonzero event, receiver, interaction or time.
