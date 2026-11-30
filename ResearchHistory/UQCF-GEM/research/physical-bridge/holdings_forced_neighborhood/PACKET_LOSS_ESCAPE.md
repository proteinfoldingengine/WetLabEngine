# One tip's withdrawal determines two later withdrawals under a fixed cover constraint

Start on the 21-site balanced tree used in the [single-history packet experiment](PACKET_STREAM.md). Supply one directed M1 packet. On its resulting holdings, enumerate all v16.26 atomic withdrawals that also pass the v16.54 nested verifier with the original tree and original cover targets. This is a composition of two archived tests. Choosing to issue another withdrawal is external. The physical site and label of that withdrawal can nevertheless become uniquely determined.

## Cross-group opening

Write the packet as u from v: every site holding v gains u. Take u and v from different groups. The two v tips become doublets, and their group head gains u. Four first withdrawals are available: either tip can lose either label.

After any of these first losses there is exactly one permitted next withdrawal. The other tip must lose the same label. Then there is exactly one permitted withdrawal again: the group head must lose that label. Withdrawal exhaustion therefore has two possible outcomes, each reached in either tip order.

| Label removed at the first tip | Holdings after all three withdrawals | Subsequent packet between the two untouched groups |
|---|---|---|
| Newly added u | Exact original table | Admitted |
| Original v | The two tips and their head have replaced v with u. Every other row equals its original holding. | Refused by the fixed guard |

Here is why the other tip follows. Once the packet reaches the donor group, two root children share u. The root cover drops from four to three, using the allowed one-unit deviation. If the two tips keep different colors, their singleton holdings require both u and v. The other two tips in their group still require the group's second original color. This raises the group cover from two to three while the root cover remains low. The fixed guard excludes this outcome. Keeping the same color in both tips preserves the group cover. Once that happens, the opposite label at the group head loses its last child support and can be withdrawn. Before then, a child still holds it.

Across all 48 cross-group openings, we replayed all four first losses (192 cases). In each case the alternative loss at the second tip passes the archived atomic test and would pass the nested verifier with refreshed targets. The original fixed targets are what exclude it. At all 192 first-loss states, the nonempty reverse M1 packet also passes on the fixed targets. Thus a unique next withdrawal specifies its site and label conditional on the operation type. The state still permits a different operation.

The untouched-groups readout follows from the same constraint. When the original table is restored, a packet linking two untouched groups spends its single allowed cover drop at the root. After replacement, the opening groups already share u. Linking the two remaining groups would let two colors cover all four root children. The verifier refuses that packet although both untouched groups retain every one of their original holdings.

## Within-group control

All eight sibling openings have four first withdrawal choices. Two immediately reopen the tested remote packet. Two leave it blocked. At withdrawal exhaustion there are four distinct named tables: the exact starting table, two changed tables admitting the remote packet, and one changed table blocking it. Reopening alone therefore does not certify restoration. Unlike a cross-group opening, the sibling opening supplies no general requirement for the second tip to follow the first tip's choice.

## Reproduction and scope

Run `python packet_loss_escape.py` in this directory and compare stdout with [expected results](packet_loss_escape_expected.json). The [script](packet_loss_escape.py) checks the archived atomic certificates, each primitive two-frame nested path, and the remote packet on the reached table. The table and reference tree stay fixed in identity across each individual trial. The holdings evolve. The script explores alternatives by branching from the same simulated state. Counts of paths do not assign likelihoods.

The [prospective scope](PACKET_LOSS_ESCAPE_SCOPE.md) specified the escape and order tests; the reverse-packet and refreshed-reference controls were added after the initial enumeration. Admissibility of the mixed operation menu does not show that the historical program dispatched this composition on its own. Whether the rules require any next event, and whether a participant can locally detect the remote change in admissibility, remain open.
