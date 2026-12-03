# A native second-sibling write, and an equally legal handoff through absence

An archived operation really does write an acquired role to a second tip while the first still holds it. The v16.53 four-child normalizer carries out acquisition, both writes and eventual release in one call. We reproduced the same sequence for the designated incoming role of the rank-three M9 preparation after removing its two full branches. The original six-parent M9 call still excludes this write. There is also a sharper obstacle to identifying a physical retention law: two complete four-parent calls can agree on the physical holdings, all original owners and the terminal assignment, yet transfer the same role through overlap or through temporary absence.

## A receipt in the original campaign

In the archived v16.53 case `["N","C",[3,2],3,"reversal","compact"]`, parent 1 starts with roles {1,2}. Its original tips 2 and 3 hold 2 and 1. Role 0 is the unique palette role missing from that parent.

| Frame | Event concerning role 0 |
|---:|---|
| 10 | Parent 1 acquires it. |
| 11 | Tip 3 acquires it during an inherited clearance. |
| 19 | Tip 2 acquires it while tip 3 still holds it. |
| 20 | Both tips hold exactly {0}. |
| 22 | Tip 3 releases it. Tip 2 retains it at return. |

The first writer tests vacancy across the focal parent's proper descendants. The second writer, invoked during recursive normalization of that same parent, tests vacancy only inside the receiving child's subtree. In the second call's actual input the source tip holds 1 and the sibling already holds 0. The recursive worker computes the two live roles, finds the desired role in the other slot, and its `cross` operation invokes `replace_role` on one child at a time. No second external call or receiver argument intervenes. A trace of the original functions is included with untraced equality checks. The recorded campaign passed its verifier; the replay reproduced all 96 normalizer paths exactly. Eleven contained an acquisition from outside the binary parent followed by the two tip gains in the same custody interval, including nine root-rank-three cases and 15 chains in total. [Campaign and replay](results.json) · [Actual writer calls](receipts.json)

## The rank-three Genesis Pin preparation

The six-parent M9 input has the three pairs on A = {0,1,2}, an isolated row B = {3,4}, and two full branches. The full branches' tips both select D = {0,1}, identifying the incoming role c = 2. The isolated parent is site 10 and its tips are 11 and 12.

Deleting the two full branches leaves a four-parent input with the original holdings and tip addresses under the natural inclusion. Any accepted four-parent path on the retained nodes lifts to a legal six-parent path when the two full branches stay fixed. Indeed, any nonempty hitting set for the four parent rows meets both full rows. Their internal ranks remain two, and every primitive edit still changes exactly one incidence. This is a mathematical extension of a path. The six-parent M9 producer calls the fixed-root clearance and never calls this binary swap; the v16.53 normalizer explicitly rejects a six-child tree. An inherited operation that identifies this reduction and invokes the normalizer on the original object remains open.

On the reduced preparation the unmodified four-parent routine accepts all 24 parent orders times 120 label orders, with the physical holdings and tip presentation fixed. Its default presentation gives no second write of c. In 208 presentations the same acquired c reaches both original tips in a single call. In each it stays with the second holder at return. There are 208 presentations each for roles 0 and 1 as well, and 2,256 with no such incoming role. These are enumeration counts, with no probability assigned. Dropping the full branches also removes the mark selecting c: every permutation of A is a symmetry of the four-parent fine entry after transporting the triangle branches and their tips. A rule using only that entry cannot single out the role distinguished by the omitted full tips.

In one c-positive run, site 10 acquires 2 at frame 10. Tip 12 acquires it at frame 37. The parent loses 4 at frame 39. Tip 11 acquires 2 at frame 47, while tip 12 still holds it. At frame 50 the first holder releases 2. The complete embedded trace passes the original six-parent nested-state checker. These transient overlaps distinguish the tips and the two B labels during the route. They do not realize the earlier [symmetry-preserving collective endpoint](../pair_incidence_read/RESULT.md). A structural reason is that the stock overlap occurs after the four parent rows have reached their final widths of two. The collective receiver theorem would require distinct nonfocal rows of width three, B union {a}, at a symmetric shared state with the full branches fixed.

The reduced process also tests whether the four active branches can be recovered from current six-parent holdings. In 72 of the 208 c-positive runs the original full pair is the unique repeated full-branch type of size at least two throughout. Its parent support and its unordered child holdings identify the two sites. In the other 136, an active branch becomes identical to both full branches. Each of those runs later directs an edit to one member of such a class, with its twins unchanged. Swapping the active branch with a twin is a symmetry of the complete current holdings, so a deterministic equivariant rule using only those holdings cannot identify that particular branch. The initial choice of four branches is identifiable in all runs. Maintaining that identification through a collision requires additional information. [Branch and role controls](controls.json)

## Same physical state, opposite handling of the acquired role

At the final binary call let the child's ordered palette be (y,x). Its two singleton tips hold these two roles. If they hold (x,y), the worker gives y to the first tip before removing y from the second. During the same four edits, x vanishes from both tips before reappearing. If the tips already hold (y,x), there is no swap. This criterion predicted every incoming-role overlap in the fixed-tip panel. The stock worker continues to use its supplied slot and palette order.

In a second panel we varied tip presentations to align complete physical terminal assignments across runs. We kept the same physical entry and enumerated the same 2,880 root and label presentations. There were 208 final switches of the designated c through overlap and 136 through a gap. Within 32 groups, two complete calls had the same full physical holdings immediately before the switch, the same full physical endpoint and the same identity-resolved P1 owner map before the switch, and took opposite routes.

The longest matched suffix contained ten identical full frames. In that pair the same parent holds {0,2}, tip 11 holds 2 and tip 12 holds 0. Both runs end with 0 on tip 11 and 2 on tip 12. The number of tips holding 2 through the next four edits is:

| Original execution | Before | Edit 1 | Edit 2 | Edit 3 | Edit 4 |
|---|---:|---:|---:|---:|---:|
| Overlap | 1 | 2 | 2 | 2 | 1 |
| Gap | 1 | 1 | 0 | 1 | 1 |

Here the aligned endpoint, root child order, and all original owners agree. The presentations differ in the focal tip order and the relative priorities of roles 0 and 2. At the end of the four edits the holdings and all original owners coincide again. Thus neither current membership nor P1 custody can tell a subsequent reader which of these two occurrences it missed. The late writer also passes an occurrence control. We replayed its original second substitution with the same arguments immediately before and immediately after the first substitution. Both starts were legal, and the addressed tip took the very same two primitive edits. The writer checks its own subtree; it reads the role to be replaced there without testing whether that role was just shared across the pair. No pair in this aligned panel had an identical entire physical prefix from the original preparation through the fork. A separate replay starting both unmodified outer calls at the identical boundary reproduced the opposite four-edit prefixes immediately; this restart is a control, separate from the uninterrupted acquisition witnesses above. [Matched complete calls](swap.json) · [Custody and restart checks](receipts.json)

## What retaining information would require at this junction

Fix the observed two-tip boundary, the same physical endpoint and the number of primitive edits. There are exactly six shortest local orders. Each of the two gains must precede the loss at its own tip, since a tip cannot become empty. These are two independent two-edit chains, giving six interleavings. The six pass the inherited global rank and nesting check on the matched type of boundary and give identical final original custody in the tested example. Four keep both roles present somewhere on the pair throughout. The other two each temporarily erase a different role, and these are the two stock orders. If continuous representation of both roles on the receiving pair is required, each gain must also precede loss of the same role at its old holder. Together these constraints require both gains before either loss, and leave all four corresponding serial orders. This is an explicit candidate local conservation postulate. The existing rank and P1 rules admit all six.

There is a scoped obstruction for the existing recursive writers. Start a v16.52 or v16.53 normalizer call with two leaf children of a binary parent of target rank two, holding distinct singleton roles a and b. Suppose both roles must remain somewhere on those two tips until they exchange holders. At the first gain of an original role by the opposite tip, a replacement whose vacancy test covers both tips cannot be the writer: its destination was already occupied. The same holds for a fixed-root clearance with both tips among its proper descendants. These routines do all destination gains before source losses and run serially. Ancestor direct expansions and row trims operate on their immediate children. Only the binary parent’s own processing can select a replacement scope containing just one of these tips; its rank-one expansion is disabled, and trimming cannot add a role. Its binary disjoint transport works on singleton child rows after compaction. While a and b are both retained, the two singleton rows must carry one apiece. The first local substitution copies a new role at one tip and removes its sole original before any substitution at the other tip. That original now has no holder on the pair. This contradicts continuous retention. The argument permits intermediate ancestor edits and extra palette roles. It is limited to these writers, this binary target and the two-tip register. A root or some remote site can still retain the role.

We also scanned every compact reversed pair attained at any point in 7,236 recorded v16.52 and 96 v16.53 normalizer paths. Only sibling pairs of leaf tips constituting the whole binary branch were counted. For each compact start we searched to its first opposite compact assignment, allowing auxiliary roles, intervening work elsewhere and extra tip edits. There were 387 such starts in v16.52 and 32 in v16.53. In all 419, at least one original role vanished from the pair. The counts include overlapping windows and do not constitute a universal search of the repository. [Finite persistence audit](persistence.json)

The second write therefore exists as an inherited operation under one prepared invocation. The unresolved choice is whether the acquired information must remain represented locally through the exchange, and how the complete preparation could launch that operation without supplied ordering. A later observer of the final holdings and original grades cannot resolve that choice. An inherited consumer acting during the overlap, or an inherited law excluding the gap at the same physical boundary, would distinguish the two alternatives. No iteration or scale limit is derived here.

## Reproduce

Use a repository checkout containing the historical Git object required by the M9 binding. From the repository root:

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/occupied_sibling
demos=ResearchHistory/UQCF-GEM/demos
python -B "$d/test.py" "$PWD" > /tmp/occupied-results.json && cmp "$d/results.json" /tmp/occupied-results.json
for name in controls swap receipts
do
    python -B "$d/$name.py" "$PWD" > "/tmp/occupied-$name.json" && cmp "$d/$name.json" "/tmp/occupied-$name.json" || exit 1
done
python -B "$d/persistence.py" "$demos/v16.52-recursive-ternary-composition" "$demos/v16.53-four-child-boundary" > /tmp/occupied-persistence.json && cmp "$d/persistence.json" /tmp/occupied-persistence.json
```

[Original plan](PLAN.md). The matched custody panel, collision criterion, exact swap classification and two-archive persistence test are follow-ups. The counts concern physical membership in the same label, with no additional register, emitted signal or cross-label identification.
