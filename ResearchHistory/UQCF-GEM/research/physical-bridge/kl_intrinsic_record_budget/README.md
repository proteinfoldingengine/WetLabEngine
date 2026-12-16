# Can the relationships supply their own record space?

Genesis Pin · 15 December 2026 · Draft for independent review · Physical bridge NOT_DERIVED

**The two-leaf chart limits how many distinct origins a record can encode. It does not establish a three-direction ceiling.** The fourth origin is already specified by the two memberships. The unresolved part is what physically retains that fact after the memberships change.

A stronger obstruction emerged. If the entire state space is exhausted by one ray per chart, nine independent input directions are available. Even full reuse of those nine cannot represent all four terminal outcomes as mutually distinguishable sectors while preserving all inputs and holder exchange. The smallest symmetric sharp realization needs ten total directions if some options may have zero weight, and twelve if both options of each single duplicate remain possible. Sixteen suffice and are necessary to distinguish every origin separately within every terminal under full support.

These counts concern **the total dimension of the sharp output sectors**, not a prescribed tensor factor, a number of qubits or a count of directions populated independently by the nine input columns. No outside record or physical interaction is assumed to exist. The larger spaces below are mathematical bounds and attainability controls.

## What is inherited?

We use the [archived two-leaf support](https://github.com/proteinfoldingengine/WetLabEngine/blob/fc3584c17d3ae360e588baeedde77744fe60a8ed/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/stock/reversible.py#L14-L49) and the [previous overlap theorem](https://github.com/proteinfoldingengine/WetLabEngine/tree/fc3584c17d3ae360e588baeedde77744fe60a8ed/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_record_overlap). Each leaf is held by the first holder, the second, or both, written 1, 2, 3. A terminal replaces every 3 by 1 or 2 and preserves the other digits. There are nine input charts and four terminals.

Global quantum preservation is modeled by an isometry on the span of the nine orthogonal input charts. A sharp terminal means different terminal values occupy orthogonal subspaces. No measurement, phase alignment, transition rate, Hamiltonian or physical order is used. We test two additional propositions separately. One is that the chart kets exhaust the physical space. The other is that the terminal chart is a sharp retained record. Neither follows from global distinguishability alone.

## 1. Count what the relations can describe

For any fixed terminal, the possible origins are indexed by the subset of its two leaves that were duplicated. At terminal 11 these are 11, 31, 13 and 33. Let x,y indicate the two duplications. The functions on those four alternatives have the basis

$$
1,\quad x,\quad y,\quad xy .
$$

Their evaluation matrix on the four masks has determinant of magnitude one. The last function is a conjunction of existing facts. It needs no third independent input bit. Only keeping the linear span of the first three is an additional restriction, and this span is not closed under multiplication. The function-space dimension is not a count of furnished physical storage modes. Moreover, the all-duplicate origin 33 belongs to every terminal's origin list. One cannot count its input ket four times.

There are four possible origin vectors per terminal, so their span has rank at most four regardless of unused ambient dimensions. More generally for two holders and n independent leaves, the existing source description permits exactly $2^n$ duplication masks per fixed terminal, indexed by products of the n Boolean indicators. The corresponding subset inclusion matrix is triangular with unit diagonal in a size-ordered basis. This counts origins, not guaranteed independent post-correction records.

## 2. Charge every simultaneous outcome to the same budget

Write the isometry as a collection of sector maps $V_t$. Define $E_t=V_t^\dagger V_t$. Each effect is positive and their sum is the identity. The least sharp output dimension realizing these effects is

$$
D=\sum_t \operatorname{rank}(E_t).
$$

Indeed each sector must contain the image of its map. Conversely use $\sqrt{E_t}$ into its own range and take the orthogonal direct sum of these maps. The resulting columns are orthonormal. This is the finite [Naimark dilation construction, Theorem 1.64](https://mediatum.ub.tum.de/doc/1706981/1706981.pdf#page=59). For covariant effects, the input permutations carry the square-root ranges to the corresponding permuted sectors, giving a covariant realization. The proof does not suppose equally sized sectors or a separate auxiliary register.

**A parity obstruction with no prescribed probabilities.** Holder exchange pairs 11 with 22 and 12 with 21. Covariance makes the ranks equal in each pair. Thus D is even. Preservation of nine independent directions requires at least nine, hence at least ten. All 56 positive ordered rank allocations summing to nine fail this pairing. The archived axis choice attains ranks (2,3,3,2). This bound is sharp. The same obstruction applies to any positive number n of these leaves. The input count $3^n$ is odd and holder exchange has no fixed terminal. This generalization proves a lower bound, not attainability for all n.

**A stronger bound with every one-duplicate option available.** At each t there are three specific inputs consisting of t itself and the two single duplicates consistent with t. Any two share only t as a possible outcome. Their projected vectors there must be mutually orthogonal, since otherwise the full input columns could not be orthogonal. If each single has both branches present these three vectors are nonzero. Each sector therefore has rank at least three, even without exchange symmetry. Summing gives twelve. The archived balanced and unequal interior controls both attain it.

**Four independent origins.** For all four positive origin vectors to be mutually orthogonal within each terminal, every sector needs rank four. This gives sixteen. For attainability label a contribution by its terminal and the two original duplication indicators. That pair uniquely recovers the input. Normalizing the allowed amplitudes in each column therefore preserves every input inner product. The construction budgets the sixteen joint directions explicitly. Inferring availability from the existence of the masks would be circular.

| Replayed case | Ranks for 11, 12, 21, 22 | Total | Beyond nine |
|---|---|---:|---:|
| Symmetric archive with zero-weight options | 2, 3, 3, 2 | 10 | 1 |
| Symmetric positive single options | 3, 3, 3, 3 | 12 | 3 |
| Identical balanced basis probabilities, fourth orthogonal direction | 4, 4, 4, 4 | 16 | 7 |

The 12 and 16 examples have the same probabilities on all basis charts when the first is taken at balance. They differ on coherent inputs. The [previous proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/fc3584c17d3ae360e588baeedde77744fe60a8ed/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_record_overlap/TERMINAL.md) explains why rank three and exchange covariance force overlap magnitude $1/\sqrt2$, whereas rank four can make it zero. The present result does not justify selecting the smaller realized rank as a physical law.

## 3. What can remain within the original nine?

The balanced effects themselves are well-defined operators on the nine input directions. They sum to identity but are not projectors. Their ranges overlap. Thus nine directions suffice for a mathematical assignment of outcome probabilities. Converting these into sharp, simultaneously budgeted record sectors is the stronger claim under test. A list of effects alone neither generates a physical outcome nor supplies a record.

As a second control one can partition the nine original directions by resolving every duplicate toward holder 1. This gives ranks (4,2,2,1) and preserves input identity as a mathematical regrouping. It breaks holder exchange and leaves some legal options unused. It is not a physical correction of the original membership observables. If those exact chart projectors are kept, the four terminal kets alone have dimension four.

Even more simply, a nine-dimensional structure may stay unchanged and never fully resolve. Failure of the sharp terminal model does not require new dimensions to be created. It may mean that compulsory completion, sharpness, symmetry or the exhaustive one-ket representation is the wrong premise. The original chart equations alone assign no multiplicity to hidden physical states with the same chart data.

## Next question

Can an existing operation use the membership relations on the same nine-dimensional space while their distinguishable consequences are still partial, without demanding a permanent sharp terminal for every possible input? A successful test should exhibit an actual inherited response on that space and distinguish it from merely writing down an effect.

## Verification

[Source and controls](budget.py) · [Recorded output](budget.txt). Python 3.12 with NumPy 2.3.5 and assertions enabled. The script checks the pinned loader and manifest, replays the inherited atomic and reversible sources, and verifies normalization, exchange symmetry of the effects, support, ranks and the compressed isometries.

~~~bash
set -eo pipefail
python3 -B budget.py | diff -u budget.txt -
~~~
