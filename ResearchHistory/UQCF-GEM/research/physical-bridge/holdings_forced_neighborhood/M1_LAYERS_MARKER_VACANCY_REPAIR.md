# First stock selection of the source marker and exact singleton repair

**Constructive answer at the original 17-site input.** Start with the two original tables, differing only at Z={9,z}, z=2 or 5. The same receiving row Y is {8}. No pulse, added row, packet list, destination index or between-family case is supplied. Give stock M1 layers a floor of 7 (initial rank 8). Under the common family of label presentations described below, the endpoint-producing leg selects z←8 on its first operation. Y becomes {8,z}; W and one of the two major rows also receive the marker. This is copying the selected source label, not identifying physically conserved material. The stock call is invoked explicitly.

## Which selection is determined?

Both arms have mandatory minimum-cover labels B={8,10,11,12,13}. The exact remaining triples are:

- z=2: {1,2,6}, {2,3,5}, {2,5,6}
- z=5: {1,3,5}, {1,5,6}, {2,3,5}, {2,5,6}

For a common presentation, put 2 and 5 at the top two numeric positions (either order) and 8 third. In arm 5 lex comparison always favors the candidate using 1 instead of 2, with the other labels identical. In arm 2 it favors {1,2,6} exactly when 3 is not earliest of {1,3,6}: if 1 is earliest it wins immediately; if 6 is earliest then among the two candidates using 6, lower 1 beats 5; if 3 is earliest, {2,3,5} wins. Hence in the stated family the two highest chosen labels are z and 8, and the existing reverse-leg policy adds z to holders of 8. If 3 is earliest, the arm-2 stock leg instead selects between 2 and 5 and leaves Y blank. The construction derives the concrete pair from live holdings under a common priority family; it does not derive an order-independent choice. In particular the union of minimum-cover label sets is the same in both arms and every cover contains 8: the unrestricted legal next values of Y are the same in both arms.

## Singleton vacancy theorem and control

For arbitrary holdings H with one row Y={y}, apply a snapshot packet x←y and call the result F. Restore only Y to {y}, making damaged table D. Every cover of H or D contains y. On covers containing y, the packet changes no row's covered/uncovered status, because the only modified rows contain y. Thus **H and D have exactly the same cover family**, not just the same rank. When the packet was chosen by the stock cover selector, the same selector with the same floor therefore chooses it again on D. It now writes only to Y, because every other y-holder still has x. In the 17-site case the floor-7 stock call on the intact F takes no step; emptying just the delivered bit raises rank to 8 and exposes the identical selection problem. The resulting repair writes Y alone and exactly reproduces F.

There is also a priority-free **conditional uniqueness** result: if all non-Y rows must remain fixed, the only rank-restoring packet on D is z←8. The packet must read 8 to change Y. Its added role must occur at all other 8-holders, whose intersection outside 8 is {9,z}. Role 9 belongs to no minimum cover of D (or H), so by the exact rank criterion adding it cannot lower rank. Other legal rank drops that write elsewhere are not ruled out; the stock code does not enforce the receiver-only constraint.

**Wrong-label negative control.** Replacing the acquired z in Y by 7−z instead of leaving a vacancy still has rank 7, in both arms: {2,3,5,10,11,12,13} is a cover. It cannot have rank below 7, since this adds just one incidence to rank-8 D. Stock floor 7 performs no repair on this incorrect record. The model repairs a missing record, not its origin or correctness.

## Shape and scope

The two inputs initially permit the same two unlabelled trees. After native marker selection the arms permit seven versus five unlabelled trees (30 versus 28 labelled trees), and the five are shared. Thus the compatible-shape sets now differ, but there is no distinct unique geometry, and the change is not attributed solely to Y because other holdings also change. Tree inference is an independent endpoint analysis, not an original geometry consumer or a physical observable.

The replay prespecifies two relative marker orders, six orders of 1,3,6, both row orientations and both arms as a finite analytic witness, not a numbered discovery campaign. It reconstructs both original legs from independently enumerated covers, runs the archived producer and verifier, checks exact row equality after repair, and preserves both the order-breaking and wrong-label controls. The priority family and floor are supplied. Repair is invoked after an intervention, not a derived withdrawal or trigger. No quantum phase, physical clock, conserved grade or authentic provenance is established.
