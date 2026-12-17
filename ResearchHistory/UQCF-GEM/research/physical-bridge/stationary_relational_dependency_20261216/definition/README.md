# Does an identifiable relationship have to retain what distinguishes it?

UQCF-GEM · Revision 26 mathematical follow-up · December 17, 2026, Arizona  
[Identification theorem](IDENTIFICATION.md) · [Two overlapping quantum rules](EXAMPLE.md) · [33-site calculation](SITES.md) · [Code](check.py) · [Results](results.txt)

**No in general. There is a precise conditional yes.** A relationship can be singled out in a network and be indispensable to its consistency while some of its standalone alternatives disappear. If the whole set of joint possibilities must uniquely determine the local rules, every direction defining each rule must survive in the span of the possibilities. Even then a distinction identified by the rule itself can have exactly the same value in every joint state.

## What “preserve” can mean without time

The test compares a relationship considered on its own with that same restriction considered alongside another. No chronological order, measurement, interaction, persistent carrier or actual occupation is assumed.

| Question | Result |
| --- | --- |
| Can the rule be located from the network, and would removing it change the possibilities? | Yes, even when a local alternative has disappeared. |
| Can the original local rules be inferred uniquely from the complete joint solution space? | If so, their entire local vector spans must be present across the solutions. |
| Must a comparison singled out by a recovered rule still distinguish possible states? | No. A comparison ranging from zero to one in isolation can become constant. |
| Does preservation of every global inner product force local distinguishability? | No. An isometry between equal-sized joint spaces can coexist with different local capacities. |
| Can the requirement of unique inference itself exclude independence? | Yes for some pairs of rules. Other uniquely inferable pairs still permit independence. |

These tests assume finite-dimensional complex quantum theory and a specified division into the private systems A and B and their common system S. A bare vector space with no such structure does not identify a physical division. The inference theorem permits all subspaces as competing local rules on these factors, with no preassigned local dimensions.

## The central example

Two local rules separately permit independence. The left rule has three product directions. Two attach to orthogonal private directions. The third is the only one whose private direction overlaps both others. This property identifies a particular alternative from the structure of the left rule, without an externally named comparison axis.

Consider the weight p of the corresponding direction of S. The two arrangements below have exactly the same left rule. The right rule has the same standalone geometry in two different relative identifications of S. Neither identification is asserted to occur physically.

| Result | First identification | Second identification |
| --- | ---: | ---: |
| Dimensions of the recovered local spans | 3 and 4 | 3 and 4 |
| Dimension of the global solution space | 2 | 2 |
| Local rules uniquely inferred | Both | Both |
| Both links informative in every allowed state | Yes | Yes |
| Range of p | 25/662 to 1225/1262 | 1/2 to 1/2 |
| Independent real directions of variation in the state of S | 3 | 2 |

In isolation p ranges from zero to one. In the second arrangement p is fixed even for mixtures and coherent superpositions. There are two orthogonal global alternatives whose entire S marginals coincide. Other distinctions still affect S. This example separates the information identifying a rule from the information a particular feature of that rule carries about the actual alternative.

**A positive result for the Genesis Pin.** In this example, every relative identification that leaves the original right rule fully recoverable forces both links to carry information. This includes all unitary identifications, subject to that condition. An identification permitting a product instead loses part of the right rule. No numerical strength of correlation or particular global state has to be postulated. [The derivation](EXAMPLE.md) also gives a control where unique recovery leaves independence possible. The implication depends on the local geometry.

## What changed from the last investigation?

The [previous bound](../origin/BOUND.md) counted how many directions the common system could retain when the local relationships separately allowed independence. We now have a reason why all the directions might matter. If a direction disappears from every joint possibility, deleting it from the local description leaves exactly the same solutions. The larger original rule can no longer be inferred uniquely from them.

There is also a limit to this argument. In the unrestricted class of competing subspaces, **the previous maximum of $(c-1)(d-1)+2$ shared directions cannot coexist with unique inference of both original rules**. At that maximum all local directions are represented, yet the rules can be enlarged without changing the joint space. The new example achieves compulsory dependence below the maximum and admits more than one global alternative. The previous bound remains valid. [See the inverse calculation](IDENTIFICATION.md).

## What happens on the actual sites?

In the [33-site control](SITES.md) the central match on sites 8 and 9 remains identifiable from the network and deleting it doubles the number of independent global directions. Yet its own nonvacuum alternative disappears. Two comparison spaces on the same sites have four global directions each. This control changes two other constraints. In the unmodified model the central match retains both directions. Neither version establishes that nature selects a particular assembly.

For the proposed law, the remaining issue is whether physically existing relationships must be inferable from the complete joint possibilities alone. If a relationship can instead be specified by an additional rule outside that set, the argument for forced retention no longer goes through. The results address static consistency. They supply no onset of interaction.

## Verification

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` in this directory using Python 3.10+ and the standard library. Keep [sites.py](sites.py) and the sibling folders listed by the [parent test](../origin/README.md), including `origin` itself. The script verifies the preceding check and output by SHA-256 and replays the earlier tests. New checks use rational arithmetic. They test the examples and controls. The proofs cover the continuous families. These are mathematical results within the model, pending independent scientific review.
