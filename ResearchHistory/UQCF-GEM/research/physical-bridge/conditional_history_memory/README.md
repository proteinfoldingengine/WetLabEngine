# Conditional quantum-state memory after reconvergence of support and branch weight

**Status:** bounded GPT-only mathematical extension and executed source replay; native bridge NOT_DERIVED. No Gemini, external review, CI, physical experiment or merge. Continues PR321, not a new physical axiom.

## Latest evidence and target

Reviewed the subsequent Part 2 findings: [fork continuation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7658394660) survives identical tables but saves exchange operands before the loss; [raw and upper-cap omission boundary](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7658558054) excludes those rules as enabling explanations; [two-sided band checker](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7658883386) permits a loss-dependent continuation conditional on a common reference; [two-reference control](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7659325040) demonstrates reference underdetermination; [authentic passage result](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7659467161) determines the center conditional on a continuing fixed-band segment. Neither segment ownership nor a live receiver is derived. These results are credited, not independently re-executed in this packet.

Switch to the earlier conditional covariant quantum instrument because it genuinely applies an existing operation to the retained state without accepting a classical prior-outcome label. Credit the prior [branch order](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/BRANCH_ORDER_BOUNDARY.md), [predictive sufficiency](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/PREDICTIVE_SUFFICIENCY_CHATGPT_LINEAGE.md), and [Dec 8 repeated instrument](https://github.com/proteinfoldingengine/WetLabEngine/blob/a172af1b6ea9a7600fda9a7c6e1b5d3672498ef7/ResearchHistory/UQCF-GEM/research/physical-bridge/quantum_record_access_review/RESULT.md). The earlier work already establishes noncommuting history effects and future predictive dependence. New refinements here: matched first/last support and branch weight with different spectra, an exact common-selected-event persistence theorem, and separation from ensemble decay and frame-free access.

## Actual source execution

Original branch_order.py, PR225-era pin 33710b92f7d89e6bdc73c31d49f0fe50c6010c38, Git blob 6f089b7ff2e64a78abed41bf78af42c6307a8f82, recovered and hash-checked before importing. Initial manual/base64 transcription mismatches were corrected against the pinned source; only the hash-matched final source was executed. The original projector and branch_update functions are used and compared to independent rational matrix arithmetic. Covariant normalization and the averaged channel come from the original ATOMIC_ACTUALIZATION.md (blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6); the corresponding full atomic_actualization.py is not imported. The selected ray words are diagnostic inputs, not events derived or physically sampled.

## 1. Equal-weight same-support history witness

Use the existing three real normals n0=(1,0,0), n1=(1,1,0)/sqrt(2), n2=(1,1,1)/sqrt(3), and Pj=I-|nj><nj|. Start with I/3. Supply two possible positive-weight selected histories (0,1,2,1,0) and (0,1,0,2,0). They share the first two events, last event, event count, and the final rank-two support P0; neither has consecutive repeated projectors. Both have product of the unweighted projection survival weights 25/108, hence identical joint Haar outcome density (3/2)^5(25/108)=225/128. Densities are NOT discrete outcome probabilities.

In the common retained plane the final normalized states are

    A = [[9/25, 0], [0, 16/25]]
    B = [[8/25, -2/5], [-2/5, 17/25]].

Both are positive definite on the plane. Purities are 337/625 and 553/625. They are not even unitarily equivalent: no coordinate renaming can remove the spectral distinction. The no-repeat words have different event multisets; do not call them a pure permutation of one inventory. A separate same-multiset control uses (0,0,1,2,1,0) and (0,1,1,0,2,0); the extra immediate repeat in each arm is stable on the selected state and leaves the same respective output and unweighted weight. These repeats are not additional strict support-loss claims.

## 2. Whole subsequent outcome law without a selected readout

For the same inherited covariant corank-one instrument, the next-event density at normal v is p(v|rho)=(3/2)(1-<v|rho|v>) relative to normalized complex Haar ray measure. The next application uses the normalized state and does not need the first history label or accumulated weight. For the two witness states the difference Delta has eigenvalues +delta,-delta,0 with delta=sqrt(101)/25, the trace distance.

More generally for dimension d and a trace-zero rank-two difference with eigenvalues +/-delta, the next-law total variation distance is delta/[2(d-1)]. Proof: squared components of a Haar complex unit vector have Dirichlet(1,...,1) law; for the two selected components x,y, E(x+y)=2/d and x/(x+y) is uniform independent of their sum. Thus E|x-y|=1/d. Multiply by delta*d/[2(d-1)]. Here the whole next-event law has TV=sqrt(101)/100, about 0.1004987562. This integrates the full outcome law, not an optimized or supplied particular next ray. At the three old named projectors the respective densities are (3/2,123/100,1) and (3/2,63/50,7/5).

**Operational reference caveat:** a common outcome manifold with its ray identities is used in comparing those laws. Distinct spectra and distinct conditional measures do not derive a frame-free single-copy observable. Any event-set statistic on a finite future outcome word invariant under all simultaneous unitary rotations has an effect commuting with that group, hence scalar by irreducibility; its probability is independent of normalized input. Even allowing the common last plane P0 as a reference, invariance under its full stabilizer makes the effect scalar when restricted to P0. A finer inherited accessible relation or another justified resource is required for such an operational read. This does not contradict the named-outcome law or assert that spectrum can never be measured by other methods.

## 3. Conditional persistence and erasure

For two distinct full-rank states on a common corank-one plane P_u, restrict the next projector P_v to the old plane. The restriction is injective (and bijective onto the new plane) iff <u,v> != 0. If the normalized selected successors agreed, multiplying by the inverse restriction and its adjoint would make the two inputs proportional. Trace one then forces equality, contradiction. This proves exact persistence under every shared finite continuation in which consecutive normals are nonorthogonal. The states stay full rank on each new plane. Under the conditional Haar law, orthogonality is a measure-zero set at each event; this is a statement about shared possible continuations, not a coupled two-history sample process or a guarantee of recurrence.

All three archived normals are pairwise nonorthogonal. The executed audit enumerates all 3,279 common nonempty words of lengths 1 through 7, applies the original branch_update to each current state with only the next selected projector, compares 6,558 one-step stock calls to exact rational states and verifies nonzero distinction at every prefix. The counters exclude the four initial history calls and the two erasure checks. No minimum distance lower bound is asserted.

Erasure is possible: a common selected ray normal (0,1,0), allowed by the covariant family, restricts the current plane to one dimension. Both normalized outputs become |e2><e2|, though their branch survival weights differ (16/25 versus 17/25). The audit executes both original calls. Conversely if no subsequent selected outcome is retained, the inherited qutrit average Phi(rho)=5rho/8+I/8 contracts the difference exactly by (5/8)^n after n averaged events, checked for 12 iterates. This is averaging over an event law, not physical elapsed time or inevitable decay on every actual branch.

## 4. Disposition

This is evidence of conditional predictive memory in the actual retained quantum state: same final support and even identical cumulative branch weight need not determine the next law. No separate chronological register, earlier-event label, clock or new controller is needed for the original state update. The complete quantum state does not reconverge; only the support and weight do. The model is one continuing mathematical carrier, not yet two native physical entities. The selected words, recurrence, covariant instrument framework and outcome identification remain supplied. No P1-to-quantum correspondence or distinct receiver ownership, operational access, actual onset or original fixed active/quiet pass is established.

Next: look for a genuinely inherited operation that uses this retained distinction on a justified relational subsystem or reference, without granting the needed outcome association. Keep conditional branch persistence distinct from ensemble decay, and require an authentic quiet control. Do not infer a physical mechanism merely from nonzero trace distance or purity difference.

## Reproduction

Run python audit.py (NumPy) beside original branch_order.py. Local executed audit Git blob ee34befd9b9d003aa2fa1611f6731accf8829ed2, exact stdout Git blob 3d36c54d80551f1446113de49126fc51beada1e4. Original source and audit readback match executed bytes. No new independent review or Gemini. Native bridge NOT_DERIVED.
