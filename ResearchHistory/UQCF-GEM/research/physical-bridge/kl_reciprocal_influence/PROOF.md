# How many extra moving directions allow circulation?

This is conditional on the [supplied two-leaf lift](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/stock/reversible.py#L18-L73). Its nine ready columns fix four terminal blank inputs and carry five nonterminal blank inputs P into five orthonormal nonblank terminal vectors Y. Write M for the nine outputs and U for the stock unitary swapping each P vector with its corresponding Y vector, fixing the rest. The proof applies to every real u,v with u²+v²=1 and to complex unitary extensions V of those columns on the same 27 dimensions commuting with the two stock swaps. The witnesses are real.

Partition all directions by number of duplicated leaves, including all tags. Let A be chart 33, B the four terminal charts and C the four one-duplicate charts. The dimensions are 3, 12, 12. Define

    F(i→j) = ‖Πⱼ V Πᵢ‖²_F
    J = F(A→B) − F(B→A).

Each source row and each destination column sums to the corresponding dimension. Thus J is also the signed excess B→C and C→A. These are subspace weights. Dividing a row by its source dimension gives probabilities for the maximally mixed input within that sector. No population, repetition, interaction time or participant access is presumed.

| Bound on rank(V−I) | Minimum J | Maximum J |
|---:|---:|---:|
| 5 | 0 | 0 |
| 6 | −1 | 1 |
| 7 | −2 | 1 |
| 8 or more | −2 | 2 |

## Rank identity

Let R = VU†. It fixes M pointwise. The range of R−I is orthogonal to M. Meanwhile the range Δ of U−I is the span of the five differences Pⱼ−Yⱼ. Its projection onto M is injective. The two ranges have zero intersection. Since V agrees with U on P, the range of V−I already contains Δ. Now V−I = (U−I)+(R−I)U shows that its range is the whole direct sum. Thus

    rank(V−I) = 5 + rank(R−I).

A rank cap of five uniquely selects U. This cap is an extra criterion on motion relative to the identity, using the phase convention fixed by the terminal blank columns. It does not follow from dimension, unitarity or minimal tag size.

## Sharp bounds

Use signs in order (leaf exchange, holder exchange). A has two ++ directions q=|33,blank⟩ and a₊=|33,+⟩, and one −+ direction a₋=|33,−⟩. Here ± are the normalized sum and difference of the two nonblank tags. Only these two signs can contribute to J. The nonblank part of B has two directions of each sign. This follows by counting the two same-holder and two split charts with the two tags, or applying the four joint sign projectors. The Y vectors occupy 2,1,1,1 in the order ++,+−,−+,−− since the four one-duplicate blank inputs form a regular orbit and q is invariant. Hence the free B space has dimensions 0,1,1,1.

In ++ the forward weight is exactly one from q, and the reverse is between zero and two. In −+ either weight lies in [0,1]. The two sign contributions are separately in [−1,1] and vanish where R is identity. This proves the bounds except the upper bound at rank seven.

If rank(R−I)≤2, positive contributions from both signs would require exactly one moving direction in each. For a rank-one change in −+, write R=I+λ|h⟩⟨h| there with h unit and orthogonal to M. The stock U fixes a₋. Within this sign, U sends the whole B space onto the terminal blank space, the free terminal space D, and the blank one-duplicate line p₋. After R, the forward weight is |λ|² |⟨h,a₋⟩|² ‖Π_D h‖². The reverse weight has the additional nonnegative term |λ|² |⟨h,a₋⟩|² |⟨h,p₋⟩|². Thus this sign cannot contribute positively at rank one. The total upper bound at seven is one.

## Attainment

Let p₊ be the normalized sum of the four one-duplicate blank inputs. In p₋ give the two charts with the second leaf duplicated a minus sign. Let z₊,z₋ be the uniform chart sum over the four one-duplicate charts with tag + or −. Let w span the free terminal −+ line, normalized. All named vectors used in R are orthogonal to M. Within each permutation their signs coincide, so each R commutes with both swaps. Set V=RU.

| R, fixing all unlisted directions | rank(V−I) | J |
|---|---:|---:|
| Identity | 5 | 0 |
| Swap q and z₊ | 6 | 1 |
| Swap p₊ and a₊ | 6 | −1 |
| Swap p₊ and a₊, and p₋ and a₋ | 7 | −2 |
| Swap q and z₊, and cycle a₋→w→z₋→a₋ | 8 | 2 |

For the rank-six positive witness, V sends q→Uq→z₊→q. The entire terminal-to-33 block vanishes even though q corrects with certainty. Four other blank-to-terminal directions still have direct reverse partners. The same V transports all three legs. No inverse, reset or scheduler is invoked. This is a possible completion, with no claim the chart generates its extra action. If withdrawal-only support were imposed on every tag, none of the completions, including the stock U, would be available.

For complex V every intermediate signed excess between the stated extrema is attained. Continuously scale each eigenphase of a witness R toward zero, preserving signs, M and the rank cap. Continuity of J suffices.

[Verification](flow.py) · [Numerical output](flow.txt). The script needs the sibling kl_correction_reference_reuse source and its stock inputs. It checks all six archived coefficient pairs, both swaps, all nine columns, ranks, unitarity, cut singular spectra and every entry of the flow tables. The proof establishes the bounds.
