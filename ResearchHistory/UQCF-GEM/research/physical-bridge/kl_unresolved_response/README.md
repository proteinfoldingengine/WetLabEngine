# Can an unresolved relationship have a distinguishable consequence?

Genesis Pin · 15 December 2026 · Draft for independent review · Physical bridge NOT_DERIVED

**Yes as a reversible quantum construction on the original nine chart directions. The existing forward withdrawal rule alone cannot produce it.** A relative sign initially invisible to either holder or either leaf can become visible to each separately. The chart remains unresolved throughout the construction. No auxiliary state, completed chart, copied label or permanent record is used.

The added premise is a coherent operation connecting unresolved configurations in both directions. We can write its matrix from the existing graph, check it against earlier archived matrices, and prove what any such symmetric mixing would accomplish. We have no derivation that an existing physical process performs it or has to act.

## The nine-direction test

Keep the [previous two-leaf space](https://github.com/proteinfoldingengine/WetLabEngine/tree/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_intrinsic_record_budget). Digits 1 and 2 denote exclusive ownership and 3 denotes both holders. The four charts with no 3 are the terminal subspace. The other five, 31,32,13,23 and 33, remain unresolved. This is a statement about membership. Coherent superposition is a separate property.

The [latest saturation check](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759822205) shows that a unitary preserving the original terminal subspace must preserve its orthogonal complement. We use that complement as the entire active space. We fix each terminal separately.

Consider the inputs

$$
|\psi_\pm\rangle=(|31\rangle\pm|23\rangle)/\sqrt2 .
$$

They are orthogonal. Their probabilities on every chart coincide. The two basis components differ in **both** leaf values and **both** holder rows. Tracing out the other part therefore gives exactly the same reduced density matrix for either individual leaf and likewise for either individual holder. The two descriptions are alternative representations of the same charts, never four extra physical registers.

| Existing property | Either input | Output from plus | Output from minus |
|---|---:|---:|---:|
| Probability that a given holder contains both leaves | 1/2 | 3/4 | 1/2 |
| Probability that a given leaf is shared | 1/2 | 3/4 | 1/2 |
| Probability that both leaves are shared | 0 | 1/2 | 0 |
| Probability that at least one currently legal withdrawal would trigger | 1 | 1/2 | 1 |
| Expected number of legal withdrawals | 2 | 3 | 2 |
| Probability of complete resolution | 0 | 0 | 0 |
| Global cover number | 1 | 1 | 1 |

The probabilities come from the output states. The first two rows apply separately to each holder and each leaf. They require no comparison between participants to define the local difference. The legal count and trigger use the [unchanged atomic rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L10-L28) as counterfactual tests. No withdrawal, detection event or later read is presumed to occur.

The same table holds for preparations invariant under both relabelings, made by averaging each input density with its holder-exchanged partner. The pure pair already suffices. Removing the input coherence makes the two inputs identical and removes every contrast. The dephasing is a comparison, never a step of the proposed reversible map.

## How the operation is constructed

Take all four actual forward withdrawal edges that start and finish in the unresolved sector. Their binary matrix is N, with destination as row and source as column. Write

$$
d=|33\rangle,\qquad s=(|31\rangle+|32\rangle+|13\rangle+|23\rangle)/2 .
$$

Then $N=2|s\rangle\langle d|$. Define the real skew matrix and direct exchange

$$
J=(N-N^\dagger)/2,\qquad U=I+J+J^2 .
$$

U sends d to s and s to −d and fixes the entire orthogonal complement. It is unitary, commutes with both exchanges and preserves every global inner product. It has no input-dependent control or distinguished holder. An interpolation $I+\sin(\theta)J+(1-\cos(\theta))J^2$ lies in the same unresolved sector on these inputs for all angles. This exhibits a continuous implementation at the level of matrices without a terminal detour. No clock or choice of physical duration is inferred.

The input plus has squared projection 1/2 onto s. Minus has zero. Thus the probability of 33 becomes 1/2 versus 0. All other output weight remains on the four single duplicates. The exact inverse restores the input including its sign. The distinction remains in the same state space. No irreversible copy is made.

**Why this is conditional.** U admits reverse contributions and matrix elements between different single duplicates. Those charts cannot be related by withdrawals in one direction. A no-go proof below shows that some such contribution is necessary under the stated symmetries. Defining a matrix using the chart is different from deriving a physical interaction.

## How much depends on choosing this example?

For every unitary preserving the unresolved sector and commuting with the two exchange symmetries, let $p=|\langle d|U|s\rangle|^2$. For the exchange-invariant inputs the local probability gap is **exactly p/4** at each holder and leaf, and the gap in the possibility of a triggering withdrawal is **p/2**. The latter is the largest possible gap over all unresolved pairs with matched individual holder and leaf states. A nonzero p suffices, without specifying any other matrix entry or aligning another phase. The identity has p equal to zero.

[Proof of the response, the upper bound, and the required departure from one-way support](PROOF.md)

There are two checks against previous work. The skew term coincides with a term of the [previous pulled-back observable](https://github.com/proteinfoldingengine/WetLabEngine/blob/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_relational_consequences/REAL.md) up to a factor of i and sign. The same U also follows by extending the overlap of two [archived lifts](https://github.com/proteinfoldingengine/WetLabEngine/blob/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/stock/reversible.py#L35-L62) by identity on its kernel. These are matrix identities. Physically running the larger lifts would use extra space. The direct nine-dimensional example runs neither lift. The archived terminal comparator W alone fixes the five unresolved blank inputs.

## A separate check of the original cover statistic

The two-leaf cover is always one without complete resolution. The [existing three-leaf star](https://github.com/proteinfoldingengine/WetLabEngine/blob/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_relational_consequences/STAR.md) permits a cover change while a leaf remains shared. Applying the same normalized exchange construction within its own fixed 27 chart directions gives probabilities **5/8 versus 3/8** of needing both holders, starting from a matched pure pair with initial cover one. This is a second fixed-size model. No third leaf was added to the nine-dimensional experiment.

[Construction and exact cover calculation](COVER.md)

## Boundary and next investigation

These are mathematical differences in existing state variables. Neither a hardware readout nor a native physical cause of mixing is established. The chart rules alone permit the identity. The next source test is whether any inherited operation coherently relates the all-shared state and the equal sum of the single duplicates, with a nonzero matrix element and no extra record. Such an operation must explain the reverse and cross-chart contributions, not just the existence of the four forward edges.

## Replay

Run in this directory with the sibling pinned sources. Tested on Python 3.12 and NumPy 2.3.5. The nine-state script verifies the inherited source blobs, compares the two matrix constructions and checks 300 seeded symmetric controls.

~~~bash
set -eo pipefail
for name in unresolved cover
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

[Nine-state code](unresolved.py) · [Output](unresolved.txt) · [Cover code](cover.py) · [Output](cover.txt)
