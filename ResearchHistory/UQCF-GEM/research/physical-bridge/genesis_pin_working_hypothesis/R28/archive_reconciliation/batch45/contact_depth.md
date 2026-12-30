# How many pairwise contacts reproduce the coherent feedback?

This Batch 45 extension asks for the **whole writer channel on every input**, including all superpositions of the old pointer. This is stronger than matching four archived density matrices, a click rate or three conditional gate probabilities.

Use R for the five-level new record, P for the old pointer and C for the surviving carrier. Begin immediately after the original writer. Count each deterministic channel on one pair as one contact. Local auxiliary systems may start independently and be discarded within each contact. Only R, P and C persist. The ordered pairs are fixed. This excludes external classical control, a common ancillary system, a persistent wire or a conditional choice of pair.

**Exactly three such contacts suffice and are necessary.** The number counts contacts after writing, with no constraint on each contact's internal complexity. The calculation supplies the order, control connections and angles. It does not explain why the receiver would launch the sequence.

## Source identities

Suppress the spectator pointer temporarily. The bare isometry W maps C into R⊗C. Write eⱼ for its record basis and E for the span of e₀ and e₃. Suppress tensor signs in the following identities from the original five writer legs.

    Wz = e₀ z
    Wx = [e₁(z+x) − e₃ z + e₄ x]/2
    Wu = [e₂(z+x+u) − e₃ z + e₄(−x+2u)]/3

Thus for r=(2x−3u)/√13,

    √13 Wr = e₁(z+x) − e₂(z+x+u) + 2e₄(x−u).

The three carrier vectors have determinant of magnitude 2. Hence Wr has Schmidt support E⊥ on R and full support on C.

With pointer basis k in {z,x,u}, the calibrated target Yₖ changes only the carrier z multiplying e₀ or e₃ into

    φₖ = cos(θₖ) z − sin(θₖ) x,    θ = (π/4, arccos(1/√3), 0).

It leaves Wr unchanged. The target on a superposition of pointer sectors acts by linear extension of |k⟩⊗Yₖ. In particular there is no measurement of the pointer here.

## Construction

Let T be the P,C contact that rotates the carrier plane (z,x) through θₖ/2 controlled by k, using the convention above, and fixes u. Let D be the R,C contact that reverses the sign of carrier x on E and acts trivially elsewhere.

Apply **T†, then D, then T**. Outside E the rotations cancel. On E the carrier starts at z, so the reflection turns the negative half-angle into the positive half-angle. The final rotation gives φₖ. This proves equality of amplitudes on the whole writer range, including any entangled reference. Equality outside that range is unnecessary. No direct R,P contact is used.

## Lower bound

A repeated identical pair can be combined into one contact, also covered by the following exclusions by inserting an identity on a different pair. We rule out all six ordered choices of two different pairs. Once a factor is omitted by the second contact, its marginal cannot change again.

### First R,C

The first contact has no access to P. If the second omits C, its output on input z cannot depend on k, yet the target carrier is φₖ. If the second omits R, its output on input x cannot depend on k, yet the target record entry (3,4) is sin(θₖ)/4.

### First P,R then P,C

Fix k=x and compare the carrier inputs (z±r)/√2. The R marginal after the first contact is a channel of the original R marginal, since P starts independently in |k⟩. Its trace distance cannot increase. For a unit carrier vector f replacing z on e₀, the difference of these two record states has only the e₀ cross terms with the vector

    [(⟨z+x|f⟩)(e₁−e₂) + 2⟨x−u|f⟩ e₄]/√13

for f in the real (z,x) plane. Its trace distance is the norm of that vector. The squared distance increases from 2/13 for z to (14−4√2)/39 for φₓ. This contradicts contractivity.

### First P,C then P,R

Fix k=z and compare the inputs z and r. The same contractivity argument applies to C. Write τ=Tr_R |Wr⟩⟨Wr|. The characteristic polynomials of |f⟩⟨f|−τ for f=z and f=φ_z are respectively

    λ³ − (105/169)λ − 269/2197
    λ³ − (105/169)λ − 360/2197.

Each difference has one positive eigenvalue because τ is positive definite, the update has rank one, and the trace is zero. That eigenvalue equals the trace distance. The second polynomial is strictly negative at the first positive root, so the distance increases.

### First P,C or P,R then R,C

The first contact must already leave the pure pointer |k⟩ intact for every basis k. Represent both contacts by isometries with local environments F and G respectively. At fixed k the first has the form |k⟩⊗Aₖ on its other factor. This follows on the entire local space because the occupied local supports span it. For C use Wr. For R combine Wr, Wz and Wx.

Let L be the second isometry on R,C. Exact agreement with the desired pure isometry on all input superpositions forces the joint environment to end in a single fixed pure state. The images of each basis vector factor with the prescribed output, and superpositions force their environmental factors to agree, including relative phases. In a Schmidt basis write the environment as ∑_f √λ_f |f⟩|g_f⟩ with s positive weights. Project the first environment onto f and put Aₖf=⟨f|Aₖ. Suppressing spectator identities,

    L Aₖf W = √λ_f Yₖ ⊗ |g_f⟩.

Any first-environment component outside this support vanishes on the entire occupied local space by injectivity of L and the same spanning argument.

If the first contact touches P,C, apply this identity to r. The right side is independent of k. Full carrier support of Wr forces Aₖf to be independent of k. This contradicts the different outputs on z.

If it touches P,R, the same argument gives equality of Aₖf on E⊥. Subtract the identity for k=u from those for k=z,x. Apply it to z and x, using the writer formulas and cancelling the common coefficient −1/2 for e₃. For j=0,3,

    L [((Aₖf−A_uf)eⱼ) ⊗ z] = √λ_f eⱼ ⊗ (φₖ−φ_u) ⊗ |g_f⟩.

The two differences of unit vectors are independent because three distinct points on the unit circle cannot be collinear. The right sides therefore span 4s dimensions. The left inputs lie in R⊗span(z), giving 4s≤5. This forces s=1. Each Aₖ is then a unitary on R. They agree on the three-dimensional E⊥, so all differences above lie in the same two-dimensional orthogonal complement of its image. Four independent vectors cannot fit. This excludes the final order.

## Exact witnesses on the original preparations

These checks address the narrower four-preparation comparison in row 1744. Unlike the contact lower bound above, each excludes one fixed pair.

* **Omit C or preprocess only before W.** On quiet_x the pointer probabilities are 36/41 on x and 5/41 on u. Only record 0 occurs. In the x sector the target carries φₓ, in the u sector it carries z. The pass probability and the weight outside the writer range both equal (36/41)(2/3)=24/41. The later K₂ click probability remains zero. A stronger trace-distance certificate follows. Put p=36/41, h=√(2/3), and select record 0 with pointer x. In that block measure the observable (|φₓ⟩⟨φₓ|−|z⟩⟨z|)/h and in every other block use the constant −h. Its operator norm is one. Every candidate has expectation −h, since its selected carrier is z whenever selected. The target has expectation (2p−1)h, giving trace distance at least ph=12√6/41.
* **Omit P.** The initial output on quiet_x is a product across P and R,C. The carrier must therefore have a common state σ in both pointer sectors after a contact on R,C. Reading the pointer basis and keeping the carrier gives distance at least (36/41)D(φₓ,σ)+(5/41)D(z,σ) ≥ (5/41)√(2/3), by the triangle inequality. This uses a more informative read than the archived binary P₀ check with lower bound 10/123.
* **Omit R.** On quiet_in_plane the idle and target record states have identical diagonal entries. Their trace distance has the exact value

    11 √((1−√2−√3)² + 2) / 696.

  To see this, trace out P. Only its x sector contributes to the difference, since u sends z to itself and the z sector is absent. The unnormalized x-sector carrier block immediately before W is

      [81|z⟩⟨z| + 5|φₓ⟩⟨φₓ| − 6√3 (|z⟩⟨φₓ|+|φₓ⟩⟨z|)]/116.

  This follows by applying the in-plane weak selector to the raw two-component coefficient matrix with diagonal (9,5)/14 and off-diagonal −2√3/14 in the orthonormal joint states x⊗(z+x+u)/√3 and u⊗z, then applying the calibrated rotation. In particular the zx and xx entries are 13√2/348 and 5/174. Substitution of the writer columns shows that the record difference consists of a rank-one cross block between labels (0,3) and (1,4), and its transpose. The block is

      (13√2,−5)ᵀ (1−√2−√3,−√2) / (696√3).

  Its sole nonzero singular value is the stated trace distance. A trace-preserving operation confined to P,C cannot change R.

## Independent checks

Run `OPENBLAS_NUM_THREADS=1 python -B contact_depth.py "$BRIDGE"` with NumPy and the original physical-bridge source tree. The test compares the full 45-by-9 amplitude, checks the source identities and the witnesses used in the proof, and evaluates the separate marginal controls. The dimension and channel arguments are analytical.
