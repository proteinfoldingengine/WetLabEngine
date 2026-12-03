# When pruning forces delivery, and what a permanent leaf records

Two questions have different answers in the same 42 archived cut-and-guard witnesses. Starting at each actual pre-cut table, every maximal sequence of rank-preserving deletions must remove the selected incidence. In the actual worker the subsequent vacancy guard writes the same label onto a new leaf below the receiving parent. That leaf stays occupied through return, keeping the parent occupied and the transferred originals there. Yet all 42 runs have an admissible same-start counterfactual with the same final holdings and the same leaf, in which the originals stayed at the source. Ten also have a second *stock* run that makes the same persistent write with identical holdings throughout the helper's subtree and no prior holding of that label at the focal site.

A separate three-receiver construction forces a persistent delivery under maximal deletion without prescribing its endpoint, the number of cuts per update, a schedule, or deterministic choice. The additional progress assumption is that a history cannot end with a legal deletion still available. Neither an admissibility test nor the inherited identity-permitting inclusion axiom requires that progress.

## The terminal carriers

Fix a finite rooted tree, a fixed root row, nonempty site rows, and child label sets contained in their parent rows. A loss changes one nonroot incidence. Maximal means unextendible by an admitted loss. There are finitely many incidences, so every sequence of strict losses is finite. This does not imply that a given history must be maximal.

**Without a cover-rank constraint.** Every terminal table chooses one of its initially available labels at each leaf. At every nonroot internal vertex its row is the union of those chosen descendant leaf labels. Conversely, every such choice gives a reachable terminal table. A leaf with multiple labels can lose one. An internal label appearing in no child can also be lost since the child rows already ensure its row is nonempty. This proves necessity. For sufficiency, choose the final leaf labels and remove everything outside the resulting table, descendants before ancestors. Nesting is preserved at every step, and each retained nonroot incidence is supported by a leaf.

For singleton initial leaves this gives a unique least table $B$ directly from the initial holdings. Deletions can only increase the minimum number of labels needed to hit all child rows. If the cover profile of $B$ equals the entry profile, every nested intermediate between entry and $B$ has that exact profile. Every maximal exact-rank deletion then reaches $B$. If the profiles differ, $B$ is unreachable at constant rank.

**An individual delivery can be forced even if the endpoint is ambiguous.** For an original currently at nonroot site $u$ with label $j$ and parent $p$, every unconstrained maximal deletion sends it to $p$ and leaves it there precisely when both conditions hold.

1. No leaf in the subtree of $u$ offers $j$ initially.
2. Either $p$ is the root or at least one leaf under $p$ initially holds only $j$.

The first condition excludes $j$ at $u$ at every terminal table. The second requires it at $p$ in every terminal table. If either condition fails, independent choices at the leaves provide a counterexample. P1 then identifies the final owner as the nearest surviving ancestor. This criterion concerns a unit at $u$ at the specified starting table. It applies equally if that unit arrived from a deeper site during an earlier preparation.

**With arbitrary exact cover ranks.** There is also an exact static construction for all terminal tables. For each internal vertex $v$ with entry rank $q_v$, assign one entry label to each of its children, using exactly $q_v$ distinct labels across those choices. Take the ancestor closure of all the chosen incidences and retain the entire root row. Form all such unions and discard each one that properly contains another. The survivors are exactly the terminal tables at the entry ranks.

To prove this, each union is contained in the original table, so none of its ranks can be smaller than at entry. The chosen labels still hit the respective child rows, so none can be larger either. Conversely, every feasible subtable contains one of these unions: choose a minimum hitting set at each internal vertex and one witnessing label for each child. Any rank-feasible subtable is reachable by peeling off its complement bottom-up, since both endpoints have the same ranks and rank is monotone between them. Thus minimal feasible subtables and terminal tables coincide. For an exact universal parent receipt, $j$ must be absent at $u$ in the union of the terminal tables and present at $p$ in their intersection. This result classifies possible endpoints without postulating that any reduction starts.

An independent traversal of every legal loss agreed with the static certificates on all **27,164** three-label nested inputs on two seven-site trees. Across **304,095** nonroot initial original incidences, **40,932** must end at their immediate parent under every maximal exact-rank deletion. In **13,476** of those cases multiple terminal tables are possible. The unranked leaf-choice criterion agreed with its own exhaustive control, including instances where adding exact ranks either blocks a transfer or forces one. [Singleton tests](endpoints.json) · [All leaf choices](owners.json) · [Exact-rank certificates and checks](rank_certificates.json)

## Delivery independent of order, batching and deterministic choice

Use the previous 22-site family with one changed spectator leaf per receiver. All three receiver parents $p_i$ are children of the root. Each $p_i$ has a source $u_i$, a singleton $x$ leaf and a singleton $z$ leaf. The three tips below each $u_i$ hold $y,y,z$. At the common comparison table all internal sites hold $x,y,z$. The new $x$ spectator prevents $p_i$ from ever losing $x$ during pure deletion. Previously removing $x$ at an empty-original source could next expose its parent's own positive original for a different transfer.

Across every reachable subtable the only legal deletions are the remaining $x$ incidences at the three $u_i$. Any subset can be removed, and every such move preserves the cover ranks. The resulting eight-state reduction has a unique terminal table. All six serial orders, the six ordered two-batch schedules, and the single joint contraction produce the same terminal carrier and original ownership. The checks use both identity-by-identity transfer and the original typed P1 aggregator. No receiving site is supplied to the reduction. [All schedules, preparations and typed output](receipts.json)

| Preparation at the common holdings | Source grades, up to branch permutation | Receiver priors | Receiver grades after any maximal deletion |
|---|---|---|---|
| A single source original. Two supplied gains fill the other sites with zero original grade. | (1,0,0) | (1,1,1) | (2,1,1) |
| A faithful counting preparation. Every source starts with an original; deletion at one initially mixed tip adds one more to its parent source. | (2,1,1) | (1,1,1) | (3,2,2) |

In the first family exactly one positive source transfer occurs, even when other addresses are deleted first or in the same batch. Its recipient retains that original. The zero coordinates describe tracked originals and cannot be interpreted as a faithful probability distribution on all held $x$ addresses. The second family uses only deletions after the prepared initial tables. All occupied $x$ addresses have strictly positive grade. The three preparations have the same total of 11 original $x$ units, so division by 11 gives faithful states on the corresponding finite commutative carriers. All three sources then deliver something; a unique *excess* unit distinguishes the three recipients. Different initial preparations were used. Pure deletion from the same pinned initial state to the same literal subcarrier would give the same P1 pushforward.

For each receiver, the terminal singleton projection pulls back to the two common-table addresses $\{p_i,u_i\}$. This fixes what the receiver's formal amount measures. In a matched-total control with $u_i$ always missing $x$, two originals are instead prepared on tips in the other branches. All candidate parents had the same prior original identities. Total counts for $(y,z,x)$ are $(13,13,11)$ in both arms. At the *identical* terminal table the chosen receiver holds grade **3 after the positive cut versus 1 when the source never held the label**. The other two parents account for the compensating difference. A prechosen receiver projection in the commutative model distinguishes these alternatives by $2/11$. Operational access by the stock worker would require an actual operand binding.

**Progress countermodels.** Staying at the initial table meets the static constraints. A nonempty strict deletion prefix may remove both unmarked sites and stop before the marked one. In the wider signed-edit model, a deterministic rule can even keep making rank-exact primitive edits without delivering the marked original. In the marked branch, the uniquely $z$-bearing tip of the source can gain $x$ and then lose that zero-original holding, returning to the same table and full original ownership. The same two-state rule transports under branch renaming and uses no path counter. This last example uses gains and lies outside deletion-only ordered inclusion. Even when only deletions are allowed, maximality or an equivalent progress premise for the relevant event is additional. Imposing the least table as a static admission rule would exclude the expanded starting table; it would not establish a transition from it. [Inherited identity and ordered-inclusion scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9e9bca2bc2b754194d48d0e2f46b5b47f37973b/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/THEOREM_NOGO.md)

## What the ternary receiver reads

In the protected geometry the local ternary selector has two possible child-pair anchors before the selected $x$ cut, one for $x$ and one for $z$. Afterwards only the $z$ anchor remains. We invoked the unchanged selector on the respective tables, directing the visit to the same parent in both arms. Eighteen of 36 child and label presentations per receiver changed their actual selected anchor. With prior cut and never-present holdings aligned on the helper subtree, every compared selector read agreed. Running the whole normalizer from the common terminal holdings likewise gave the same physical path in both arms. The positive cut or its deletion history was supplied before this comparison call. The earlier first-anchor theorem for a single stock invocation is unaffected.

The stock continuation from the deletion normal form took 57 edits. Its canonical target gives each receiver two labels, while its fixed singleton descendants in the deletion model require three. Consequently no presentation of that canonical target can realize the endpoint while keeping all the supplied singleton leaf labels fixed. The two models agree on some paths but have different completion criteria. [Traced native reads and width check](receiver.json)

## What the original 42 cuts establish

For each of the 42 previously reviewed losses, start at the factual table immediately before the loss, compute the possible terminal owners under exact-rank deletion, and follow the actual transferred originals separately through stock return.

| Question | Result |
|---|---:|
| The focal incidence must disappear in every maximal exact-rank deletion from that frame | 42 of 42 |
| Every such deletion carries its packet above the immediate parent by termination | 38 of 42 |
| The stock packet instead remains at the immediate parent through return | 42 of 42 |
| The accepted vacancy guard writes a new same-label leaf below that parent and it survives through return | 42 of 42 |

No leaf under the parent held the transferred label immediately before any of those 42 losses. The new occupied leaf protects its entire chain of ancestors by nesting for as long as it remains occupied. In case 2014, label 1 at site 2 carries two originals to parent 1. The next guard writes label 1 onto leaf 4, where it remains. This gives a concrete cut, vacancy guard, leaf write and surviving parent occupancy. The relevant stock inputs were the occupancy and role slot. [Packet owners and protecting leaves](guards.json) · [Independent review of the live guard interventions](../balanced_root_delivery/REVIEW.md)

**Does the leaf certify the cut?** In each path, remove the selected loss and the next gain of that same incidence while preserving all other physical edits. The independent path verifier admits **all 42** alternatives from their identical original starts. In 32 the removed edits were consecutive. The terminal holding table, including the persistent leaf, is identical. Exactly the originals in the transferred packet now remain at the source instead of the parent. These alternatives establish admissibility; the unchanged vacancy guard would reject a still-occupied destination.

The original campaign gives a stronger local control for ten of the witnesses. In a different stock run, the destination label had never been held at the focal site, yet the same helper with the same source, destination, sites written and *entire helper-subtree table* made the same persistent leaf write. In all ten the genuine prior-loss arm gave the parent formal grade three at the guard, versus one in the never-present run. None of these ten matches extends to the receiving parent's whole subtree or to the whole global table. They isolate precisely the read the helper performs. Example: case 4450 and case 4449 both write leaf 4. [Same-start bypasses and unchanged-worker comparisons](leaf_controls.json)

**Archive frequency.** Of the 7,236 certificate starts, 3,801 had singleton leaves. All 3,801 were already at their leaf-implied minimum. At interior exact-profile visits, there were 34,013 nonminimal, singleton-leaf visits compatible with the minimum. On 14,428 visits the immediate stock path actually completed the deletion normal form using only losses; 12,592 of those segments carried an original. Visits and overlapping segments are counted individually. None of these completed segments contained one of the 42 selected guard cuts. Their loss-and-gain continuation matters. [Archive path windows](windows.json)

## Remaining obligation and reproduction

The missing launch premise is now specific for the protected family. A continuing contraction must exhaust the remaining deletions, or at least exclude termination while the distinguished source incidence persists. Symmetry, rank preservation and conservation allow the stated countermodels. The receiver test is also specific: the parent-owned grade or original identity separates histories after holdings coincide, while the permanent leaf can be produced from prior absence. The next inherited candidate must implement the needed progress or consume that retained distinction on the same object. This example delivers to the P1 image of a source. It makes no claim about effects beyond that image, or about the general owner-light-cone conjecture.

From this directory in the checkout, with CPython 3.12:

```bash
set -euo pipefail
src="$(git rev-parse --show-toplevel)/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition"
for check in endpoints owners rank_certificates receipts receiver windows guards leaf_controls
do
  python3 "$check.py" "$src" .. | cmp "$check.json" -
done
```

[Initial registration](PLAN.md) · [Ambiguous leaf choices](OWNER_PLAN.md) · [Persistent leaf controls](LEAF_PLAN.md). The general exact-rank certificate construction, faithful preparation and its never-present control were developed in this investigation. The conclusions here await independent review.
