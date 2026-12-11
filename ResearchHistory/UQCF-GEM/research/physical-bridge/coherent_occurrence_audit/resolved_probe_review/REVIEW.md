# Same-model independent review of PR281

Reviewer task: `/root/proof_review`. This is an independent derivation and local replay by another agent of the same model lineage. It is **not** Gemini acceptance, GitHub CI, or a new native producer result. No external files or comments were mutated by this reviewer.

## Verdict

The mathematical support obstruction and sharp factor-one-half error bound are correct under the published contract: the first probe operation is the original coordinate-plane instrument in the same fixed frame, its first outcome is resolved, and later operations have only the remaining probe, the classical outcome, and independent ancillas. The documentation requires two factual corrections and one scope clarification.

The published `check.py` at commit `84d4eb73183643d7b075a536ab55d75b18ea78dc` was fetched and executed unchanged. It printed `PASS 124 exact assertions; 9 first-branch inequalities; equality witness in each surviving plane`.

## Independent derivation

Every later terminal side outcome has effect A = sum_i K_i* B_i K_i, with 0 <= B_i <= I. If both wrong program probabilities vanish, positivity puts the support of A on the unique reciprocal ray s_j. Each positive summand has support contained in A, but K_i* B_i K_i is contained in coordinate plane i. The reciprocal ray has nonzero coordinate i for every i. Therefore every summand vanishes. This argument also covers arbitrary adaptive downstream instruments and independent ancillary states because their entire conditional terminal branch is represented by an effect B_i on the surviving input probe.

The published branchwise inequality N_ij - T_ij/2 >= 0 is correct. The i=j surviving-plane gap has eigenvalues 0,1/4; i!=j has eigenvalues 0,5/8. Summing traces against positive B_i gives wrong-program probability sum >= true-program probability/2. The equal-prior posterior bound of 2/3 follows when the side outcome has nonzero probability.

The factor is attainable at the specified true probability 1/2, not only as an infinitesimal ratio. In each branch choose B_i to be 5/9 times the rank-one projector onto the surviving-plane gap kernel. The unscaled true probability is 1/2 + 1/5 + 1/5 = 9/10, so scaling gives 1/2. Both wrong probabilities are then 1/8. B_i and I-B_i are positive, yielding a valid one-side-plus-fallback process. `independent_review_check.py` verifies this exactly for each selected label. The three separate saturation witnesses must not be silently combined as simultaneous outcomes of one common instrument.

The number 1/4 is the sum of two conditional false-positive probabilities. With equal preparation priors it corresponds to unconditional false mass 1/12; unconditional true mass is 1/6. Calling it a 25% unconditional error rate would be incorrect.

## Required correction 1: tetrahedral source was located

`quantum_audit/source/history_algebra.py` has Git blob hash `44dfe458bfb620ca219c2351f4d4c5fc1d133613`, matching the pinned original source. Its `tetrahedral_projectors()` has normals (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1). Thus its entries j+1 are P_j = I - |s_j><s_j|/3. The README's statement that the tetrahedral normal source was not independently located should be removed and explicitly corrected.

The inherited tetrahedral instrument uses the rank-two effects (3/8)P_j. The proposed side effect is E_j = (3/4)(I-P_j), so citing the same normal ray does not make the proposed three-outcome POVM or its invocation inherited.

There is an additional exact conditional source identity: the original `atomic_actualization.minimal_face_path(P_j, 1/2)` returns a second Kraus J with J*J = (3/4)(I-P_j) = |s_j><s_j|/4. I replayed the unchanged constructor and tetrahedral source, checking their Git blob hashes first; maximum numerical error was 2.220446049250313e-16 across all three labels. The atomic source hash is `3861dcad6b21d5f29a2888603fa94bb32e6d3c2c`.

This identifies an inherited parameterized constructor for one side effect before resolving the coordinate instrument. It does not derive P_j selection, the strength 1/2, physical probe access, a joint instrument containing both desired side effects, or invocation and adoption by the carrier. No new physical connection is established.

## Required correction 2: fixed probabilities are not uniform

The full PR280 continuation at `442ef75c5ce452446b774496e96ccb9598c7b0fe` has probabilities (2/3,1/6,1/6) on the accepted family. They are independent of the input in that family but are not uniformly distributed. Replace the sentence with: "On the declared accepted family, the complete continuation has the constant outcome probabilities (2/3,1/6,1/6); this does not establish a state-dependent initiation rate."

The abstract individual probe program probabilities are different: the corresponding selected side effect has probability 1/2 on r_j and zero on the other two. Do not extrapolate the accepted-family constant distribution to arbitrary probe inputs.

## Scope clarification

The theorem rejects one first-resolved realization of the dual-ray selective side effects. It does not establish that every possible native producer or every possible implementation of the full coarse map must preserve a quantum record until this same point. Suggested wording: "For this proposed dual-ray route, the first resolved coordinate instrument must be avoided or an additional accessible resource must supply the lost selective distinguishability. Other production architectures remain outside this theorem."

Likewise, "lost reference" should be read as the lost ability to unambiguously select these particular program rays under the declared information restrictions. It is not a theorem that all historical information disappears.

Pre-rotations, extra correlated copies, coherent recombination of first outcomes, and joint access to the retained original pointer remain outside the bound. The accepted occurrence itself is not being re-derived.

## Artifacts and primary sources

- `published_check.py`: unchanged fetched published verification script.
- `published_README.md`: unchanged fetched original report for review comparison.
- `independent_review_check.py`: exact intended-strength saturation and original conditional-constructor identity replay.
- `independent_review_result.json`: execution result.

Pinned source links:

- https://github.com/proteinfoldingengine/WetLabEngine/blob/84d4eb73183643d7b075a536ab55d75b18ea78dc/ResearchHistory/UQCF-GEM/research/physical-bridge/native_probe_producer_boundary/README.md
- https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/history_algebra.py
- https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/atomic_actualization.py
- https://github.com/proteinfoldingengine/WetLabEngine/blob/442ef75c5ce452446b774496e96ccb9598c7b0fe/ResearchHistory/UQCF-GEM/research/physical-bridge/minimal_full_joint_consumer/README.md

Native binding remains **NOT_DERIVED**.
