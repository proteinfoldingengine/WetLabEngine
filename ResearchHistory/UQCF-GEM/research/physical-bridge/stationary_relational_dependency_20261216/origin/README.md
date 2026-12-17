# Where can incompatible requirements for independence come from?

UQCF-GEM · Revision 26 mathematical follow-up · December 17, 2026, Arizona  
[Proof of the bounds](BOUND.md) · [Tests on the equality rules](MATCHING.md) · [Previous investigation](../participation/README.md) · [Code](check.py) · [Output](results.txt)

**Independent identifiability alone does not force a conflict.** There is a conditional route. Two relationships can each permit independence in isolation, yet every way of preserving their shared possibilities together can exclude independence. A conflict can then be deduced without choosing a relative direction, a coupling, a clock or any probabilities. The physical question is whether the original relationships require those possibilities to survive.

## 1. Which sense of consistency?

Let AS and SB be two separately identifiable structures with one common quantum system S and private systems A and B. An independent link means its reduced state is a product. A joint state with one product link is already enough to disprove the claim that both links must carry information. This is a question about the allowed states, with no assumed communication or preparation. Quantum composition and finite-dimensional complex state spaces remain model inputs.

There are three different requirements.

* **Joint feasibility.** At least one state satisfies both local rules. This can leave only an independent solution.
* **Retention of a span of possibilities.** Particular directions that occur in the individual descriptions remain represented somewhere among the joint alternatives. No individual state is required to occupy all of them.
* **Extension of every local state.** Every separately allowed density must be a marginal of some joint state. This would preserve the separately allowed product states as well, preventing universal dependence.

The middle condition can force the effect. It is stronger than feasibility and weaker than extending every state. It does not follow just from being able to identify the two structures. [The previous example](../participation/PROOF.md) already recovered both structures from one unordered family while permitting all four correlation patterns.

## 2. What if relative orientation is completely open?

First consider arbitrary pair-state rules with no other joint restriction. For each side i, record the set $M_i$ of possible spectra of the common marginal, dropping unoccupied zero eigenvalues. Record also the subset $P_i$ that occurs when that side is independent. Compare the sides over all unitary identifications of S, or common isometric embeddings if unused dimensions are immaterial. Fix any other compatibility requirements on the private systems before making the comparison.

| What is possible for at least one identification? | Exact test |
| --- | --- |
| Both links independent | $P_L\cap P_R\ne\varnothing$ |
| AS independent | $P_L\cap M_R\ne\varnothing$ |
| SB independent | $M_L\cap P_R\ne\varnothing$ |

For example, a match in the second row allows the two S marginals to be identified by their spectral decompositions. Tensor the private state of A onto the given SB state. The resulting joint state has exactly the two requested pair marginals. The converse follows by taking the marginals of a witness. Thus, given at least one feasible completion, both links are forced informative across **all** identifications precisely if the last two intersections are empty. A match of unrestricted marginal spectra alone cannot guarantee joint feasibility. For example, a pure entangled AS pair factors out of any extension and cannot coexist with a pure entangled SB pair.

If both sides allow a pure S marginal, both product sets contain the spectrum $(1)$. A pure marginal factors out of every extension. The two pure directions can always be aligned. This defeats universal incompatibility for **any two local subspace rules that separately permit products**. The argument leaves the local rules fixed and varies only their relative identification. It assumes no further shared structure that already distinguishes different identifications.

The [shared-bit audit](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7811075091) separates agreement from correlation. The [conditional qubit calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7811972699) and [global spectral example](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7814679491) show how extra directional or spectral data can matter. This test does not import those data into the benchmark.

## 3. A sharp limit on how much can survive independence

Now specify the local rules by allowed vector subspaces C on AS and D on SB, admitting every density supported there. Each separately admits a product. Let $c,d\ge2$ be their dimensions. For each possible identification, take the whole joint solution space K. Let s count the linearly independent directions of S present across **all** solutions. These three numbers are computed from the spaces. Enlarging them by unused ambient coordinates changes none of the counts.

[The proof](BOUND.md) gives two limits.

| Joint situation | Upper limit on s |
| --- | --- |
| Even one joint state can keep either link independent | $(c-1)(d-1)+1$ |
| Each side separately permits independence and a joint solution exists | $(c-1)(d-1)+2$ |

At the second limit both links must be informative in **every** solution. No orientation is prescribed by this test. Every identification reaching the limit has that property. The limit is attainable for every pair of sizes $c,d\ge2$. One direction below it, both outcomes occur. The counts alone no longer decide the issue.

**A test using only descriptions available before joining.** Compute the span on S required by C alone and the span required by D alone. If the joint possibilities must reproduce both original pair subspaces by contraction, both shared counts must equal s. Thus, if the separately calculated common count exceeds the first limit, any such joint realization forces both links. One must still demonstrate at least one realization. No scan of orientations is needed to rule out independence.

For example, in the [earlier two-plane control](../participation/CONTROLS.md) each separately specified plane has two generators whose private contractions span three independent shared directions. An identification allowing independence collapses the combined possibilities to a single product ray. Recovering the original planes from that ray is impossible. An alternative identification preserves all three shared directions and forces both links. This explains exactly which assumption excludes the former identification. An external label for each plane, or knowledge of its standalone definition, would not exclude it.

**Important limitation.** At the upper limit the joint state is unique up to a physically irrelevant vector phase. Correlation can be compulsory there while no second global state exists within those constraints. In [another construction](BOUND.md#5-more-than-one-global-alternative) the common system retains distinguishable alternatives and both links are forced. That construction requires particular local distinctions to remain possible, without saturating the count.

## 4. Does the original model supply the conflict?

**No.** On any finite network with just one exact matching equation per pair of sites, joint feasibility guarantees a fully product vector. This holds even when the relative identifications are fixed, and for arbitrary finite local dimensions. The [network proof](MATCHING.md) identifies what fails when several independent matching equations refer to the same pair.

For the 33-site benchmark the original 31 homogeneous matches admit the vacuum. All 272 ways of adding one joining equality retain it. In the joined system both local subspaces have dimension two and the common site has two possible directions. The independent limit is two, and the vacuum attains independence even though the full common span survives across the family. If positive occupations are supplied, normalized lowerings can be defined and the earlier pair-entanglement conclusions apply. Those occupations are excluded as premises here.

Preservation of global distinguishability alone does not make the local spans mandatory. An isometry can preserve orthogonality of two global alternatives and give them identical states on S by distinguishing them in an existing private factor. Whether the existing rules forbid this is a separate mathematical and physical question.

## 5. Evidence and scope

The script exhausts 46,305 incidence tables with two to four rows and columns and no isolated row or column. Of these, 23,927 permit independence separately on both sides. All 356 reaching the upper limit force both links and have a unique joint ray. One direction below it, 79 tables permit an independent link and 1,953 force both. The script also compares 726 relative permutations against direct rational intersection ranks, tests 128 sharp constructions and checks five matching systems. These are finite model checks. Generality comes from the proofs. No frequencies in nature, novel physical law or onset of dynamics are inferred.

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` in this directory with Python 3.10+ and the standard library. Retain the sibling folders `participation`, `sharing`, `necessity`, `joint`, `constraints`, `intrinsic`, `redistribution`, `persistence` and `boundary`. The script checks the previous code and output by SHA-256 and reruns the standard-library chain. Independent scientific review is pending.
