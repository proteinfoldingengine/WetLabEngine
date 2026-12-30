# What must differ if every role keeps the same axes?

F16/Q02-R28-ANONYMOUS-PARTIAL-PAIRING · GPT AI research · 30 December 2026 UTC · Conditional analytical companion

**With all six anonymous phase lists, each role must use both possible pairings if every role keeps its two unordered axes.** Eight paired assignments are then necessary and attainable. Allowing different axes between groups lowers the minimum to six. Hence every realization with six or seven paired assignments must vary at least one unordered axis. Ignoring correspondence altogether permits one common pair of axes per role. This is a tradeoff in static representations of one supplied example.

## What is compared

Use the four labeled roles and groups F_k (all roles except k), two spectral blocks on C⁴, density diag(3,3,1,1)/8 and dense two-by-two unitary overlaps of [#768](https://github.com/proteinfoldingengine/WetLabEngine/pull/768). Each block contributes an unordered list of squared magnitudes on every edge. On selected edges retain the separate unordered list of four relative phases formed at corresponding entries. Placements and row phases are local to a group, with one choice of row phases at each role within it. The local correspondence used to form phases is supplied. There are no cross-group moment constraints.

An unordered axis in one block is the complementary pair of rank-one projectors, represented by ±u on the Bloch sphere. For fixed axes ±u, ±v, two distinct pairings exist. They can be represented by (u,v) and (u,−v), each modulo simultaneous reversal. Throughout the new test the axes of each role are common to all its appearances. For a subset K of roles, require the pairing to agree across appearances at every role in K. Elsewhere both pairings are permitted. We count distinct (role, paired class) assignments, including at the unrestrained roles when reporting cost.

## Short proof for the full data

1. Choose one sign for every common axis in each block. By the absolute Gram calculation in [#769](https://github.com/proteinfoldingengine/WetLabEngine/pull/769), signs can be chosen so both complete Gram matrices equal their native templates G,H. The remaining geometric freedom is one orthogonal map per block. Let a,b be their reflection bits.
2. Use simultaneous row exchanges to restore the chosen first-block signs in every group. Write s_ik for the relative reversal bit of role i in block two on F_k. In all 40 separate-list fits in the [#768 verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8235244860), the two edge signs relative to G and H coincide, and the product of the two signed volumes is positive. The [correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8235540628) concerns deletions only. Since H has no zero off-diagonal entry, s_ik must equal s_jk on each edge. All three bits in a group are one bit c_k.
3. The native products of volume signs are +,−,+,− for F_0 through F_3. The orthogonal maps contribute (−1)^(a+b). Reversing three second-block vectors contributes (−1)^(3c_k). Positivity forces c_k = a XOR b XOR (k mod 2). Thus each role, present in three groups, occurs twice with one pairing and once with the opposite pairing. No role can keep a fixed match. Both pairings are realized on the very same axes using a=b=0 and second-block switch masks 0,13,0,7 respectively. See paired.txt and partial.json. The two classes differ even after a joint exchange because the vectors have unit norm.
4. If axes may vary, [#770 and its signed completion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8238304705) give the minimum six. No three faces have a common representative for the full data. A six-assignment realization aligns the other groups along the two roles they share with one reference group using proper rotations in each block. Those rotations can change the axes of the remaining role.

## Partial data

Bits 0 to 5 of m refer to edges 01,02,03,12,13,23. Bits 0 to 3 of K refer to roles 0,1,2,3. Across 64 choices of m and 16 of K, 855 admit the required matches and 169 exclude them. The least paired count with axes common is 8 minus the largest feasible size of K. A role contributes one when its match is fixed and two otherwise. Any extra fixed match would enlarge K.

| Phase masks | Count | Minimum with common axes | Minimum allowing different axes |
| --- | ---: | ---: | ---: |
| Masks admitting four in #769 | 45 | 4 | 4 |
| 15,25,27,29,30,39,47,51,52,53,54,57,60 | 13 | 5 | 5 |
| 61 | 1 | 6 | 6 |
| 31,55,59,62 | 4 | 7 | 6 |
| 63 | 1 | 8 | 6 |

Masks 30 and 51 show a collective constraint. Any three roles can keep their row pairing, but all four cannot. At mask 25, the star about role 1, precisely the sets K containing role 1 are impossible. At mask 52 the counterpart is role 3. The all-phase result is stronger still. Even one fixed pairing is impossible, regardless of the chosen role. With no phase lists every K works. All statements use the fixed axes premise except for the last column of the table.

## Finite verification

The input and the two original frame lists are in witness.py. Each row comes from the normalized matrix with rows (1,z) and (−conj(z),1). Positive normalization can be suppressed for phase comparisons. The unordered magnitudes specify absolute inner products. Of all 64 sign patterns in each block exactly eight have vanishing four-vector Gram determinant. They equal the full vertex sign orbit of the native rank-three Gram. Thus two global reflection choices per block and a relative switch at each occurrence exhaust the common-axis geometries up to proper rotations. Simultaneous reversals simply permute each anonymous list. Each local relative reversal is used on both edges incident to that role in that face.

For a trial phase placement p on i<j, set X=A_j A_i† and Y=B_j B_i† from the trial frames. The residual q = phase(p X conjugate(Y)) is evaluated entrywise. Row phases must give q_rs=f_jr conjugate(f_is). This holds precisely when the within-edge products q00 q11 and q01 q10 coincide, the endpoint ratios q00/q01 and q10/q00 agree with those from any other edge at the same endpoint, and the q00 transports close on a full triangle. To see sufficiency, solve first for row zero along a spanning forest, then assign row one using the endpoint ratios. These are exact positive Gaussian rays. No tolerance is used.

For fixed a,b and group F_k form its set S_k of passing four-bit switches s, leaving the missing role free. K is feasible if for some a,b the projections of all four S_k on K have a common string. This is necessary by the global axis argument and sufficient by choosing one lift in each group with the same projected string. The choices of row phases are independent between groups.

- [partial.py](partial.py) implements projection and also selects one switch pattern per group and reads off agreement directly. For a=b=0 it checks all 24 relabelings of the projected sets for all masks and K. These permute already computed feasibility sets. They do not rerun every relabeled input.
- [compare.py](compare.py) reconstructs all local sets and all 1,024 decisions from the independently reviewed [frozen keys](https://github.com/proteinfoldingengine/WetLabEngine/blob/0b787ae2b9440a40ad4964ece4d44cc627d80fce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/anonymous_phase_subsets/REPLAY.json), copied as KEYS769.json with a digest check. Restrict m to the edges of one group. Every other group then has at most one retained edge, and all representatives pass on every single edge. The old global keys for that restriction are therefore exactly the desired local set. The output in partial.json uses local[a*2+b][k] as a bitset with bit s selecting a passing switch pattern. The field triples counts common representatives after dropping each group. The field minimal gives all inclusion-minimal infeasible K.
- [paired.py](paired.py) also reproduces the 45/13/6 unrestricted minima. When four fail, five would force one role split 2+1. Dropping the exceptional group leaves three groups covering all six edges with common representatives. In six cases no such triple passes, before testing the exceptional group. In the other thirteen the printed choices match the two shared roles on the exceptional group. Matching their second-block switch parity makes both noncollinear signed pairs agree up to a common choice of names, so proper rotations align them. No assumption on exceptional sign branches enters the exclusions.

**Exploratory checks beyond the primary scope.** Allowing an arbitrary common scalar phase on each retained edge occurrence drops only row-zero triangle closure. None of 1,472 representative and edge-subset feasibility decisions changes, preserving the above conclusions for this input. The cost table is a deduction from the K census. A weaker test in [witness.py](witness.py) even lets each endpoint choose its quotient independently with replacement. This still excludes three shared groups for all six hardest masks but admits spurious four-group fits on masks 15,39,47. Pooling all quotient sets removes that relaxed obstruction. This is a control on a necessary test, not a sufficient realization.

## Interpretation and falsifier

This is a constraint on descriptions of a stationary example. All the fixed block operators commute with the density. Applying identity to the same whole leaves the density, every operator, and all of their products exactly unchanged. Exchanging a pairing in a comparison does not enact an exchange. The roles, groups, density, blocks, local phase correspondence and, in the new comparison, common axes are supplied. There is no derived time, trigger, measurement, event, novelty claim, adoption or numbered closure.

A full-data model on four common axis pairs retaining even one role's pairing refutes the main claim. The next test is to vary the axes as little as the data allow. If only six paired assignments are used, is a quantitative lower bound on some axis separation forced by the anonymous data alone?

## Reproduction

Scope 84136d3f8be2215b746f54aa635c08f7402e17f6 on working #395 add5bda93520168b8b47444b041026017c26f492. The [signed #770 completion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8238304705) was posted during this investigation. It independently settles the preceding five-assignment question. It does not review the new partial matching result. Replayed twice using Python 3.12.16, standard library, assertions enabled. Run from this directory.

~~~sh
python3 witness.py | cmp - witness.txt
python3 paired.py | cmp - paired.txt
python3 partial.py | cmp - partial.json
python3 compare.py | cmp - compare.txt
sha256sum -c SHA256SUMS
~~~
