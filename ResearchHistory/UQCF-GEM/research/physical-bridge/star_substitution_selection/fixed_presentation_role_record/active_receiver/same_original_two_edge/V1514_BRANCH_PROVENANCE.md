# A surviving quantum branch checks record agreement, not source origin

Controlled replay of the original v15.14 B2 consumer, separate from P1 cut 4. [Registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7466205352) · [Replay](v1514_branch_provenance.py).

The stock driver explicitly performs A1 and stores its selected result in the returned snapshot. The B2 resolver reads that bit, not the selected B2 outcome, to choose the sign of its rotation. A1 and B1 can be evaluated in either order with the same state at the B2 boundary. Removing only the A1 record entry blocks B2 even on the honest quantum state. Flipping only the entry makes both positive-weight B2 branches fail the stored-record invariant for each honest A1/B1 prefix.

## Exact guard boundary

For a fixed declared, ready B2 context, let P be the product of previous record projectors, U the actual B2 unitary chosen in that context, and K_b=Q_b U for new outcome projector Q_b. Both U and Q_b commute with P. The B2 operators act trivially on the A projectors and preserve the B1 projector, since they are block diagonal in B1. For a positive normalized input rho and nonzero branch weight, the old post-selection sector test is equivalent in exact arithmetic to

    m_b = Tr((I-P) K_b rho K_b†) = 0.

The new Q_b sector follows automatically by construction. Positivity turns zero exterior weight into supportedness, and completeness and commutation give

    m_0 + m_1 = Tr((I-P) rho).

Thus checking all branches for zero exterior weight certifies **prior sector agreement**; a single realized branch does not. A zero-weight branch contributes zero to this identity rather than a successful code call. The original guard uses a finite numerical tolerance and also checks positivity and normalization.

Fix the same B2 context and operation. In the wrong A1 sector, choose the inverse-U image of a basis state with the complementary B2 outcome and the correct B1. Mix it with 40% weight into the honest prefix. The selected branch annihilates the wrong component and returns the honest normalized successor at 60% of its former conditional weight; the complementary branch rejects. The replay checks all four A1/B1 prefixes and both target branches.

Matching the entire declared sector still does not verify the source operation. Flip the local A1 register and the record together after the *other* A1 outcome. The control keeps the complete B reduced state fixed, selects the opposite B2 rotation and passes both branches. It is at trace distance greater than 0.17 from the genuine opposite-A1 prefix in all four cases. It is a supplied alternative test input, not a stock-driver history. The stock function also validates the normalized rho but not the sector of its separate unnormalized tau: changing only tau to the opposite A1 sector while preserving its input trace is accepted and yields mismatched tau in both branches. In honest driver histories rho and tau are produced together.

**Scope.** A trusted A1 call demonstrably commits a bit used by B2 in the stock program. B2's check guarantees consistency on the output, not history provenance. Sector support alone also does not give it access to the record. The event dependency, operators, basis and selected outcomes are supplied. The next unanswered question is what binds a record accessible to the receiver to the actual source operation. No native P1 delivery, process without a caller, or physical quantum witness is claimed.
