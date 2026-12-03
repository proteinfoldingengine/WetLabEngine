# When does restoring a common source force an original unit to move?

In the finite fixed-tree model, every family obtained by conservative ancestral transport from one common source can regain global compatibility while every original stays at its current site. Preserving the union of holdings throughout does not remove this option. For the separately documented case-25 unit-grade preparation, every successful repair must instead deliver at least one original to site 1. One unit suffices, even with the final holdings restored exactly. The minimum local cover number necessarily falls during the repair.

These results concern admissible paths. Eventual common-source compatibility is an imposed endpoint condition. None of the proofs supplies an instruction that launches a path. [Prospective question](SILENT_REPAIR_PLAN.md) · [Accepted common-initial transport theorem](COMMON_INITIAL_PAIRWISE_GLOBAL_THEOREM.md) · [Reviewed case-25 initial data](V1652_CASE25_INITIAL_GLUING_CORRECTION.md)

## An exact criterion for repair without original transport

Let H_i be finitely many nonempty ancestor-closed views on a finite rooted tree and U their union. Each view has a nonnegative grade g_i. A non-root leaf loss pushes its grade to its parent and must preserve U. A gain at a child of a held site carries zero grade. Individual originals, when tracked, have strictly positive mass. Call a path silent if every loss carries zero mass. There is no fixed-rank constraint in this theorem.

Let C_i consist of the root, the positive-grade sites in view i, and all their ancestors. Write C for their union. Grade on C_i is inherited by restriction since all omitted sites have grade zero. A common source means a nonnegative mass on the union of the relevant views whose nearest-ancestor projections give every grade.

**Theorem.** A silent path to a globally compatible family with the same union exists if and only if the restricted grades on the C_i have a common source on C.

**Necessity.** Every positive site remains held along a silent path and retains all its units. Its ancestors must also remain held. At a compatible endpoint, push the common source from U to C and then from C to C_i. By composition this gives the same grades as pushing first to the terminal view and then to C_i. The latter gives the original restricted grade, since every site outside C_i has zero grade. This argument also covers a zero-grade role whose compulsory set is just the root.

**Sufficiency.** For v in U let r(v) be its nearest ancestor in C, counting v itself. Set K_i = {v in U : r(v) belongs to C_i}. Each K_i is ancestor-closed, K_i intersects C exactly in C_i, and the K_i cover U. Ancestor closure follows because r sends ancestors to ancestors or to the same site. Extend the common source on C by zero to U. Projection to K_i sends each mass on C to its nearest ancestor in C_i. The resulting grade agrees exactly with the original positives, with zero at every other site. To reach these views, grow each H_i to H_i union K_i in ancestor-first order. Then remove the sites in H_i outside K_i in descendant-first order. The additions maintain coverage during growth and the K_i maintain coverage during deletion. Every loss is legal and outside C_i, so no original moves. These orders exhibit a path. The proof makes no claim that a native process executes these two stages.

**Consequence for the Genesis Pin fixed-tree witness.** If the current family evolved from one common initial source b by these transport rules, let L_i be the initially held sites never cut in role i. The accepted transport normal form gives the current grade by pushing b to L_i and extending by zero. Hence C_i is contained in L_i, and pushing b to C_i gives the restricted current grade. Pushing b to C supplies the required common witness. This covers different initial holdings and initially zero subtrees. The common source used in the proof can be unknown to every individual role.

Thus eventual consistency, conservation, ancestral legality and uninterrupted union coverage together cannot force even one additional original transfer in this common-initial family. Fixed immediate deadlines, prescribed rank paths, or additional restrictions on gaining custody could change the conclusion. The theorem grants no process access to the constructed K_i.

## Case 25 forces a delivery to a particular parent

Use the pinned v16.52 initialization with one original unit per occupied role/site as an **explicit overlay**. All three roles hold sites 0, 1, 5, 6. Each also holds exactly one of the three private leaves 2, 3, 4 below parent 1. Every role sees total mass two in the subtree at 1. These are the reviewed inputs. Initially the three leaf masses require a signed common-source value of minus one at parent 1.

**Any repair path must move an original from leaf 2, 3 or 4 to parent 1.** Until the first such transfer, each original leaf remains held by its original role. That role must still hold parent 1. No mass can enter the subtree from above and its mass for each role stays two, since that role cannot yet cut parent 1. Any global nonnegative source would therefore need at least three units in a subtree whose total is two. Moves elsewhere cannot remove the contradiction. On the first loss of an original private leaf its only possible recipient is site 1, where that role's grade increases. This fixes a receiver site for an unavoidable event along every successful path.

**Rank three is an obstruction.** Union preservation requires another role to hold that leaf before its original holder can lose it. At the first cross-role acquisition of a private leaf, all original leaf holders still hold their leaves. The acquiring role now covers two of the three children, and one other role suffices to cover the third. The branch cover number has fallen from three to two. An exact rank-three-at-every-frame law rules out eventual repair in this preparation.

**Sharp witness.** Choose any one of the three leaves and either of the two other roles as helper. Have the helper gain that leaf, the donor lose it, the donor regain it with zero grade, then the helper lose its zero-grade copy. Global gluing first succeeds on edit two. All initial holdings are restored on edit four. Only the donor's original unit has moved. The reconstructed global mass is zero at the selected leaf and at parent 1, and one at every other site. The donor now holds two original units at parent 1 in its own view. Distinguish that projected value from the global source value there.

| Stage | Branch cover number | Positive original units transferred on this edit | Common source exists |
|---|---:|---:|---|
| Start | 3 | — | No |
| Helper gains | 2 | 0 | No |
| Donor loses | 2 | 1 | Yes |
| Donor regains | 2 | 0 | Yes |
| Helper loses | 3 | 0 | Yes |

At least two edits are required to first repair because prior coverage is required for the first positive loss. With the additional requirement of exactly restoring the initial holdings, the donor must regain and the helper must eventually lose its copy. These four membership edits are distinct. The witness attains both bounds. The unlabelled preparation admits every simultaneous permutation of the three private leaves and their roles. Thus all three sources remain symmetry-equivalent even though their recipient is uniquely determined.

For the analogous mathematical star with n private leaves, one per role, and one unit at each private leaf and at its parent in every corresponding view, at most two private originals can remain unmoved at compatibility. If any survives, its role continues to see subtree total two, and every surviving private original still requires a unit at its own leaf. If none survives the bound is automatic. For n at least three, n−2 original transfers suffice: apply the four-edit relay to each of n−2 distinct leaves. In the final common source put one unit at each of the two surviving leaves and zero elsewhere in the star; exterior shared sites, if present, retain their common masses. This extension is analytical and requires mutually identical exterior data. Case 25 uses n=3.

## Evidence and physical boundary

The [single-case check](silent_repair_case25.py) imports the pinned v16.52 initializer, v16.26 atomic loss and its separate verifier, and v16.23 positive gluing. It checks all six choices related by symmetry and independently pushes each successful global source back to all three views. The [receipt](silent_repair_case25.json) lists the ranks and sources after every edit. From the repository root run:

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
python -B "$audit/silent_repair_case25.py" "$PWD" | diff - "$audit/silent_repair_case25.json"
```

Case 25 starts outside the common-initial family under the supplied overlay. Its target profile is (1,3); it supplies no example of launch before an original rank-two ternary read. This constructed relay tests the admissible mathematics, not an observed normalizer path. The two results distinguish what additional physics must explain. For common-initial transport it must exclude a whole class of silent repairs to compel original transfer. For case 25 a demand for eventual compatibility already forces a receiver site, but a physical theory would still need to explain the preparation, that demand, how to cross the rank barrier and how the resulting grade enters a native consumer.
