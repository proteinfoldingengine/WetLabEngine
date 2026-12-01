# The holdings determine the unordered tree and leave two possible receiving tips

For the nine physical rows of #212, erase the edges, the ordering of all children and the order of the six labels. Within the inherited class of rooted trees of internal arity two or three, the holdings uniquely recover the indexed parent map. They determine which two tips descend from the source. Even conditioning on the original worker executing the sole legal cut as its first primitive before its first ternary anchor, either tip can receive and retain the source label. The two possibilities are interchanged by a symmetry of the entire input.

## Reconstruction from rows

| Physical site | Initial holdings |
| --- | --- |
| 0 (root) | 0,1,2,3,4,5 |
| 1 | 3 |
| 2 | 0,1,2 |
| 3 | 0 |
| 4 | 1 |
| 5 | 4,5 |
| 6,7 | 4 at each |
| 8 | 5 |

Each child's holdings must be contained in its parent's. Sites 1, 2 and 5 can attach only to 0. Together they exhaust the root's capacity. Sites 3 and 4 must consequently attach to 2. Site 8 attaches to 5. Sites 6 and 7 could contain one another, but either would then have just one child: no other row can attach below a singleton holding only 4. Unary internal sites are excluded. Thus both attach to 5. The indexed parent vector is (-1,0,0,2,2,0,5,5,5). The complete enumeration of acyclic parent maps agrees.

If internal degrees above three are allowed, while unary sites remain forbidden, the same rows admit exactly ten parent maps. Sites 3,4 either both attach to 2 or both attach to root; independently, zero, two or all three of 6,7,8 attach to 5, with the others at root. That gives 2 × 5 choices. The tree is inferred at fixed site identities, designated root, nesting law and bounded arity. This is an identifiability result for the prepared input. The stock worker still takes a tree and rank profile as arguments. [Inherited tree scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/e00fa4a119eb897cf5f6c6f2c16f87183e1fdf8b/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py#L1-L27)

## Which member of the pair receives label 2?

Run all 51,840 presentations (6 root orders × 2 binary orders × 6 ternary orders × 720 label orders) on the recovered topology. The first-edit cohort requires that the unchanged worker removes label 2 at site 2 as its first primitive and visits that binary source before entering the ternary branch. Its unique physical anchor there is label 4 at sites 6 and 7. The incoming physical label remains 2 in all comparisons.

| Label 2 at outer return in the first-edit cohort | Presentations |
| --- | ---: |
| Leaf 3 | 36 |
| Leaf 4 | 36 |
| Neither tip | 4,248 |
| Both tips | 0 |

All 72 positive receivers retain label 2 continuously from first acquisition through outer return. These are presentation counts, with no probability measure asserted.

**Independent count.** The leaf branch at 1 takes one canonical role, the binary branch at 2 takes two, and the ternary branch at 5 takes two. A first primitive at the source requires that its two original tip labels are already first and second in the local palette, in physical presentation order, followed by the surplus label 2. Otherwise the binary worker must first rearrange tip holdings. Half the root orders put the binary before the ternary, and one sixth of palette orders meet the local condition for a fixed binary order. Thus the cohort has 51,840/12 = 4,320 members. The two labels at the binary endpoint occupy the two canonical palette positions assigned to this child by the outer disjoint transport. With label 2 third or later in global order, the binary can retain it only if the simple leaf comes first, the binary comes second, and 2 is the third global label. In that case the first three global labels are exactly the two binary tip labels in tip order followed by 2. This gives 1 × 2 × 6 × 6 = 72 presentations, and the second binary tip receives it. The numerical check independently verifies uninterrupted retention; the spare label cannot enter the global slots before its own target slot is filled in this cohort. [Stock child normalization and disjoint transport](https://github.com/proteinfoldingengine/WetLabEngine/blob/e00fa4a119eb897cf5f6c6f2c16f87183e1fdf8b/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py#L99-L155)

**Symmetry control.** Swap physical tips 3 and 4 and simultaneously physical labels 0 and 1. The unordered tree, all holdings as a site–label incidence relation, the source incidence (2,2), and the anchor on 6,7 with label 4 are invariant under this joint permutation. The root, the order of the outer children, and the order of the ternary tips can stay fixed. The identity presentation delivers to 4; its symmetry mate delivers to 3. Both witnesses pass the archived independent verifier, have 43 edits and peak (1,1,1). Every physical edit in each of the 25,920 paired full paths is the image of the corresponding edit under the same permutation. This symmetry proves that no deterministic rule equivariant under these input symmetries can select one of the two individual tips from these data. It can identify their pair. If extra physical information distinguishes the two labels, that is a different input.

## Boundary and reproducibility

The reconstructed network narrows what is supplied in the #212 argument. It earns an unordered parent relation for this input under the inherited arity restriction. The invocation, ordering of transport and actual choice of a tip remain open. The first anchor reads label 4 in a disjoint branch; #212's admissible cancellation still reproduces the focal receiver holding history. This result adds no event-specific history reader and derives no physical access or geometry beyond the finite tree adjacency. [Earlier omission and history controls](https://github.com/proteinfoldingengine/WetLabEngine/pull/212) · [Prospective registration](https://github.com/proteinfoldingengine/WetLabEngine/blob/f10ac175693af1ba8d8dd01289c6c9d80d01f349/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_receiver_orbit/CONTRACT.md)

Run from this directory. The stock replay saves the complete primary outcome string (physical recipient, 0 for neither, dash outside the cohort; lexicographic order of outer, binary, ternary and palette permutations). It also records full-domain digests and both full focal edit words. Formulas independently reconstruct all terminal tip identities and cohort membership. Five data corruption controls must reject.

```sh
python3 -B replay.py > /tmp/orbit-paths.json && cmp paths.json /tmp/orbit-paths.json
python3 -B independent.py > /tmp/orbit-results.json && cmp results.json /tmp/orbit-results.json
```
