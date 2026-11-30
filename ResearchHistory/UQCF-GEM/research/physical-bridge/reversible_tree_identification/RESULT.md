# A temporary edit permits a lasting change in inferred parentage and root cover

Start with the 17-site unordered holdings from PR #191. One membership gain, a gain at a different site, and restoration of the first membership can leave an untouched singleton with a different parent. In every compatible final tree C2 itself becomes a child of the root. The root's minimum cover falls from **3 to 2**. Only one membership bit differs between the start and finish. Changing that bit directly would be illegal on the initial tree.

“Lasting” here means surviving the undoing of the first edit. The entire trajectory can be reversed. It requires no supplied initial parent array, but uses the inherited arities, global access to the rows, a sequence of selected edits and a rule for allowing a change of tree between edits. We verified explicit paths for a proposed local tree-swap rule. An intrinsic law initiating or choosing those swaps remains open.

## One exact path

Write u = p0.1 and v = p0.2 for the two outer singleton labels. Initially the leaf holding v is a child of the root C0, and C2 is a child of C1. The membership word is:

1. C1 gains u.
2. C2 gains v.
3. C1 loses u again.

C1 returns to its original holdings. The singleton holding v was never edited. Nevertheless, its only possible parent is now C2. There are four possible final trees, one for each choice of a deep leaf that moves from C2 to C1. All four agree on the other two parent changes. Reconstructing every tree gives 1, 5, 21 and 4 possibilities at the four successive holdings states. The initial and final sets of trees are disjoint.

Here is a shortest explicit realization if a topology update can exchange the parents of two sites. Each individual membership edit retains its current tree. Each exchange preserves the current holdings and ends at a valid tree.

| Order | Operation |
|---:|---|
| 1 | C1 gains u |
| 2 | Exchange parents of C2 and the singleton holding u |
| 3 | C2 gains v |
| 4 | Exchange parents of the singleton holding v and deep leaf L2.0 |
| 5 | Exchange parents of the singleton holding u and L2.0 |
| 6 | C1 loses u |

At the end C0 has children C1, C2, D and the singleton holding u. The three composite children share x. The outer singleton requires u, and x covers all three composites, so the unique minimum cover is {u,x}. Initially the unique minimum cover was {u,v,x}. For the symmetric endpoint the minimum is {v,x}. All eight endpoint-tree readouts were checked. Reversing the six operations restores every membership and parent and the original three-label cover. [Cover certificates and round trip](results/readout.json)

## Which raw neighbours can be reached?

We tested all 195 non-root bit toggles that preserve nonempty rows and the palette. We did not select the lasting bit in advance.

| One-bit difference from the starting holdings | Neighbours |
|---|---:|
| No compatible tree at the changed holdings | 102 |
| Directly reachable with a compatible tree held fixed during the edit | 91 |
| Compatible trees exist but the direct move has no shared tree | 2 |

The two indirect neighbours are C2 gaining u or v. Each is reachable in exactly three membership edits, with **four shortest membership words per neighbour**. The temporary site can be C1 or D; the temporary label can independently be u or v. All other memberships are restored. To see that the list is exhaustive, the two endpoints differ in one bit f. In any three-step path between them, every other bit toggles an even number of times. A word beginning or ending with a consecutive cancelling pair would require a direct f edit at the initial holdings. Thus the only remaining form is e, f, undo e. We tested both intermediate transitions for every legal first e. Parity and failure of the direct edit prove the length lower bound of three.

Four final trees are possible per neighbour. The original tree class allows only four children per composite. D must take its four singleton children. C0 must now take C1, D, C2 (which has acquired an outer label absent at C1), and the unchanged other outer singleton. Capacity forces the singleton holding the lasting added label to attach to C2. One of the four deep singleton leaves consequently attaches to C1. The full tree remains ambiguous, but these two parent destinations and the local cover are determined. Jointly exchanging u and v and their singleton sites permutes the two outcomes and the eight words. The starting rows do not privilege either particular outer label. [Every neighbour and shortest word](results/neighbors.json)

## What a tree update must do

For the primary prospective screen we required the middle edit to be newly possible on the first edited rows and still illegal on the initial tree at those rows. There were 354 indexed first/middle candidates. Six permitted undoing the first edit; the other 348 would leave no compatible final tree. The two additional shortest words in the unrestricted census have C1 temporarily acquire the very label later gained at C2. They were excluded by the primary screen's original-tree condition. The stricter screen and the complete distance census answer different questions. [Counts](results/summary.json) · [Full completion and intersection tables](results/paths.json.gz)

For each of the six primary words we tested whether one can actually carry a realized tree from the initial to a final state. We allowed topology changes only between membership edits, never after the last edit. A single-site reparenting reaches **none** of the final trees. At both intermediate states for these words the same four composite sites must fill all four of their child positions. Moving a single child to a new parent would exceed capacity or give a singleton an inadmissible single child. The proposed swap updates two parents simultaneously. The larger rotation updates up to three parents simultaneously. Both preserve the arity constraints at their endpoints.

| Temporary gain and lasting gain | Number of primary words | Minimum swaps per final tree (minimum schedules) | Minimum moves if three-site rotations are also allowed (minimum schedules) |
|---|---:|---:|---:|
| C1 gains one outer label; C2 gains the other | 2 | 3 (1) | 2 (1) |
| D and C2 gain the same outer label | 2 | 4 (3) | 2 (1) |
| D and C2 gain different outer labels | 2 | 5 (4) | 3 (12) |

All four final trees are reachable for each word under either exchange regime. Counts specify an individual final tree and exclude the three membership edits. One verified shortest schedule is saved for every reachable endpoint in these tests. Jointly relabelling deep leaves and their private labels carries a shortest witness to each of the four endpoints. The local exchange rules were explicitly supplied as hypotheses. The original historical programs have not been shown to dispatch them. [Explicit schedules](results/topology.json)

## Reversibility depends on what a move must preserve

Let C(S) be every tree compatible with holdings S. For a signed one-bit change from S to S′, the edit is possible on some tree exactly when C(S) and C(S′) intersect. On a common tree, the edit and its inverse both preserve nested, nonempty membership. Existential legality is therefore reversible. For a nonempty source class, the edit is legal on every source tree exactly when C(S) is a subset of C(S′). Its inverse is universally legal as well exactly when the two classes are equal. A strict expansion is one-way under this universal rule. The tree-class size is a nondecreasing integer along a chain of universal edits. This conclusion is about preserving all compatible possibilities.

The initial state has one tree. All 91 legal first edits are therefore universally legal; 77 have universally legal inverses and 14 do not. The 14 strict expansions are gains. Their destination classes contain 2 trees (4 edits), 5 (5), 6 (3), or 29 (2). No chain of universal edits can reach either indirect neighbour from the starting state, at any length: every such chain must retain the initial tree, and both final classes exclude it. Reaching them requires allowing a choice among compatible trees at some point.

The original two losses from PR #191 provide a control. Their holding states retain the same singleton tree class in both directions. Performing the inverse gains in reverse order restores the exact starting rows. The root cover sequence is 3, 3, 4, 3, 3. A final measurement on the restored holdings cannot by itself establish that the cover had risen earlier.

## Scientific record

The [primary plan](PLAN.md) was committed before running the 354-candidate screen. The [local tree-move plan](TOPOLOGY_PLAN.md) was committed after finding the six primary words and before searching their topology schedules. The [complete neighbour plan](DISTANCE_PLAN.md) was committed after the topology runs and before enumerating all one-bit neighbours. The [cover readout](https://github.com/proteinfoldingengine/WetLabEngine/pull/192#issuecomment-7265901726) was registered after observing the final parent changes and before computing endpoint covers. These analyses share one constructed preparation.

An independent verifier reconstructs trees by partitioning child blocks, tests signed events against every parent constraint, and checks the complete set of qualifying words. A separate layer-by-layer distance calculation verifies all minimum move counts and schedule multiplicities. Checks reject a missing realization and an altered path count. [Replay instructions](README.md)
