# What resources must realize the hidden mixtures?

F16 · proposed Q01-R27-COMBINATION-CAPACITY · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematical proof and author checks. Independent scientific review pending.

**The R27 ambient space has enough room. The occupied relationships do not supply the required operation.** Exactly three complementary dimensions suffice and are necessary for a common pure isometric realization of the two target mixtures. Every such realization transfers a definite distinction to its full complement, even though the retained state has lost that distinction completely. The complement need not be a separately accessible receiver.

## Scope

Keep the [previous single-input task](AVAILABILITY.md). The two mixtures were derived from the [relay kernel](RELAY_COMBINATIONS.md). A single unknown input is supplied without a label, and the output must be one of the two density operators with both represented deterministically. The only feasible partition is 02 versus 13. Both orientations work. A unique partition does not mean a unique map.

Use scaled vectors of squared norm 72. In orthonormal coefficient coordinates S,E,T put

    a=√(3/2),  x=8S+aE,  y=iaE,  z=√5 T,
    q₀=x−y+z, q₁=x−y−z, q₂=x+y+z, q₃=x+y−z.

Write A,B,C,D for their outer products and P for the unit projector onto x. The scaled targets are M=(1637A+2046D)/3683 and N=(1947B+1736C)/3683. Their supports intersect precisely in the x line. Take M on 02 and N on 13. Reversing them gives the same conclusions. We count the dimension of the complete complementary factor in an isometry, including any purification of auxiliary randomness. This is not a count of particles, fresh states or physically separable devices.

## Necessary structure of every successful map

Let W be an isometry from the three-dimensional coefficient space to retained coefficient space times a complement. Each input maps into the support of its target tensored with that complement. Since q₂−q₀=q₃−q₁=2y, the unit vector E must map to x̂⊗e for some unit e and x̂=x/‖x‖. This uses only linearity and the intersection.

Set r±=8S±z. For either fixed center r, the pair consists of r+aE+iaE and r+aE−iaE. Write b=(I⊗⟨e|)Wr±. Orthogonality to WE gives b perpendicular to x. Equality of the two reduced outputs for opposite imaginary signs requires b x̂†−x̂ b†=0. The real aE entry cancels from this difference. Multiplication by x̂ gives b=0 for each center. Thus

    W(E) lies in the complementary e line,
    W(span{S,T}) lies wholly in its orthogonal complement.

This forces the retained map to discard every off-diagonal operator between E and the S,T plane. It also fixes the reductions of Wr₊ and Wr₋ to U=M−3P and V=N−3P. Both residuals are positive, rank two and trace 69. Purifying either of them requires two directions orthogonal to e. The total complementary dimension is therefore at least three. This proof covers every dilation of any successful deterministic channel.

## Exactly three suffice without separately preparing residual mixtures

Choose three-by-two full-column-rank factors F,G with FF†=U and GG†=V. Interpret matrices as bipartite amplitudes, so the retained reduction of F is FF†. We need purifications with inner product 59 because ⟨r₊,r₋⟩=64−5. Let F†G=L diag(s₁,s₂) R† be a singular value decomposition. Then

    (s₁+s₂)² ≥ tr(UV) = 6975835287501/1776948059 > 59².

Choose a real plane rotation O with cosine 59/(s₁+s₂). The amplitudes F and G R O L† have overlap exactly 59 by taking their matrix inner product. Place them in the two complement columns perpendicular to e, with WE=x̂⊗e in the first column. This maps the basis r₊,r₋,E to vectors with the same entire Gram and thus defines an isometry. Adding a(1±i)E to each center contributes 3P on reduction with no cross term. All four outputs follow exactly.

The construction replaces separate preparation of residual states by a coherent embedding. It does not assume a random mixture selector or a measurement. The embedding itself remains a supplied operation. Both signs of the rotation sine work. They give different retained maps on |r₊⟩⟨r₋| since F,G have full column rank. The four assignments therefore do not fix the action on arbitrary superpositions.

## A compulsory complementary distinction

The original within-pair trace distance is √414/72. Both retained distances vanish. In the full complement let h±=(⟨x̂|⊗I)Wr±, perpendicular to e. With T₊=U and T₋=V,

    ‖h±‖² = tr(P T±) = 8192/131.

This number is the same for both targets because every original column has the same squared projection on x̂. The complementary difference between opposite imaginary signs is, up to overall sign,

    (2ia/72)(|e⟩⟨h±| − |h±⟩⟨e|).

Its only nonzero eigenvalues are ±2a‖h±‖/72. Therefore **both complementary trace distances are exactly 16/√3537 ≈ 0.269031079**. The global distance remains √414/72. These distances are not additive. This is a necessary consequence of the task, with no specified choice of a complementary measurement. Tracing away part of the complement can reduce it further. The calculation proves neither physical access nor a record being used.

## Which resources are already present?

The [writer stacks](WRITER_STRENGTH.md) identify an occupied subspace of dimension 9 inside token times pointer of dimension 27. On that subspace the [logical factorization](LOCAL_ACCESS.md) is coefficient qutrit times logical qutrit. Three different resource statements follow.

1. **The occupied space alone is insufficient for a closed implementation there.** A unitary preserving an arbitrary logical input cannot leave its independent logical factor intact and also turn a pure coefficient into a rank-two target without a complementary factor. Even sacrificing an independent maximally mixed logical qutrit as the only auxiliary cannot work. Unitary coupling to that state followed by discarding it is unital. But any successful channel sends |E⟩⟨E| to P. Unitality would send the remaining plane into P's orthogonal complement, contradicting tr(PU)>0. This also excludes random mixtures of coefficient unitaries.
2. **The full 27-dimensional space can hold the construction.** Extend the occupied factorization by identifying the occupied copy with coefficient times a fixed complement line times logical input, and the unused 18 dimensions with the two remaining copies. Then W tensored with logical identity embeds the nine input dimensions in 27 and extends to a unitary on that space. No additional Hilbert space need be appended in this realization. The fixed line represents the initial support restriction. Choosing the extension and the output factor to retain is additional structure. This does not deliver a mixed state back into the original occupied code with its original physical wiring. That would require a further resource or routing argument.
3. **The inherited projectors do not supply that extension.** Each of the four encoding range projectors has range in the occupied space. Each of the three token sector projectors preserves it by construction. Thus the entire algebra generated by these seven projectors, including its unitaries, leaves it invariant. In particular, unused dimensions cannot be recruited by those generators alone. This statement does not exclude arbitrary other operations on the token and pointer. The [post-test no-go](AVAILABILITY.md) separately excludes downstream delivery using only the classically split outputs.

The numerical match 3×3×3=27 is a capacity statement in a tensor-product implementation. It does not prove that every physical encoding needs 27 levels, or that the abstract complementary qutrit is the unused part of a specific physical token. The missing ingredient is an inherited identification and coupling of those directions. The next test is whether the original writer's operators before the range split, beyond the seven projectors, provide that coupling without adding a map by hand.

## Verification

Run python combination_capacity.py with SymPy, NumPy and assertions. [Verifier](combination_capacity.py) · [output](COMBINATION_CAPACITY_REPLAY.txt) · [input revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/144c58c17ae3c18966f1be58ac48f93895547943). Positivity, ranks, overlap margin, complementary distances and invariant subspace are checked exactly. The two singular-vector constructions are also evaluated numerically as a cross-check. The dimension and overlap arguments above are analytic.
