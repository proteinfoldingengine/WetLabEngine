# When does occupied silent space carry a second distinction?

F16 / Q02-R28-INDEPENDENT-CAPACITY · [Question](https://github.com/proteinfoldingengine/WetLabEngine/blob/95b9a8bdc9009c8cc0d9c724b3ee0b626a656da5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/INDEPENDENT_CAPACITY_SCOPE.md) · [Base definitions and constructions](https://github.com/proteinfoldingengine/WetLabEngine/blob/a5c4b2c8035b30b6a915259abf0ecb4879e4d346/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SILENT_CAPACITY.md) · [Exact checks](independent_capacity.py) · [Replay](INDEPENDENT_CAPACITY_REPLAY.txt)

## Fixed relationships

Keep the [227] logical qubit L, three-label pointer P, carrier C, and silent subspace perpendicular to the original active plane. An independent distinction here means variation at fixed old input, with the new alternatives perfectly distinguishable jointly. A variable at fixed input is already extra structure. This definition leaves open ordinary randomness and the possibility of different realizations of the same data.

There is a substantive check for hidden variation inside the old family. The archived full pointer Λ(σ)=(UσU†)∘G is injective because every Gram entry is nonzero. Divide entry by entry by G and compress by U† and U. This linear inverse need not be a physical decoder. Indeed orthogonal logical partners have overlapping pointer supports [225]. In any one fixed [227] construction, equality of pointer states therefore implies equality of logical and joint states. This concerns densities, not individual outcomes. Even a single mixed state can have distinguishable components. Choosing a decomposition or retaining a flag associating a component to a new alternative supplies another relationship.

The fixed seed in [227] can be discarded after decoding and supplied afresh on re-encoding. All the resulting joint families are mutually convertible as statistical experiments via decode and re-encode. This can change carrier associations and need not preserve the active weight. In particular the original active code and silent two-dimensional code have the same pointer and logical information. Removing redundant information alone cannot establish compulsory participation. Different embeddings can already differ relative to the old reference rays. They are different assignments, with no independent variable within one assignment.

## Diagnostic with a deliberately added input

How much occupied silent space would suffice **if** a second variable were supplied? Keep the full pointer channel and exact joint decoding on all inputs. Count d as the dimension of the span of all carrier marginal supports, required silent. A classical bit means two channels for L whose outputs admit a joint decoder of L and the bit. A quantum factor K of dimension k means one reversible channel on L⊗K with pointer Λ∘Tr_K, even for correlated inputs. No occurrence or decoding operation is asserted.

Write uᵢ=⟨i|U, Fᵢ=uᵢ†uᵢ. The three Fᵢ are independent. For a diagonal form vanishing on n⊥, test vectors with entries nⱼ and −nᵢ on each pair. The coefficients divided by nᵢ² then have every pair sum zero. Also Σ Fᵢ=I.

An exactly reversible finite channel has the form W(ρ⊗τ)W† with W isometric and τ fixed of rank r on its support [Nayak and Sen](https://arxiv.org/abs/quant-ph/0605041). Briefly, composing encoding Kraus operators with decoder Kraus operators yields only scalar multiples of identity since the identity channel has Choi rank one. Hence pairwise encoding Kraus products Aₐ†Aᵦ are scalar multiples of I. Diagonalizing their scalar Gram matrix yields weighted isometries with orthogonal ranges. Use seed space R of dimension r.

For quantum K the i-th pointer row of W factors as Tᵢ(uᵢ⊗I_K⊗I_R). Indeed the label probability vanishes on ker uᵢ tensored with K, so positivity and full seed support annihilate these vectors in each seed branch. Then W†W=I and independence of Fᵢ imply Tᵢ†Tᵢ=I on K⊗R separately for every i. Their ranges lie in the occupied carrier support by taking a faithful input. Thus d≥kr. The same argument applies separately to each classical alternative with k=1.

## Exact thresholds

**Coherent factor.** If r≥2 then d≥2k. If r=1, comparing each pointer entry on all product inputs yields Tⱼ†Tᵢ=Gⱼᵢ I_K (choose a logical input with every label positive and vary the K density). The concatenated Tᵢ have Gram matrix G⊗I_K of rank 3k. Thus pure joint outputs on pure inputs require d≥3k. Both thresholds are attained by tensoring the [227] silent two- or three-dimensional realization with the untouched K, counted inside the carrier. Tracing the carrier gives the required pointer even on correlated inputs. A full-label input with faithful K marginal in a product state occupies all these directions. Hence the unrestricted minimum is 2k and the pure minimum is 3k.

**Classical bit.** Orthogonal bit outputs require W₀†W₁=0 by orthogonal supports for faithful logical inputs. Expanding in Fᵢ forces Tᵢ₀†Tᵢ₁=0 for every label. Thus d≥r₀+r₁. If d=2 both ranks must be one and each code already needs three directions by the pure bound. So d≥3.

Three suffice. In a silent three-space use tags tᵢ=(a,b,z) for bit zero in copied coordinates, and O tᵢ for bit one. In coordinates (z,x,u) put

    q=(1,−1−√2,√2+√3), N=qᵀq, K_q v=q×v,
    O=(qqᵀ−I+√(N−2) K_q)/(N−1).

Using K_q²=qqᵀ−NI gives OᵀO=I. The q inner products with the tags are −1,1,1. Thus each tag is orthogonal to its rotated partner. Both codes have the same tag Gram matrix, hence identical pointer channels, and the two isometric ranges are orthogonal. Their direct decoding recovers the bit and qubit. The cross Gram matrix is invertible with zero diagonal, so off-diagonal pointer entries can reveal bit coherence if these isometries are superposed. This is why the example cannot hide a coherent qubit, which requires four silent dimensions.

These are conditional sizes for the archived channel, not general dimension laws. Perfect joint decoding, silence and the new input are supplied for the diagnostic. The original relationships require none of these extra inputs. The script checks the linear inverse, independence, rotation and code identities, and the controlled Pauli trace and pure ranks for k=1 through 4. Generality rests on the proofs. For context see [Kretschmann, Kribs and Spekkens](https://arxiv.org/abs/0711.3438) on private and correctable subsystems. Our decoder acts on the joint output. No priority claim.
