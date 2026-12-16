# Can one record condition another in a stationary structure?

Genesis Pin · 15 December 2026 · For independent review · Physical bridge NOT_DERIVED

**Yes for a necessary condition on a possible consequence. No implication of a physical event or a causal direction follows.** A record can determine whether an admissible change in a different record would matter, even in a global state invariant under every unitary on the chosen finite space. No time, path ordering or Hamiltonian is needed for this conditional statement.

The [previous twenty cases](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cce0d93cb482f4882621176db26fbd4873fd4fe/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_stationarity/README.md) all admitted stationarity. Here we use the [existing chart rules](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cce0d93cb482f4882621176db26fbd4873fd4fe/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L5-L28) to ask what is already determined within a stationary description. The tree, division into holder rows, ancestor closure, fixed union and definition of a minimum cover remain inherited premises. The argument does not recover these from abstract distinguishability.

## A four-configuration example without a chosen order

Take the tree behind IDs 09 and 10. Root 0 has children 1 and 2, with 3 under 1 and 4 under 2. Consider the sector where row A uniquely holds leaf 3 and row B uniquely holds leaf 4. Ancestor closure forces A to include 013 and B to include 024. There are exactly two free bits.

- X is 1 if A lacks vertex 2.
- Y is 1 if B lacks vertex 1.

The root needs two rows to cover its children precisely when neither row contains both. Each lower parent has only one child. Hence the **existing** global cover number satisfies

$$
h=1+XY .
$$

This uses only the current membership relation. X and Y indicate absence, without implying a withdrawal occurred in the past.

| A | B | X | Y | h | If the existing rule tests a withdrawal |
|---|---|---:|---:|---:|---|
| 0123 | 0124 | 0 | 0 | 1 | Either legal withdrawal is quiet |
| 0123 | 024 | 0 | 1 | 1 | Only A can withdraw, and that withdrawal triggers |
| 013 | 0124 | 1 | 0 | 1 | Only B can withdraw, and that withdrawal triggers |
| 013 | 024 | 1 | 1 | 2 | No legal withdrawal |

The first two rows of the table have **identical A, identical initial h, and the same legal test on A**. The status of B alone changes its consequence. Whenever X is zero, A's withdrawal of 2 is legal and its trigger equals Y. Whenever Y is zero, B's withdrawal of 1 is legal and its trigger equals X. These are counterfactual identities. The calculation exhausts all legal tests, without selecting which one executes.

The conditional effect is reciprocal even though the values of X and Y are independently specifiable. The static mixed difference of h is $2-1-1+1=1$. This gives a joint condition that cannot be represented as a sum of separate functions of the two records. Both orders reach the same chart. Exchanging the two rows and the two tree branches swaps X and Y and preserves the relation. On this symmetric sector the relation cannot intrinsically choose an ordered pair of distinct roles.

## Stationarity and the operational boundary

Represent the four charts as orthogonal kets. On this subspace the diagonal projector for cover two is exactly $P_X P_Y$. The two predicates for the existence of a triggering edit in A or B are $(I-P_X)P_Y$ and $P_X(I-P_Y)$. These follow by enumerating the stock tests. This is an operator identity on the sector, so no probability model or physical interaction is needed to infer the dependency. When conditioning on an event its probability must be nonzero.

**No specified evolution.** There are 25 valid ordered, full-union two-row charts on this tree. On their Hilbert space and any finite k-dimensional auxiliary, the density operator $I/(25k)$ is invariant under every unitary of that closed space. The displayed sector has weight 4/25. Its conditional state on the chart is $I_4/4$. X and Y are then independent fair bits. Nevertheless, with A's test legal, its trigger probability conditional on Y changes from 0 to 1. This is the truth of a chart predicate, not a probability that an edit occurs. The uniform state is an existence witness, not a proposed law or a choice of blank auxiliary. Projecting onto the sector is an analytical restriction, not a claim of an implemented measurement or sector conservation.

**A pure-state control with a blank.** Use the [previous nontrivial reversible control](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cce0d93cb482f4882621176db26fbd4873fd4fe/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_stationarity/README.md) that acts on duplicated global leaves. No global leaf is duplicated in the four configurations. Every vector on this sector with the blank tag is fixed pointwise, while the control acts on nine other inputs of the same tree. In bit order XY consider

$$
\Phi=(|00\rangle+|11\rangle)/\sqrt2,\qquad
\Psi=(|01\rangle+|10\rangle)/\sqrt2 .
$$

Both are stationary under that example control and invariant under the row-and-branch exchange. Each individual row has the same state $I_2/2$ on its two alternatives. The probability of cover two is 1/2 on Φ and zero on Ψ. For Ψ every basis component has precisely one available edit and that edit would trigger. The state remains fixed. Those probabilities survive complete dephasing in the chart basis. The displayed dependency is relational but requires no quantum coherence. The specific control only checks compatibility with a nontrivial fixed operator. It is unnecessary for the chart theorem.

A conditional response does not transmit information by itself. A physical system reading only A cannot learn the value of Y from identical A inputs. The stock function uses the joint chart. A physical realization still has to explain access to the relevant relation and why anything acts. These tests concern logical dependence, not a clock-conditioned history or emergence of time.

## Beyond the example

The [general proof](SQUARES.md) constructs a four-chart comparison around every triggered atomic withdrawal, using another row already holding the same vertex. On each comparison the local minimum cover has the exact form $\tau=\tau_0+XY$. The two edits occur in different rows. The source data can determine whether another record is essential to a possible consequence without selecting a physical direction.

| Replay through five vertices | Result |
|---|---:|
| Source charts | 3,522 |
| Accepted withdrawals | 19,995 |
| True triggers | 4,111 |
| True triggers raising global h | 4,090 |
| Trigger and alternative-holder comparisons checked | 5,693 |
| Previously isolated sources | 20 |
| Tested withdrawals on those sources | 22 |

The 20 supply 22 cases of the same local edit changing from consequential to quiet by varying one other row and keeping the initial global and local cover numbers fixed. For 20 edits the contrast needs one extra membership in that other row. In IDs 15 and 16 the contrast needs two. Those original configurations are therefore not themselves the single-edit middle corners of the constructed comparisons. The proof identifies the two-context condition precisely.

## Reproduction

From this directory on the pinned branch, with Python 3.12, NumPy 2.3.5 and assertions enabled, run

~~~bash
set -eo pipefail
for name in square stationary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

[All-source test](square.py) · [All 22 comparisons](square.txt) · [Stationarity and conditional effects](stationary.py) · [Output](stationary.txt)

The scripts load sibling directories kl_stationarity and kl_leaf_access, verify the inherited source blobs and compare the prior audit byte for byte. All labels and enlargements are mathematical probes. There is no claim that a chart generates its own extension, evaluates its own predicate or enacts a move.
