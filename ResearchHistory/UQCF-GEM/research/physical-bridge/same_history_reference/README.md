# Same-history relational reference: absorbing-history obstruction and feedback reopening

December 14, 2026. Aaron-approved continuation of [Revision 22](https://github.com/proteinfoldingengine/WetLabEngine/blob/548d62f40735a2c1b7ccb4f8d435624d031ad36d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md). Conditional algebraic derivation and local replay; independent review pending. Native physical bridge NOT_DERIVED.

## Premise ledger

- [Pinned stopped receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py), blob 288277a5e2e6e2054342d177aa748f68d029cc7d. Original five legs.
- [Source history and dephasing](https://github.com/proteinfoldingengine/WetLabEngine/blob/b57e18bb4332ae1dd27633ac68d0816e369baf5c/ResearchHistory/UQCF-GEM/research/physical-bridge/fixed_pairwise_receiver_paths/origin.py), blob 2263cf4e4b92bdd5a6be571045f28f9d059e4af1. Reconstruct raw -> unread weak event -> idle -> surviving read. Idle there is the existing d->x rotation, not identity.
- [Calibrated contact](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/calibration.py), blob 0ebeedaed2518b6fd6ef9f7f57286eceaa483484; [archived feedback rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/76ae1c1fddb6dd94fec674d910aa16289341fe91/ResearchHistory/UQCF-GEM/research/physical-bridge/repeated_quiet_receiver/two_rounds.py), blob 2db9bc9c30e99cdfac0e14e4a53976596e5ed64b.
- [Prior mutual-coherence result](https://github.com/proteinfoldingengine/WetLabEngine/blob/adbe610cf480164a839e8edff2b46e6980fc5a67/ResearchHistory/UQCF-GEM/research/physical-bridge/mutual_coherence_access/README.md) used separately prepared phase references or two independently prepared pairs and a supplied exchange. [Earlier same-history anchor comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7690426258) compares calibrated U with an outcome-matching reset; the present test instead compares the specific intact and dephased source history and proves a no-contact all-depth restriction.
- [Record exchange access](https://github.com/proteinfoldingengine/WetLabEngine/tree/c1695e805e09db63d05bca990d5d07a10eb13400/ResearchHistory/UQCF-GEM/research/physical-bridge/record_exchange_access) is the immediate question.

The physical common frame, coherent storage of the new records, accessibility of both, the coherent lift of the archived feedback rule, and its invocation are SUPPLIED. Neither an independent reference preparation nor a target-fitted mixer is used. The frame is a stipulated restriction on comparison, not a derived conservation law.

## 1. A single uninterrupted stopped history cannot supply this reference merely by retaining more records

Let D=span(z,x), and use old pointer O as a spectator. On D, the five original carrier legs are

    K0=|z><z|, K1=(|z>+|x>)<x|/2,
    K2=0, K3=-|z><x|/2, K4=|x><x|/2.

Every surviving word w has a coherent record amplitude L_w=K_{w_n}...K_{w_1}. In fact K_j K0=0 for all j !=0 on the full qutrit; K0 K0=K0. On D, K3 also returns z. Therefore any nonzero word has all zeros in one suffix. Its number of nonzero tags completely determines at which positions tag 0 appears.

Grant all n record factors, the final carrier and O, with no intervening mixer and no independently prepared reference. Impose the common U(1) action on the n records that multiplies each nonzero-tag subspace by exp(i phi) and fixes tag 0. A twirl retains exactly the record cross blocks w,w' of equal nonzero-tag count. At every write k such words have the same tag-0/nonzero class. Insert the carrier z/x dephasing at the boundary just before write k and compare with the intact sequence. Each cross-block contrast after that write is K_{w_k}(X-deph(X))K_{w'_k}†, where X is the intervening operator block conditioned on the preceding coherent word pair. The two legs have the same input support class, hence this vanishes. Subsequent legs preserve equality. This proves, for arbitrary finite depth, boundary and correlated O,D initial preparation, equality of the two twirled joint states, even retaining every record and the final carrier. Other independently supplied phase-asymmetric systems and interventions are outside this result.

This is a constraint under the common occupation-phase restriction, not a claim that the untwirled coherent histories are identical. The source distinction is globally retained by the coherent isometry; the existing stopped history lacks two distinct patterns in the same total occupation sector that reveal this contrast. Common U(1) is the center of the larger record-frame restriction used in the earlier mutual-coherence study; the result therefore also bounds that more restrictive comparison.

## 2. The archived feedback contact gives a same-history positive control

Use the actual pooled source r just before the second write. It is normalized, supported on O tensor D, and Delta=r-deph(r)=B tensor |z><x|+adjoint. The diagonal old-pointer entries of B are (1/224,11/112,1/224), summing to 3/28.

Apply the original writer coherently twice to the same carrier, producing R1 then R2, with the archived calibrated feedback in between: apply U to O,C on the coarse return A={0,3} of R1, otherwise identity, with no additional weak event. This is a coherent lift of the archived class-conditional dynamics, not a claim that its original resolved caller retains both records. The contact is already specified by the archived rotations, not fitted to this test.

Within A, both first legs return the same z ray. In old-pointer sector i the pinned contact sends z to c_i z + s_i x with

    c=(1/sqrt(2),1/sqrt(3),1), s=(-1/sqrt(2),-sqrt(2/3),0).

The two history amplitudes (R1,R2)=(0,3) and (3,0) now both exist and end on z. They have the same total occupation and the same multiset of labels. Write T03=L3 U L0 and T30=L0 U L3, where L_j=I_O tensor K_j. Their reduced record cross entry changes by

    Tr(T03 Delta T30†) = sum_i B_ii s_i c_i/4
                      = -1/1792 - 11 sqrt(2)/1344.

The single binary comparator on the two coherent guard records is the antisymmetric projector F_-=|a><a|, a=(|0,3>-|3,0>)/sqrt(2), zero outside A tensor A. Both record labels come from the same carrier history. Under any common U(2) rotation on the two guard record frames F_- is invariant (the antisymmetric line transforms by a determinant phase), not just under a shared diagonal rephasing. The complement includes all other outcomes, so there is no fine-tag or success postselection.

The antisymmetric probability increases between dephased and intact arms by

    1/1792 + 11 sqrt(2)/1344 = 0.01213270028727977

per original input. Intact probability about 0.05801564, dephased about 0.04588294. The exact same supplied feedback, comparator and initial preparation apart from the dephasing are used for both arms. Omitting the intervening contact makes the contrast zero; the old-pointer u sector, where U leaves z fixed, contributes exactly zero. Independent phase randomization on the two guard records removes the cross term. The common-frame invariance does not imply independent frames can be aligned, or that a common frame has been physically derived.

## 3. The current resolved receiver still cannot use this new relational reference

For each resolved first tag, L_i Delta L_i†=0. Consequently all subsequent resolved probabilities and output matrices are identical under the existing class-conditional feedback (and under arbitrary further outcome-conditioned maps on those resolved branches). The new contrast resides in a cross-history coherence, not in the stock labels or final pooled carrier. A coherent comparison is required before the two records are lost. The antisymmetric measurement is a diagnostic already motivated by the earlier same-history study; it is not an identified native caller. The result does not demonstrate a physical need to perform it, an autonomous return from the absorbing sector, or the required record mixing of the fixed pairwise Hamiltonians.

## 4. Replay and next target

Run OPENBLAS_NUM_THREADS=1 python replay.py (NumPy and SymPy). Local execution, not stock runtime import:

    checks 6536 maximum residual 5.558049685633556e-16
    idle antisymmetric contrast: 0.0
    feedback pair [symmetric,antisymmetric] intact: [0.03375024 0.05801564]
    feedback pair [symmetric,antisymmetric] dephased: [0.04588294 0.04588294]
    feedback antisymmetric contrast: 0.012132700287279773

The finite checks cover same-count coherent word blocks through depth four at each boundary on the reached and one random correlated input, exact symbolic absorption identities, the calibrated rays, common-frame invariance, quiet and omitted-contact controls, and all resolved two-write branches. The absorbing-history argument, not the finite enumeration, establishes the arbitrary-depth claim.

The reference resource is conditional: a supplied existing feedback contact breaks the absorbing history structure and allows two occurrences of the same writer to establish an invariant relative distinction, without a separately prepared phase reference. The next question is whether an inherited physical interaction can reopen z under a source-generated relation, preserve the two records in coherent custody, and consume their distinction rather than wait for the caller. Keep the quiet, idle, inaccessible-record and resolved-output controls. Do not treat the diagnostic comparator, feedback schedule, or common frame as derived. Native bridge NOT_DERIVED.
