# Retaining the receipt to exact rank forces an original release

## Rank bound

At a node with n nonempty child rows, let the cover rank q be the minimum number of labels meeting all rows. Suppose x is held on m positive rows. Pick x, then pick one available label from each uncovered row. This constructs a cover of size at most 1+n−m, so **m ≤ n−q+1**. For the four-child target q=3 this caps the final multiplicity of every label at two. In an excursion to q=2 the cap rises to three. The inequality applies to each observed state without any assumption about an endpoint selected by the producer.

In the studied preparation the two original 0 units occupy sites 2 and 3. If the distinct site 4 holds 0 at any rank-three state, at least one original site has already lost its 0. More generally, starting with m₀ original holders, b new distinct holders at a rank-q observation force at least max(0,m₀+b−(n−q+1)) of the original holdings absent then. The count concerns incidences of one physical label. It needs neither cross-label identification nor a stored rank observer. It is a constraint on allowed states. It does not initiate a transfer or specify which original unit moves.

## Every stock visit, without conditioning on an upcoming transfer

Fix the #221 physical input with Q leaves (0,0,1,2), and the intermediate rows (012,012,1,02). All six other sites are fixed while Q runs. Test every frame of all 144 Q-first calls on that start (24 orders times six palettes). Filter on both original 0 units remaining intact. Compare each complete original call with independent reconstruction and verify its exact canonical endpoint. The 16 matching visits occur once each in 16 distinct calls. Event counts refer to the suffix after that visit.

| Data held fixed in addition to the physical state and start | Visits | Original cut next | Original cut by return | +0 at site 4 by return |
|---|---:|---:|---:|---:|
| None | 16 | 6 | 16 | 4 |
| Physical palette (0,1,2) | 2 | 2 | 2 | 2 |
| Every site’s separate focal prefix | 6 | 2 | 6 | 2 |
| Complete focal global prefix | 3 | 1 | 3 | 1 |
| Focal global prefix and palette | 1 | 1 | 1 | 1 |
| Focal physical endpoint | 2 | 2 | 2 | 2 |

The three exact-prefix calls even share the same child order (4,5,2,3). All execute the first five edits encoded by 0b192d1b2f. With palette (0,1,2) the next edit cuts original 0 at site 2 and the subsequent edit fills site 4. With either (1,0,2) or (1,2,0) the next edit is instead −1 at site 2 and neither suffix gives 0 to site 4. Across the 16, every actual receipt follows an original cut. Each recorded canonical endpoint excludes 0 at one or both initial holders, accounting for the eventual stock loss. In the original complementary-cover routine the supplied target and palette set the goal vacancy and the first unsettled label. The five-edit prefix and the vacancy alone do not force the next physical edit, even with the sibling order fixed.

## Admissible alternatives and sharpness

From the same five-edit prefix, first remove the inserted 0 at site 5, then give 0 to site 4. Sites 2 and 3 both keep their original 0 through receipt. All four controls below pass the unchanged full path verifier, reach its exact canonical endpoint in the stated physical presentation, and have peak excursion one. The latter three distinct endpoints are explicitly supplied as comparisons. The alternative continuations are verified signed paths, not executions selected by the stock planner.

- Undo the two new edits and follow the original suffix. The first receipt precedes either original cut even with the same preparation, global prefix, physical endpoint and verifier presentation as the focal stock run.
- Undo the two new edits and reverse the initial five additions. Both originals survive throughout, the receiver relinquishes 0, and the endpoint is the initial physical table, canonical under the identity presentation.
- Keep the receipt at site 4, then cut 0 at site 3. Trim the remaining rows to (0,1,0,2). Site 2 retains its original 0 throughout.
- Keep the receipt at site 4, then cut 0 at site 2. Trim to (1,0,0,2). Site 3 retains its original 0 throughout.

The last two controls attain the lower bound of one original loss while giving opposite survivors. The obligation arises **by restoration of exact rank with the receipt still present**. Neither the earlier receipt nor the excursion-one condition alone compels a particular original donor to act first. This extends the earlier three-peer certificate: the two admissible ranks imply different multiplicity caps. The active worker already checks rank, but the proof adds no new activation rule and makes no claim that rank itself causes an update.

## Reproduce

Run `python3 -B launch_completion.py` beside the frozen #221 scripts and compare stdout byte-for-byte with `launch_completion.json`. The JSON includes all 16 full prefixes and suffixes, not only the four transfer cases. The retained-receipt inequality and its two sharpness controls were developed after the registered stock scan.

[Prospective stock test](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7319953911) · [Earlier source-fork proof](SOURCE_FORK.md) · [Original cover worker](https://github.com/proteinfoldingengine/WetLabEngine/blob/463cc0a7f1e0b285ab67b0f0372117d6702b3be5/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/cover.py)
