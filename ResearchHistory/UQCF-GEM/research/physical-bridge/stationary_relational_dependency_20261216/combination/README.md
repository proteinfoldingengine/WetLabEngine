# Does distinguishability constrain combination?

UQCF-GEM · Revision 26 mathematical follow-up · December 17, 2026  
[Proofs](PROOF.md) · [Verification](check.py) · [Results](results.txt) · [Previous test](../independent/README.md)

**Distinguishability alone leaves joint compatibility undetermined.** Even knowing every proper subset of the possible joint distinctions can leave the full combination rule unresolved. The result concerns logical possibility. Physical realizability remains open.

Consider three distinct relationships, each with two distinguishable alternatives. Allow all eight combinations in one model. In another, allow only 000, 011, 101 and 110. Every single relationship and every pair have exactly the same range in both models. Only the second model constrains the third alternative once the other two are specified. These examples test necessity. They assign no probabilities and propose no fundamental number of alternatives.

## What changes if the relationships share something?

If A overlaps B and B overlaps C, A and C may still be disjoint. For instance, take the three sets {u}, {u,v} and {v}. If A and B have the same value of one attribute, and B and C agree on that very attribute, A and C must agree. The shared middle item is present in both examples. **The meaning of agreement does the work.**

For equality, the three answers to “same?” can be 000, 100, 010, 001 or 111. Exactly two yes answers are impossible. This leaves every pair of answers individually unrestricted. A single consistency principle produces two linearly independent quadratic equations. No participants need privileged names. The premise that the comparisons express a common equality is additional structure, equivalent to allowing partitions into classes. If the compared items are already required to differ on this attribute, all answers are zero.

## Removing assumptions from the earlier benchmark

The table counts independent real coefficient vectors of identities in pair indicators after reducing squares. The last column includes affine equations.

| Admissible family on 33 items | Affine equations | Equations through degree two |
|---|---:|---:|
| Earlier 6,585 weighted divisions | 46 | Uncomputed here |
| Every nonempty two-part division | 0 | 98,208 |
| Equality with any number of classes | 0 | 10,912 |
| Arbitrary undirected links | 0 | 0 |

All 46 earlier affine equations disappear once the weighted restriction is removed. The two-part condition alone contributes 87,296 additional equations through degree two relative to unrestricted equality. These counts track pairs separately. They do not count laws.

If the whole equation must be unchanged under every renaming, unrestricted equality gives zero identities through degree two and exactly **two through degree three** for four or more items. One already enforces the entire consistency condition on binary answers. The other is linearly independent yet logically implied. For the earlier weighted divisions a separate test in the proof isolates exactly what a single division reveals once all participant names are removed.

## Implication for the Genesis Pin

A static restriction can arise before any interaction is specified. The unresolved step is to establish why distinct informational relationships must share a common criterion of identity. An intrinsic test should compare two candidate interpretations of the same structure, require invariance under all its symmetries, and check whether a nontransitive interpretation survives. Invariance alone allows both equality and overlap.

Run `python3 -B check.py` here in the repository with Python 3.10 or newer. The script replays the previous test, checks every graph on three through six items, and verifies the finite calculations. Large counts use proved formulas. No empirical or independent physical validation is claimed.

Background on the standard transitivity condition appears in [New Facets of the Clique Partitioning Polytope](https://www.lancaster.ac.uk/staff/letchfoa/articles/cpp-facets-rev.pdf).
