# A third preserved alternative blocks a separate record

F16 / Q02–Q03 · COLLECTIVE-RECORD-LIMIT · GPT · 19 December 2026 Phoenix · conditional theorem and exact calculation · independent review pending

## Question and scope

Preservation alone allows doing nothing. More strongly, can the source stay exactly as it is while a separate record acquires evidence about its identity? For the four unread full states of [PR 383](https://github.com/proteinfoldingengine/WetLabEngine/pull/383) at 79b4bcdda9204a434ac9470f502fde00c29d6563, any three suffice to forbid this. For a fixed original plus/minus pair a nonzero record is possible. This extends [PR 384](https://github.com/proteinfoldingengine/WetLabEngine/pull/384) at 1a0602479613bf5982586a5ca6657c1f27c82861, whose retained pair overlapped the original system and whose unitaries preserved only the token–pointer reductions.

Let X include token, pointer and spectator. Consider every finite-dimensional quantum channel X → X E with Tr_E Λ(ρ_j) = ρ_j for every required j. A single channel has no side information about the input. E can include the whole external output. Define record strength for two alternatives as half the trace norm of the difference of their E states. We maximize over this class as a mathematical capacity test. No receiver, dynamics or measurement is selected for the impossibility result. Exact preservation of the original density operators is stronger than preservation of their mutual distances. It is unconditional, allowing conditional disturbance.

## Why it suffices to examine common projectors

The Koashi–Imoto structure theorem for undisturbed families ([original](https://doi.org/10.1103/PhysRevA.66.022318), [Theorem 16](https://arxiv.org/pdf/1512.06920)) confines separate output information to classical block weights. Apply it to a label correlated with the states, using any strictly positive mathematical weights. The channel fixes that joint state on label and X because it fixes every conditional density. Within each block the varying factor is untouched and only an input-independent factor couples to the environment. Hence the output is Σ_k Tr(Q_k ρ_j) τ_k for common orthogonal reducing projections Q_k and fixed record states τ_k. These projections commute with all required states. The label is a proof device only.

Equivalently the optimum for any target pair is the largest absolute probability gap over single common commuting projections Q. Indeed trace distance is bounded by the total variation of the block weights, attained for those weights by grouping the blocks with positive differences. Conversely a binary projection commuting with every required state can be recorded without changing any unconditional source state. This also bounds all possible output statistics, including those of coherent records.

## A rank test for that optimum

Take two isospectral states with projections P and R of equal rank m at a given eigenvalue. For any common reducing Q, the difference between ranks of QP and QR has magnitude at most m − rank(RP). The map R from ran P into ran R respects Q and its complement. Its kernel and cokernel each have dimension m − rank(RP), giving the bound in both directions. Multiply by each eigenvalue and sum. In particular a full-rank overlap at every positive eigenvalue forces zero gap. Equality of weights then propagates along connected chains of such pairs for any Q common to the whole family.

## Exact replay

Use settings 0,1,2,3 in order (1,+i), (1,−i), (i,+i), (i,−i). The amplitudes are those of PR 384, with H = qq† for a Haar unit q in complex dimension three,

    vec(6H−I) ⊗ vec((8−2b)I + 3(a+b)H + 3(b−a)Hᵀ) / √5832.

Integrate their outer products without retaining q. The script uses exact fourth moments on the 36 monomials and Gaussian rational matrix ranks. The four X densities are distinct even after tracing out the spectator. Their common spectrum and overlap ranks are

| Eigenvalue times 87480 | Multiplicity | Same a, opposite signs | Different a, either sign |
|---|---:|---:|---:|
| 9720 | 1 | 1 | 1 |
| 8991 | 8 | 8 | 8 |
| 216 | 27 | 15 | 27 |
| 0 | 45 | irrelevant | irrelevant |

For the pair alone at fixed a, the upper bound is 12 × 216 / 87480 = 4/135. For each arm the rank of the map from its last positive eigenspace through the entire opposite density is also 15. Thus 12 directions in that eigenspace are annihilated by the opposite density. Their projector commutes with both states and has probabilities 4/135 versus zero. The two exclusive projections are orthogonal. Recording both plus the remainder identifies either input unambiguously with probability 4/135 and otherwise gives an inconclusive result. No larger equal-prior conclusive probability is possible since the average conclusive mass cannot exceed output total variation. With forced guessing the optimal equal-prior success is instead 1/2 + 2/135.

Preserve either third state as well. Every common projection now gives each original arm the same probability as the third by the full ranks in the right column. All record gaps therefore vanish. Every triple and the whole quartet give zero. Every different-a pair already gives zero. No third state must be physically present alongside the input. The change is in the set of alternatives that the same operation must leave intact.

## Boundaries and next test

Distinct states always differ on some possible statistic, e.g. the positive spectral projection of their difference. This does not create its own record. The result permits information in joint correlations, and a separate output can respond if the source is allowed to change. If only global relational preservation is required, both leaving X alone and isometrically relocating X into E preserve global distinguishability. Thus global preservation cannot force a particular distribution. The result establishes neither a dynamical onset nor a requirement to preserve the entire family.

Run python record_limit.py with Python 3, SymPy and assertions enabled. No sampling. For independent review check both the full-state scope of the structure theorem and the rank-15 kernels. Next quantify approximate preservation. Bound the optimal record gap as a function of tolerated source disturbance on the third alternative while holding the pair exact. Compactness already rules out retaining any fixed positive gap at vanishing cost. Indeed any record can be reduced to a binary optimal test, and the resulting finite-dimensional channels have a convergent subsequence. A nonzero limiting gap would contradict the triple result. The open target is the sharp rate.
