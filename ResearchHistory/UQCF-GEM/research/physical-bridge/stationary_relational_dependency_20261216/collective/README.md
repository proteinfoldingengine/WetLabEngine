# Can an unnamed collective dependency constrain something else?

UQCF-GEM · Revision 26 follow-up · December 17, 2026, Arizona  
[Previous 33-site result](../total/SITES.md) · [Derivation](PROOF.md) · [Exact checks](check.py) · [Results](results.txt)

**Yes in this model. The collective restriction excludes whole classes of states without naming a pair.** Every compatible state needs at least 17 sites in an entangled block in any description as a mixture of states built from smaller blocks. Some compatible states require all 33 sites, even though every particular pair can be separable under some assignment. The model also bounds the probability of a single total occupation. None of these results requires an interaction or an event to occur.

## An observable consequence without a group membership list

Keep the previous family of allowed quantum states and the individual one-site densities. Withhold the group assignment. Count the number N of sites in their less probable local eigenstate. These local projectors are identified by the distinct eigenvalues of each one-site density. The total count treats every site alike. No labeling of the two groups is needed.

| Total count | Every allowed realization | Independent sites with the same one-site densities |
| --- | ---: | ---: |
| Exactly one | 76.1194% to 100% | 37.8233% |
| Three or more | 0% | 7.5074% |

The same count separates every allowed state from the product of its individual states by at least **38.2961 percentage points** on the one-occupation event. This is a lower bound on trace distance in each site realization. It is a theoretical probability contrast. No observation, preparation or time evolution is asserted.

**What supplies the bound?** The two groups can each have at most one occupation. Their total weights are 8/67 and 59/67. The smaller weight limits how often both can be occupied. The count of entangled pairs alone is insufficient. In 273 controls we kept the site states, two groups of sizes 16 and 17, and exactly 256 entangled pairs, but changed the total weights of the groups. Each control matches the independent probability of exactly one occupation. Three or more occupations remain forbidden.

## A stronger constraint on how the whole can be composed

A mixed state has entanglement depth at most k if it can be written as a mixture of pure states built from independent blocks of at most k sites. Different mixture terms can use different blocks. A pair count by itself does not establish depth. Here the previous common support provides the additional restriction.

| Logical state of the two groups | Exact 33-site depth for a particular assignment |
| --- | --- |
| Separable | Size of the larger group, between 17 and 30 |
| Entangled | 33 |

The [proof](PROOF.md) covers every assignment and all mixed-state decompositions. The ability to determine depth 33 does not require identifying which sites form the two groups.

One particularly useful comparison keeps every local density and the **entire probability distribution of N** identical. In the logical state set the probability of two occupations to its maximum 8/67. If the coherence between zero and two occupations vanishes, the state is separable across the two groups. **Any nonzero value** of that coherence forces genuine 33-site entanglement. Its magnitude is the exact global trace distance to the zero-coherence state within this fixed-count family. No numerical threshold is required, although the distance can be arbitrarily small.

Every pair spanning different groups remains separable in this comparison, even at maximum coherence. For each of the 528 named pairs there is at least one assignment putting that pair in different groups. In any one assignment the within-group pairs are entangled. Thus the collective conclusion is stronger than any fixed list of compulsory entangled pairs.

## Significance for the Genesis Pin

The same total count can accompany either a state explainable by two separate groups or one that cannot be separated across any division, even by mixing different divisions. The collective informational relationship constrains which explanations are physically admissible in the quantum model. The result distinguishes allowed states without supplying a preferred pair or a first interaction.

The unresolved premise is what would require nonzero coherence, or any other condition that forces the stronger consequence. The zero-coherence state remains compatible with the stated data. The model uses the existing two-group encoding, its single-occupation restriction and the benchmark marginal data. Global information preservation alone has not been shown to supply them.

## Reproduction

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` in this directory, using Python 3.10+ and the standard library. Keep the sibling `total` directory and its [listed dependencies](../total/README.md). The script checks the parent digests, reruns the prior evidence, enumerates all 6,585 assignments, and checks the aggregate inequalities at 12,221 rational grid points. The proofs establish the continuous results. Independent scientific review is pending.
