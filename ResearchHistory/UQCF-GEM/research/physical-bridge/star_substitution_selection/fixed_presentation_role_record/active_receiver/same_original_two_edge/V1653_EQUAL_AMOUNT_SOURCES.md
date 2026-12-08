# Equal delivered counts hide structurally different source sets

An exact stock comparison separates the identity of delivered originals from their amount. In the largest tested family, 70 preparations have different source sets on the same ordered 29-site tree. Each delivers 12 originals from the same donor to the same receiver at edit 22. The entire tree has identical memberships from offset 11 and identical counts at every site for every role from offset 21. The identities carried under the P1 rule differ throughout the common continuation.

[Registered test](https://github.com/proteinfoldingengine/WetLabEngine/blob/06e2628a28afc1d86e69e6dc6b5870b07842b570/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/EQUAL_AMOUNT_SOURCE_PLAN.md). The group of sources is inside the receiver's subtree. The receiver site itself has the same starting memberships and original masks, and sees the same site-local membership word and counts in all runs. The deeper subtree starts differ. No clock shift, modified target, supplied later cut or restarted call is used.

## Preparation and count

Begin with the [13-site custody witness](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7448332375). Replace the donor leaf with a binary tree shaped as a chain of n internal vertices, each with a side leaf. The last internal vertex has two terminal leaves. Designate one eligible leaf at each depth 1 through n from the donor root D. The remaining terminal leaf always carries only role 0. Set every internal donor vertex to {0,2} and every terminal leaf to {0}, then give role 2 to exactly m designated leaves. Keep the surrounding tree, four-role order, initial holdings elsewhere, and target fixed. All new internal vertices have target rank one. Distinct selections differ in their multiset of distances from D, so an isomorphism fixing D cannot equate two selected depth sets. The test does not grant the receiver a depth measurement or origin decoder.

During initial child normalization the narrow tree expands its leaves to the two-role palette and compacts each child onto role 0. The already-full internal children require no initial addition of 2. There are n+1−m leaf gains and 2n proper-node withdrawals of 2. Then D withdraws 2 on edit 3n+2−m. Nesting requires all role-2 descendants to be clear. Since this is the first loss at D, all n internal originals and exactly the m selected leaf originals leave D together. All groups therefore have amount n+m and there are exactly binomial(n,m) distinct original masks at this receipt. The reader can verify identities directly by intersecting the initial role support with the physical donor subtree. This counting argument is general. The detailed later return and onward offsets below are replay results.

## Stock follow-through

All 146 preparations for n from 2 through 8 and m=floor(n/2) passed the independent historical verifier with zero rank excursion. At n=8 there are 70 selections of four out of eight depths. Each membership path has 171 primitive edits.

| Event | Result common to the 70 runs |
|---|---|
| Offset 11 | Beginning of the identical whole-membership suffix |
| Offset 21 | Beginning of identical counts on every role and site, with R still holding just its own role-2 original |
| Edit 22 | D releases 12 originals to R |
| Offset 69 | The entire offset-21 membership table returns. R still has the 12 it received in addition to its own original. D now holds the role with zero originals. |
| Edit 86 | R releases 15 originals to its parent |
| Edit 87 | The parent releases 16 originals to the root |

Every membership frame from immediately before receipt through the endpoint agrees. At each aligned frame the only custody differences are the selected leaf originals at the current owner. Removing just those variable origins from the comparison gives identical whole custody tables. The absorbing root ultimately holds the distinctions. The normalizer's own edit decisions are membership operations. The origin masks and counts are computed under the inherited custody accounting.

## Why probing with further count-based operations cannot recover the source

For nested holdings with empty gains and whole-slot upward transfers, the projection from origin sets to counts commutes with each legal edit. A gain creates a zero slot. A loss adds the departing count to the parent's count and removes the child slot. Disjoint ownership makes that addition exact. Thus two states with the same memberships and all counts yield identical memberships and counts after any common legal edit, by induction after any common sequence. A policy that selects edits using only those observations, started with equal internal memory, also produces equal future transcripts. A reader carrying a record from before alignment is outside that statement.

This explains how location-specific provenance survives while all subsequent count observations coincide. The claim applies to these transport rules. It does not extend to an operation that actually reads the origin masks. Separately the [accepted M5 relay review](https://github.com/proteinfoldingengine/WetLabEngine/blob/fe47b1e785abac1fc797906edca7305bc71f57b1/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/M5_RECEIVED_RELAY_REVIEW.md) establishes stock use of a received row value. Its identical-value substitution also succeeds. Neither experiment establishes a stock selector that reads which original supplied a value.

Run `python v1653_equal_amount_sources.py` and compare its output with `v1653_equal_amount_sources.json`. The replay checks every preparation, every aligned custody frame, first-loss basis masks at three edges, source counts and the shared continuations. Independent scientific review of this comparison is requested separately.
