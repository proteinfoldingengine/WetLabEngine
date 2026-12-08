# A leaf original survives a whole-call membership return and two onward withdrawals

Two unchanged v16.53 calls on a 13-site tree differ initially by one role-2 membership at leaf 6. In the original-bearing arm, the first stock withdrawal moves that leaf's original to its parent R under the existing P1 custody rule. Sixteen primitive edits later, counting from entry, the entire membership table equals its starting value. R still owns the leaf's original. Later stock withdrawals move that original from R to its parent and then to the root. At aligned boundaries every membership, every subsequent membership edit, and the emitted stock trace agree across the two arms. The extra original changes the transported amount while leaving the action selection identical.

[Registered question](https://github.com/proteinfoldingengine/WetLabEngine/blob/da551cf88c34bdd7b60c02eaff541f98a859d03f/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/WHOLE_CALL_CUSTODY_PLAN.md). The fixture was selected after screening and embedding a smaller recursive witness. It is a whole-call result. The two compared visits straddle recursive child work, beyond the boundary of the earlier [single-root-lift theorem](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7448049144).

## Fixture and comparison

In preorder the root has children 1,10,11,12. Site 1 has children 2,7,8,9. R (site 2) has children 3 and 6, and site 3 has leaves 4 and 5. Every other site is a leaf. The target ranks in preorder are (1,1,1,2). There are four roles in default order. The complete input masks in role order are [8159,1,111,3] and [8159,1,47,3]. Their XOR consists solely of site 6 in role 2. In particular the internal receiver's own starting holdings and original masks agree, although its full starting subtree differs at that leaf.

| Observation | Original present initially at leaf 6 | Original absent initially at leaf 6 |
|---|---|---|
| First occurrence of the same whole membership | Entry, offset 0 | Offset 1, after leaf 6 gains an empty role-2 slot |
| Return to that membership | Offset 16 | Offset 17 |
| Role-2 originals held at R on return | Sites 2 and 6 | Site 2 alone |
| R withdraws role 2 | Edit 33, four originals leave R | Edit 34, three originals leave R |
| R's parent withdraws role 2 | Edit 34, five originals move to the root | Edit 35, four originals move to the root |
| Complete path | 54 edits, peak rank excursion 0 | 55 edits, peak rank excursion 0 |

The earlier withdrawal at leaf 6 happens at edit 1 in the original-bearing arm. The later gain restores its membership with zero originals. Across all 55 aligned frames, the only difference anywhere in the custody tables is that single site-6 original. Its successive owners are sites 6, 2, 1 and 0. Membership endpoints agree, and the original remains at site 0. The matched suffix covers the entire original-bearing path and the control from offset 1 onward. Both runs are complete calls from their own entries. Neither receives a supplied later cut, restart or intermediate edit.

## What was retained

The inner four-child root attains its entire local palette at offset 8 in the original-bearing arm. The earlier and later visits bracket that saturation, but the original was already at R from edit 1. The control also reaches saturation, one edit later, with no leaf-6 original. The outer root reaches full support only after the return, at offsets 27 through 33 in the original-bearing arm. Thus the retained distinction has a specific cause, the initial leaf original transferred at its first loss. It does not identify saturation.

The stock normalizer works on membership. The amount and identity transported are consequences of applying the inherited P1 rule to its actual edits. To cross-check that interpretation, the replay independently applies the original v16.25 scalar `push_between` on each original basis unit for every withdrawal, and zero extension for gains. It agrees at every checked step with the owner-mask replay. Neither audit is part of the v16.53 decision procedure. This supplies a stock route carrying a retained distinction, while a native decision conditioned on that distinction remains open.

Run `python v1653_whole_call_custody.py` and compare its output with `v1653_whole_call_custody.json`. Both complete trajectories pass the independent historical membership verifier. Scientific review of this new comparison has been requested separately.
