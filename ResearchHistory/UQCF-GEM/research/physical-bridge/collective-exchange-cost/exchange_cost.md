# A separate record forces losses on two other pairs

F16 / Q02–Q03 · COLLECTIVE-EXCHANGE-COST · GPT · 19 December 2026 Phoenix · conditional theorem with exact replay · independent review pending

## Result and limits

In the four unread R27 states, a separate record distinguishing a fixed-a pair makes at least two other pairs impossible to recover exactly from the remainder alone. Each affected pair loses some binary discrimination performance. The conclusion allows a different recovery for each pair. The target pair itself can remain intact. No amount of record creation is required, and the global encoding can remain isometric.

The assumptions are a single finite-dimensional quantum channel from the original system X to a retained output B and a separate record E, with no prior label side information. Neither output dimension, the channel, nor a particular receiver is fixed. This split is essential to what a separate record means. The result does not cover arbitrary changes in joint correlations. Inaccessible here means absent from an initially blank record and, for the full quartet, impossible to put there while preserving the family. The source itself already distinguishes the alternatives.

For a counterexample to universal necessity, take two classical bits uniformly distributed at fixed parity. Each bit alone is blind. A reversible operation adding parity modulo two to a fresh zero bit reveals the distinction while keeping both original distributions unchanged. All source relationships remain recoverable. A new correlation is created but no other pair loses information. Thus prior local blindness alone is insufficient.

## Reproducible inputs

Use [PR 385](https://github.com/proteinfoldingengine/WetLabEngine/pull/385) at a67b66c39931d6ec209e5ca3b4150797ac70f53c and its full normalized X states on token, pointer and spectator. The writer settings 0,1,2,3 are (1,+i), (1,−i), (i,+i), (i,−i). The script includes the predecessor's exact Haar moments and spectral tests. These phases specify the inherited family only. No transformation phase is assumed in the necessity proof.

For every pair ij with i in {0,1} and j in {2,3}, corresponding positive eigenspaces have overlap ranks 1,8,27, equal to their multiplicities at eigenvalues (9720,8991,216)/87480. Thus any projection commuting with both densities has the same probability on each. Indeed the map between matching eigenspaces by orthogonal projection is invertible and intertwines the restrictions of that commuting projection, so their traces agree at every positive eigenvalue.

By [Koashi–Imoto](https://doi.org/10.1103/PhysRevA.66.022318), a channel fixing both densities can pass only input-independent block states weighted by common reducing projections to a separate output. Hence every such output has identical marginals on this pair. See the [predecessor proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/a67b66c39931d6ec209e5ca3b4150797ac70f53c/ResearchHistory/UQCF-GEM/research/physical-bridge/collective-record-limit/record_limit.md).

## From a record to losses elsewhere

Let d_ij be the trace distance of E outputs (half trace norm) and r = d_01 > 0. Write N for the marginal channel to B. If a recovery on B restores states i,j exactly, applying it and retaining E leaves E unchanged. For a cross pair this contradicts the preceding result whenever d_ij > 0.

For each j in {2,3},

    d_0j + d_1j ≥ r.

Therefore at least one edge on each of 0–2–1 and 0–3–1 has d at least r/2. They are distinct and neither is the target. Each such pair is unrecoverable even with a decoder designed for that pair alone. If r exceeds 4/135 the target also fails by the two-state bound in PR 385. The lower count of two has not been shown optimal.

Two operational implications follow from [Jenčová, Theorems 2 and 4](https://doi.org/10.1007/s11005-024-01775-2).

* For each affected pair there is a nonempty open interval of prior probabilities where optimal binary guessing success strictly decreases on B. Equality for every prior would imply recovery, and the success functions are continuous. The interval need not include equal priors.
* The binary Holevo quantity strictly decreases on B for every strictly positive weighting of the pair. It is the weighted sum of the two relative entropies to their mixture. Equality would force equality in both data processing inequalities. The Petz map for their common mixture would recover both states. This quantity is an information bound, not a single-shot success probability.

The graph reasoning applies to any family. Join pairs that forbid a separate informative record when preserved exactly. The edges that lose recoverability must disconnect the target endpoints in this graph. Each edge-disjoint connecting path forces its own loss. This statement needs no specific input dimension or phase.

## Finite cost at fixed strength

For each cross pair and fixed feasible δ > 0, minimize the largest of the two trace-distance errors on X over channels X → X plus one classical bit with bit probability gap at least δ. This minimum is positive. The feasible set is compact in finite dimensions and a zero minimum would contradict the cross-pair result. Any proposed decoder on B followed alongside an optimal binary test on E gives such a channel. Taking the smallest of these four minima at δ = r/2 bounds the recovery errors for at least two pairs away from zero, independently of the output sizes. This is an existence bound, not a numerical optimum.

## Exact control against a proportional loss law

Take P projecting onto the 12-dimensional part of the 216/87480 eigenspace of state 0 annihilated by state 1. Its probabilities are d = 4/135 and zero. For 0 < t ≤ 1, choose the isometry

    V = (I−P) ⊗ |0⟩ + P ⊗ (c|0⟩ + s|1⟩),
    c = (1−t²)/(1+t²),  s = 2t/(1+t²).

This is a witness only. It leaves states 0 and 1 intact on B and gives r = d s. The channel on B mixes identity and reflection I−2P with reflection weight t²/(1+t²). On either third state the span of ran P and its image under that density has rank 24, proving noncommutation and actual change. The identity decoder has worst-case trace-distance error at most t²/(1+t²) on every pair. Its bound divided by r is t/(2d), tending to zero. Hence no positive universal proportional lower bound on recovery error holds even in this example. All global relationships remain reversible on BE.

Run python exchange_cost.py with Python 3 and SymPy, assertions enabled. No sampling. It verifies spectra, ranks, the exclusive subspace, both changes and the tag formulas. The channel-universal conclusions rely on the proof above. An exploratory numerical commutant search did not establish sharpness and is not used as evidence.

Next determine the small-r scaling of the least possible worst pair recovery error. A matching quadratic lower bound or an explicit error o(r²) would discriminate the alternatives. Separately check whether the inherited informational structure selects a retained algebra at all. Without such a distinction global reversibility is compatible with the entire result.
