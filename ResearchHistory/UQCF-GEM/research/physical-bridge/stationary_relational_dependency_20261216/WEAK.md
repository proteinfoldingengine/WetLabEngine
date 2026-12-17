# Must a global eigenspace carry a weaker local preference than its constituent?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Phase calculation and proof](PHASE_GAP.md) · [Full spectrum analysis](WIDTH.md) · [Previous count theorem](COUNT_THEOREM.md) · [Earlier study](DIRECTIONS.md)

**No. The existing relationships admit states in which every global eigenray gives a stronger preference locally than the constituent itself.** This remains true when all four eigenvalues are positive and distinct, the two constituents are dependent, and all four rays are misaligned with both constituents. A weaker preference is sufficient to rule out the aligned explanation in this case. It is optional even among states that already rule out alignment.

## 1. The physical question and the comparison

A constituent can have a less pronounced preference than every global eigenray contributing to it. When the local directions point different ways, some contributions cancel in the weighted sum. No individual contribution has to be weak. This is a property of a single density matrix, with no assumption of a dynamical averaging process.

We retain the [two groups from the 33 sites](CONSISTENCY.md#1-inputs-and-result), their given single-site states, the 31 internal equalities and the ordinary quantum rules for subsystems. The two group states have eigenvalues $59/67$ and $8/67$. Their preference is the difference $r=51/67\approx0.76119403$. A global eigenray gives a reduced density on each group. Its gap g is the difference between that density's two eigenvalues. Zero gives no preferred local direction. The question for a simple ray is whether some gap must satisfy $0<g<r$.

We impose no extra occupation, purity, interaction, or time condition. Values fixed in the examples below hold the alternatives to stricter comparisons. The original model does contain single-site populations and a subsystem structure. The counterexample also rules out a universal requirement if those data are relaxed.

## 2. What survives when only the relative phases differ?

The [exact pair](PHASE_GAP.md#2-two-alternatives-with-identical-magnitudes) shares the following data.

- Both complete group densities and all 31 internal equalities.
- Four distinct positive global eigenvalues, approximately $(0.00574255,0.05589552,0.11366043,0.82470149)$, with the same entropy, purity and mutual information between the groups.
- Every occupation probability in the original site basis, by the [disjoint supports of the four logical basis vectors](DIRECTIONS.md#2-three-states-with-the-same-global-and-local-eigenvalues-and-all-the-same-occupation-probabilities).
- Every matrix-entry magnitude in the group eigenbases, both full sector blocks and both singular values of the block connecting them.
- Four directional levels, all four misaligned on both sides.

The joint $00$ probability is $a/2$ with $a=8/67$, whereas independent groups would give $a(1-a)$. Thus both states have nonzero dependence. Their local gaps are as follows, ordered by increasing global eigenvalue.

| State | First | Second | Third | Fourth | Weak levels |
|---|---:|---:|---:|---:|---:|
| A | 0.92809645 | 0.76125302 | 0.95946240 | 0.99996646 | 0 |
| B | 0.92777575 | 0.76114381 | 0.95977251 | 0.99996687 | 1 |

The second level falls on opposite sides of $51/67$. The displayed differences are small. Exact rational bounds certify their signs and a [nonzero interval of examples](PHASE_GAP.md#4-the-phase-dependence-holds-on-an-interval). Other controls with less information held fixed give wider differences.

The relevant phase is independent of the arbitrary phase convention used for any local eigenvector. Given the spectrum and entry magnitudes, **one additional real quantity suffices** to calculate every gap,

$$
T=\operatorname{Re}(\rho_{00,01}\rho_{01,11}\rho_{11,00}).
$$

The [formula](PHASE_GAP.md#1-a-scalar-test-for-an-arbitrary-state-in-the-model) follows by expanding the spectral projectors. The two states differ in T. The three indices refer to matrix elements already present in one state. They do not designate a signal path or a physical ordering. The formula does not establish that the existing data select a value of T.

## 3. What is necessary?

**The largest eigenvalue cannot be the source of weakness.** Its eigenray is unique in the inherited model. Its local preference is strictly stronger than the constituent's for a mixed state and equal for a pure state. The other three levels can have zero, one, two or three weak directions, as illustrated at [one common spectrum](WIDTH.md#4-further-fixed-spectrum-controls). Those four examples need not have identical site occupation distributions.

**A repeated eigenvalue requires care.** Keep the entire eigenspace together. For a rank-m projector write g for the gap of its unnormalized partial trace. Its normalized preference is $g/m$. Dividing by rank can itself put $g/m$ below r even when every level aligns. For example, $dI+r|01\rangle\langle01|$ with $d=4/67$ has a positive triple level with normalized preference $1/3$ and unnormalized gap one. The [sufficient test for a third level](DIRECTION_BOUNDS.md) is $0<g<r$, equivalently $0<g/m<r/m$. Both definitions agree in the main comparison.

**The full joint spectrum cannot force the unnormalized test.** Every compatible spectrum admits an aligned state without a weak unnormalized gap. Some spectra with degeneracy do force weakness of the normalized preference. The [spectrum classification](WIDTH.md) separates those cases and treats the zero eigenspace explicitly. The main pair has no zero eigenspace on the inherited four-dimensional space.

## 4. Implication for the Genesis Pin

The previous chain of sufficient conditions remains valid. A weak simple ray would force at least three directional levels and misalignment in this model. The same misalignment and its associated sector coherence can exist without a single weak ray. A weak preference therefore cannot be a necessary explanation for the coherence.

The next discriminating question is which invariant phase relationships, if any, follow from independently justified constraints on the whole state. A derivation based only on entry magnitudes, the internal blocks and the spectrum cannot select between the two outcomes above. Any added relation needs a justification independent of the desired weak direction. The calculation establishes no physical initiation, transformation, time ordering or loss of information.

## 5. Reproduction

The [parent study](https://github.com/proteinfoldingengine/WetLabEngine/commit/07dc2efc05a1e990125625bdc22b9d9b7bb43e90) was checked against its committed files. Its two scripts reproduced the stored results. The present checks use Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0.

```sh
python -B width_checks.py
python -B weak_checks.py
```

- [Spectrum script](width_checks.py) and [results](width_checks.txt) cover 648 aligned controls, 192 weak constructions, degeneracies, kernels, and 128 additional general states.
- [Phase script](weak_checks.py) and [results](weak_checks.txt) verify symbolic identities, rational bounds, 102 pairs, 192 general cases with phase convention checks and six repeated-level controls.

The numerical suites are implementation checks. They are neither probability estimates nor experimental observations.
