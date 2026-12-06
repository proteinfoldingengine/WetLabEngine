# Frozen hypothesis: does the actual q=3 support consumer read P1 origin identity?
Date: 2026-12-06 America/Phoenix.

## Previously independently accepted baseline
PR #228 P1_Q3_FIXED_CUT_PAIR_CONSUMER.md at source SHA 70e81f20c473e7a760b06dccddbd211732257865; independent Gemini accepted at SHA 5dc686db57e2868a5482f82e1bea434502fd2154, workflow run 47667469529. Original v16.53 producer.py blob 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80 and verifier.py blob 54e23706c170d0bb82c1b78161290145b6b99af7. These archived operations must not be modified.

The actual A stock path at frame19 has four role masks [539,551,673,865]; B frame18 has [539,871,673,545]. They have same exterior, same root memberships, same pending deletion of role3 at root5. In A role3 holds the pair at leaf sites6,8, in B role1 holds it. A's next genuine clearance edits copy role3 pair to role1 and erase it, B's root cut is direct. A frame23 equals B frame18, and both stock suffixes coincide. This is a real **support-sensitive native consumer**, NOT yet a read of P1 origin grade. The original invocation, root plan, site and role ordering remain supplied.

## New counterfactual, explicitly NOT an original stock grade input

Use one pinned actual A state (the exact unchanged membership tuple), and two origin-grade preparations:
- W6: one nonnegative original unit at site6, no unit at site8.
- W8: one nonnegative original unit at site8, no unit at site6.

Both sites are genuine currently present proper descendants of root5 and are held in role3 under the A memberships; these are mathematically valid `F_X` extensive grade vectors on the common unchanged full site carrier. Total original grade is one in each. **This deliberately isolates the source identity while holding every original executable bit and pending plan fixed.** The grade is an auxiliary P1 diagnostic, not an argument accepted by stock `normalize` or `clear_role`. It is not a claim that a grade was carried or acquired in the original code. To count as an authentic grade-sensitive event one would need an **existing** executable read of this grade and a changed stock action with all executable inputs otherwise fixed.

### Registered predictions / falsifiers
1. The two original-grade decorations W6/W8 differ as finite graded states and have the same total=1. On a retained view including both site6 and site8 they are distinguishable. On the coarse retained root/ancestor-only view (retain root5 but not 6/8), P1 pushforward makes both e_5, erasing the distinction; the nearest-retained-ancestor typing must be made explicit.
2. The exact unchanged original v16.53 `normalize(A,tree,4,[3,2,2])` shall return the **same full primitive path** for both grades because it is invoked on the same actual stock A masks and never accepts either extra grade as an input. It includes the actual four clearance edits and the same planned cut. Original `verifier.path_check` and both original q3 regression checks must accept.
3. Stock B with the pair under role1 remains a **positive sensitivity control**: for the same pending role3 root cut it does not perform the four edits. Thus the experiment is not claiming a state-insensitive worker; the observable branch depends on support membership.
4. Source inspection: check actual argument signatures for `normalize`, `clear_role`, `lift_root_path`; check no P1 grade operand is accepted and no hidden origin-grade read exists in this pinned source path. This is a bounded program contract, not a global no-go over future programs.
5. Before any comparison, verify A and B are the true matched reviewed original states and equality of pending root suffixes as in the accepted baseline. Deliberate mutation (alter role3 leaf6 bit) must be detected as a changed *support* or rejected—not misreported as a grade effect.
6. Do not assign P1 physical unit movement to the role3→role1 membership copy; P1 grade moves only under **typed site contractions**, not role membership replacements. No contraction of site6 or site8 occurs in this q3 support clearance. A proposed grade-on-role copying rule would be a new physical/model postulate and is prohibited.

## Process and decision
Preregister before writing/running experiment. Independent reproducible checker, immutable source hashes, original producer and verifier, full stdout and rejecting controls, named source phase, and GitHub Action receipt. Publish all negative findings and test failures; notify PR #111 bots. New branch from accepted PR #228 review commit, draft PR back into `research/clip-active-receiver` if supported; do not merge without independent mathematical review.

A PASS supports only the typed **provenance-operand noninterference for the stock worker**, not a theorem that source provenance is physically irrelevant. A FAIL must preserve logs and examine actual input. No derived first act, time, quantum coupling or geometry is claimed. `native_bridge=NOT_DERIVED`.
