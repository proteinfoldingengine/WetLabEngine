# Does a distinction supply a common identity criterion?

UQCF-GEM · December 17, 2026 · Mathematical investigation  
[Proofs](PROOF.md) · [Verification](check.py) · [Output](results.txt) · [Previous investigation](../combination/README.md)

**No universal implication follows from the bare existence of distinctions.** Three different questions arise.

1. Can separate local distinctions identify one another? Two separate pairs of alternatives admit two possible one-to-one alignments. Exchanging the alternatives in only one pair preserves every local distinction and exchanges the alignments. Neither alignment is intrinsic.
2. Can an existing pattern of distinctions define a common identity? Yes, if the same alternatives can be referenced across comparisons. Treat two alternatives as interchangeable when replacing one with the other leaves every distinction unchanged. This criterion is derived from the pattern and respects every renaming.
3. Must this criterion reproduce precisely the original distinctions? Only under a specific additional condition called cotransitivity. Any existing distinction between A and C must extend to at least one distinction between A and B or B and C, for every B.

This last condition forces a collective consequence without identifying which pair supplies it. It is a standard axiom of [apartness](https://unimath.github.io/agda-unimath/foundation.apartness-relations.html). In classical two-valued logic it is equivalent here to transitivity of the complementary relation. Calling it a property of distinction cannot by itself derive the missing premise.

## Smallest failure and a physical control

Suppose A differs from C by the given test, while B differs from neither. The three relational profiles are distinct. A distinguishes C, B distinguishes nobody and C distinguishes A. The profile criterion separates all three. Alternatively one could group B with either endpoint if only the positive distinction must survive. If both negative answers are binding, no exact common equality is possible.

In quantum theory let A and C be the two computational basis states and B their equal positive superposition. Only A and C can be perfectly discriminated. All three states differ, and each pair can produce different outcome statistics. [IBM Quantum explains the perfect discrimination condition](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/quantum-circuits/limitations-on-quantum-information). The quantum example tests interpretation only. The abstract argument assumes no quantum encoding.

## Verification

Each row enumerates all symmetric, irreflexive distinction patterns on indexed alternatives. The final columns count what happens when we distinguish alternatives with different profiles.

| Items | Patterns | Unchanged | Changed, some ties remain | Changed, all distinct |
|---:|---:|---:|---:|---:|
| 3 | 8 | 5 | 0 | 3 |
| 4 | 64 | 15 | 18 | 31 |
| 5 | 1,024 | 52 | 385 | 587 |
| 6 | 32,768 | 203 | 11,090 | 21,475 |

Of 33,864 patterns, 275 already support exact identity. This counting measure carries no physical probability. The script checks the previous replay, the fixed point condition, stability under repetition, and the intersection of every family of consistent extensions. Run `python3 -B check.py` in this folder with Python 3.10 or later.

## Genesis Pin implication

The previous equality equations hold for profile identity. Applying them directly to the original relation requires justification. A static way to derive identity is available if substitution in all existing relational positions has physical meaning. Neither the availability of those positions across contexts nor a physical response to substitution has been derived. The next test is whether the native structure itself makes two different profiles physically inequivalent when exchanging the alternatives merely renames the whole structure.
