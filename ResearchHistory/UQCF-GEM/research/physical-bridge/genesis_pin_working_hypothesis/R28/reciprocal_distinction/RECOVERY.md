# What survives exact recovery, and what can stay silent?

## A robustness test

Take one encoding E and one recovery R, both finite-dimensional quantum channels, with RE(Pᵢ) = Pᵢ for all original pure states. On the encoded states ρᵢ = E(Pᵢ), recompute the minimum-purity mixture M′ and use

    Δ′ᵢⱼ = Tr(ρⱼ sign [ρᵢ,[ρᵢ,M′]]).

The entire matrix Δ′ equals Δ, including zeros. The proof allows disconnected families, nonunique weights and mixed outputs. Recompute the spectral sign directly. Dividing by the original pure-state variance formula on mixed outputs is unjustified.

## Proof

Connect labels with nonzero inner product and write k for a connected component. Components span mutually orthogonal spaces. As in [§4.19.6](../intrinsic_center/RECOVERY.md), let U and W be isometric dilations of E and R. Exact recovery of a pure marginal implies

    (W ⊗ I) U |i⟩ = |i⟩ ⊗ |eᵢ⟩.

Inner products force identical environment vectors on each edge and hence throughout each component. Tracing the encoding environment out leaves WρᵢW† = Pᵢ ⊗ τₖ for a fixed density matrix τₖ on that component. Isometric embedding leaves the sign calculation unchanged on the image, with sign zero on unused dimensions.

Let Mₖ be the normalized within-component minimizer and pₖ its purity. For component masses αₖ the original minimum at fixed masses is ∑ αₖ² pₖ. After encoding it is ∑ (α′ₖ)² pₖ Tr τₖ², since the factor is constant within each component. Thus within-component minimizers stay fixed. The optimal masses are strictly positive, proportional respectively to 1/pₖ and 1/(pₖ Tr τₖ²), by elementary constrained minimization. The k blocks of the two minima are αₖMₖ and α′ₖMₖ ⊗ τₖ. For i in k the double commutators vanish outside that block and inside it satisfy

    B′ᵢ = (α′ₖ/αₖ) Bᵢ ⊗ τₖ³.
    sign B′ᵢ = sign Bᵢ ⊗ supp(τₖ).

Here supp denotes the support projector. Tracing against ρⱼ gives Δᵢⱼ within the component and zero across components. Thus the original normalized differences survive exactly. Raw S and V can change. The bound in [the proof](PROOF.md) uses the original pure family's V and m.

The verifier appends an orthogonal fourth ray to H, then attaches τ = diag(3/4,1/4) only in H's block. Recovery discards that factor. H's mass changes from 2/3 to 16/21. Direct spectral projectors reproduce all sixteen differences.

## Limits that matter to the hypothesis

- **A different comparison can be silent.** In H all Tr(Pⱼ i[Pᵢ,M]) vanish by real symmetry versus antisymmetry. Every member has the same expectations for every spectral function of M. The two other states agree on each reference's comparison. Even a nonzero difference need not separate the two partners or select one by symmetry.
- **A third distinct label is optional.** For the positive X, Y and Z Pauli eigenstates, each distinct pair has trace overlap 1/2. For three different indices the real triple trace is 1/4, cancelling the product of pair traces. Only k = j contributes in the sum for Sᵢⱼ when i ≠ j. Still V = 1/18 and every off-diagonal S = 1/6. A compulsory pair does not imply an irreducible three-label effect.
- **Mixed inputs need care.** For arbitrary density matrices the self-zero and weighted sum identities for the double commutator still hold with the squared commutator norm. Actual noncommutation therefore still forces another positive raw score. The pure-state implication from V, the reciprocal proof and the two-ray formula do not automatically extend. Attach the same τ to every centered L state. Then V′ = 3/256 yet every commutator and score vanishes.
- **No initiation follows.** The unchanged family satisfies the premises. Even if a dynamics is requested as a countermodel, identity on the entire system and any fixed auxiliary preserves every state and all global information. All auxiliary marginals can remain identical. An actual change or independent record would need an additional premise excluding that realization. No transfer, inaccessible-to-accessible conversion, selected comparison, or occurrence has been inferred.
