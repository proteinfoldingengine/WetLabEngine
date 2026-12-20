# When every distinction identifies a direction that identifies no state

F16 / Q02–Q03 · 20 December 2026 Phoenix · Conditional theorem and exact controls

## Question and answer

Can relationships alone force every state to have the same statistics on a direction recovered from their differences? Yes, under a common-square condition, in any finite dimension. Can we infer that some physical party is unable to distinguish the states, or that a whole sector loses a mixture distinction? No such inference follows. The [Section 4.22 family](../mixture-dependence/mixture_dependence.md) separates these statements.

## A criterion using pairs only

Work on a finite joint support of dimension d. For a Hermitian difference D let Q(D)=D²−Tr(D²)I/d. Assume the real span V of the state differences has at least two independent directions. Suppose all Q(ρᵢ−ρⱼ) lie on the same line and at least one is nonzero. No sign agreement, mixture weights, degeneracy, block split, or particular value of d is imposed. Write Z for any nonzero generator of that line.

**Claim.** For every spectral projector P of Z, Tr(Pρᵢ) is independent of i. Equivalently every function of Z has the same expectation for every input. This is a property of the matrices even if no measurement occurs.

**Proof.** Use differences to a common anchor as a spanning set. By expanding Q(A−B) for two such differences, the centered anticommutators are on the same line. Hence D² belongs to span{I,Z} for every D in V. Whenever Q(D) is nonzero, D commutes with Z. To include a D with Q(D)=0, perturb it by s times a contrast with nonzero centered square. The quadratic coefficient is nonzero, so arbitrarily small s avoid the zeros. Commutation follows by continuity.

On the eigenspace of Z with eigenvalue z the restricted D obeys D_z²=q_z(D) I, where q_z is a nonnegative quadratic form on V depending affinely on z. The weighted sum of these forms with eigenspace multiplicities is Tr(D²), positive definite on V. Thus the forms at the two extreme eigenvalues have no common nonzero null vector. Every interior form is a strict convex combination of those two and is positive definite.

When q_z has rank at least two, every D_z has zero trace. If its square vanishes this is immediate. Otherwise choose another contrast orthogonal to D for the bilinear form of q_z and of nonzero q_z length. Its restriction is invertible and anticommutes with D_z by polarization. Conjugation therefore sends D_z to −D_z, forcing zero trace.

A zero form contributes nothing. Only the two extreme forms can have rank one. In that case the restriction depends on just one real linear functional, since it vanishes on that functional's kernel. Its trace is proportional to the same functional. If both forms have rank one, the functionals are independent by the absence of a common nonzero kernel and dim V ≥ 2. Since the sum of all block traces is identically zero, each remaining trace vanishes separately. This proves the claim.

The same proof gives a limitation. An extreme block may fail to be injective. Every interior block is injective. When the centered squares have a common strict orientation throughout V except at zero, the block at the largest eigenvalue of the oriented Z is injective as well. No conclusion that a whole block must hide a distinction is possible.

## Quantitative check on the original four states

The [original X and Y vectors](../forced-imbalance/forced_imbalance.md) have invertible anchored edge matrices A and B. There the operators commuting with every difference form exactly span{I,Z}, verified by a linear system. Thus even the entire set of common commuting observables is insensitive to input identity. Each of the two sectors separately distinguishes all different mixture weight lists.

For any common nonzero zero-sum coefficient list, the sector contrasts are Pauli blocks with vectors u and Tu, where T=BA⁻¹. The fraction of total trace norm carried by the unnormalized Y block is ‖Tu‖/(‖u‖+‖Tu‖). The extrema follow by applying s ↦ s/(1+s) to the smallest and largest singular values of T. Exact isolation of the three eigenvalues of TᵀT gives approximately 17.1924% through 31.4993%. These are shares of a block diagonal contrast norm, not success probabilities or an information loss rate.

## Controls

- One independent direction is insufficient. D=diag(2,−1,−1) has Tr(D Q(D))=6. The pair I/3 and I/3+D/12 is strictly positive. Adding the analogous permutation with its 2 in the second slot supplies two independent contrasts but loses the common line.
- The theorem concerns functions of Z. For D₁=diag(2X,Z₂) and D₂=diag(2Z₂,0₂), with Pauli X and Z₂, take I/4 and I/4+Dⱼ/16. Centered squares share the direction diag(I₂,−I₂). Yet diag(0₂,Z₂) commutes with both contrasts and distinguishes the first from the second state. A larger commutant need not be blind.
- For any nonzero D, D itself has a nonzero expectation difference Tr(D²). The theorem cannot establish inaccessibility to every observable. A restriction of physical access to functions of the shared direction, a process preserving that restriction, and any assertion of persistence in time would require further premises.

Run python shared_blindness.py with SymPy and assertions enabled. It uses the sibling partner-order/partner_order.py. The dimension-independent claim rests on the proof. The script checks the original family and controls. No experimental or priority claim.
