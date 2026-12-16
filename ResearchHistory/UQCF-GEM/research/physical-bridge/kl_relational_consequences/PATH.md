# What survives every legal chart withdrawal route?

The [archived chart rules](https://github.com/proteinfoldingengine/WetLabEngine/blob/9c34efe24a9e73f24a2350cf1bbd0fc8bf0e76ff/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L5-L32) impose a restriction independently of how the quantum amplitudes are chosen. A fixed input can force a change in the global cover number on **every** terminal route even while the affected parent, final chart and number of operations remain undetermined.

This section uses finite rooted trees, ancestor-closed holder rows and the unchanged withdrawal rule. An active vertex belongs to the union of all rows. That union is constant under every legal step. A terminal chart admits no further legal withdrawal. This is distinct from an intermediate chart at which an implementation elects to stop. We assume neither that an operation is initiated nor that all possible operations execute.

## A path invariant from the source code

For an active parent v let τᵥ be the fewest rows whose union contains every active child of v. Take τᵥ = 0 for leaves. The global cover number h is the maximum of 1 and all τᵥ. A legal step drops one nonroot vertex from one row, leaving the union unchanged.

Only the direct parent's child-cover problem changes. A former cover can fail only because of this vertex. One other row still holds it, so adding that row to a former minimum cover suffices. Row shrinkage cannot lower the minimum. Thus the local number increases by zero or one. The stock trigger checks whether **every** former minimum cover fails. Any new cover would already have worked before the deletion. Hence the local increase equals precisely the trigger bit.

For any ordered legal path from A to B, including a partial path,

    Number of true triggers at v = τᵥ(B) − τᵥ(A)
    Total number of true triggers = Σᵥ [τᵥ(B) − τᵥ(A)].

These numbers are determined by endpoints. The order and identity of the dropped vertices need not be. A true trigger raises global h if and only if its parent was already at the global maximum immediately before the step. For example with parents (−1,0,0,0,1,1) and rows (0124),(01345), dropping 4 from the second row raises τ₁ from 1 to 2, while the root already needs two rows. The global h stays 2. A constant global cover can hide a local change.

## Which changes are forced without choosing an endpoint?

A terminal chart assigns each nonroot leaf of the active tree to exactly one of its initial holders. Its rows are precisely the root and ancestor paths to the assigned leaves. Indeed, a duplicate active leaf would still be removable. Any row containing an unsupported internal vertex would have a maximal such vertex with no child in that row and an active child elsewhere, so it too could be removed. Conversely any such assignment is reachable by deleting extraneous vertices deepest first. Its target rows retain the whole union, so all these steps are legal. At the target the remaining nonroot row tips are uniquely held leaves. For a root-only tree the assignment is empty.

Trim each initial row to the root and paths to its initially held active leaves. Then

    min over terminal B of τᵥ(B) = τᵥ(trimmed input).

Every terminal is contained in the trimmed rows. To attain the bound for v, take a minimizing set of trimmed rows covering its active children. For each child choose a leaf below or equal to that child in one of these rows and assign the leaf there. The child subtrees are disjoint, so these choices are consistent. Assign all other leaves arbitrarily among original holders. The parent minimum follows. Different parents can require conflicting assignments.

For example parents (−1,0,0,1,2) and rows (012),(013),(024) have initial τ₀ = 1 but trimmed τ₀ = 2. Every terminal route must incur exactly one root trigger. In this example every possible **first** withdrawal already triggers, although either of two vertices can be dropped. Inactivity remains consistent if no move is required.

## A sharp result for global cover one

A terminal chart has h = 1 precisely when all active leaves belong to a single row. Each leaf has a unique holder. Inductively, if each child subtree's leaves belong to one row, each child's vertex has that unique holder. Cover one at their parent requires all those rows to coincide. Induction up to the root proves the claim. The converse follows by using that common row as a cover everywhere. The root-only case is immediate.

Therefore a source with h = 1 forces h ≥ 2 at every terminal **if and only if** no initial row contains the full active tree. A full row permits assigning all leaves to it. Without a full row no such assignment is possible.

For the preceding three-row example with parents (−1,0,0,1,2), completion is unnecessary. Every strict descendant of that particular source has h = 2. The first step forces the increase, monotonicity prevents reversal and no parent has more than two children. On this input, any quantum output supported on the unchanged chart and its legal descendants therefore satisfies

    Probability(h = 2) = 1 − Probability(the original chart).

The corresponding projectors agree on that output space, with the identity on all auxiliary records. This holds for arbitrary amplitudes and even if the implementation stops after one move. A change confined to the auxiliary leaves the chart unchanged. No argument here rules out zero probability of a chart change.

A contrasting example uses parents (−1,0,0,1,1) and rows (0123),(0134), where 0 is the root, 1 and 2 its children and 3 and 4 children of 1. Both local cover numbers begin at one. Their individual minima over terminals are each one, but they cannot be attained together.

| First choice | Subsequent withdrawal | Trigger parent | Final rows | Final h |
|---|---|---|---|---:|
| Drop 3 from first row | Drop 1 from first row | 0 | (02),(0134) | 2 |
| Drop 3 from second row | None | 1 | (0123),(014) | 2 |

Both routes are exhaustive and have distinct endpoints. By contrast, the same tree with rows (01234),(013) has identical initial local cover numbers and total incidence count, but admits a terminal with h = 1 as well as one with h = 2. The incidence structure adds information beyond h and the individual cover numbers.

## Scope for a quantum implementation

If a proposed quantum map sends a basis chart only into superpositions of its allowed terminal descendants, an endpoint property common to all those descendants holds throughout that output subspace, including any extra record. In the two-route example every such map has output h = 2 with certainty on that basis input. There is no need to fix a measurement in order to establish this support statement. Choosing to measure h, reading a particular past trigger, and enforcing terminal correction remain separate questions.

On the two-leaf star all damaged inputs begin with h = 1. Exactly one trigger is incurred on a path to a split terminal and none on a path to a common-holder terminal. A terminal input itself incurs no triggers. The endpoint split projector thus represents the net trigger predicate on the damaged sector in a terminal readout. This does not supply coherent input phases or an independent trigger record. Retaining a detailed sequence of steps can itself change interference.

These invariants come from withdrawal support and containment. Global preservation of quantum distinctions alone imposes neither the withdrawal rule nor terminal completion.

## First departure and terminal completion differ

If a global leaf has multiple holders, some first withdrawal can leave **every** trigger quiet. Choose one minimum cover at its parent and keep a holder in that cover witnessing the leaf. Remove the leaf from any other holder. The chosen cover still works even if the second holder also belonged to it. As multiple terminal assignments require a duplicated global leaf, a source where every legal first withdrawal raises h can have only one terminal assignment. Its first move can still be ambiguous, as above.

More generally assume an isometry V has support on legal descendants of each input, allowing the unchanged chart. Let Q be the projector on any chart property preserved along every allowed edge. Here preserved means that once true it remains true. Examples include h at least a given threshold, and the analogous local threshold on τ. Then

    V† (Q ⊗ I) V ≥ Q.

On the Q subspace the output effect has probability one. The complementary positive effect annihilates this subspace, including all cross entries. This proves the inequality even for coherent superpositions. For an ordinary property with a permitted transition from true to false the same universal assertion fails when arbitrary flags and basis assignments are allowed. Send that source to the offending descendant and leave the other basis charts in place, assigning orthogonal flags if needed. This converse presumes unrestricted tags and no further symmetry requirements. No clock or repeated application enters the implication.

## Reproduction

[Script](path.py) · [Output](path.txt). Keep the sibling kl_leaf_access directory. Run Python 3.12 with assertions enabled.

~~~bash
set -eo pipefail
python3 -B path.py | diff -u path.txt -
~~~

The script checks the Git blob ID of atomic.py and calls its actual withdrawal, trigger and cover routines. Scope is every source returned by the stock shapes(5) and covers enumeration, using 17 rooted tree shapes through five vertices and one to four distinct initial rows per source. The 3,522 initial charts lead to 35,034 reachable ordered states. Dynamic programming counts 306,557,180 ordered terminal paths over 39,350 source–terminal pairs and verifies the trigger vector by induction on the acyclic graph. There are 282 initial charts with h = 1 that force an increase upon termination, and 51 whose minimum terminal h exceeds both one and every individually attainable parent minimum. These are enumeration counts, without any assumed probability measure.

Of the 3,416 nonterminal sources, 20 force a strict h increase on every first move and 295 force one at every terminal endpoint, allowing any initial h. Each of the 3,219 sources with multiple terminal endpoints has a quiet first move. Thus separately demanding h conservation would exclude every nontrivial chart departure on the first 20 examples. The support theorem itself does not demand such conservation.
