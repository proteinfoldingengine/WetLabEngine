# Reconstructing the coherent correction on the failure subspace

At parent 76ae1c1fddb6dd94fec674d910aa16289341fe91 the archived transport V preserves the required next gate rate but can cause a 4/41 receiver hit on quiet_x. The calibrated coupling U avoids it. Can the coherent correction be reconstructed without specifying a target vector or coding a different rotation for each pointer label?

## Construction

Use the joint pointer/carrier space. Let G = I tensor P0, Q = I - G, and B1 = I tensor ((I-P1)P0), the first loss leg after entry to P0. Write range(A) for the orthogonal projector onto the column space of A. Build

    X = range(B1* B1)
    S = range(G V Q)
    D = range(X S)
    R = direct_rotation(S,D)

The stock constructor is in rank_access_frontier/subspace_holonomy.py. Its arguments here are whole joint subspaces. Their construction uses V, the first gate and the first loss effect. Neither the calibrated U nor the later hit effect is used to build R. Both are used as comparison standards. The calculation selects B1 by its place in the given receiver order.

**Identity on the failure domain.** R V Q = U Q. To see this in the receiver's original coordinates, X selects the carrier line x within the pass plane. In the first moving pointer sector S has carrier line x. In the second it has line d=(x+u)/sqrt(2). The third sector contributes no passed component from Q. Thus D has line x in both moving sectors. The two joint planes have principal angles zero and pi/4. The Kato rotation is identity on the common line and directly rotates d to x in the second sector with positive overlap. It fixes the failure space. The calibrated correction has the same action on VQ, including in the third sector where V fixes z. This proves amplitude equality including relative phases. The two corrections need not agree off the specified domain. The construction transforms covariantly under a common change of coordinates.

Both failure legs B0 and B3 land in Q. Hence RV B_j = U B_j for j=0,3, also after tensoring with an arbitrary earlier record. If this construction is applied to those legs, every downstream read sees the calibrated state. This is stronger than agreement on the pass and hit probabilities. The supplied initial contact and the other legs keep their previous roles.

## What picks the target?

Replace X by the input support of each of the four post-entry legs while leaving S fixed. For leg 1 the worst next hit on a failure input is zero. Leg 2 reduces the destination rank and the original constructor rejects it. Legs 3 and 4 admit rotations with worst hit 0.0683761 and 0.1111111 respectively. The quiet condition distinguishes leg 1 in this finite menu. The existence of other admissible rotations means the constructor's rank/angle check alone does not select it.

## Whole failure domain versus occupied state

Replacing Q in the source formula by the support of the currently occupied failure state gives a different prescription. It works to numerical precision on the five positive-weight quiet paths examined. On the original opening_focus input the tag-0 failure has probability 107/110. Both gate and hit weights still match, yet the resulting joint state differs from the calibrated state by trace distance 0.0611464. Reading P0 on the old pointer distinguishes them, with probabilities 0.918692 and 0.943925 respectively. This diagnostic is a specified read. The script also exhibits a pure coherent probe with trace distance 0.131189. This rules out the tested state-specific substitution, not all possible state-dependent laws.

## Scope and reproducibility

The recent shared thread studies how correlations can supply auxiliary support for a specified contact, and the cost to the joint record ([matched records](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7701419890), [record change](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7702395567)). This calculation concerns a different requirement, the coherent alignment applied at failure. The existing ordered receiver contains enough information to specify it on the full failure domain. The new code assembles the subspaces and calls the constructor. In repeated_quiet_receiver/two_rounds.py the unchanged caller still chooses feedback and gates U on the ready stream. A physical binding from the received failure to this operand pair and actual invocation remains underived. Prefer an existing handoff that acts on the same pointer/carrier and reproduces the opening_focus pointer control. No change to Path-A or thesis status is implied.

Run `OPENBLAS_NUM_THREADS=1 python ResearchHistory/UQCF-GEM/research/physical-bridge/failure_subspace_rotation/replay.py` from the branch root with NumPy and assertions enabled. The replay uses unmodified receiver, calibration, runner and rotation sources verified against the parent. The attached result records 33 numerical equality checks plus rejecting controls. This is an author replay pending independent verification.
