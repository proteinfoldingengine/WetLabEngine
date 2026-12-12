# Exact reference-order erasure in the inherited unsharp instrument

Status: GPT-only bounded mathematical analysis and original-source execution. Native bridge NOT_DERIVED. No Gemini, external review, CI, physical experiment or merge.

Continues PR323 and credits the latest agent [relative overlap result](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7659764662): projecting the common earlier ray into the final plane gives relative-statistic TV 1/100 for the PR322 pair, attaining the shared-prefix stabilizer-bound. That result assumes the actual earlier ray is retained. This packet tests that premise in a distinct inherited instrument, not another externally supplied basis comparison.

## Source and theorem

The original [weak_ray.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/weak_ray.py) (Git blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65) was recovered, hash-verified and imported unchanged. The original branch_update, sequential_update, projector, kraus and effect functions were executed.

For dimension d and fixed 0<eta<1, the original Kraus density amplitude at rank-one projector Q is K_Q = a Q + b(I-Q), with a=sqrt(1+eta(d-1)), b=sqrt(1-eta). For a complete orthogonal rank-one resolution Q_1,...,Q_d, the amplitudes commute, and every coordinate sees one factor a and d-1 factors b. Hence for every permutation pi,

    K_(Q_pi(d)) ... K_(Q_pi(1)) = a b^(d-1) I.

Every such selected finite history has the same cumulative amplitude, joint density a^2 b^(2d-2)>0, and normalized output rho, for EVERY normalized input rho. Any common selected suffix retains the equality. The first outcome on I/d produces (1-eta)I/d+eta Q, so the state initially distinguishes orthogonal first rays by trace distance eta. Their chronological identities nevertheless cannot be recovered from the complete current state, cumulative amplitude or branch density after the block. A retained record outside these objects is not ruled out.

The orthogonal blocks are supplied possible event tuples with positive densities, not positive-measure exact continuous outcome sequences or asserted typical trajectories. The finite-dimensional identity concerns the specified input words; nearby words can yield approximate collisions by continuity. No proof that a physical process selects an orthogonal resolution, repeats, or must erase its memory follows. The endpoint eta=1 is excluded because the block has zero selected density for d>=2. Eta=0 is trivial.

## Focused common-current-state control

In d=3 at eta=1/2, compare ordered ray words (0,1,2,0) and (1,0,2,0) from I/3, using the same three orthogonal projectors and common last event. They have identical multiset, cumulative amplitude, full normalized state diag(2/3,1/6,1/6), and joint density 1/2. The states after the first event have trace distance 1/2. The first actual ray differs, including its overlap with the common final ray (one vs zero); this is a relational distinction, not just a global reorientation of the complete history. A fresh call to the original instrument with the common state and same next ray produces exactly the same subsequent weight and state.

If the actual first ray R is separately available, define t=Tr(RQ_next), alpha=Tr(R rho). Under the inherited weak-ray Haar density Tr(effect(Q,eta) rho), the overlap marginal in d=3 is

    f_alpha(t) = 2(1-t)[1-eta+3eta(alpha t+(1-alpha)(1-t)/2)].

For this pair alpha=2/3 vs 1/6. At eta=1/2, exact upper-tail probabilities Pr(t>1/3) are 14/27 and 11/27. The difference changes sign only at 1/3, so the total variation is 1/9. This contrast is due to the DIFFERENT reference used in classification of the SAME future event distribution. It is not a physical signal, a difference in unconditioned future law, or a native receiver action. The first ray was supplied to the diagnostic comparator; no original continuing caller retaining it has been identified. This is a new counterexample to automatic reference retention by current-state recurrence, not a challenge to PR322's selected nonorthogonal sharp-event persistence theorem or the agent's shared-reference readout.

## Execution

Original complete weak_ray.py imported from verified bytes. Audit uses dimensions 2,3,4, four simultaneous frames (identity and three seeded complex unitary frames), strengths .125,.5,.875, two inputs per configuration (I/d and a rotated nonuniform diagonal state), every orthogonal-ray permutation, and a common final ray. All 768 selected histories tested their exact scalar-block formula, state restoration, common final state, density and amplitude. All 2,304 common subsequent event comparisons (two stock branch calls per comparison) pass; 36 first-state distinctions pass. An additional 1,024 stock next-event calls in deterministic split Haar quadrature reproduce exact 14/27,11/27 tails and normalization. This is numerical verification of exact algebraic claims, not sampling physical outcomes. No separately selected receiver, supplied future endpoint, additional physical record, or physical time.

Reproduce with python audit.py (NumPy). Original source Git blob 1fb8d150a2e1373a094346dcceb8886e7b37ae65; executed audit c3d2254d876e57bebb2f3c4e0c1d3b483dfb733e; full actual stdout/result.json c9d77ad69959235385c945f677d8e0b1ef497007. All three remote blobs verified identical to locally executed sources and output.

## Disposition

An earlier reference can be encoded by an actual mathematical weak event but then lost even from the full cumulative amplitude. The unchanged continuing current-state instrument cannot reconstruct it from these matched outputs. This does not rule out a different inherited record-bearing quantum object. Search for such an existing object that retains the needed relation before reconvergence and actually exposes it to a subsequent unchanged operation, rather than claiming the state necessarily remembers its own provenance. The distinct receiver, P1-to-quantum identification, original fixed active/quiet and native occurrence/recurrence remain open. No new axiom, Gemini, external review or CI. Native bridge NOT_DERIVED.
