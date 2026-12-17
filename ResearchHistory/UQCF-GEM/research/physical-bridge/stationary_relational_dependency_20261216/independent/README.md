# Does one unavoidable collective constraint require another?

UQCF-GEM · Revision 26 mathematical follow-up · December 17, 2026, Arizona  
[Proof and exact rank certificate](PROOF.md) · [Code](check.py) · [Output](results.txt) · [Previous collective test](../collective/README.md)

**No universal second requirement follows.** A single rule can nevertheless force several independently testable relations. The number depends on the structure of the alternatives. In the previous 33-site family one weighted rule has exactly **46 linearly independent consequences expressed as affine equations on pair separations**, counting the original equation. In an equally collective comparison family the corresponding number is exactly one.

## Which meaning of independence?

* **An independent physical postulate** would further reduce the set of possible configurations. Something that already follows from the first rule and the fixed background cannot do that.
* **An independent equation** can test a different combination of quantities. Two equations are linearly independent when neither is a scalar multiple of the other. The full set here is independent in the stronger sense that no equation is a linear combination of the rest.
* **A distinguishable consequence** can separate alternatives that the original aggregate alone fails to tell apart. A condition that is true for all allowed states cannot distinguish those states by its truth value. Its internal terms can still vary together in a constrained way.

We use static sets of admissible alternatives. There is no assumed observer, operation, preparation procedure or ordering in time.

## The smallest control used here

Divide five otherwise interchangeable elements into two nonempty unordered groups. Require two in one and three in the other. No participant or pair is singled out. Every possible pair occurs both together and apart. Exactly six pairs cross the division.

This is the only nontrivial restriction on a single division that respects all permutations, up to logical equivalence. The only other shape is one plus four. Even if every pair is tracked separately, the ten possible two-plus-three assignments satisfy just **one** independent affine equality on their ten pair-separation indicators. All six crossing pairs are required collectively and none is individually fixed.

The choice of five elements exhibits a counterexample to necessity. It is not a proposed fundamental size. The proof covers an infinite family. An even more general argument uses only the distinction between allowed and excluded possibilities, with no constituent list at all.

## What the earlier 33-site example actually contains

For this calculation erase the quantum states, numerical weights, original ordering and group names. Retain the complete collection of [6,585 compatible two-group assignments](../total/SITES.md) and which occurrences refer to the same element across those assignments. Each assignment is counted once. No probabilities on assignments are used.

The data recover a unique positive list of relative weights, up to overall scale and relabeling. In primitive integer units it is the set of squares from 1 through 33 squared. Each smaller group sums to 1,496. These values are recovered by solving for every possible constant weighted sum, without entering the old weights into that calculation.

| Restrictions on the 528 pair-separation indicators | Independent equations |
| --- | ---: |
| Weighted sum over all separated pairs | 1 |
| Pairs too heavy to belong together on the smaller side | 38 |
| Other pairs that cannot be completed on that side | 6 |
| A further condition on odd weights when the largest is present | 1 |
| **Total** | **46** |

The last condition is particularly useful. In every assignment where the element of largest recovered weight belongs to the smaller group, exactly three other elements of odd weight must accompany it. The data contain 61 such assignments. The total is fixed while the companions vary. No particular pair is forced to stay together or apart across the full family.

**Scope.** The assignment family was originally obtained using the two-group quantum model and its benchmark site probabilities. Removing the labels and recovering the weights shows where that information is encoded. It does not derive the assignment family from information alone. The 46 equations are consequences for partitions. They are not 46 new quantum laws or 46 successive physical events.

## Implication for the Genesis Pin

A collective relationship can constrain other combinations of distinctions without an activation command. The crucial ingredient in the example is the structure of the possible combinations. Interchangeable alternatives can stop at one equation. Unequal weights and the requirement of a consistent division can force many additional equations. This evidence does not explain the origin of those differences or require an interaction.

A useful next question is whether any of the additional equations remain necessary when the original compatibility family itself is allowed to vary, retaining only the distinctions justified by the underlying physical model.

## Verification

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` in this directory using Python 3.10+ and the standard library. Keep the sibling folders `collective`, `total` and their [listed dependencies](../total/README.md). The program pins and replays the prior checks, tests 12 comparison families and proves the two rank bounds with exact integer arithmetic. Independent scientific review is pending.
