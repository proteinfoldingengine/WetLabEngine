# Writer-derived guard and exact separable-channel obstruction

Status: unnumbered exploratory source audit and mathematical result. Native event binding is NOT_DERIVED. This is not a numbered retained-research stage or a new preregistered campaign.

## Positive source candidate

The unchanged original modules at commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, under `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`, contain:

* `record_dilation.coordinate_plane_instrument`: K_i=(I-|i><i|)/sqrt(2).
* `record_dilation.isometry_from_kraus`: V is the vertical stack of the supplied Kraus operators.
* `atomic_actualization.minimal_face_path(P,s)`: the complete two-outcome channel has Kraus P+(1-s)(I-P), sqrt(2s-s^2)(I-P).
* `predictive_consumer.active_event_projectors`: fixed original P0,P1,P2; `full_qutrit_closure_amplitude` composes the supplied fixed event sequence.
* `event_commutant_handoff.global_writer(record_blocks,target_block)`: a different-domain writer whose destination block remains an explicit argument. Its diagnostic result packet supplies 0 or 1 literally.

For this actual V, V*V=I. Therefore its range uniquely supplies the orthogonal projector S=VV*. No independently selected disturbed-sector projector T is needed to define the **candidate** complete sharp operation

Tensor convention: the original implementation uses `np.vstack(kraus)`, so its matrix rows have record-first ordering `|record,carrier>`. The prose docstring describes the factors in the reverse verbal order; this audit follows the actual matrix implementation throughout.

    C_S(Y) = S Y S + (I-S) Y (I-S).

It is exactly the original `minimal_face_path(S,1)` constructor, with both outcomes retained. It fixes every density matrix V rho V* and is a nonidentity CPTP map.

In the inherited exclusion domain Q=span{|i,j>:i!=j}, S<=Q and T=Q-S. Thus C_S agrees on every operator supported in Q with the previously tested sharp one-use map having P=I-T. This includes the same possible receiver response without T-to-S population transfer. Outside Q the two full-domain channels are different; their equality is not claimed there.

**What was removed mathematically:** once the actual coherent writer V and its output domain are identified, its quiet guard S is uniquely determined; an arbitrary joint T is unnecessary for this candidate.

**What was not supplied by the source:** none of the 27 non-test/non-verifier Python modules in this source directory directly calls `minimal_face_path` or `isometry_from_kraus` from a live event producer, or passes one constructor's output to the other. The candidate composition above is new audit code, not an inherited caller. The actual event must still retain the writer relation/domain and invoke its joint guard. Sharpness is a candidate choice; identity remains available unless an inherited proper-repeatable restriction is established. The original constructor permits every 0<=s<=1.

Computing S from a known preparation formula is also not an operation extracting S from one unknown physical state. A rank-deficient writer input identifies only a subspace of S. The theorem below assumes the whole declared coherent quiet family, not only one archived input.

## Exact obstruction in the declared original writer family

Let R=C=C^3 with basis |0>,|1>,|2>, and write

    r_j = (sum_{i!=j}|i>)/sqrt(2),
    V|j> = r_j tensor |j>,
    S = im(V).

The three r_j are linearly independent and pairwise nonorthogonal. Their Gram matrix has diagonal 1 and off-diagonal 1/2.

**Theorem.** Let Phi be a CPTP map from B(R tensor C) to the same full 9-dimensional output algebra. Suppose Phi admits a separable Kraus representation

    Phi(Y) = sum_alpha K_alpha Y K_alpha*,
    K_alpha = A_alpha tensor B_alpha,

and fixes every coherent quiet density matrix pointwise:

    Phi(V rho V*) = V rho V* for every density matrix rho on C^3.

Then Phi is the identity channel on the full 9-dimensional algebra. In every product-Kraus representation, each nonzero K_alpha is scalar times I. Consequently any instrument realizing this identity total channel has input-independent outcome probabilities.

This covers product local channels and all finite-round LOCC channels on the specified R|C interface, including local ancillas discarded at the end and classical communication/shared randomness. It does not cover a shared entangled ancillary resource, quantum communication, a genuinely joint operation, a changed output domain, postselected normalization, or a weakened quiet requirement. More generally the proof covers every separable CPTP channel; finite dimensions permit a finite product-Kraus representation.

### Proof

1. **Every Kraus acts as a scalar on the code.** For any unit vector psi in S, Phi(|psi><psi|)=|psi><psi|. Each positive term K_alpha|psi><psi|K_alpha* therefore has support in span{psi}. Thus K_alpha psi is a scalar multiple of psi. Linearity applied to every pair of independent code vectors and their sum forces a single scalar c_alpha, independent of psi:

       K_alpha|_S = c_alpha I|_S.

   Trace preservation on any code state gives sum_alpha |c_alpha|^2=1. This reasoning includes Kraus operators with c_alpha=0.

2. **A nonzero code scalar determines a determinant.** Fix a product Kraus K=A tensor B with c!=0. For each j,

       (A r_j) tensor (B|j>) = c r_j tensor |j>.

   Equality of nonzero simple tensors gives nonzero a_j,b_j such that A r_j=a_j r_j, B|j>=b_j|j>, and a_j b_j=c. Since the r_j are a basis,

       det(A) det(B) = product_j(a_j b_j) = c^3.

   The determinant of a 3-by-3 Kronecker product consequently is det(K)=c^9.

3. **Complete trace preservation excludes all nonunitary filters and zero-on-code branches.** The nine squared singular values of K have product |det(K)|^2=|c|^18. Arithmetic-geometric mean yields

       Tr(K* K) >= 9 |c|^2.

   If c=0, the same inequality is the trivial nonnegativity Tr(K* K)>=0. Summing over all Kraus gives

       9 = Tr(I_9) = sum_alpha Tr(K_alpha* K_alpha)
         >= 9 sum_alpha |c_alpha|^2 = 9.

   Every term must achieve equality. A c_alpha=0 Kraus then has zero Hilbert-Schmidt norm and vanishes. For c_alpha!=0, equality in AM-GM makes all squared singular values equal to |c_alpha|^2, hence K_alpha* K_alpha=|c_alpha|^2 I_9.

4. **The only surviving product unitaries are scalar.** Since A* A tensor B* B=|c|^2 I, each positive factor is scalar times I; A and B are nonzero scalar multiples of unitaries. Therefore A is normal. Distinct eigenvalues of a normal operator have orthogonal eigenspaces, while all r_j pairs have inner product 1/2. Their eigenvalues a_j must all coincide. As they form a basis, A=a I. Then b_j=c/a for every j, B=(c/a)I and K=c I.

   Hence Phi(Y)=(sum |c_alpha|^2)Y=Y for every Y.

5. **Flags cannot evade the result.** Any instrument decomposing the identity total channel has a combined Kraus family for the identity map. Its Choi matrix has rank one; every Kraus is scalar times I. Grouping Kraus by outcome yields an outcome effect p_z I, independent of the input. Equivalently, if the instrument itself has product Kraus, step 4 already proves this directly.

## Implication for the current source candidate

C_S is nonidentity while it fixes the exact declared quiet family. The theorem therefore says that C_S has no separable implementation across the existing R|C split. One cannot obtain the required effect by merely repairing/composing the original carrier-only P0/P2 sequence using further local operations and classical communication while keeping every coherent quiet state fixed. A real joint resource is needed; this conclusion does not assume the recent common-sign covariance condition.

This does not prove that no inherited joint rule exists. It focuses the search: the needed source edge is an actual producer that preserves or reconstructs the writer relation and applies a joint operation on its actual output. The nearby source `global_writer` already has joint writing semantics on a different direct-sum domain, but its target block is supplied and it is not an implementation of C_S on this tensor product.

The P0/P2 effect from PR270 comment 7602802272 does not close this edge. From intact V|1>, the all-outcome P2 operation after certain P0 retention has populations S=2/3,T=1/9,E=2/9. Those positive leakages survive coarse-graining. The original effect's probabilities and an alternative square-root instrument are not the same state transition.

## Meaningful controls and scope

The accompanying `check.py`:

* verifies the original source blob hashes and compares the original numeric writer/face constructors against independent exact matrices;
* verifies all nine quiet code matrix units and all 36 exclusion-domain matrix units, with both outcomes;
* demonstrates that C_S is nonidentity and gives opposite receiver readouts on a matched-marginal pair;
* reconstructs the P0/P2 all-outcome leakage exactly;
* checks a nonunitary product stabilizer that preserves the quiet rays only as a postselected filter and cannot be mistaken for a complete quiet-preserving channel;
* rejects two false generalizations: quiet-support-only preservation permits nontrivial local dephasing; replacing the nonorthogonal record vectors by orthogonal copy records permits nontrivial quiet-fixing product unitaries.

The universal assertion is proved above, not inferred from finite tests. These controls are exact finite supporting checks, not a search over all channels, a native invocation, or a new probability law. Quietness is the full coherent S family throughout the positive candidate and theorem.

## Local execution and independent review

`python check.py` completed with 118 checks passed. `RESULT.json` records all counts, exact readouts, exact leakage populations and the bounded direct-call census. Original source identities are in `SOURCE_MANIFEST.json`.

A separate current-session agent independently accepted the proof, including the nonzero and zero-on-code Kraus cases, all-outcome trace budget, finite-dimensional separability and outcome flags. Its independent exact controls used a different nonunitary product stabilizer and a nonzero product code-annihilator. Review artifacts are in the sibling `binding_theory/` directory as `SEPARABLE_RIGIDITY_REVIEW.md`, `check_separable_review.py` and `separable_review_results.json`. This is separate-agent review, not an external Gemini acceptance, GitHub publication, full inherited-stack replay or post-merge audit.

