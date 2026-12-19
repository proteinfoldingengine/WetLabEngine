# Does incompatibility complete the collective identity?

F16 · proposed Q01-R27-INCOMPATIBILITY-IDENTITY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**The missing three operator directions are present in first commutators. They do not automatically give three more constraints on the common state.** Even the entire pattern of linear dependence and independence of subsets of the projectors and their first commutators permits the state to vary.

## Setup and scope

Use the seven R27 rays with [exact normalized vector dependencies](DESCRIPTION_RIGIDITY.md). In each realization write Pᵢ = F Xᵢ F† with F the three independent dependence-scaled columns and Xᵢ = cᵢcᵢᵀ/ℓᵢ. The first four real cᵢ are the three coordinate vectors and minus their sum. The last three are c₀+cⱼ for j=1,2,3. Squared lengths are (72,72,72,72,20,6,262). The seven Xᵢ span the six real symmetric directions. Their length equations give

    F†F = S+iK,   S = [[72,−62,−69],[−62,72,59],[−69,59,72]],
    (K₁₂,K₁₃,K₂₃) = (a,b,c) in one-based matrix coordinates.

K is real skew with S+iK positive definite. The archive has (0,−3,3). Coefficient matrices are compared in this same vector frame, thereby removing a common unitary choice of physical coordinates. No algebra of physically available operations is assumed.

## The three missing directions

For Hermitian A,B put C(A,B)=i(AB−BA). In coefficient coordinates C(FXF†,FYF†) has matrix

    i(XSY−YSX) − (XKY−YKX).

The first term is imaginary skew and the second is real symmetric. The equation is a direct product identity. Computing this diagnostic does not grant its physical use.

For the three pairs among original rays 0,1,2, the imaginary parts are nonzero multiples of the three elementary skew matrices since all three off-diagonal S entries are nonzero. Thus the seven projectors together with just those three first commutators span all nine Hermitian directions in every admissible realization. Commutators of the three intersection rays alone add zero directions because their real inner products vanish.

Even differences suffice. For each original triple define

    Dᵢⱼₖ = C(Pⱼ−Pᵢ, Pₖ−Pᵢ).

The imaginary upper entries for D₀₁₂,D₀₁₃,D₀₂₃ form a matrix with determinant −655/11609505792. All four three-column choices are nonsingular. Thus any three of the four difference commutators fill the gap. No extra rays or repeated algebraic closure enter.

## What the full commutator span contains

For K nonzero the 21 first commutators alone span the eight-dimensional traceless Hermitian space. At K=0 they span only the three imaginary skew directions in coefficient coordinates. The combined rank remains nine in both cases.

Proof. By bilinearity the span includes the brackets of all real symmetric coefficient matrices. For a Hermitian test operator H write F†HF = U+iV with U symmetric real and V skew real. Orthogonality in trace inner product to every bracket of real rank-one inputs x,y requires

    (xᵀKy)(xᵀUy) = (xᵀSy)(xᵀVy)     for all real x,y.

The polynomial xᵀSy is irreducible over the reals. A factorization of this bilinear form would require a product of a linear form in x and one in y, which would give rank one. It cannot divide the nonzero skew form xᵀKy. Unique factorization therefore gives U = λS and V = λK, including the zero case. Thus H = λI. This proves the rank-eight claim. At K=0 the direct pair calculation suffices.

## Why the common state can still vary

Along [the previous comparison](COLLECTIVE_IDENTITY.md) replace K by tK for 0 < t ≤ 1. Write Lₜ(X+iY)=tX+iY on Hermitian coefficient matrices with X real symmetric and Y real skew. This real-linear map is invertible for t>0. It takes every archive bracket to its recomputed counterpart and every projector coefficient to t times itself. Consequently:

* The same two pairs 45 and 46 commute and the other 19 do not.
* All ranks of all subsets of the 28 operators remain identical. Every exact relation among projectors survives, and every exact relation among brackets survives.
* Mixed relations involving both types can change their relative coefficients. The map Lₜ is an algebraic certificate for ranks. It is not the congruence induced by identifying the seven vectors.

Yet the unique common density operator has occupied determinant 5(131−3t²)/497664. At t=1 and t=1/2 the values are 5/3888 and 2605/1990656. These cannot describe the same state even up to unitary alignment. The original 29 independent squared volumes expand together. No nonzero lower bound follows from incompatibility status since t can approach zero through positive values.

## Two conditional boundaries

1. **The same traceless subspace in the vector comparison.** Under the congruence T identifying the old normalized columns with the new ones, suppose only that three old independent gap-filling difference brackets stay traceless after congruence. No matching to individually recomputed brackets is needed. Then tr((T†T−I)X)=0 for those three matrices and for the seven original unit projectors by normalization. They span all nine directions, so T†T=I. The common state is fixed up to unitary identification. Equivalently for nonzero K one could ask that the old bracket span still be traceless under the vector identification. Every freshly computed bracket is automatically traceless. This does not imply tracelessness of an old bracket under congruence.
2. **A single direction under the vector identification.** In the above coefficient frame the real upper entries of 72² D₀₁₂ are (−a,b,−c), the imaginary upper entries are (−62,69,59), and the diagonal vanishes. If this bracket agrees even up to a real nonzero multiplier with its counterpart under the same congruence, the imaginary entries force multiplier one. The real entries then fix K. The verifier checks injectivity for every ordered original triple. This is an additional comparison requirement and is not assumed in the negative result.

These boundaries explain why the earlier projector rigidity test cannot simply count derived operators as normalized states. No selection of physical states, interaction, time, measurement or operational access follows from dimensional completeness.

## Reproduction

Run python incompatibility_identity.py with SymPy and assertions enabled beside collective_identity.py and cycle_weakening.py. [Exact verifier](incompatibility_identity.py) · [replay](INCOMPATIBILITY_IDENTITY_REPLAY.txt). The verifier checks the skew minors, all 24 ordered triples, archive ranks, the common scaling identity and trace conditions. The rank-eight generalization uses the analytical polynomial argument.
