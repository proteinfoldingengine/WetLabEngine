# Can the existing chart receipt distinguish the two models?

The [archived factor and atomic functions](https://github.com/proteinfoldingengine/WetLabEngine/blob/931a23af2d0fb27d4bc7c706980fc5c9fe1d0020/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L20-L34) return each removed leaf in the step list. We used the inherited [two-leaf chart representation](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L35) to enumerate every reachable terminal for each source. We gave each terminal to factor and checked its steps by calling atomic. The endpoint is an argument of the replay. We use only the set of removed leaves, independent of order.

Across 16 legal source–terminal pairs, every terminal admits four removal sets. For example, terminal 12 can arise as follows.

| Source | Recorded removals | Two flags | Probability of 12 under either balanced lift |
|---|---|---|---:|
| 12 | Neither | 00 | 1 |
| 13 | Second leaf | 01 | 1/2 |
| 32 | First leaf | 10 | 1/2 |
| 33 | Both | 11 | 1/4 |

When a chart input is a basis state, the [independent four-tag construction](LEAVES.md) writes exactly this set to its flags for every terminal. The two archived balanced three-tag lifts agree on every terminal probability. They disagree with this construction about access to the removal set.

## A sharp discrimination test

**Readout restriction.** First resolve the terminal chart in the ordinary basis. Allow an arbitrary measurement on the remaining tag conditioned on that terminal. With all chart coherence intact, a joint inverse on the full output could recover the source perfectly.

For any terminal and either balanced lift the four normalized tag vectors are, up to individual phases, blank, y, x and $(x+y)/\sqrt2$. The last overlaps both single-removal tags. For hypotheses of probabilities $p_i$ with normalized tag states $\rho_i$ and effects $E_i$ summing to identity on a three-dimensional space, the success probability satisfies

$$
\sum_i p_i\,\mathrm{Tr}(E_i\rho_i)\ \le\ \sum_i p_i\min(1,\mathrm{Tr} E_i)\ \le\ \text{sum of the three largest priors}.
$$

The last inequality uses $\sum_i\mathrm{Tr} E_i=3$. Measuring blank, x and y and never guessing a double removal attains both bounds below.

| Priors after resolving the terminal | Best recovery with three tags | With two independent flags |
|---|---:|---:|
| Equal weights on four removal sets | 3/4 | 1 |
| Uniform over the nine source charts before correction | 8/9 | 1 |

The second row follows from conditional probabilities $(4,2,2,1)/9$ after normalizing the probability column above. The first is a separate ensemble. Neither prior is a proposed physical law.

Thus any implementation required to expose the full set at a resolved terminal on every positive-probability branch needs at least four perfectly distinguishable conditional records somewhere accessible. The existing software can reconstruct the four sets. Treating its step list as a persistent physical register would add a premise. Conversely, discarding that list and insisting on a three-dimensional space would also add a premise. The next decisive evidence would be an inherited consumer whose observable result distinguishes the double removal from both single removals after other chart coherence is unavailable.

[Replay](receipts.py) · [Output](receipts.txt)
