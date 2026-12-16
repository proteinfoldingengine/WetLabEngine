# Which relative phases does the chart fix?

Genesis Pin · 15 December 2026 · Research draft · Independent review requested · Physical bridge NOT_DERIVED

**The existing relationships determine some phase equalities under ordinary exchange symmetry. They leave two independent loop phases free on this chart.** Even globally reversible implementations with the same move probabilities can realize different values. The chart also does not guarantee coherent addition in the first place.

This tests the [previous record pair and graph matrix](https://github.com/proteinfoldingengine/WetLabEngine/tree/e1d5a2120cc0fe31e9733bc62197815cd969452d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_record_identity/). It separates three levels of the question.

1. The [existing atomic rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/e1d5a2120cc0fe31e9733bc62197815cd969452d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L24-L38) specifies legal edits and returns classical data. It provides no complex amplitudes. Its factor routine exhibits a sequence for a supplied endpoint.
2. To ask what symmetry would force, provisionally assign a nonzero scalar coefficient to every arrow. Relabeling the holders or branches acts by ordinary permutation with no extra phases. The phase count below uses no prescribed magnitudes. Neither projection onto this scalar representation nor positive support on all arrows is derived.
3. To test whether information preservation closes the freedom, construct isometries and compare invariants of their reduced channels. The common normalization and record convention are controls. They are not proposed physical laws.

## 1. A phase comparison that needs no external origin

For two legal orders from s to t via x or y, write $a_{xs}$ for the coefficient of the move from s to x. Compare

$$
W=\operatorname{phase}\left(\frac{a_{tx}a_{xs}}{a_{ty}a_{ys}}\right),\qquad
\operatorname{phase}(b)=b/|b|.
$$

Changing the phase convention of any chart cancels in this ratio. The calculation compares two possibilities. It assumes neither path actually happens. A loop here compares paths with common endpoints and involves no physical backward move. For standard graph phase counting see [Band, Berkolaiko and Weyand, §2](https://arxiv.org/pdf/1503.07245#page=4). Only the gauge argument is used.

An important qualification of the previous result follows. Conjugating the whole adjacency matrix by a diagonal unitary changed its response to **fixed** input states. That example left every W unchanged. It tested the alignment of the preparation with the matrix. The present test varies W itself.

## 2. Exact phase count from the stock chart

Use root 0 with children 1,2 and corresponding grandchildren 3,4. Each of two labeled rows contains the root and the ancestors of its entries. Together they cover the tree. On either branch the two holders' depths have five possible values, listed in coordinate order from −2 to 2.

$$
20\leftarrow21\leftarrow22\rightarrow12\rightarrow02 .
$$

Each arrow withdraws one membership. Taking the Cartesian product gives 25 charts, 40 directed arrows and 16 elementary squares. The branch coordinate's absolute value is the number of withdrawals from the fully duplicated branch. Its nonzero sign records which holder retains the leaf.

Without symmetry the underlying connected graph has $40-25+1=16$ independent cycle phases. These squares give them all. For instance, if all squares agree between two assignments, the ratio of assignments has identical products along any two directed paths from the center to the same chart. Adjacent exchanges of independent branch steps relate those paths. The common products give a vertex rephasing. The exact incidence rank is also 16.

Holder exchange negates both coordinates, and branch exchange interchanges them. Use horizontal-first divided by vertical-first in W.

| Starting absolute coordinates | Squares | Consequence under these permutations |
|---|---:|---|
| (0,0) or (1,1) | 8 | W = 1. An exchange fixes both endpoints and swaps the two routes. |
| (0,1) | 4 | One free phase for same leaf owner and one for split owners at the endpoint. |
| (1,0) | 4 | Inverses of the corresponding (0,1) phases. |

There are 10 edge orbits and 9 vertex orbits. The connected quotient leaves $10-(9-1)=2$ phases. Explicitly multiply only a global-leaf withdrawal made while the other coordinate has magnitude one by $z_T$ for leaves together or $z_S$ for leaves split in its output. Leave all other phase factors one. Each (0,1) square has exactly the indicated W. This realizes any two unit complex numbers with both symmetries intact, so no additional equation fixes them. A missing edge can make a ratio undefined. More general symmetry actions with extra phases or record matrices need a separate analysis.

**Example.** From (0,1) to (1,2), one order goes via (1,1), the other via (0,2). The first product has phase $z_T$, the second 1 in this construction. Taking $z_T=1$ or $-1$ reverses their relative sign with no change of legal moves or probabilities. Forcing the two orders to have equal phase on every square would set both parameters to one. Equality of final chart data alone does not imply this extra postulate.

[All 16 squares and exact ranks](graph.txt) · [Generator](graph.py)

## 3. Does global quantum preservation remove the choice?

No. [The channel proof](CHANNEL.md) constructs reversible extensions with a common three-dimensional receipt and proves that dimension is minimal for this all-edge one-step contract. Two distinct predecessor charts with the same output must leave orthogonal records there. Consequently their unconditioned chart probabilities cannot interfere at that endpoint. They may still contribute to other coherences.

We compared the chart channels after the receipt is ignored. A basis-independent quantity of the single channel changes even though every basis transition probability is fixed. It is the sum of sixth powers of the channel's singular values on operator space. No repeated physical uses or selected final chart enter the test.

| Together phase | Split phase | Sixth moment |
|---:|---:|---:|
| 0 | 0 | 166.540141481 |
| 0 | π | 165.221622962 |
| π | π | 164.495697037 |

Numbers use equal probabilities per available output including stay, solely for replay. The strict change from the positive case holds for arbitrary common positive weights under the same receipt convention. Retaining a separate orthogonal receipt for every distinct transition instead makes the reduced chart channel insensitive to all these phases. The inherited software receipt does not specify its physical quantum implementation.

[Exact rational replay](channel.txt) · [Script](channel.py)

## 4. What does this imply for the earlier identity question?

A conditional positive result is available. In the earlier unit-magnitude coherent matrix model, if both loop phases differ from one and from one another, the joint matrix distinguishes the two signs statistically for **every** alignment of their relative phase convention. The difference can move from its first moment to its second. Even there the loops alone cannot calibrate which input to call plus. The chart rules allow both phases to be one, and supply no physical read of that joint matrix.

[Proof, controls and scope](ALIGNMENT.md) · [Calculations](alignment.py) · [Output](alignment.txt)

## 5. Boundary and next test

The [latest P1 comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7758703264) notes that nested nearest-ancestor grade sums give the same final grades. That statement concerns a classical pushforward. Identifying it with equality of complex path products would add a phase law. The [accepted receiver review](https://github.com/proteinfoldingengine/WetLabEngine/blob/bed0f2b69fb5c271475aebb94242d6a631bbd1ad/ResearchHistory/UQCF-GEM/research/physical-bridge/p1_receiver_access_review/ACCEPTANCE.md) leaves event identification, physical access and preparation open.

The next decisive test is whether an existing operation fixes the **overlap of the actual records left by different alternatives**. If they are orthogonal and ignored, coherent cross terms disappear from the accessible probability. If they overlap, the overlap's phase must be included. Deriving that record structure could decide which, if any, of the mathematical phase freedoms can affect an inherited physical response.

## Replay

Keep the sibling directories kl_record_identity and kl_leaf_access. The scripts verify both inherited blobs. Tested on Python 3.12 and NumPy 2.3.5 with assertions enabled.

~~~bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1
for name in graph channel alignment
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~
