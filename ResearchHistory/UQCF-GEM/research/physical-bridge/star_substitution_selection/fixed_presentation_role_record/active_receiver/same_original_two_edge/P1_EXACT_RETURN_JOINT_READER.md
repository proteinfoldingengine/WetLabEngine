# A joint grade reader changes its answer at an exact membership return

The 29-site v16.53 path reaches the same complete table immediately before the same donor withdrawal at offsets 21 and 69. For a unit source in the donor subtree the archived v16.23 joint reader accepts at the first visit and refuses at the second. The next membership edit in each case removes role 2 from site 6. Immediately after that edit the same reader again reconstructs the original source in both cases. This gives a genuine history-dependent answer from an existing joint function on an exact return. The replay calls that function on separately transported grades. The membership normalizer does not call it or branch on its answer.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7460270748) · [Stock receipt and return fixture](V1653_EQUAL_AMOUNT_SOURCES.md) · [Earlier joint-reader result](P1_JOINT_GRADE_READER_BOUNDARY.md).

## Whole-table return with a controlled grade

Use the earlier 29-site donor tree with four designated origins at depths 1–4. This fixes its *membership input*. For the graded test, choose one global scalar source and initialize each role view by pushing that same source onto its held sites. This differs from seeding an independent unit at every membership incidence. Along the actual 171-edit normalization, apply the archived P1 push on a loss and zero extension on a gain. Pass the resulting views and their grades to the original glue_many with positivity required. The archived membership verifier checks the complete path at zero rank excursion.

| Fixed source placement | Before first withdrawal, offset 21 | Before same withdrawal, offset 69 | After either withdrawal |
|---|---|---|---|
| Any of the 17 sites in the donor subtree | Reconstructs original | Refuses incompatible overlap | Reconstructs original |
| Any of the 12 other sites | Reconstructs original | Reconstructs original | Reconstructs original |

For a donor-subtree unit, every grade entry in every view agrees at the two visits except two entries of role 2. Its unit moved from site 6 to parent 2. Role 0 continuously held site 6 and still assigns the donor subtree one unit. Role 2 regained the site with an empty slot and assigns that subtree zero. The two views disagree on their common data. For a unit initially at site 6, all 64 ordered nonempty subcollections of the four views were tested twice. Refusal on the second visit occurs exactly for subcollections containing both roles 0 and 2. Each single-view call accepts. The source's location need not be supplied to the reader.

## General criterion for a common source

Fix a tree with a fully covered union, a common initial signed grade g, ancestor-closed views at each step, upward P1 transfers on losses and empty gains. Let C(v) be the initial total of g in the subtree rooted at v. For each role j let K_j be the intersection of its views up to the read. The previously proved [persistent-view formula](../BALANCED_TERMINAL_RECORD.md) pushes that role's initial grade onto K_j and then extends by zero. It follows that at a currently held site v, the role's current subtree sum equals C(v) if v belongs to K_j and zero otherwise.

Call a site mixed when one currently covering role continuously held it and another currently covering role did not. The signed joint reconstruction exists exactly when C(v)=0 at every mixed site. Necessity follows by comparing the two local subtree sums. For sufficiency, take K to be the union of the K_j. Push g onto K and extend by zero on the full tree. At v in K the candidate's subtree sum is C(v); elsewhere it is zero. These sums give exactly every recorded view by projection whenever the mixed-site condition holds. Subtree sums determine the grade uniquely by subtraction of child sums. For nonnegative initial g this construction stays nonnegative, also on each partial union used by the archived sequential reader. The signed assertion uses its signed mode.

Here site 6 alone is mixed at offset 69. All sites are continuously represented by at least one view. Thus acceptance is exactly the condition that the total in the donor subtree is zero. A signed +1 at site 6 and −1 at its child 7 supplies a cancellation control. It reconstructs unchanged. The same scalar rule covers all nonnegative mixtures, beyond the 29 basis replays.

## Controls on retention and erasure

In the [reviewed q=3 fixed-cut pair](P1_Q3_FIXED_CUT_PAIR_CONSUMER_REVIEW.md), the complete physical leaf supports differ before the cut. The four persistent masks in the two runs at the compared frames are nevertheless identical, (17,7,161,513). For every common initial scalar source, the local grade vectors, extended by zero onto the ambient sites, therefore agree even while the role holding the leaf pair differs. At A frame 23 and B frame 18 the full membership tables converge. All graded inputs to the joint reader then coincide through all nine remaining frames, as do its answers. The replay checks all ten point sources. This narrows the earlier result: the local support difference was consumed in that case and its route cannot subsequently be distinguished by these grades for a common initial source.

A separate three-site control starts with two full views and a unit at leaf 1. Remove and restore that leaf in the first view, then in the second. At three identical full tables, the reader returns the leaf unit, refuses the disagreement, then returns a root unit. Both views eventually relinquished the leaf, so the original location is lost to both. This history-writing loop is deliberately supplied. Appending an unchanged stock continuation gives a complete verifier-admitted path at zero excursion. A reconstructed source different from the input on a stock-generated exact return is not established by this control.

Run python v1653_return_joint_grade.py to reproduce v1653_return_joint_grade.json. The replay checks the original v16.25 and v16.23 engine blobs and uses the existing loader for the exact v16.23 function bodies. The tree, inputs and normalization entry are supplied. The joint reader is invoked at the reported checkpoints by the experiment. An operation that delivers its verdict to a receiver and changes a subsequent membership decision remains open.
