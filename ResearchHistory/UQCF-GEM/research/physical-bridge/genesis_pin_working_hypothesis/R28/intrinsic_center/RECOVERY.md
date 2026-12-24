# Can a reversible change of description restore the center?

All channels below are finite-dimensional and completely positive and trace preserving. Exact recovery means the same recovery channel R satisfies R E(ρᵢ) = ρᵢ for every listed state. Testing all such changes of description is a robustness check. It does not introduce an operation into the static decision.

## A silent spectator can create apparent exclusion

Take the centered triple L in [the comparison](README.md). Append the same state τ = diag(3/4,1/4) to every member. Tracing it out recovers the original family and all trace distances are unchanged. The auxiliary alone is constant. Yet the minimum purity mixture becomes M ⊗ τ, with P' = 5/16, Tr[(M ⊗ τ)³] = 7/64, and V' = 3/256 > 0. The occupied space doubled in dimension. Thus V on a represented family is not by itself a property of all reversibly equivalent descriptions.

## For pure input states, genuine exclusion persists

Partition the rays into connected components of the graph joining pairs with nonzero inner product. The component spans Sₖ are mutually orthogonal. Let U and W be isometric dilations of E and R, with corresponding environments F and G. Exact recovery of a pure state forces

    (W ⊗ I_F) U ψᵢ = ψᵢ ⊗ eᵢ

for a unit vector eᵢ in G ⊗ F. Preservation of inner products implies eᵢ = eⱼ along every edge, hence one vector per component. Trace out F to get

    W E(Pᵢ) W† = Pᵢ ⊗ τₖ,   τₖ = Tr_F |eₖ⟩⟨eₖ|,   i in component k.

Their joint support after W is the orthogonal sum of Sₖ ⊗ supp τₖ. Its center, compressed to any block and normalized, is the product of the two block centers. If any output mixture were the full center, each block would have positive mass. Normalizing that block and tracing out G would give the center on Sₖ as a mixture of its original rays. Mixing these component centers with weights proportional to dim Sₖ would give the original center. This contradicts original exclusion.

For connected pure families the minimum trace distance of mixtures to their occupied center cannot decrease. The encoded center becomes the original center tensored with the center on supp τ. Tracing out G recovers the original mixture and center, and trace distance contracts. In particular the triple H stays at least 1/3 away in every exactly recoverable representation. Identity attains 1/3. No trace-distance monotonicity across disconnected families is needed.

## A sufficient obstruction for general mixed inputs

A broader check uses [the no-broadcasting theorem](https://arxiv.org/abs/quant-ph/9511010). A pair can be broadcast, reproducing both marginals, exactly when it commutes. A pair that can be exactly recovered after encoding commutes if and only if the encoded pair commutes. In either direction compose a broadcaster with the forward or recovery channel on its input and the reverse on each of its outputs.

If a mixture of encoded states is their occupied center, it commutes with every encoded state. Linearity makes that mixture exactly recoverable as well. Thus there must exist an original mixture X commuting with every member. If the linear equations [X,ρᵢ] = 0 have no simultaneous solution with X in the convex hull, no exactly recoverable representation can center the family. For a family whose only common commuting operators on its support are scalars, V > 0 suffices for this obstruction. For a general family the commuting test is only a sufficient obstruction when it fails. The spectator example shows why an original positive V alone cannot be used for general mixed inputs.

## Consequence for initiation

The four tetrahedral inputs of [#575](https://github.com/proteinfoldingengine/WetLabEngine/pull/575) average to I₂/2 and V = 0. No static calculation turns those unchanged relationships into a family excluding I₂/2. Triple H already excludes its own center, so identity on that triple with an unchanged auxiliary is a consistent realization. No new record is forced by starting off center. To use the earlier complementary bounds one still needs a specified retained qubit, the common encoding, and a decrease in the relevant retained measure. There is no derivation here of an interaction, a receiver, a clock, a preferred external direction or an event.
