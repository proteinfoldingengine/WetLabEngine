# Does disagreement initiate the correct withdrawal?

In the tested archived rules, it does not. Holding presentation fixed and changing which branch is the unique immediate repair leaves the entire 103-edit membership path unchanged. Holding the source on the same physical branch and swapping two distinguishable child presentations changes which branch the worker cuts first. A compatible comparison with the same receiver record produces the very same withdrawal. At completion the joint reader can still reject the graded cover.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7460491256) · [Prior unique-repair result](P1_UNIQUE_GRADE_REPAIR_AT_RETURN.md) · [Executable](v1653_disagreement_trigger_test.py) · [Exact output](v1653_disagreement_trigger_test.json).

## Controlled runs

The original 18-site replay again matches the role-2 record from entry and returns the two opposite unique addresses at frame 32. For the new presentation control, use that construction with one extra leaf on one of its narrow donors. One narrow donor now has two children and the other three. This identifies them independently of their preorder numbers. Exchange the order of those two complete child subtrees in the serialized tree and retain their physical identities by their arities. The common initial membership masks are (524255,1,47,3), the ranks in preorder are (1,1,1,2,1,1), and the initial invocation and role order are fixed. The prior study used equal donor shapes; the shape control here tests whether position beats a site-specific disagreement.

For each presentation run the unmodified v16.53 normalizer with the initial table, tree, palette size four and ranks. The normalizer has no grade argument. Separately project each common source to the initial views, carry its grades along actual losses and empty gains, and invoke the original v16.23 module's glue_many on every frame. The observer supplies this latter call. A second, unprofiled full run checks the membership path. The original verifier checks all ten complete trials at zero rank excursion. The legal-cut counts and reader results are observed independently of the ordering rule.

The probe is the fourth visit to the full input table with the two donor memberships of role 2 added. It occurs at frame 34 with the binary donor first and 36 with the ternary donor first. The table has already occurred three times in each run. For the single-donor trials we independently check every structural one-edit successor against the original source and confirm exactly one successful repair. The active control splits the same unit mass equally across both branches. The parent-source compatible control holds the unit at site 2. From entry through the probe this control and all three active trials have identical grades in roles 1, 2 and 3. The receiver, role 2, always holds one unit at site 2. Only the source role (0) differs. A further root-source control is compatible at every frame.

| Source | Binary donor presented first | Ternary donor presented first |
|---|---|---|
| Parent, compatible at probe | Cuts binary | Cuts ternary |
| Binary donor | Cuts binary; agreement after 1 edit | Cuts ternary; agreement after 6 edits |
| Ternary donor | Cuts binary; agreement after 8 edits | Cuts ternary; agreement after 1 edit |
| Both donors | Cuts binary; agreement after 8 edits | Cuts ternary; agreement after 6 edits |
| Root, compatible throughout | Cuts binary | Cuts ternary |

For a fixed presentation all five normalizer paths and the profiled sequence of local change calls are identical. Both active single-source trials reach agreement by frame 42. A later disagreement persists at every observed frame from 43 through the terminal frame 103. Thus the worker's completion condition can be met while the calculated grades disagree. This is a separate episode from the disagreement at the probe.

## What the original routines do

The v16.23 reader projects grades onto their common overlap and raises ValueError with the sole argument "incompatible overlap sources" on a mismatch. It returns no repair site and invokes no membership worker. The v16.53 normalizer iterates its ordered child subcalls and changes memberships; its public inputs and recursive choices contain no transported grade, grade-reader result or error handler for a call to that reader. We profiled each actual invocation with the three named archived modules loaded, verified that the worker never called the reader or the v16.26 structural routines, and verified that the reader never called the worker. The audit calls the reader even on the final frame; it does not feed its answer back or interrupt the worker. This matches the stock interfaces and avoids inserting a new causal connection.

We also evaluated the separately archived v16.26 function named trigger. Its inputs are the covers before and after an already specified withdrawal and the affected parent. At either probe there are exactly three structurally legal losses, including both candidate donor cuts. All three yield false. A separate original three-site example with overlapping views yields true and a cover-rank increase of one. Each atomic record passes that version's independent verifier. This predicate detects a structural loss of the old minimum cover and supplies no site-selection or grade-disagreement mechanism.

A source-reference search at input commit 2b8c0213dde7bedf874e7f4cfad63e33ee3b9f62 checked all 295 Python paths (250 distinct blobs) under the v16.* directories in ResearchHistory/UQCF-GEM/demos for the reader names glue and glue_many, the exact mismatch message, and the v16.23-overlap-descent directory name. Seven paths matched. Besides the original engine, its tests and its publication script, the four later campaign scripts refer to archived test suites or folders. Within the original engine its cone census calls glue on an already compatible pair. No match implements mismatch-to-site dispatch. This is a bounded search for direct references; the causal conclusion rests on the specific tested entry points, not on absence of matches elsewhere.

## Inference

In this example the graded records constrain a unique one-edit return to agreement if that objective is imposed. The membership worker takes the same cut when agreement already holds, takes the wrong first cut for one of two equally prepared source locations, and can finish while the grades disagree. Its observed action therefore cannot be credited to the disagreement selecting and initiating the repair. This leaves open a differently coupled inherited operation in another model. No new feedback rule is used in this test.

Run python v1653_disagreement_trigger_test.py and compare stdout to the adjacent JSON. Importing the complete historical v16.23 engine requires its SymPy dependency.
