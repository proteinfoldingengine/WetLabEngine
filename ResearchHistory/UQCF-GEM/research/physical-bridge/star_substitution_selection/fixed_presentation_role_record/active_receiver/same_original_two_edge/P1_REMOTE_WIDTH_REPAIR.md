# A remote change in support can select the unique immediate repair

In a 39-site stock replay, withdrawing one remote membership and supplying its resulting rank changes which holder the worker removes at site 2. Both receiving states admit exactly one single edit that immediately reconstructs the donor. In the width-two run the worker takes it. In the width-one run the worker takes a different legal edit. Both runs start with the same donor and site-2 memberships, take the same first site-2 action, and have the same site-2 holdings and numerical grade records immediately before the second action. The unmodified worker uses its structural rules. An external grade reader establishes whether its choice repairs the disagreement.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7461599831) · [Previous local-history result](P1_LOCAL_WITHDRAWAL_HISTORY.md) · [Executable](v1653_remote_width_repair.py) · [Exact results](v1653_remote_width_repair.json)

## One membership eleven edges away

Keep the 39-site tree, four roles, unit source at site 26, initial receiver, role order (0,2,1,3), and child order fixed. Site 12 has two leaves. Role 0 holds the first. In the width-one preparation roles 0 and 2 hold the second leaf, site 14. Remove role 0 from site 14 to make the two leaves disjoint. This is the only initial membership difference. The required hitting rank at their parent changes from one to two. This is the only difference in the supplied target profile. The archive's coordinate function and independent verifier both recover those targets from the initial holdings.

The membership intervention is eleven tree edges from site 2. The changed rank is ten edges away. The worker computes a subtree width of one or two at site 2 from the supplied target profile. Its first action at site 2 is the same in both runs, adding role 3. Immediately before its second local action, roles 0, 2 and 3 hold the site, only role 2 has a unit at the site itself, and roles 0 and 2 have positive donor mass in its subtree. The external joint reader refuses in both cases. The receiver's subtree memberships and the worker's width can distinguish the runs.

| Observation at site 2 | Width one | Width two |
|---|---|---|
| Prior global edit count | 56 | 43 |
| All legal next losses at site 2 within the rank budget | Roles 2, 3 | Role 3 |
| Admissible single edits over the whole tree | 27 | 36 |
| Edits that immediately recover the exact donor | Withdraw role 3 at site 2 only | Withdraw role 3 at site 2 only |
| Actual second site-2 action | Withdraw role 2 | Withdraw role 3 |
| Role 2's unit immediately afterward | Moves to parent 1 | Stays at site 2 |
| Joint read immediately afterward | Refused | Recovers the donor at 26 |
| Joint read at the canonical endpoint | Recovers the donor at 26 | Recovers the donor at 26 |

The unique-repair comparison is exhaustive over structurally valid one-membership edits whose new state has total rank deviation at most one. Each is evaluated with the archived grade update and joint reader. On the higher-width arm the returned subtree holdings also exclude role 2 as a legal immediate loss at site 2. The original recursive root plan directly yields the two observed local actions. Trace observation leaves both full paths identical to a separate uninstrumented run. Substituting a compatible unit source at the root yields the same stock paths and local actions; the external reader accepts immediately before and after in that control. Thus a structural constraint can force the edit that repairs this disagreement even though disagreement provides no input to the selection.

## Dependence on role order

We also ran all nine nonempty assignments of roles drawn from {0,2} to the two remote leaves, each under all 24 role presentations. The seven assignments in which the leaves share a role have width one; the two disjoint assignments have width two. Every run passed the independent membership-path verifier. Peak total rank deviation was zero in 180 paths and one in 36. For each fixed presentation and width, the entire sequence of membership changes at site 2 was the same across that width's leaf assignments.

| Role 2 held site 2 continuously | Presentations |
|---|---:|
| At both widths | 6 |
| At width two only | 6 |
| At width one only | 0 |
| At neither width | 12 |

Exactly the six presentations putting role 2 second switch its continuous retention. This is a statement about this finite family. The full grade-repair census in the preceding table is for the indicated matched pair and presentation. The nine-assignment extension and exhaustive one-edit grade checks were added after registration.

## What reaches the caller in the earlier one-fork and two-fork pair

Trace the previous 39-site pair with the identity role order and unchanged preparations. After its first child call, the outer worker possesses different returned membership rows, which reappear in the corresponding part of its own table. Each input still gives width two at the relevant child. The full outer sequence of planned root edits agrees. At the stock clearance of child 1, the distinct roles occupying proper descendants are {0,2} in each run. The worker chooses the same replacement 1 for withdrawing role 2.

The worker then copies role 2's memberships to role 1 at twelve sites in the one-fork run and fourteen in the two-fork run, and removes role 2 from those same sites in reverse order. The additional sites are 15 and 17. These counts and addresses are checked against the actual primitive edit streams. Both runs still withdraw role 2 at site 2. The remote difference therefore survives the recursive return and changes actual writes. The width and the set of used roles coincide, allowing the same destructive withdrawal in the two-fork arm documented in the earlier study.

## Scope and reproduction

The tree, entry call, ordering and rank profile are supplied. The original worker computes the width from that profile. We verified that the initial membership tables realize the profiles; the experiment supplies them separately to the worker. The return values are membership rows. The transported grades and recovery objective enter only the retrospective tests. Neither the grade comparison nor the remote incidence intervention was generated spontaneously. Whether an inherited disagreement record reaches the decision and changes the action with structural inputs fixed remains open.

Run `python v1653_remote_width_repair.py` from this directory and compare stdout with the adjacent JSON. Original producer, verifier and grade modules are pinned by the imported harness. The results here are an author-side replay submitted for independent scientific review.
