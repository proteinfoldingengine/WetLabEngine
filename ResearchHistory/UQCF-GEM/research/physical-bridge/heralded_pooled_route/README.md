# Exact routing after pooling, conditional on success

Follow-up to the [resolved single-miss report](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7710486459). Keep the second opening boundary's old-pointer sector z, discard both the class and the fine record, and permit a single success/failure instrument on the carrier. Conditional on success, require z to become v=(z−x)/sqrt(2), tag 1's y=(z+x)/sqrt(2) to remain y, and every carrier ray in P0=span(x,u) to remain itself on tag 4. The first two rays occur in the earlier audit. The last condition explicitly protects the whole rank-two range of the original tag-4 operator. Optimizing only for the one realized mixed tag-4 input is a different problem. This is a resolved-branch specification; pooled weights will be biased by heralding.

## Sharp one-sector bound

Every success Kraus operator F must map z to a multiple of v and y to a multiple of y. Preservation of every pure ray in P0 forces F on P0 to be a scalar times the identity: apply linearity to x, u and their sum. These conclusions hold separately for every Kraus operator because a sum of positive output matrices has rank one only if all nonzero terms share its range. From sqrt(2)y=z+x, comparing the z and x components then gives F=bT, with

    T = |z−x><z| + 2P0.

Thus even with many success outcomes the success map is rho -> w T rho T*, for w=sum |b|². The eigenvalues of T*T are 3−sqrt(5), 4, 3+sqrt(5), so w ≤ 1/(3+sqrt(5)). Equality is attained by the normalized filter and the complementary failure operator sqrt(I−w T*T). All three success probabilities increase with w. The simultaneous maxima are 2w on ready z, w on tag 1 and 4w on tag 4. This filter routes without identifying which leg occurred. Conditioning the pooled process on success changes the relative class weights; the original deterministic process has not been recovered.

## What can the stock operations supply?

Each original resolved stopped leg has rank at most two. Any product on this qutrit containing one such leg is singular, even if interspersed with qutrit unitaries. Pooling those paths as classical alternatives cannot implement the successful filter, since each nonzero success Kraus operator must be proportional to the full-rank T. Coherently recombining paths or adding accessible quantum memory changes the interface.

The pinned nonsharp weak-ray formula does permit an algebraic factorization. In the right singular basis of T, enhance each of the two larger singular directions relative to the smallest by its singular-value ratio. The required eta values are 0.5854101966 and 0.6611739947. Their projectors are orthogonal, so the two positive factors commute. One polar unitary after them and an overall normalization yield the exact bounded filter. Putting that polar unitary first changes the matrix. One weak ray bracketed by unitaries cannot do this because a qutrit weak ray has two equal singular values. The weak-ray branches in the source are densities for a continuous instrument. This factorization supplies neither the selected rays nor a positive rate for observing an exact ray pair under Haar sampling. The quoted optimal probabilities describe the explicitly normalized binary filter.

## Extending to coherent old pointers

If the same flag-free success operation on old pointer and carrier must work for every old-pointer state (including superpositions) in all three classes, **no nonzero success map** meets that stronger specification. For each success Kraus operator, linearity forces scalars a,b,c on the ready subspace (action aU), tag-1 subspace (bI) and full tag-4 subspace (cI), respectively. Apply the relation sqrt(2)y=z+x with any pointer psi. Project the output onto the z carrier line. This yields a <z|U|z> psi=b psi for all psi. The operator <z|U|z> on the pointer has diagonal squared magnitudes 1/2, 1/3, and 1, hence is not scalar. This forces a=b=0, then c=0. Those input subspaces span the system. Restricting the pointer sector is therefore an essential resource for the positive result; the universal result does not assert impossibility on every smaller reached ensemble.

## Source and interpretation

The unchanged repeated_quiet_receiver/two_rounds.py still pools tags 1 and 4 and applies U to ready on the next scheduled iteration. The replay imports its original coupling, projection legs and weak-ray code. No input was experimentally collected and the trace contains no native launch of the success instrument. The parsimony trade is testable: removing a class report can be paid for by restricted input support, heralding and branch-dependent success rates. An inherited interaction that owns the contact and its ordering remains the open target. Run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/heralded_pooled_route/check.py` from this branch. Independent review pending.
