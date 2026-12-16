# Does global preservation determine how much the records overlap?

Genesis Pin · 15 December 2026 · Draft for independent review · Physical bridge NOT_DERIVED

**Sometimes it fixes the overlap exactly. Global preservation alone supplies a cancellation condition.** The permitted outcomes, the available record space and the symmetry determine whether that condition forces a particular overlap. This study separates alternative routes into the same outcome from alternative outcomes of the same input.

## Main findings

| Model and premises | Forced consequence |
|---|---|
| Distinct source records with exactly one shared outcome | Their residual records there are orthogonal. |
| All 16 two-order squares in the earlier 25-chart model, with each step implemented isometrically on the relevant records | The two orders leave orthogonal records at their first reunion. Even equal route phases cannot change that result. |
| Two-leaf terminal model with a blank and two further record dimensions, all single-duplicate options positive | A sum rule forces some nonzero overlap, even without symmetry. |
| Same three dimensions, ordinary exchange symmetry on the complete map | Every active single-versus-double duplicate comparison at a shared terminal has normalized overlap magnitude $1/\sqrt2$. No numerical amplitude or phase is chosen to derive it. |
| Same balanced probabilities and symmetry, one extra invariant record direction | The same magnitude can range continuously from zero to $1/\sqrt2$. |
| Four departures of one central chart, three receipt dimensions | Some pair of outgoing receipts must overlap by at least $1/3$ in magnitude. The particular pair is not fixed in general. |

The two-leaf chart and the 25-chart tree use **different** support rules. In particular an isometry directly to terminal outcomes need not decompose into individual forward withdrawals. We did not assume that one of these implementations is the fundamental dynamics.

## What quantum preservation requires

Write a possible isometry of orthogonal chart inputs as

$$
V|i\rangle=\sum_t |t\rangle|r_{ti}\rangle,
\qquad \|r_{ti}\|^2=p_{ti}.
$$

The unnormalized vectors include all residual degrees of freedom. For two different inputs the exact constraint is

$$
\sum_t \langle r_{ti}|r_{tj}\rangle=0 .
$$

At a shared outcome define the normalized overlap magnitude $\gamma_{t,ij}=|\langle r_{ti}|r_{tj}\rangle|/\sqrt{p_{ti}p_{tj}}$. Values zero and one mean orthogonal and parallel records respectively. It is undefined for zero probability. Multiple shared outcomes allow cancellation, while a single shared outcome forces zero. For one input and different t the full alternatives are already orthogonal by the chart factor. Their residual records need not be orthogonal.

In general the endpoint Gram matrices $G_t$ are positive semidefinite, have diagonal $p_{ti}$, rank at most the record dimension, and sum to the identity. Conversely any such family gives an isometry by factoring each matrix into vectors in the same record space. This is a characterization before any symmetry constraints. The relative orientation of vectors at different endpoints is additional freedom. For background see [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227) and [Englert on which-way information and visibility](https://doi.org/10.1103/PhysRevLett.77.2154).

The [prior two-source bound](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759254773) permits zero overlap with ample records. The new result imposes **all nine input columns simultaneously** and tests what happens when the actual modeled record space is saturated.

## Why a nonzero overlap can become compulsory

The [archived two-leaf correction](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L78) sends inputs to four terminal charts. Digits 1 and 2 indicate the holder of a leaf, and 3 indicates both. Consider terminal 11. It receives 11 itself, two single-duplicate sources 31 and 13, and the double duplicate 33.

At that terminal the first three sources must leave mutually orthogonal records. With three available dimensions they fill the space. The record from 33 must be orthogonal to the blank used by 11. It is therefore entirely within the plane spanned by the two other records. Leaf exchange interchanges those two directions and fixes 33. The normalized squared projections are equal and sum to one. Each is $1/2$. A combined holder and leaf exchange gives the corresponding result at split terminals.

The [full proof](TERMINAL.md) gives the asymmetric sum rule, the probability constraints and an explicit fourth-direction control. The [earlier archive replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/e4e4fac4256223dc59420d49d4a260863aec7f4f/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_reciprocal_influence/receipts.txt) already reported these absolute overlaps for two particular balanced maps. This result explains what forces them across the entire class.

### A consequence for the existing cover

At balance the single-duplicate inputs have probability 1/2 on either legal terminal and 33 has probability 1/4 on each. The existing cover separates 11,22 from 12,21. With the three-dimensional record and both symmetries, the largest cover probability difference for phase-aligned opposite superpositions of **31 and 33** is exactly 1/2. With no symmetry or capacity constraint the [previous bound](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759254773) allowed up to $1/\sqrt2$.

For the equal sum of the four single-duplicate inputs versus 33, a matched relative phase gives cover probabilities **one and zero**. The fixed three-dimensional model forces this capability. It supplies neither the preparation nor the alignment. A real archived balanced map already realizes the contrast with the ordinary plus and minus inputs. Changing the phase can make this particular read blind to those fixed signs.

| Balanced model | Normalized single-double overlap | Best collective cover probability gap |
|---|---:|---:|
| Three dimensions, symmetric | 0.707107 | 1 |
| Four dimensions, half the original overlap | 0.353553 | 0.5 |
| Four dimensions, orthogonal record of the double duplicate | 0 | 0 |

The model always preserves global distinguishability. The receipt dimension is inherited from the archived example, not deduced as a universal capacity. Four dimensions allow every intermediate value in this table with exactly the same chart probabilities.

## Consequence for the earlier path phases

The [phase study](https://github.com/proteinfoldingengine/WetLabEngine/tree/e4e4fac4256223dc59420d49d4a260863aec7f4f/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_transformation_phases) found eight symmetry-fixed comparisons and two free loop phases. On this graph distinct one-step parents share at most one output. If one implements a square as two individually information-preserving steps, its distinct intermediate parents therefore leave orthogonal residual records at their common child. A chart probability there has no interference term between those two histories when the records are ignored. This applies even to the eight phase-matched cases. It does not imply blindness of every joint test, or of a different channel acting directly on the larger reachable sets.

[Proof, 25-chart counts and sharp outgoing bounds](GRID.md) · [Script](grid.py) · [Output](grid.txt)

## Scope and next test

An isometry here is a consistency test. It is neither an activation mechanism nor a derivation that a physical event occurs. No physical timing is used in the terminal result. The two-step claim is conditional on an implementation through individually represented intermediate charts. Merely drawing a path cannot establish that implementation. This result does not identify atomic membership withdrawal with the classical P1 grade push, resolve the [receiver objection](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7758930535), or supply an external phase standard.

The next question is whether the existing informational structure itself excludes an additional symmetry-compatible record direction for the double duplicate. The sum rule locates precisely what must be excluded. Without this restriction the overlap may vanish.

## Reproduction

The scripts use the pinned sibling directories. Tested with Python 3.12 and NumPy 2.3.5. The first replays the archived correction and verifies both stock source blobs. The second reconstructs the prior graph from the stock withdrawal rule.

~~~bash
set -eo pipefail
for name in terminal grid
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

[Terminal script](terminal.py) · [Terminal output](terminal.txt) · [Grid script](grid.py) · [Grid output](grid.txt)
