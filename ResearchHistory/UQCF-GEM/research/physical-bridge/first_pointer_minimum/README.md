# First-occurrence pointer sufficiency and the minimum consequential record

**Status:** GPT-only original-source execution and conditional mathematical bounds. Native bridge NOT_DERIVED. No Gemini, new independent review, CI, physical experiment, or merge.

Continues [PR324](https://github.com/proteinfoldingengine/WetLabEngine/pull/324). Its exact orthogonal weak-event erasure shows that the full current state, cumulative amplitude and branch weight can fail to retain the actual first reference. The approved target is the smallest retained structure that can preserve the consequential relation, not an externally supplied full history.

## Original source and explicit adapter

At immutable archive ref 33710b92f7d89e6bdc73c31d49f0fe50c6010c38:
- [weak_ray.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/weak_ray.py), blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65.
- [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py), blob 2b722dc944b0c36361265fcdc6e37bc2d841067b.

Both complete originals were imported and executed after exact Git blob checks. Credit the existing Kraus-stacking isometry, pointer state, pointer projectors and pointer-probabilities reader. This audit composes those original functions through an explicitly supplied diagnostic adapter. The original archive does NOT already supply this caller or its physical realization.

Use a complete orthogonal rank-one ray family Q_i on C^d, fixed 0<eta<1, and the original weak-ray amplitude W_i=a Q_i+b(I-Q_i), a=sqrt(1+eta(d-1)), b=sqrt(1-eta). The finite diagnostic instrument K_i=W_i/sqrt(d) satisfies sum K_i†K_i=I. This equal-weight discrete orthogonal instrument is not the original continuous Haar instrument, although its selected normalized successors agree with those of the corresponding original weak rays.

Original isometry_from_kraus stacks K_i into V, with a d-dimensional pointer. Its Kraus span has dimension d for eta>0: W_i=b I+(a-b)Q_i are independent. The first selected branch is supplied as an actualization by projection onto the original record projector |i><i|. Thereafter the adapter applies only the selected K_j on the system factor; it does not append later pointers. The original pointer reader recovers i. This is a conditional one-record construction, not a derivation of the pointer subsystem, first outcome selection, or later system-only intervention.

## 1. Retain one event, not the entire history

The PR324 full orthogonal block gives a scalar cumulative amplitude independent of order. Append any final ray Q_j. The system's normalized output and total selected weight agree across every block permutation with the same j, yet the already-selected first pointer still records i. Thus a first-versus-final relational equality query i=j has a definite answer from the one retained pointer plus the final ray's known label. No stored intermediate sequence is used.

The audit tests every orthogonal permutation and every possible final ray, dimensions 2,3,4, four simultaneous frames (identity and three seeded complex unitary frames), eta=1/8,1/2,7/8, and two initial states per configuration. All 2,832 selected histories pass, including 768 first=last and 2,064 first!=last. All 2,832 independent fresh current-state controls agree on the system output, demonstrating that it alone cannot supply the first label. There are 36 isometry and 72 first-writer marginal checks, and 72 unresolved-pointer controls: without first-branch selection the pointer probabilities remain nontrivial, not a unique actual first record. The maximum numerical residual is 1.1592175244409842e-14.

Focused PR324 collision d=3, eta=1/2, I/3:
- 0120 and 1020 have the same system diag(2/3,1/6,1/6), the same finite selected word probability 1/162 (original continuous-density weight 1/2), and different first pointer labels 0 and 1.
- First-versus-last equality is true vs false.
- If the first label is available, the earlier PR324 Haar overlap-tail probabilities 14/27 vs 11/27 can be correctly associated to the two records. The adapter reads the label using the original pointer reader; it does not derive a physical cross-reference or change the unchanged system operation.

## 2. Exact relational identity versus predicting a later statistic

Consider a fixed record encoding of the first ray, produced BEFORE the final ray j is selected. The decoder receives j and the record, not the original history. It must work for all d possible final references. For the exact deterministic equality question (i=j), at least d classical record values are needed. Any collision i!=k in the encoding would require two opposite answers to j=i. The same holds for stochastic classical encoding with perfect answers, by disjoint supports. For a quantum record with exact deterministic equality effects E_j, Tr(E_j sigma_i)=delta_ij implies each sigma_i support lies in the one-eigenspace of E_i and all other supports in its kernel. These supports are mutually orthogonal. Thus Hilbert dimension at least d is required for this fixed encoding and family of exact queries. The original pointer attains the bound. For a single reference known at encoding, a binary exact record suffices; that is a different supplied-reference contract.

The audit enumerates every deterministic assignment of d first labels into d-1 possible classical values, for d=2..6, all rejected: 1+8+81+1024+15625=16,739 assignments. This finite enumeration corroborates the elementary pigeonhole proof, not a new physical law.

Now ask for only the probability of the earlier PR324 statistic t=Tr(Q_i Q_next)>1/d, under the **original Haar weak-ray next-outcome law** on the final state generated from I/d by Q_j. We do not require reading the exact first identity in one shot.

Write h=((d-1)/d)^(d-1). The final state is rho_j=(1-eta)I/d+eta Q_j, hence alpha_ij=Tr(Q_i rho_j)=(1-eta)/d+eta delta_ij. Under normalized complex Haar ray measure, t has density (d-1)(1-t)^(d-2) and the mean projector conditioned on t is t Q_i+(1-t)(I-Q_i)/(d-1). Multiplication by the original weak-ray effect density and integration above 1/d yields

    B_ij = h [1+eta(alpha_ij-1/d)]
         = h [1+eta^2(delta_ij-1/d)].

Thus B=(h-h eta^2/d)J+h eta^2 I, eigenvalues d h and h eta^2 (multiplicity d-1). It has rank d at nonzero strength, and its same/different tail gap is h eta^2. Any fixed classical probabilistic record with m possible values and a decoder receiving j has B=ED, rank at most m. Hence at least d classical values are required even for this exact probability family. This is not a bound for approximations, dynamically updated records, or a record receiving the later reference at encoding. All 36 exact rational rank checks passed.

For a quantum encoding of dimension r, the real space of Hermitian matrices has dimension r^2, so rank(B)<=r^2. For d=2,3,4 the lower bound r>=2 is attainable for this binary statistic. Use d unit Bloch vectors v_i forming a regular simplex in R^3, so v_i dot v_j=-1/(d-1) for i!=j. Encode sigma_i=(I+v_i dot sigma)/2. Set

    E_j = h I + h eta^2 (d-1)/d (v_j dot sigma).

Both effect eigenvalues lie in [0,1] for 0<eta<1 and d=2..4. Then Tr(E_j sigma_i)=B_ij exactly. The audit tested all 9 dimension/strength cases, effect positivity and every matrix entry. Distinct record states have squared overlap 0,1/4,1/3 at d=2,3,4 respectively. For d=3,4 these states are not orthogonal, so they reproduce the specified probabilities but cannot identify the event exactly. This is a **diagnostic proposed encoding and effect**, not a recovered original writer, native selector, or new implemented coupling.

One can extend this same simplex construction to the entire scalar overlap law with effect density

    (d-1)(1-t)^(d-2) [I+eta^2(dt-1)(v_j dot sigma)].

It integrates to I and is positive throughout exactly when eta^2(d-1)<=1. At eta=7/8 it fails positivity for d=3,4 near t=1; the binary-tail construction still succeeds. This is a limit of the stated full-law representation, not a general impossibility result for any quantum encoding. The tests use positivity of the bracket at selected t values alongside the analytic condition; no continuous sampling campaign is claimed.

## 3. Scientific disposition

A complete historical record is unnecessary for the stated continuation/query class. A d-valued selected first-outcome pointer suffices and is minimal for the exact first-versus-any-later-reference equality interface. A smaller quantum statistical record (one qubit) can reproduce the exact tested binary overlap probabilities for d=2..4, even where an exact classical record needs d values. This demonstrates a mathematically precise distinction between preservation of identity and preservation of operationally relevant statistics.

The initial frame, orthogonal ray family, writer capacity, first outcome selection, system-only subsequent branches, read basis and final-reference association remain supplied. The compressed qubit states and effects are not inherited implementation. No original continuing caller was found that produces this record from the actual source occurrence and couples it into a subsequent receiver's operation. We have not earned a separate physical receiver, derived the quantum/P1 correspondence, or passed the original fixed active/quiet controls. The positive result is conditional sufficiency and minimal capacity for a specified query, not native delivery or physical interaction.

**Next gate:** trace an original occurrence-owned object that writes or retains a reference before reconvergence and whose unchanged subsequent operation consumes that particular distinction. Test whether the operation needs exact identity or only the predictive statistic. Do not import the pointer, label association, compression encoder, or measurement as a new physical postulate.

## Reproduce

Run python audit.py with NumPy and the two unchanged original modules in this directory. Original source blobs, executed audit 580deb520d18ab56fcf536a829fb3f6bbf9a30b6, and full actual stdout result.json e4c966372aa1562a1b28abec26df06ecc8b03753 were verified by remote readback against local bytes. Native bridge NOT_DERIVED.
