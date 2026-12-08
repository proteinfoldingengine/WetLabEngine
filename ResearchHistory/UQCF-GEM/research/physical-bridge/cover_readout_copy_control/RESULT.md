# Can an existing cover or response readout distinguish the three copy gains?

For the eleven-site input of #251, all three proper one-label copies remain candidates. We tested two inherited ways of reading an edit. The first measures the minimum number of labels needed to cover all children at each internal site of a compatible tree. The second finds the newly legal edits at other sites after the copy. Neither exact cover preservation nor the number of newly enabled edits selects the two productive gains.

| Single gain from the same starting state | Trees preserving every internal cover count (of 7,313) | Newly enabled edits at other sites | Existing unique-loss worker if called immediately |
| --- | ---: | --- | --- |
| Site 5 gains x (receiver locks) | 6,975 | Sites 3 and 4 can gain x | No edit |
| Site 6 gains a (productive) | 6,464 | Sites 0 and 4 can gain a | Site 2 loses x |
| Site 10 gains b (productive) | 6,531 | Sites 0 and 2 can gain b | No edit |

The joint control matters. On 5,964 trees all three gains preserve every internal cover count. On **zero** trees do both productive gains preserve every count while the locking gain changes one. On 270 trees all three change at least one count. Requiring preservation on every tree admits none of the three. Requiring it on some tree admits all three. The test supplies a preservation criterion to give it the opportunity to distinguish the edits. The normalizer does not impose global exact preservation at every step. An independent minimum hitting-set enumeration checked every coordinate used.

The new permissions are computed from the original universal signed menu before and after each proper gain. The unmodified all-event comparison aborts on this fixture because a separate option allows site 7 to acquire the full root holding, violating the menu's unique-root precondition on the next read. For the three registered gains, direct calls to the archived menu and advance functions reproduce the comparison expression and agree with the separately implemented bit-mask menu. No original rule was changed. A new permission does not execute an edit.

Both productive gains open a new permission at site 0, whereas the locking copy does not. This gives a concrete distinction worth testing. Using it as a selector would require the model to identify the relevant receiving site and use the distinction **before** choosing the copy. Site 0 was the designated source in the earlier experiment. The new count alone does not give it that role. Restricting to gains that immediately elicit an edit from the existing loss routine would discard the productive gain at site 10. No result here excludes other holdings-based operations or derives autonomous release.

The output records one complete parent map and its per-group cover counts for each realized joint pattern. Run cover_control.py with the four source directories used in #255 in the same order. The two productive gains are scored against the previously established preparation and release result, rather than defining productivity by their measured cover coordinates or responses.
