# STAR-192 · Does the unique edit have to happen?

**No.** The restricted star specifies admissible configurations and which distinct configurations are neighbors. It supplies no requirement to traverse an edge. The identity is a stationary assignment, not a one-bit edge. Requiring an edge at every step would add the premise under investigation.

## Domain and corrected count

As in [the original scope](../../../COUPLED_C3_STAR_CARRIER_SCOPE.md), take four indexed nonempty subsets of four labels, minimum hitting size three or four. One edit toggles one membership. We test deterministic choices respecting independent permutations of rows and labels. This symmetry test is a restriction on candidate rules. The stationary counterexample also works without it.

Of 2,976 states with 20,928 directed edits, 192 have exactly one neighbor fixed by all symmetries that preserve the source. Those choices are mutual. The other legal edits are not individually distinguished. For a source x and target y, extending x to y by relabeling is well-defined precisely when the stabilizer of x is contained in that of y. It is injective on that orbit precisely when they are equal. If we FIRST filter for equal stabilizers, **768** states have one remaining neighbor. This different criterion must not be called the 192 count. Every bare toggle can of course be undone.

## Classification without a one-edit premise on the output

Up to relabeling, the family consists of the two ordered tuples

- A = ({a},{b},{c},{a,b,c})
- B = ({a},{b},{c},{a,b,c,d}).

There are four choices of the large row and 24 ordered assignments to the other rows per type. The three singletons require three hits. Simultaneously permuting them and their labels fixes the input, so only the large row and the remaining label d are individually fixed. Their intersection is the unique invariant toggle. Exhaustive enumeration checks the converse.

Both types have the same stabilizer H of order six. In the 192-state family the only H-fixed outputs are A and B. The large row must be fixed, the three singleton labels must move with their rows, and the only permutation commuting with every permutation of three objects is the identity. Thus each of the two input orbits independently chooses A or B at its representative. Of the four equivariant self-maps, two collapse each pair onto one endpoint. The two bijections are identity and simultaneous exchange of all 96 pairs. This classifies maps on the family only. Both bijections extend to all admitted states by fixing the complement. Both preserve global state identity in the sense of invertibility. Neither asserts a physical evolution. Even without locality, if one additionally demands a nonidentity equivariant bijection of this family, every pair must swap. That demand excludes stasis by hand.

## Reproduction

Run `python verify.py` with Python 3.10 or later and compare with [the output](REPLAY.txt). The first histogram counts fixed neighbors, the second counts equal-stabilizer neighbors. The script generates orbits, compares the mutually unique subset with the explicit family, and enumerates all possible equivariant outputs on it. The finite illustration supplies no native choice of rows, labels, symmetry, interaction or time. No historical source credit changes.
