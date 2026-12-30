# Exact rational certificates for a heralded receiver gap

**F16/Q02-R28-HERALDED-RATIONAL-CERTIFICATE · conditional finite-QM and finite-count result.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/f302333a61488bd8b04f76882581f6dc75fac159/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/heralded_rational_certificate/SCOPE.md). Extends [§4.36.8 proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/0bcb585ec10e2beacb61ce51f661f293a0771268/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/heralded_joint_counts/README.md) and [independent review 8066107816](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8066107816). Supply the same common instrument, four preparations 0,1,+,− in a real qubit plane, source and meter sign readouts, attempted totals, and fixed independent multinomial trial rows at one setting. The construction can preserve the complete flagged output as an isometry. The laboratory occurrence, readout assignment and action of an instrument are supplied premises of this model.

## Replace logarithmic tolerance with a rational likelihood comparison

Let n_ik be recorded counts of observed grouped category k in preparation i, n_i the row total, N their sum, and T the product of row multinomial type counts. Define L(E)=product p_ik(E) raised to n_ik over cells of positive count. The §4.36.8 confidence condition at rational error alpha is precisely L(E)≥L_min, where L_min=(alpha/T) times the product of (n_ik/n_i) raised to n_ik. This is an exact rational threshold. For zero model probability in a positive-count cell, the likelihood is zero. Unrecorded categories do not get independent counts. The model probabilities are affine effects, grouped once per trial.

For an arbitrary positive rational reference q_ik on every positive-count cell, let L(q)=product q_ik raised to n_ik. It is permitted to choose q after seeing counts for the deterministic bound; this does not change the region or its coverage. Weighted AM–GM with weights n_ik/N gives the linear majorant

    L(E) <= L(q) W(E)^N,   W(E) = sum_(i,k) (n_ik/N) p_ik(E)/q_ik.

This remains valid whether or not q is a feasible physical model. Equality occurs when all p_ik/q_ik in the positive-count cells coincide.

## A certificate for a continuum of center values

For a proposed conditional distance cap d and an interval of centers [a,b] contained in [0,1], let s_i be basis success and t_i positive-meter-and-success mass. For a compatible receiver with center z in [a,b] and gap at most d, both normalized meter probabilities lie in its width-d interval. They satisfy the relaxed linear inequalities t_i−(a−d/2)s_i≥0 and (b+d/2)s_i−t_i≥0. Use these two inequalities for each of the two basis rows. These are necessary interval conditions; they need not imply there is a common center of that width.

Write W(E) as sum Tr(A_j E_j) and the four linear rows as g_k(E)=sum Tr(G_kj E_j)≥0. All matrices are real symmetric qubit matrices. An explicit rational certificate consists of multipliers lambda_k≥0 and a symmetric matrix H satisfying

    H − A_j − sum_k lambda_k G_kj is PSD for every effect j, and Tr(H) <= u,

where u≥0 is rational. For PSD E_j with sum I, this gives W(E)+sum lambda_k g_k(E)≤Tr(H) and hence W(E)≤u. In dimension two, exact checks are nonnegative diagonal entries and determinant. If L(q)u^N < L_min, this excludes the cap for the entire center interval; strict comparison matters. A finite list of intervals can cover [0,1], with possibly different q and witnesses for each interval. Coverage and all witnesses are checked rationally. The certificate establishes sufficient exclusion, not a promise that every excluded cap comes with short rational witnesses or will be found by a particular solver. If no interval-cover proof verifies, the exclusion is not established by this method. Separately require a nonempty confidence region and basis success positive throughout it before stating a normalized receiver bound. Region infeasibility means conflict with the fitted model, not a receiver result.

A minimal dual check in the replay uses objective t0, center interval [0,1/2] and d=0. Its single nonzero multiplier is 1 on (1/2)s0−t0. Set H=(1/2)|0><0|. For each success effect the total objective-plus-constraint coefficient is H; the failure coefficient is zero. This demonstrates exact verification of a score bound. It is not an assertion that this one interval proves the full finite-count result.

## A grid-free analytic certificate for a specific synthetic count pattern

Take the source+ category on 0, source− on 1, and parity+ on both probes as favorable. Write their model probabilities g0,g1,g+,g−. Let b_i=1−g_i for the basis rows, with b_i comprising failure f_i plus wrong-source mass e_i. Let x_i=t_i/s_i, and C the sum of the per-attempt signed parity means on the two probes. Since rho_++rho_−=rho_0+rho_1 for the two pairs, C is also the sum of the two basis signed parity means. A wrong-source sign can change parity relative to the nominal source sign by at most two, and failure contributes zero to parity. Therefore, if |x0−x1|≤d,

    C <= s0(2x0−1) − s1(2x1−1) + 2(e0+e1)
       <= |s0−s1| + 2 min(s0,s1) d + 2(e0+e1)
       <= 2(b0+b1) + 2d.

The middle inequality follows from |x0+x1−1|≤1−|x0−x1|. The final one uses |s0−s1|=|f0−f1|≤f0+f1. Also C≥2(g++g−)−2 since each probe success rate is at most one. Thus g0+g1+g++g−≤3+d. This linear aggregate bound is attained with no failures or source errors, taking receiver-positive odds (1+d)/2 and (1−d)/2 and diagonal effects. Its sharpness as an aggregate bound does not imply an exact likelihood optimum. Applying AM–GM when n attempts in each of the four rows are all favorable gives L(E)≤((3+d)/4)^(4n).

At n=100, alpha=1/20, there are binom(102,2)^4 joint types when all four rows have three recorded categories. At d=1/2, (7/8)^400 is strictly below 1/[20 binom(102,2)^4], verified by exact rational arithmetic. Thus the compatible regional minimum conditional receiver distance is greater than 1/2 on this **synthetic** table, without evaluating a conic solver or a center grid. The perfect recording instrument gives likelihood 1, so the region is nonempty. Each favorable basis probability must have nth power at least L_min (other factors at most one); hence each s_i stays uniformly positive. Compactness gives attainment of the minimum. At n=6 with the same pattern, a diagonal silent instrument with both probe favorable probabilities 1/2 and both basis favorable probabilities 1 fits inside the region, so the same conclusion does not hold for that count total.

## Controls, scope and remaining empirical gate

[Exact Python verifier](verify.py), two byte-identical [replays](REPLAY.txt), SHA-256 `6a1f55ccc3adbd182965b59a1f6a3649724da6ec0029ec94fe933d1f52810653`. Checked 196 pairs of small diagonal outcome tables, three attaining aggregate examples, the synthetic positive and silent controls, the unequal-exponent majorant, and adverse PSD, multiplier, score, interval-coverage and missing-count cases. The continuum statements follow from the proofs. Neither data from a laboratory nor a fitted solver run was used. The existing optical study's matched attempted-trial and category counts remain unverified, as scoped in §4.36.8. A common-instrument fit passing the exact likelihood threshold at the excluded distance cap, or a valid set of effects violating a checked dual bound, would refute the respective step. Seek one matched real count table, assess the supplied stationary and independent trial model, and verify any exclusion with an exact witness or independently rigorous confidence calculation.
