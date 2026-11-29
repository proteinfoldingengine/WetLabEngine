# One peripheral membership controls whether two distant tips acquire a root label

In a prepared 17-site tree, enumerate every way to add memberships that preserves the cover targets and respects the symmetries of the current holdings. Allow a collective addition only when the archived primitive can perform its writes in every order. The search receives no chosen label, list of destinations or preferred ordering. All 25 maximal histories end at the same full table. A label initially held only at the root reaches both terminal tips. Adding one incidence on a third branch to the starting table prevents that label from reaching either tip. The other transfers still complete, giving a matched positive control for activity. Each tip can distinguish the outcomes from its own final holdings.

This finite result advances the [previous fixed-endpoint repair calculation](FIRST_RETURN_REPAIR.md). Here the endpoints are outputs of the enumeration. The tree and initial memberships come from the earlier cut-of-1 preparation. Requiring additions, an exact completion, invariance under renaming, and continuation to a maximal state are explicit hypotheses. The original verifier also accepts withdrawals and allows one unit of temporary rank deviation. It supplies no obligation to start or to continue.

## The full 17-site comparison

| Starting table | Reachable batch-boundary states | Directed transitions | Maximal batch histories | Terminal tables | Label 1 at W and T |
|---|---:|---:|---:|---:|---|
| Root alone holds label 1 | 12 | 23 | 25 | 1 | Both |
| One peripheral leaf also holds 1 | 3 | 2 | 1 | 1 | Neither |

The second row holds separately for all three possible leaves at the root outside P1. Each control differs by one legal addition from the first preparation. The fixed tree, rank targets, root and the two receiving tips start identically across the comparison. Both tips initially hold just label 0. At completion W holds {0,1,8,9,10} and T holds {0,1,5,11,12} in the first preparation. Their holdings in each control differ only by the absence of 1. The readout is the membership bit at either tip. No information about which history occurred can be obtained from that bit alone.

**Why one bit blocks delivery.** The root has four children and cover target four. This forces its four child rows to be pairwise disjoint at an exact state. Once a side leaf outside P1 holds label 1, an addition of 1 to P1 would make those children overlap. The native verifier accepts that temporary one-unit loss. Further additions can only maintain or lower the cover rank, so a subsequent exact completion is impossible along that path. Nesting then prevents either distant tip beneath P1 from acquiring 1. This blocking argument also holds without symmetry and for copies of arbitrarily many labels.

**Why the unmarked input delivers.** At the symmetric 17-site start, just two sites (R and P1) and two labels (0 and 1) are individually fixed by every renaming. The root is fixed by the rules, and P1 must retain 0 for its children. The only nonidle admissible *single* edit fixed by all renamings is P1 acquiring 1. There are three possible nonempty *collective* openings. Alongside that single edit, the two sibling branches can acquire each other's three private labels. The two openings can also be combined. The search explored all three and every continuation.

The complete state graph has a simple description. One sequence sends 1 to P1, then to the pair {H,P2}, then to the pair {W,T}. A second sequence copies each sibling branch's three private labels to the other branch, then to the tip carrying 0 on that side. At a batch boundary either sequence may advance one step, or both can advance together. The two sequences have respectively three and two steps. Their prefix pairs give all 12 states. Counting the paths that advance either coordinate or both gives 25 maximal histories. In the peripheral controls only the second sequence remains. Thus the third branch controls one specific delivered bit while both tips still receive three other labels. The marked label's final footprint in the unmarked preparation reproduces the pre-existing footprint of label 0.

## Rules and completeness

A state consists of a fixed rooted tree and the holdings at every site. The cover rank of an internal site is the minimum number of labels needed to hit every immediate child row. Target ranks come from the exact starting frame. A batch is a nonempty set of distinct absent site-label incidences. It must be unchanged by every joint renaming of sites and labels preserving the current tree and holdings. This is a deliberate requirement of independence from names and palette order. Ordinary mathematical equivariance could instead return a set of alternatives and allow a run to select one asymmetrically.

For every permutation of the edits, each individual addition must satisfy nonemptiness, nesting, fixed root and the archived one-unit guard. An exact final state under additions forces every intermediate rank to stay exact, since adding memberships cannot increase any local hitting number. Hence it suffices to require exact rank at the batch boundary. Every parent must already hold each candidate label at the start of the batch, since its child's write could be performed first. Grouping commutable or otherwise order-independent writes introduces no new native primitive. Symmetry applies to the batch itself. A particular serialization may pick one of two equivalent recipients first.

The enumeration encodes vertices and labels as two types, distinguishing children, parents and incidences. Color refinement narrows possible renamings. Individualization, backtracking and a final relation check construct exact automorphisms. Representatives of each point orbit, followed by the point stabilizer, generate the symmetry group. The search builds its orbits on eligible site-label pairs and tries every union that keeps the target profile exact. An unsafe orbit cannot be rescued by adding further incidences because all ranks are nonincreasing. The symmetry group is recomputed at every reached state. Finite monotone growth ensures termination of every history that continues while such a move remains.

A second construction, independent of that graph search, builds the state and edge identities from the two prefix lengths. Exact equality of both directed graphs is checked, including all three control preparations. The archived v16.54 verifier accepts every distinct single-edit edge in the subset lattices representing every possible serialization. This covered 4,215 distinct primitive edges in the unmarked run and 384 in each control.

## Assumption checks and larger preparations

* **Release symmetry.** The single addition to any of the three side leaves is legal and rank-exact. Allowing a schedule to pick one such leaf from the unmarked preparation reaches the blocking control immediately.
* **Release exact completion.** After P1 has acquired 1 in the 17-site preparation, the two singleton children beside H and P2 can both acquire 1. That alternative costs one rank unit and can never return to the initial rank by additions alone.
* **Allow withdrawals or inactivity.** The inverse of the first P1 copy is legal. The initial exact state also satisfies the static constraints if no write is performed. Maximal growth is a supplied condition.
* **Allow several labels in a batch.** The full 17-site result already includes this control. All 720 serializations of the alternative initial six-edit cross-branch transfer retain exact rank. The archival verifier accepts each serialization.

A separate search limits each batch to a single label but tries every label and site. Under that limit, the 17-, 21- and 25-site preparations all have exactly one admissible, name-independent single opening (even when withdrawals are considered), P1 acquiring the root-only label. All maximal exact copy histories in this family send it to both tips.

| Sites | Exact states | Directed transitions | Maximal one-label batch histories | Terminal tables |
|---:|---:|---:|---:|---:|
| 17 | 4 | 3 | 1 | 1 |
| 21 | 13 | 24 | 25 | 1 |
| 25 | 16 | 31 | 41 | 1 |

In the 17-site tree the two arms are exchanged by a renaming, so they must advance together. In the deeper trees their depths distinguish them. After P1, the two arms can advance independently subject to containment. The enumerated state and edge identities agree with the two-arm prefix construction at each depth. A reverse relabeling of all nonroot sites and all labels preserved every computed single-label choice and primitive decision. In all nine peripheral controls the extra membership left zero exact invariant single-label additions at the initial state.

## A local contrast after a supplied copy

The accompanying four-leaf calculation studies a different question. Four individually named singleton leaves initially have four different labels. A first copy is supplied, and its new membership is retained until the first restoration of rank four. Six named assignments can be the first exact endpoint. Two of those assignments respect the symmetry that exchanges the untouched peers. If every single edit must itself respect that symmetry, just one can be reached, exchanging the originally involved pair. If symmetric batches are allowed and every ordering must pass the native verifier, both symmetric endpoints can be reached. The witness for exchanging both pairs uses 16 individual edits including the opening copy, and all 64 serializations of its chosen batches pass. This counts serializations of one witness and makes no optimality claim.

Before any copy, one four-tip hub in the prepared tree already distinguishes its tip carrying the externally shared label 0. Within that hub the only symmetry-preserving nonempty opening gives that tip the three private labels. All six orders pass. A subsequent withdrawal of 0 at that same tip is the only move to a previously unseen symmetric state. This three-state local graph has only the starting table at full rank. Considering the whole network exposes the two hubs and the additional root-only label, producing the different global result above.

## Reproduction and standing

From this directory on the research branch, use stock Python with assertions enabled.

```sh
python collective_copy_closure.py > /tmp/collective_copy_closure.json
diff -u collective_copy_closure_expected.json /tmp/collective_copy_closure.json
python whole_tree_copy.py > /tmp/whole_tree_copy.json
diff -u whole_tree_copy_expected.json /tmp/whole_tree_copy.json
python symmetric_first_repair.py > /tmp/symmetric_first_repair.json
diff -u symmetric_first_repair_expected.json /tmp/symmetric_first_repair.json
```

[Complete mixed-label search](collective_copy_closure.py) · [17-site output and all three matched controls](collective_copy_closure_expected.json) · [Single-label search](whole_tree_copy.py) · [Three-depth output](whole_tree_copy_expected.json) · [Local first-return search](symmetric_first_repair.py) · [Local controls](symmetric_first_repair_expected.json) · [Original verifier](../../../demos/v16.54-parent-support-connectivity/verifier.py)

Exploratory finite computation on the research branch, based on parent 46ef4083da3cc56da65da522f1454409f1da4e31. The fixed tree was reconstructed from the earlier prepared prior and retained throughout the replay. The outstanding Genesis Pin question is what intrinsic rule would initiate and sustain this growth while excluding permitted reversals. Inferring a new tree or a physical spacetime would require separate results.
