# Can an idle/active record account for the inherited coupling?

Use the fixed two-system calibrated mixer U and its original repeat caller. The earlier loss-pointer tags select different carrier unitaries. There are two distinct proposed records: which pointer tag selects the operation, and whether the joint vector lies in the eigenspace where this implementation of U fixes amplitudes pointwise.

## The pointer label

Every pointer-sector projector commutes with U and each receiver Kraus leg. The Kraus product of any supplied finite receiver history is therefore block diagonal in the pointer. Recording the label once and discarding that record leaves all later resolved-history probabilities unchanged under this repeat. It can still destroy coherence visible to other instruments. Each of the three carrier blocks has a one-dimensional eigenvalue-one space and two complementary dimensions. Thus no pointer label by itself identifies a block on which U is identity for all carriers.

## The fixed space

Fix the actual matrix phase convention of U and write F for the projector onto ker(U−I), A=I−F. Then U=F+UA coherently and UF=F. This is pointwise amplitude equality relative to the other sectors. An eigenvector with a different eigenphase also has unchanged isolated density matrix. This test is for the stated definition of inactivity.

If a new environment stores orthogonal flags for F and A, the reduced pair is dephased between them. In the original quiet_x preparation after round one, the next designated K2 first hit has probability zero for the original repeat and 0.114171881070 for this flagged repeat. The pointer-only dephasing leaves it zero. Fixed-sector weight is 0.432251821559, and survival mass is one. The tagged state was inserted once immediately before the next contact. The unmodified rounds function supplied every subsequent call. On all four reached preparations the tests compare the complete next four first-hit probabilities. If the two environmental flag vectors have real overlap h, the output after ignoring the flag is the convex combination h times the original plus (1−h) times the sharply flagged output. The quiet_x false hit for this recording model is therefore (1−h) times 0.114171881070. Imaginary overlaps are outside this interpolation.

## Why an exact flag costs something

More generally, suppose an instrument summed over its flags must reproduce the same unitary channel on every joint input. The Choi matrix of the sum is rank one. Positivity puts the Choi matrix of every flag operation on that same line. Each flag operation is consequently a constant multiple of the unitary channel and its probability is independent of input. This argument assumes full channel equality. The pointer-label control above is compatible with equality of the narrower family of receiver probabilities. No part of the calculation rules out an alternative dynamics that initiates a coupling or makes no separate readable record of activation.

Run `OPENBLAS_NUM_THREADS=1 python check.py` here with the sibling directories at this commit. The maximum residual and per-input probabilities are in result.json. This is an author replay pending independent review.
