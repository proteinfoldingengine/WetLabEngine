# Correction, identity and the information a correction must retain

15 December 2026 · Finite research result · Independent review pending · Physical bridge NOT_DERIVED

**Two claims can be separated.** The chart relationships can determine a unique outcome conditional on continuing a specified kind of move. The existing cover trigger stays false even as this happens. Anonymous membership structure can identify the roles in a record. Distinguishability alone does not specify which item in another record plays the same role.

| Question | Answer in the tested model |
|---|---|
| Does every legal loss create instability? | No. 3,872 of 24,200 possible single withdrawals leave the record stable. |
| Does the existing trigger require correction? | No. An optimal cover survives every prefix of every tested three-source correction. |
| Is an endpoint prescribed in the new calculation? | No. All maximal serial paths of strict local improvement agree for this family. The requirement to continue improving is supplied. |
| Can anonymous structures identify chart roles? | Yes, given the within-record incidence relation. The 4,760 immediate snapshots each have a unique chart correspondence to an independently renamed copy. |
| Does that identify the original event? | No. Multiple distinct event records lead to the identical corrected atlas. |

## 1. A correction test with no target state

The [atlas](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/orbit_probe.py#L40-L54) relates 121 chart rows to 968 leaf columns. A holder is a chart containing a particular leaf. Each leaf initially has 25 holders. We used the [previous inverse stability theorem](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_minimum_work_necessity/README.md) and the [repeated two-arm construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/classes.py). There are 2,380 source triples up to translation, each with two alternatives. Three sources each withdraw four leaves of distinct original holder types.

At a chart infer the nonnegative, normalized weights on other charts that minimize the number of strict one-leaf improvements. On the intact atlas the unique answer assigns one quarter to each of four charts. On that neighborhood a held leaf is unstable when fewer than two neighbors hold it. An absent leaf is unstable when more than two hold it. Ties require no change. This test extends the archived [majority diagnostic](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/orbit_probe.py#L83-L91). The archive does not instruct a chart to act on it.

For this experiment allow any one strict improvement at a time, preserving the full leaf union. Continue until none is available. A move reduces the sum of disagreements on the original undirected graph by at least two. This finite integer prevents cycles. Both addition and withdrawal are allowed in the general diagnostic. The [archived atomic function](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L20-L27) implements withdrawals only.

| Outcome under this extra continuation rule | All possible single withdrawals |
|---|---:|
| Already stable | 3,872 |
| Only endpoint is restoration | 968 |
| Unique endpoint with three further losses | 15,488 |
| Different possible endpoints | 3,872 |

The [enumeration](corrections.py) exhausts each of 484 distinct holder sets at each of its 25 possible first losses, with multiplicity two for the twin leaves. These counts describe possibilities, without a probability law. [Output](corrections.txt).

### Why the three-source family has one endpoint

For each of its 12 edited leaves, four of its original holders form an isolated square within the subgraph of holders. The square for source 0 is {0,111,120,99}. The others are translations. Removing one corner leaves a path of three. Both endpoints of the path are unstable. Removing either leaves two choices, and removing either of those leaves the final singleton. The other 21 holders remain stable. No absent leaf becomes unstable. The script checks all proper subsets of the square for all translated column choices.

Each such leaf has four serial correction orders and one final holder set. Distinct columns evolve independently. Over the 12 leaves, every maximal path makes **36 further withdrawals**. There are exactly 4¹² × 36! / (3!)¹² such orders. The endpoint is unique for each input and generally differs from the original. Both arms still have equal row counts and pair work at completion. Different shapes of withdrawal need not have this property, as the table shows.

**The inferred weights remain unique throughout.** At a given row let k be its current strict failures, all on held leaves. Any competing fixed row of weights had at least 24 failures initially by the [sharp bound](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_minimum_work_necessity/stability.py). On these k columns the center still holds the leaf. Deleting other holdings cannot remove a competing failure already present there, because its weights are nonnegative. At most 12−k other altered columns can repair an initial failure. The competing score is at least 12+k, exceeding k. This proves that recomputing the minimizing row at every step gives the same graph. Consulting the original graph in the replay is a computational shortcut. A physical participant has not been shown to perform the inference.

### Why the archived operation does not launch the correction

The full-atlas trigger tests whether every previous minimum cover ceases to cover the old union. Let q be the original minimum size. A known line of 11 charts covers all leaves. At most 12 charts lose memberships in any of the tested paths.

* For q ≤ 10, translate any optimal cover in all 121 ways. Each touched row excludes at most q translations, so at most 120 translations are excluded. One optimal cover survives untouched.
* For q = 11, the script verifies that all eleven translates of the line remain covers even at every terminal record. They therefore cover at every earlier deletion-only prefix.

Withdrawals cannot decrease the minimum cover size when the union remains full. A surviving optimum at each step establishes that the trigger is false throughout. This extends the [earlier ten-row argument](https://github.com/proteinfoldingengine/WetLabEngine/blob/1566736e090a6c37add423b020dda004ee24d26e/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/intrinsic_first_actor/RESULT.md#L30-L40). The proof concerns the full atlas. The code also calls the original primitive on small families as separate legality checks.

For example, after 0 loses leaf 41, both 111 and 120 are unstable. An unrelated legal withdrawal of leaf 1 at 1 leaves both failures untouched. The final withdrawal at 99 on the tested correction path has a surviving witness elsewhere, but no remaining holder among its four neighbors. Restrict the union test to that neighborhood and the final withdrawal fails. A certificate using an outside holder succeeds. Thus even the conditional result depends on what information is accessible. No spontaneous execution follows from the proof. The [earlier shortest-return experiment](https://github.com/proteinfoldingengine/WetLabEngine/blob/1566736e090a6c37add423b020dda004ee24d26e/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/intrinsic_first_actor/RESULT.md#L1-L21) also shows how changing the objective can favor restoring the source instead.

## 2. Does global distinguishability establish identity?

Suppose two records each have n ≥ 2 distinguishable alternatives. Even granting the partition into two records, the distinguishability tables alone admit independent permutations P and Q. A bijection F selected solely from those data must satisfy F = Q F P⁻¹ for all such permutations. Set P to the identity and Q to any transposition. No bijection satisfies this. The only invariant doubly stochastic assignment is uniform. Perfectly orthogonal quantum alternatives realize this counterexample. No assumption about time or a particular observer is required. A common physical encoding, correlations, a cross-record overlap or a comparison operation would be additional data.

**A chart counterexample.** Two alternative histories start on the same atlas. Chart 0 withdraws leaves 1 and 12. Chart 2 withdraws 1 and 496 in A, or 485 and 12 in B. Initially (1,485) and (12,496) are twin pairs. Swapping both pairs within row 2 alone maps its entire local sequence between the histories. All other row sequences agree. The terminal row populations, holder-count distribution and all 7,260 pair-work values agree. The [test](matching.py) checks these equalities and the stock withdrawal certificates.

| At the end of the four supplied withdrawals | A | B |
|---|---:|---:|
| Strict violations, including additions | 7 | 3 |
| Further losses if only strict withdrawals are exhausted | 13 | 2 |
| Unresolved strict violations after that | 0 | 1 |

For withdrawals alone the closure removes vertices with fewer than two remaining adjacent holders. Degrees of surviving vertices can only decrease. No such deletion can remove a vertex of a stable subset, since that subset supplies at least two neighbors. Hence exhaustion yields the same largest stable holder subset in any order. An unresolved addition can remain. Only three columns changed, so the original weights stay uniquely optimal by the 24-violation gap.

This example grants chart identities and even the endpoint work matrix. The complete intermediate work transcript differs at step three, and stock receipts with global leaf identifiers would distinguish the histories. In a simpler control, withdrawing leaf 2 or 3 at 0 yields exactly the same minimum edges, but two violations versus none. [Recorded checks](matching.txt).

## 3. The extra information supplied by incidence

The [anonymous alignment proof](identity.md) treats the charts and leaves as unnamed vertices of two different kinds. It retains which incidences are shared inside a snapshot. That relation is stronger than independent private names or global distinguishability alone.

All 4,760 immediate snapshots identify the chart correspondence to an isomorphic copy uniquely. The 472 untouched twin pairs still permit 2⁴⁷² leaf bijections. At completion the twelve shortened columns still have a unique joint matching to their original types in every triple. With four sources even that matching can become ambiguous. After correction 2,320 of 2,380 classes per arm retain unique chart alignment. This is a mathematical identifiability test. No comparison procedure is attributed to the physical model.

## 4. The information cost of a common endpoint

Take the completed example with sources {0,1,66} in arm A. Its chart symmetry group is trivial, verified in [identity.py](identity.py). Hold fixed the same twelve selected leaves and their squares. For this expanded control allow the initial missing corner to be chosen independently in each square. This expands the original three-source preparation family. Each of the 4¹² = 16,777,216 inputs produces the very same completed array. The trigger proof and weight bound apply throughout these paths too.

The inputs are distinct even up to global renaming. An isomorphism of two inputs would also map their unique completions to one another, since the inference and permitted improvements commute with renaming. The terminal chart symmetry is trivial. Its twelve 21-holder columns are distinct and therefore individually fixed. This fixes each initial missing corner, so different choices cannot be isomorphic.

If a reversible quantum implementation accepts these alternatives as orthogonal inputs and leaves the chart register in one fixed pure output, the remaining system must support at least 4¹² orthogonal states. Indeed inner products are preserved and the common output factor has inner product one. That requires **at least 24 qubits of capacity** in the remaining system. More generally the output subspace compatible with the common displayed record must have dimension at least 4¹². This counts capacity under exact preservation, with no prediction of a literal memory bank. It does not show that the atlas constructs such a complement. See the [related reversible-withdrawal analysis](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7751512654).

The open physical question is whether an existing interaction uses the distinction retained by the complement to provide a reference for a later record. The bound establishes a need for retained information conditional on reversible correction. It cannot make correction occur.

## Reproduction

In this directory, with Python 3.10 or later and assertions enabled, run in Bash

```bash
set -eo pipefail
for test in corrections matching identity
do
  python3 "$test.py" | diff - "$test.txt"
done
```

The [loader](envdata.py) uses the sibling [verified inputs](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_minimum_work_necessity/inputs.py) and [class construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/classes.py). The preliminary output from classes.py reports zero external JSONL comparisons because the class orbits are rebuilt internally. [Earlier raw-output comparison](https://github.com/proteinfoldingengine/WetLabEngine/blob/9bc24588292d85e51e2b0b1b059b7b6b2c685244/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/compare.txt).
