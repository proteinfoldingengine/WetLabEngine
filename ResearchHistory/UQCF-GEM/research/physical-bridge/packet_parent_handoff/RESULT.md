# What can the packet know before its child write?

In the archived v16.54 single M1 packet, the instruction deciding whether to attempt a write reads the marker in the entry row. The primitive then checks whether the addressed row currently holds the outgoing label. Neither instruction uses a parent map. In v16.52 the recursive normalizer already has a tree when it reads the parent's currently held labels and constructs the child's input. PR #237 verified that this read can change delivery.

## Replay

We ran the archived family dispatcher with pair (0,1) on both sibling presentations. An unobserved run and a read-only observed run produced identical full records for each preparation. The Python frames observed while the packet was active were Path.packet, Path.toggle and the Path.last property. In the diagnostic run we deliberately removed label 0 at site 1 immediately after the stock primitive added it. In both original sibling presentations the packet went on to add 0 to the marked child. Among the ten tested assignments of the five leaves, only the original assignment fit the initial holdings for each original presentation. The loss preserved containment until the child write.

## The same write on two compatible trees

A pair of constructed controls asks whether a different calculation using only this packet's data could always tell when the write would violate parent support. Both controls give the opposite parent all four labels and change leaf 5 from {1} to {3}. Within each sibling presentation we run the packet once per arm and score that one trace against alternative parent maps. The two maps have the same root, internal sites and ordered row identities. They differ in whether the marked child or leaf 5 belongs to site 1. No map is passed to M1.

| Marked child | Leaves under site 1 on map A | Leaves under site 1 on map B | Write of 0 on A | Same write on B |
| --- | --- | --- | --- | --- |
| 3 | 3, 4 | 4, 5 | Breaks containment | Preserves containment |
| 4 | 3, 4 | 3, 5 | Breaks containment | Preserves containment |

In each modified presentation three of ten maps fit every state through the instant before the child gains 0. Two of the three fail at that write and one survives the complete run. For the displayed pair, the entire packet history, scan position, addressed child and supplied loss are identical. Any deterministic function of those identical inputs returns the same decision. It therefore cannot exactly classify the write for both given maps. A conservative pause on both would be possible. This argument is about parent-specific classification when a particular map governs admissibility. A theory that updates the set of compatible maps after the write asks a different question.

## Where the next candidate sits

The v16.54 M9 native caller has a concrete parent/child map and a conditional call to the v16.53 clearance rule. In mechanisms.native it first finishes guards(parentcase), then iterates through consecutive states in that returned path. For a planned deletion whose label is still in use by a child below the addressed site, it invokes clear_role before applying the planned deletion to the nested state. This is a genuine conditional action in the nested replay. Its stock source supplies neither a callback inside the running M1 packet nor a read of the eight-site leaf's parent immediately before the M1 gain. This M9 statement comes from source inspection. The executable controls here ran M1.

The open question is whether an inherited operation can carry or derive the governing parent relation at the pending child write. The original preparation alone does not prove that a new state variable is required. Its holdings select one map within the tested shape. The constructed pair establishes the limit of a holdings-only classifier over both preparations and maps.

## Reproduction and scope

Run `python -B replay.py /path/to/v16.54-parent-support-connectivity` at archive commit 63bdb1e6c38b13385213e3003b1415374914afb4 and compare stdout with result.json. The study tests edgewise containment, nonempty rows and root-held roles in one eight-site shape. It does not test every admissibility condition of the recursive normalizer. The tree alternatives are supplied for scoring and the parent loss is an external diagnostic intervention. No physical time, spontaneous loss, or autonomous repair follows from these tests.
