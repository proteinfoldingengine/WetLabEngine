# Reviewed claim candidate: priority-free singleton-overlap receiver record

## Status and scope

This package isolates one bounded necessary-mathematics consequence of two legal P1 support-leaf contractions from one common precursor.  It does **not** close the requested native-acquisition bridge.  The stock normalizer does not execute either contraction before its first anchor read, and the receiver record contains the *complementary surviving label*, not the label removed by the contraction.

The fixed carrier is v16.52 `F=(T,T,L)`, rank profile `(2,2,3)`, palette size six.  In physical-site coordinates,

```
C = [99,163,289,23,11,513]
A = [99,161,289,23,11,513]  # delete label 1 at source root 1
B = [97,163,289,23,11,513]  # delete label 0 at source root 1
```

Source sites are `{1,2,3,4}` and receiver sites are `{5,6,7,8}`.

## Positive construction

For `C -> A`, label 1 loses exactly source root 1.  For `C -> B`, label 0 loses exactly source root 1.  Neither deleted label occurs at source descendants 2--4, so root 1 is a leaf of that label's support and each arm is a legal P1 support-leaf contraction.  All receiver bits are unchanged by both contractions.  The independent verifier admits `C`, `A`, and `B` with the same exact target profile `(2,2,3)`.

In each post-contraction state, source and receiver are the unique overlapping pair of nontrivial root children.  Their overlap is a singleton: label 0 in `A`, label 1 in `B`.  Therefore stock producer lines 93--98 select that pair and that label without using either root-child priority or root-label priority.  The child labels are then reordered with the selected anchor at producer lines 105--124 and recursively normalized.

The prospectively frozen campaign exhausts all

`6 root-child orders * 720 label orders * 6 receiver-leaf orders = 25,920`

matched presentation pairs.  For every pair, both independent implementations establish:

1. the selected root pair is source--receiver;
2. the selected physical label is the singleton overlap;
3. at receiver child return the singleton is held at the first presented receiver leaf;
4. both arms reach the same indexed canonical endpoint;
5. the stock verifier accepts every path with total-excursion peak at most one.

The producer and independent checker agree on canonical-row digest `b9fe05f6d93bd9e07f87c1b476d578ef803434747a59f2dc3f780fbda0017f1a`.  Each physical receiver leaf 6, 7, and 8 is first in exactly 8,640 presentation pairs.  Under the default presentation the arms have summaries `(13 edits, receiver return 7, peaks [1,1,1])` and `(35 edits, receiver return 11, peaks [1,1,1])`.

The frozen rejecting controls also pass: omitting the deletion leaves a two-label overlap; the duplicated-arm control executes the stock normalizer twice from `A` and requires identical anchor, receiver-return holding `[0]`, and endpoint; a wrong expected label fails the exact holding assertion; changing a receiver bit fails the same-receiver contract; and deleting label 3 at source root 1 is rejected because label 3 remains on source descendants.

## Necessary correction: provenance is complementary

This campaign removes a real premise--root-label priority--but it does **not** trace the deleted label's own record into the receiver.

| Arm | P1-contracted label | Singleton read by stock anchor | Label held at receiver return |
|---|---:|---:|---:|
| `C -> A` | 1 | 0 | 0 |
| `C -> B` | 0 | 1 | 1 |

Thus the receiver observes a system-side consequence of which source membership was deleted, through the surviving complementary overlap.  Calling that receiver value the same provenance-bound record as the contracted label would require an additional cross-label provenance correspondence not supplied by P1, the stock normalizer, or this campaign.  No coordinate, software trace, or first-leaf convention is promoted to a physical receiver.

## Preserved adverse evidence

The first frozen workflow run failed its declared per-site multiplicity assertion.  The implementation counted one occurrence per receiver-leaf order rather than one per label presentation.  No positive artifact was published.  The workflow trigger was paused; producer and independent checker were corrected; then the frozen workflow was restored and rerun.  The first whole-argument review subsequently returned `REVISE` because the duplicated-arm control was a vacuous equality assertion in both implementations.  That adverse review is preserved.  Both implementations were corrected to execute the duplicated stock arm and compare its actual receiver record and endpoint, and the entire frozen campaign was rerun successfully.  `RED_EVIDENCE.md` identifies both adverse records and the correction chain.

## What is derived, verified, and still supplied

**Necessary mathematics derived:** two competing P1 support-leaf contractions from one precursor force a singleton source--receiver overlap and hence a root-priority-free anchor label in this bounded carrier.

**Software identification verified:** the unmodified pinned v16.52 normalizer consumes that singleton as its anchor, recursively creates the reported receiver-return record, and reaches the shared endpoint for every frozen presentation.  Independent producer/checker agreement and the stock independent verifier support this statement.

**Not derived / supplied:**

- execution or selection of either source contraction before the original anchor read;
- invocation of the normalizer after that contraction;
- the prepared precursor, fixed carrier, rank profile, and presentation;
- the receiver first-leaf address convention;
- same-label or same-object provenance from the contracted label to the complementary receiver label;
- physical event/state/record identification, receiver ownership or access, observer readout, and a probability law;
- PN/Bl/Side, broad C3/C4--C6, physical origin, or Path B.

Native bridge: **NOT_DERIVED**.  The next exact obligation is an inherited operation that executes one legal source contraction before the original anchor read and preserves a same-provenance record into a native consumer, without a dispatcher, restart, priority rule, extra reader, or cross-label provenance declaration.
