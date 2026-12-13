# Coherent first-loss memory: a binary record is not a binary closed realization

December 12, 2026 MST. Author-level exploratory continuation of PR346. Frozen scope 5ab2a3d1fdf3e29aa6aa81b027d988db278f1cff. Credits the prior first-failure CP obstruction and binary-tag benchmark, original PR225 Julia and defect dilation studies, and the pointer-custody audit 7664797757. Native bridge NOT_DERIVED. This is not a new physical law or certified stage.

## 1. Test the original Julia operation with one reused coherent flag

Use the original qutrit projectors P0,P1,P2 in predictive_consumer.py and active inclusion J: C^2 -> C^3 with columns e1,e2. Q_i=I-P_i. The exact primitive successful word is B=P0 P2 P1 J=J M, M=[[1/2,-1/3],[0,2/3]]. We start in the accepted active plane and supply that three-projector order. The earlier initial P0 projection is implicit; no claim on arbitrary coherent anchor-active inputs.

The original julia_recurrence.julia_unitary applied to a sharp projection P gives the exact mathematical unitary
 U_P = [[P,I-P],[I-P,-P]]
on two copies of the qutrit. Reuse the same two-dimensional sector flag, initialized in 0, through U_P0 U_P2 U_P1. No fresh flag or conditional stop between gates. This is a newly supplied composition of the original constructor, not an archived primitive feedback caller. The original result_packet invokes its Julia unitary twice for the closure contraction M, not this sequence.

A complement factor Q toggles the sector, so 0 identifies an even number of complement alternatives, not exclusively the all-survive path. With coherent alternatives this is an amplitude statement, not a claim that classical failure histories actually occurred. After final active compression, the sector-0 amplitude is
 J† P0 (P2 P1 + Q2 Q1) J = M + [[1/3,0],[1/3,0]].
The extra path is the first two complement alternatives followed by final P0. On input e1, the nominal success flag and output e2 have joint probability 1/9, whereas the exact original successful word gives zero for that output. Even inserting arbitrary diagonal phase gates on the flag between the primitive steps cannot cancel this population: both terms acquire independent phases of modulus one, and the original e1-to-e2 amplitude is zero. The result is exact for phase-only control and does not rule out arbitrary other gate synthesis or a new resource.

## 2. Final pointer read cannot restore the intended survivor in the unphased word

The two rectangular Kraus matrices of the exact reused-flag isometry, in the original basis and with no intermediate phase controls, are
 K0=[[-1,2],[5,-2],[2,4]]/6,
 K1=[[-1,-2],[1,-2],[-2,-2]]/6.
The target B=[[0,0],[3,-2],[0,4]]/6 is linearly independent of K0,K1. It remains independent after compressing their outputs to the active plane, where the target is M.

For any final positive effect E on the flag alone, and no subsequent carrier correction, every conditional carrier Kraus matrix belongs to span(K0,K1). Equivalently the conditional Choi support lies in the span of their vectorizations. A nonzero exact success map proportional to B(.)B† would have rank-one Choi support on vec(B), outside that span. Therefore **no final flag-only POVM can recover that original successful map** in the unphased reuse protocol, even with supplied final active compression. This is stronger than the particular computational-basis flag failure. It is not a theorem about arbitrary intermediate phase controls with arbitrary readouts, or arbitrary joint/receiver correction.

Exact orthogonal-residual squared norms of vec(B) relative to the span are 35/216 (full carrier), and 17/157 (active compression). On the normalized maximally entangled two-dimensional reference input, the projector onto the respective normalized residual has target weight 35/432 or 17/314, and actual conditional weight zero for every flag effect. These are lower bounds on absolute discrepancy in a subnormalized event probability, for the original unscaled target map, not on normalized conditional-state trace distance.

## 3. Separate the minimum physical realization from the accessible record

The PR346 original stopped first-failure channel F on the active input has Kraus matrices
 B, N1=Q1 J, N2=Q2 P1 J, N0=Q0 P2 P1 J.
These four matrices are exactly linearly independent. A pure Stinespring environment implementing the same complete unread carrier map must therefore have dimension at least four (the Choi rank); the original record_dilation.isometry_from_kraus stack of these four matrices attains the bound. The distinction may be read in two accessible classes, survival (one dimension) versus failure (three dimensions). No need to read the actual failure index for the old recovery task.

For comparison, the original predictive_consumer.qutrit_absorbing_channel_kraus restricted to active input has Choi rank three: one survivor and two independent rank-one anchor-loss rows. A pure dilation realizing that already-routed channel has minimum environment dimension three. This matches the rank-two defect and one survival class, but incorporates the absorbing completion by definition. A binary logical distinction does not mean a two-dimensional pure environment suffices for either full channel. These are minimum dimensions for preserving the indicated complete maps, not for all possible response-specific or open/mixed memory models.

## 4. A constructive equivalence, with its missing physical connection exposed

Let F_stack=[N1;N2;N0], stacked with the actual loss carrier directions. Completeness implies
 F_stack† F_stack = I-M†M = D_M².
Here D_M from the original Julia constructor is strictly positive. Hence C=F_stack D_M^{-1} is an isometry from the two-dimensional defect sector into the actual nine-dimensional loss-output space. Define the isometric embedding W=diag(J,C): C^2 plus C^2 -> C^3 plus C^9. The original stopped-map coherent writer V=[B;N1;N2;N0] then satisfies
 V=W [M;D_M].
The right side is the first input-sector column of the original closure Julia unitary followed by the embedding. This derives exact mathematical equivalence between the archive's compressed defect state and the primitive coherent first-loss output. No external failure label enters that identity. All loss amplitudes and relative coherence are preserved by the embedding, including on inputs entangled with an independent reference.

But W is a new mathematical identification, not an inherited physical operation found executing on the actual state. In particular W generally requires access to the joint failure and carrier space. A deterministic operation on the pointer alone cannot change the original carrier marginal; the measured partial-trace control confirms that. The original stopped writer, the stopped instrument, physical joint domain, order and realization are supplied. This is not a proof of a native first-failure record, intrinsic routing, absorbing recurrence, or next-event initiation.

## 5. Actual verification

Four original Git blobs verified before import:
- julia_recurrence.py 77aad0be9d03cfa8e6284a7ded3904852e60922d
- predictive_consumer.py 9ecbd92ccde7c8e60b245d5939551ed02e384ae0
- atomic_actualization.py 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c
- record_dilation.py 2b722dc944b0c36361265fcdc6e37bc2d841067b

Seed 346348. Actual execution: 12 simultaneous complex frames (including identity), 48 active matrix units, 96 random states, 96 pointer effects on reference-entangled fixtures, 12 reference controls, 768 phase choices including cancellation controls, 40 original Julia calls, one defect call, 24 stack calls, 1574 original apply_branch calls, 48 original absorbing-channel calls. Independent exact rational algebra verifies the relevant rank, residual and leakage identities. Numeric comparisons 4546: 2656 strict, maximum residual 3.875056699822808e-15; 1890 sharp-boundary comparisons, maximum residual 5.6741931248018275e-8. Original source remained unchanged.

Important numerical limitation and disclosed adjustment: the unchanged square-root routine at an exact singular projector evaluated in floating point may see tiny positive eigenvalues, resulting in O(sqrt(eps)) deviations. The first run failed a strict unitarity tolerance (1.5758490091918463e-10). Preserved initial script and failure note. Final audit explicitly classifies literal stock sharp Julia comparisons, including their unitarity/trace checks, at 2e-7 tolerance; analytical exact-block and all other checks remain at 1e-10. These are separate numerical tests, not a claim that the stock primitive square-root replay has 1e-15 accuracy. Exact rational results do not depend on the adjusted tolerance. All final declared assertions passed. No independent scientific review or CI.

[Executed archive](EXECUTED.tar.xz), 4588 bytes, Git blob 78f8d4cd4c52d193a5cf86fced17e6c39a2877bf, SHA256 9343d5a125b4ba5adeac818a40f71ba836cf3cc935bb679efd9c469b8df9f9f7. Contains audit.py, audit_initial.py, initial_failure.log, result.json and run.log. Exact audit Git blob 26eb8d7b9c6432905a49f4bcd1527f0b07dbed3d, SHA256 5ae4d66a9473e04e24fe4015a49821656fa1c674dccdd519bb9554e57351f053. Initial script Git blob 2b9f80dfde786f14a766b145432dad0373fc918f; failure note fc55491837d668b3b0e0733301d7179ca479a4b7. Actual result and log identical Git blob c7a50d95078f24b30d00dcc1e26db281f4ec90af, SHA256 efe52f486f8bfd08a907b8764b9154a85cae199a6a75da5e0761cdac5e2958c8. Extract beside the pinned originals and run OPENBLAS_NUM_THREADS=1 python audit.py. Numerical residuals may vary by library/platform.

## 6. Next distinguishing test

The original defect amplitude is a sufficient coherent representation of the full stopped primitive loss on the declared active domain, but a reused one-qubit Julia flag is not the requisite first-loss record. The missing assumption is not a classical label alone. It is a physical operation that retains or transports the loss subspace and makes the appropriate continuation available without destroying the survivor or reactivating the settled branch. Seek an existing occurrence-owned joint operation implementing the derived defect embedding or an equivalent delivery on the actual output, rather than introducing an independently prepared record, a new flag, a chosen routing map, or an external stopping rule. Exact prior finite-closed recurrence and CP postprocessing obstructions remain in force. No archive-wide absence theorem is asserted. Native bridge NOT_DERIVED. Gemini cap unchanged, no retry.
