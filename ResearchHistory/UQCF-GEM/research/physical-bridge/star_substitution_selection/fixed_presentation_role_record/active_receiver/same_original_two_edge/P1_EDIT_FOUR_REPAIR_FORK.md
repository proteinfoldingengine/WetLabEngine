# Two legal withdrawals, one disappearing source distinction

The stock seven-site relay reaches a point just before edit 4 where its two legal withdrawals both restore grade agreement. One preserves the original source. The worker executes the other, which shifts every unit originally at leaf 4 into its parent 1. The existing structural certificate distinguishes these two proposals at that frame. The worker never consults it or the grade disagreement to choose the write.

[Prospective tests](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7470755854) · [Additional endpoint test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7470776321) · [Executable](p1_edit_four_repair_fork.py) · [Exact results](p1_edit_four_repair_fork.json)

## What is available before the loss

Use the verified 13-edit v16.53 path from masks (95,47) to (95,33), with rank targets (2,1). Role 0 is the donor and role 1 the receiver. Role 1 gains leaf 4 blank at edit 1. Role 0 removes leaves 2, 3, 4 at edits 2, 3, 4. Attach the inherited P1 grade projection to a loss and a zero coefficient to a gain. This is the explicit grade comparison on the stock membership path. The membership worker itself accepts no grade argument. Index 3 means after the third edit and before the fourth.

For each of the 210 nonnegative unit sources on the seven-site quarter grid, we applied the existing [single-fault diagnosis](P1_SINGLE_EMPTY_GAIN_DIAGNOSIS.md) separately to the current records at frames 1, 2 and 3. It was given the tree, views and grades only. At each frame it identified role 1, site 4 and the exact amount in all 84 positive cases. The other 126 were already faithful and received no correction. Applying that one grade write at any of the three frames, then following the unchanged remaining edits through edit 4, preserved all 210 original sources. The test harness invoked the diagnosis. The stock path called the grade reader and atomic cut routine zero times.

This window follows directly from the maps. The receiver remains unchanged after its empty insertion. The donor retains leaf 4 through frame 3. Its losses at 2 and 3 project exact grades to smaller views and preserve the donor's coefficient at 4. Thus the only correction needed in role 1 on the unchanged holdings is to move the donor's amount a at 4 from the receiver's coefficient at 1 into its coefficient at 4. At edit 4, unassisted projection produces the same complete pair of graded charts as an originally prepared source with all of a moved to 1. For a fixed parent-plus-leaf sum the entire family of splits then has the same records.

## Which withdrawal actually occurs?

Enumerate every admitted one-site withdrawal with the unmodified v16.26 atomic and its independent verifier. Apply P1 to the departing holder. Score two separate outcomes with the positive v16.23 gluer: compatibility and recovery of the original source. For an active source at each frame, the only withdrawals giving compatibility are at site 4. Dropping the stale receiver copy returns the exact original source. Dropping the faithful donor copy returns the source with its leaf amount erased. All other withdrawals leave the grade reader refusing. Both site-4 withdrawals pass compatibility for every value of a, including zero.

| Frame | Masks | Legal withdrawals | If donor drops 4 | If receiver drops 4 | Next actual edit |
|---:|---|---:|---|---|---|
| 1 | 95, 63 | 6 | Exact ranks, trigger false | Exact ranks, trigger false | Donor drops 2 |
| 2 | 91, 63 | 4 | Exact ranks, trigger false | Inner rank 2, trigger true | Donor drops 3 |
| 3 | 83, 63 | 2 | Exact ranks, trigger false | Inner rank 2, trigger true | Donor drops 4 |

The archival field called `trigger` asks whether a **proposed** deletion destroys every prior minimum cover at the affected parent. It can single out the source-preserving rollback among the two proposals at frame 3. It has exactly the same value when a = 0 and the original joint reader accepts before the cut. At frame 2 it also flags a cut of receiver site 3 that leaves the grade disagreement unresolved. At frame 1 it flags neither rollback. The predicate sees only memberships and takes the proposed withdrawal as input. These controls distinguish its actual function from disagreement-driven choice or positive grade transfer.

## Why arbitrary membership rescheduling cannot supply the missing receiver write

Leaf 4 has no descendants in the underlying tree. In role 1 it begins absent and is gained empty. At a loss, that role's P1 pushes each coefficient to a retained ancestor. At a gain, old coefficients remain at their sites and the new one is zero. By induction on edits its amount at 4 stays zero whenever it holds 4. The proof permits any choice of which edit to make, even a chooser with full access to the disagreement. Holding the receiving site and acquiring a positive amount requires an additional grade operation. A membership rollback can protect the source in the donor by withdrawing the blank receiver copy.

For the point source at leaf 4 we verified the distinction by breadth-first search from each pre-cut frame. Each state contained both masks and both point locations. We admitted all one-bit changes consistent with the union, ancestor closure, and the specified rank budget. A gain had to reverse a verified legal withdrawal. These are candidate paths in the structural relation. The original deterministic normalizer executes only its own path.

| Rank budget | Frame 1, shortest faithful agreement | Frame 2 | Frame 3 |
|---|---:|---:|---:|
| Both ranks exact throughout | 1 edit | 2 edits | 3 edits |
| One unit of total rank excursion allowed | 1 edit | 1 edit | 1 edit |

For exact ranks, the donor must regain every missing child of 1 before the receiver withdraws leaf 4. Otherwise neither role covers all three children (2,3,4) and the inner rank rises from 1 to 2. The missing counts at the three frames are 0, 1 and 2. At frame 3 the two shortest exact paths add 2 and 3 to the donor in either order and then withdraw receiver 4. Each search reached 163 states at exact rank or 907 with the larger budget. None put positive grade at receiver site 4. Eventual joint recovery by a rollback and an affirmative write at a still-held receiver are different requirements.

## An earlier deadline for reaching the canonical endpoint faithfully

Some information can still be read jointly after a stock edit even though the prescribed endpoint can no longer represent it by any continuation of these grade rules. The final masks (95,33) assign leaves 2, 3 and 4 to the donor alone. Once role 0 drops any of these true leaves, its coefficient there is permanently zero, by the same ancestry argument. Final recovery of the original source therefore requires zero original mass at every such leaf already dropped. This condition is sufficient at frames 0–4. Add the missing canonical leaves back to the donor, then withdraw the receiver's excess leaves followed by its excess parent. This path maintains both exact ranks and attains the Hamming distance to the endpoint. Direct projection and the original gluer verify sufficiency on all 210 sources. In general, lost zero coefficients can be reinserted faithfully, and the receiver's excess mass at parent 1 is correctly projected to its final view when that parent is withdrawn.

| Stock prefix | Already dropped by the donor | Sources with a faithful canonical completion, out of 210 |
|---:|---|---:|
| 0 or 1 | None | 210 |
| 2 | 2 | 126 |
| 3 | 2 and 3 | 70 |
| 4 | 2, 3 and 4 | 35 |

This last count concerns fidelity at the fixed endpoint. Immediately after edit 4, the ordinary current grade pair still reconstructs the original in the 126 cases with zero mass at 4. In the other 84 the gluer accepts the erased source. In particular, the parent-1 versus leaf-4 distinction remains correctable through frame 3 and is erased on the observed fourth edit.

The [separately reviewed M4 relay](https://github.com/proteinfoldingengine/WetLabEngine/commit/4e614f661877c76b09c8ca2d583a550ac6304760) does contain a stock writer consuming a surviving membership under a supplied command sequence. Here the missing connection is specifically from a *graded* disagreement to a live receiver write on the P1 relay. No such connection is present in the tested membership and projection rules. Executable scope is finite mathematical models with supplied tree, preparation and worker call.

Run `python3 p1_edit_four_repair_fork.py` from this directory with the repository's archived demos and SymPy available. The imported replay helpers pin the original producer, verifier, P1, overlap and structural modules. Two executions with different Python hash seeds produced byte-identical JSON.
