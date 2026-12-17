# Does preservation force consistency across relationships?

UQCF-GEM · December 17, 2026 · Mathematical follow-up  
[Proofs](PROOF.md) · [Code](check.py) · [Exact output](results.txt) · [Previous identity test](../criterion/README.md)

**Preserving a difference is weaker than preserving which alternative corresponds to which across every relationship.** Even perfect one-to-one correspondence on every link can fail to support a single global identification. The failure can itself be a property of the whole structure that survives all local renamings.

Here preservation means no merging of the two alternatives in any participating relationship. This static requirement is stronger than mere retention of a distinction somewhere. If preservation already means agreement on every comparison across contexts, that agreement is part of the premise.

## Two controls

**Keep the endpoints fixed.** In one context A and B agree and C differs. In another B and C agree and A differs. Both preserve A versus C. Both are internally consistent. No single equivalence reproduces both full classifications. The joint description can keep all three distinct and retain both context-specific classifications. If only positive differences must survive, keeping all three apart is allowed. This control grants shared endpoints to show that even shared reference does not suffice.

**Remove fixed identities across contexts.** Give each of three contexts two alternatives. Each pair of contexts has a one-to-one correspondence. In temporary local names two correspondences match like names and the third exchanges them. Every edge and every composition keeps the two alternatives distinct. Yet the direct correspondence between two contexts disagrees with the indirect one. Exchanging the names anywhere changes two incident signs, preserving the odd parity of the loop.

This is a static diagram of possible comparisons. No sequence occurs physically. The diagram exists consistently as a family of relations. Reading all edges as literal identity would make it inadmissible. If one instead treats edges as simultaneous requirements on a single selected alternative per context, the odd triangle has no solution. Neither interpretation produces a forced event.

## Test results

Exhaustive enumeration covers indexed connected simple graphs with two to five contexts and every binary bijection on every edge.

| Contexts | Graphs | Assignments | Common identification | Obstruction |
|---|---:|---:|---:|---:|
| 2 | 1 | 2 | 2 | 0 |
| 3 | 4 | 20 | 16 | 4 |
| 4 | 38 | 624 | 304 | 320 |
| 5 | 728 | 55,248 | 11,648 | 43,600 |
| Total | 771 | 55,894 | 11,970 | 43,924 |

These are counts of mathematical models, without physical probabilities. A control with three alternatives separates the existence of one consistent choice from identification of all alternatives. Of 216 triangles, 108 admit exactly one consistent choice and fail full identification.

## Implication for the Genesis Pin

A pattern of correspondences can encode a collective distinction even when every individual link has exactly the same local structure up to renaming. For a binary triangle the two possible collective classes differ by a single parity. Removing any link erases the obstruction. This gives a precise example of a global distinction that survives without an absolute local naming convention.

The correspondences and their overlap pattern were supplied for the counterexample. Preservation fixes neither their existence nor the parity. The previous identity equations still apply under their stated conditions. This investigation supplies no law requiring globally aligned identities, reorganization or a physical response.

A next test can ask whether the two parity classes impose different constraints on a further relationship defined entirely by the existing structure, while allowing both classes and requiring no globally selected alternative.

Run `python3 -B check.py` here with Python 3.10 or newer. The script first reproduces the preceding criterion investigation.
