# A cut writes a mark that survives complete agreement of original ownership

Two complete, verified M9 calls start from identical physical holdings, the same allocation of 35 original units, and the same target. Their supplied guard shifts differ. They converge to the same six-parent table and the same remaining 16 parent edits. At the last edge where original custody differs, the inherited clearance writes label 0 onto leaf 17 in one history and leaf 18 in the other. The ensuing parent loss puts the last differing original at the root in both runs. **Seven intervening parent edits later, the original worker reads that new 0 holding and edits precisely the leaf that received it.** Every original already has the same owner across histories.

There is also an order-independent consequence. From the parent-table join, *every* completion using the local clearance law and reaching the specified terminal row must act at the leaf currently holding 4. This fixes the recipient without prescribing the sequence of parent operations. The terminal target, hierarchy and initial invocation remain inputs.

The [prior 19-site witness](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9449e50745632e4650ff52ef6684765d8c00594/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/clearance_order_and_custody/RESULT.md) had an identical fine suffix. The [agent's reconstruction](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7361457755) showed that its custody contrast vanished after the second common cut. The present pair uses a different shared target and retains different fine holdings through the common loss. [Pre-execution plan](PLAN.md)

## The two actual executions

The initial rows are those of the smallest registered M9 case. The common target in site order is ({3,4}, full, full, {2,4}, {0,1}, {2,3}), with palette {0,1,2,3,4}. The focal parent is site 16, with leaves 17 and 18. Neither a leaf address nor a manually assembled parent word is passed to either complete call. The guard shifts are 2 and 4. Each call passes the original full-record verifier.

| At parent 16 | Shift 2 | Shift 4 |
|---|---|---|
| At the common parent-table join | Leaves 17,18 hold 2,4 | Leaves 17,18 hold 4,2 |
| Immediately before the common cut of 2 | Original (16,2) at site 16 | Original (16,2) already at root 0 |
| Clearance during this cut | Leaf 17 gains 0, loses 2 | Leaf 18 gains 0, loses 2 |
| Parent 16 then loses 2 | One original goes to root 0 | Zero originals move |
| Next common cut, of 4 | Leaf 18 gains 1, loses 4 | Leaf 17 gains 1, loses 4 |
| Later common cut, of 0 | Leaf **17** gains 2, loses 0 | Leaf **18** gains 2, loses 0 |

The common parent suffix begins at boundaries 22/30. The cut of 2 occurs at 28/36 and the later cut of 0 at 36/44. The first cut adds the mark *before* the parent loses its original. Neither leaf held 0 immediately before the writer. Only the written leaf holds 0 at all 14 fine states from completion of the writer through entry to the reader. The later caller obtains its descendant operand from the current support of 0. The marked tip's subsequent loss of 0 moves zero original units in both cases. A third different recipient occurs at the final cut of 1. Other fine sites also differ, but the code reads only the proper descendants of the selected parent to find the occupied tip. Those are exactly sites 17 and 18. [Primitive frames and original identities](witness.json) · [M9 caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9449e50745632e4650ff52ef6684765d8c00594/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L296-L323) · [Inherited clearance](https://github.com/proteinfoldingengine/WetLabEngine/blob/f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L35-L69)

The unit born at (16,2) is the only original with different owners immediately before that loss. All 35 individual locations agree immediately afterwards and at every subsequent parent boundary. The primitive histories of original locations also agree after consecutive repetitions are suppressed. We verified the location of each original and checked the exact mass at every surviving address against the archived typed P1 pushforward on every loss. The reader uses a surviving record of a membership write. The mark reflects the tip that held 2 when the clearance ran. There is no demonstrated causal coupling from the amount of original grade to the choice of that tip.

## What follows without a supplied future schedule

Let P be the current row of a parent with h tips holding distinct singleton roles. Let T be its required terminal row. A parent addition leaves the tips alone. A deletion of an occupied role x replaces it at its tip with an unused role in P and then removes x at the parent.

**Forced recipient.** If tip v currently holds x and x is absent from T, every finite completion to T includes a first parent loss of x. Until then v must retain x. Other deletions act on their own occupied tips and are forbidden to select an already active x as a spare. The first loss of x must therefore clear v. This fixes both occurrence and address conditional on completion. It assigns no physical clock, next global edge or numeric label priority. In particular, the join has focal row {2,4} and target {2,3}. The leaf holding 4 at the join will have to act, even on continuations omitting the stock detour through a cut of 2.

**Forced use of a newly written mark.** Immediately before the stock cut of 2 the focal row is {0,1,2,4} and its tips hold 2 and 4. Either legal spare, 0 or 1, lies outside T. Consequently the replacement written at the former holder of 2 must itself be read and removed there on every completing continuation. This holds even if the two histories use different spare priorities. The actual runs choose 0 in both. The initial cut of 2 is an input to this second implication.

The local converse holds in the unrestricted row model: if x belongs to T, add the missing target roles and then remove the surplus roles. This gives a completion retaining x at v whenever the endpoint has at least h roles. Global constraints in a particular caller may narrow that family. For the five-label, two-tip test we enumerated all 160 local states and both marked tips per state. From each of the four post-write alternatives, forbidding the marked read leaves 32 reachable states and zero target states. [Exhaustive local check](obligation.json)

**A conditional derivation of the replacement role.** At the full-table join exactly ten parent incidences differ from the target. There are 201,600 ten-edit orderings that keep every row at width at least two and the parent hitting number between two and three. A subset recurrence counts them by summing all admissible next target-directed toggles. Existence of such an ordering attains the ten-edit lower bound. In every shortest completion the focal row must add 3 before it can remove 4, since it starts at width two. There is then exactly one spare, 3. This forces a 4-to-3 transfer at the already determined leaf on every such shortest completion. We lifted one full alternative from each *actual* joined fine state using the bound historical clearance helper, and the stock nested-path checker accepted both. The original M9 suffix has 16 parent edits. Shortest completion is an additional mathematical criterion; the archive does not establish it as the physical dynamics. [Count and admissible lifts](shortest.json)

## Can P1 itself select the spare?

In the symmetric seven-site fixture, start the two tips at 0 and 1, with candidate spares 2 and 3. Delete and restore just one unused spare at their parent. The full holdings return exactly. The local original grades of the two spare roles are now (0,1) or (1,0), depending on the excursion. Thus original custody *can* break the exchange symmetry of the enriched state before the common cut of 0. Nevertheless, in each case the unmodified worker selects 2 in 12 of the 24 priority orders and 3 in the other 12. With the order fixed, exchanging the two grades leaves the choice unchanged. Following a higher or a lower grade would require a binding rule. [Seven-site controls](spares.json)

There is a sharper restriction on scoring the alternatives by their P1 consequences. For the M9 two-level model with unit originals at entry and zero at a new holding, each original born at a parent or one of its tips stays at its birth address at completed parent boundaries until the first loss of that role at the parent. At that edge it reaches the permanent root. This is because the only code that removes an occupied tip role is clearance for its own parent loss. An original born at the root stays there. Therefore fixing the entry state and parent word fixes the *entire sequence of original-owner maps at completed parent boundaries* regardless of legal choices of spares. In the seven-site controls the full post-cut original owners agree across both possible choices for each fixed preparation. An objective using only those owner maps cannot rank the two choices for a fixed parent word.

## Scope and reproducibility

The complete-call scan tested all 360 target layouts obtained by permuting the six target rows; 1,080 of 2,160 calls passed the stock verifier. Among 1,080 verified within-target pairs, exactly one produced different descendant edits after complete original custody agreed on a common parent suffix. That pair gave three opposite-tip responses. None queried the same role at the same branch as the last extinguished original difference. The later read instead consumes the new 0 mark. The theorem and the finite graph and shortest-path checks are follow-ups to the registered comparison. [Panel results](panel.json)

The outstanding upstream question is what fixes the terminal constraint or commits the parent to an operation without the supplied guard. The projected shortest completion provides an explicit legal route avoiding the stock focal cut of 2. The established conditional necessity of the cut of 4 and of consuming any out-of-target mark gives a test for a proposed derivation of the target.

From the repository root in a checkout containing the original bound commit, run the following. The archived source and P1 dependencies are pinned through the preceding sibling audits.

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/after_custody_coalescence
for name in panel witness spares obligation shortest
do
    python -B "$d/$name.py" "$PWD" > "/tmp/uqcf-after-$name.json" || exit 1
    cmp "$d/$name.json" "/tmp/uqcf-after-$name.json" || exit 1
done
```
