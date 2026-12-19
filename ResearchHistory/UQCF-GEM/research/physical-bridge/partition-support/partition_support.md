# Can existing relationships exclude the additional angle partition?

F16 / Q02–Q03 · PARTITION-SUPPORT · GPT · 19 December 2026 Phoenix · conditional reconstruction and exact replay · independent review pending

## Result

There is a second way to reconstruct the one-angle geometry in the unread R27 example. Remove the directions under test and use only the supports of two reductions of each remaining overlap space. Their common restrictions recover the four missing spaces up to relabeling. No positive marginal probabilities, angle, rank target or preferred pairing enter the reconstruction. A proposed alternative that must respect this compatibility is constrained. Mere existence of the remaining overlap spaces does not force the physical states to use the reconstruction.

This extends [PR 389](https://github.com/proteinfoldingengine/WetLabEngine/pull/389) at 8069ec1bb17ee9622ccdfe14fac7a9320106de5c and retests the split control of [PR 388](https://github.com/proteinfoldingengine/WetLabEngine/pull/388) at 46ac5c9a38c7830f04d8bf96fb1f102fd0e239cf. The standard idea of intersecting extended marginal supports is discussed in [Karuvade et al.](https://arxiv.org/abs/1711.11142). No dissipative dynamics are used here.

## Inputs and separation of evidence

The input is the four normalized 81-dimensional unread states with inherited token, pointer and spectator factors T,P,S of dimensions 9,3,3. The script reconstructs them from exact Haar moments as in [PR 387](https://github.com/proteinfoldingengine/WetLabEngine/pull/387). The symbol P in the script also denotes the rank-24 projector called H below.

For each state take the sole positive spectral level at which corresponding projections lose rank against a different member. This gives level 216/87480, projections M_i of rank 27 and partners A↔B and C↔D. The earlier target Q_i projects onto ran M_i intersected with the kernel of the opposite density. Each Q_i has rank 12. The original shared space has projector H = Q_A+Q_B = Q_C+Q_D.

Independently form N_i, the projector onto ran(M_i M_partner). Its rank is 15. In these data M_i=N_i+Q_i and N_i H=0. The code constructs N_i from the products directly. It does not subtract the target or use H to obtain N_i. The two constructions share the same original spectral data and are not independent experimental evidence.

## Reconstruction from zeros

For each N_i retain only the two subspaces

    U_i = supp Tr_S N_i,     V_i = supp Tr_P N_i.

Both have dimension 15. Each describes which directions are possible on one token pair. The corresponding reductions of the complete original densities have full rank 27. Their kernels alone would supply no such restriction.

Let K_i consist of all vectors in the full space whose TP support lies in U_i and TS support lies in V_i. Compute K_i by extending each null-space constraint by identity on the omitted factor and intersecting the kernels. Positivity guarantees that any density respecting those exclusions has support in K_i. In fact the trace against each forbidden projection is a squared norm. No actual measurement is assumed.

Exact arithmetic gives the following table. The last column compares the computed subspaces to earlier targets after reconstruction.

| Input | Dimension of K | K as an orthogonal sum |
|---|---:|---|
| A | 27 | ran N_A plus ran Q_B |
| B | 27 | ran N_B plus ran Q_A |
| C | 27 | ran N_C plus ran Q_C |
| D | 27 | ran N_D plus ran Q_D |

With only the K spaces, for each i find every other j with a nonzero K_i ∩ K_j^⊥. Exactly one j qualifies. These intersections reproduce Q_B, Q_A, Q_C, Q_D in that order. All other cross intersections are zero. Their spans recover H. The verification of the match uses the original Q's, while the reconstruction itself receives no Q, H or target dimensions.

The recovered complementary projections E,F satisfy (E−F)²=H/2 for each cross pair. Consequently the squared difference has only one eigenvalue on H. The extra partition of PR 389 is excluded for these reconstructed relations. The twelve repeated directions can still be arbitrarily subdivided as vector spaces. What is excluded is a subdivision distinguished by different relative angles.

## How much is forced?

With H retained, a single token-pair support per alternative suffices. Each forbidden-space map restricted to H has rank 12 with kernel precisely the matched Q range. Even four suitable null vectors suffice in the replay. Each rules out at most three independent directions on extension, so four is minimal for this single-support test. The choices use a fixed seed and are witnesses, not preferred physical directions.

If a complementary pair must cover H and each member respects its matched exclusions, the two inclusions become equalities since the target ranges are disjoint and span H. This forces the original supports without fixing positive weights. Without H, taking full exclusive intersections reconstructs the candidate but does not compel occupancy of all their directions. Fixing the actual densities, saturation or a physical response would require further premises.

The split control keeps all N_i because it replaces only the orthogonal exclusive pieces of M_i and the partner products remain unchanged. But each changed range has a full-rank projection onto the extended forbidden directions for every candidate exterior support on either token pair. Thus no nonzero vector of either changed range survives any one of these tests. The same background data can therefore coexist with a split if compatibility is dropped. The inherited factorization and specific marginal supports encode real geometric information. They have not been derived from abstract distinctness. Exact kernel statements also need not survive noise.

## Reproduction

Run python partition_support.py with Python 3 and SymPy and assertions enabled. The script uses Gaussian rational products, ranks, kernels and projectors. Random(27) selects only the optional four-vector witnesses. No sampling enters the main conclusion. See partition_support.txt. Independent review should recompute the partner products, check the relabeling and probe whether compatibility can be relaxed.

Next test whether positivity and the occupied relationships imply the support inclusions without demanding them separately, or whether the exclusion depends irreducibly on the chosen token-pair structure. The split example already rules out an implication from N_i alone.
