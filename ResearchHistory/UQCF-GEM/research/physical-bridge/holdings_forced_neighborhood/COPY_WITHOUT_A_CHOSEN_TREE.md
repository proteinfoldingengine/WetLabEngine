# A source withdrawal determines a remote receiver bit across reconstructed trees

A prepared 17-site table admits two archived withdrawals at the same source T, which holds labels 0 and 1. A second site W holds only 0. Make exactly one withdrawal and start the same copy calculation immediately. When T loses 0, W finishes with {0} in all four complete histories. When T loses 1, W finishes with {0,1} in all 42. Both preparations start from the same table. The single source edit leaves W, every intervening holding, and every site's cover target unchanged. The copy search is given neither a destination nor a tree.

| Input to copying | Candidate trees at the start | Reachable tables | Terminal tables | Histories ending with 1 absent at W | Histories ending with 1 present at W |
|---|---:|---:|---:|---:|---:|
| Common prior, no withdrawal | 1 | 82 | 15 | 7 | 154 |
| T loses 0 once | 1 | 6 | 2 | 4 | 0 |
| T loses 1 once | 2 | 30 | 6 | 0 | 42 |

The whole terminal table can vary after either source edit. W's own final holdings distinguish the two edits. T's loss of 1 leaves earlier copies of 1 at R, P1 and P2. In one verified continuation P1's other branching child H first acquires 1, and the two tips T and W then acquire it together. The model copies a surviving label. The path counts enumerate complete histories of batches under the specified rules and carry no probability interpretation.

## What generates these results

The [earlier experiment](COLLECTIVE_COPY_CLOSURE.md) held one tree fixed. Here a compatible tree has nonempty nested site holdings, a fixed root, and between two and four children per internal site. A site's cover rank is the least number of labels hitting all of its child rows. We first enumerate trees using only the starting holdings and arity, allowing equal rows and rejecting cycles. All candidates agree on the same rank at each site for the no-cut and both one-withdrawal inputs. We retain that profile as an input to copying. We rebuild the entire set of trees compatible with it after **every individual addition**, including partial batches.

A copy can add multiple labels at multiple sites. Its set of additions must be invariant under every joint renaming that preserves the current holding table. This uses the incidence data alone, without a tree or an order on sites or labels. Every serialization of the batch must preserve nesting and exact rank on every tree then possible. After a batch, all remaining choices are explored. A history is complete when no nonempty such batch remains. A native write remains one site acquiring one label. The archival guard permits a one-unit rank deviation. On a fixed tree, additions can never raise a cover rank, so an excursion below a target cannot be repaired using further additions on that same tree.

For the two one-withdrawal cases, two searches agreed on every reachable table's complete set of outgoing transitions. The first built child blocks, generated incidence symmetries via individualization and checked the local rank change at each parent. The second assigned parents to children, enumerated relabelings by the multiplicities and supports of the label columns, and checked inclusion of full tree sets along the subset lattice of each batch. The archived loss producer and verifier supply the original source choices. The copy policy is an additional mathematical hypothesis.

**What happens if a schedule can pick a named label?** After T loses 0, the labels 1, 8, 9 and 10 are interchangeable as additions to H. Choosing 1 alone at H, then choosing 1 at W, passes the original verifier and preserves exact rank on every then-compatible tree. That gives W the opposite bit. The negative result in the table depends on treating these interchangeable alternatives alike. After T loses 1, the addition of 1 at H is itself invariant, and forwarding it to both tips is an invariant batch.

## Two possible parents can create a joint prerequisite

Allow all archived losses of label 1 to finish before copying. This yields the initial table of the earlier fixed-tree experiment. The two compatible trees exchange the parents of W and T. In either tree one tip attaches to H and the other to P2. The data do not say which. The complete search from these holdings has just three nonempty batches in sequence. P1 acquires the root-only label 1, both H and P2 acquire it, and then both tips acquire it. The same two trees survive every individual write. The tips finish with {0,1}. Giving 1 at the start to any one of the three peripheral leaves leaves both tips at {0}, with no available nonempty batch.

The diagram shows the union of possible parent links on the copied footprint. Each tip has one parent in each tree. Requiring a write to succeed on either tree means both candidate parents must already carry 1. That ordering can be read from the data without deciding which parent is actual.

```mermaid
flowchart TD
  P1 --> H
  P1 --> P2
  H --> W
  H --> T
  P2 --> W
  P2 --> T
```

The six private-label writes from the fixed-tree experiment expose why rechecking between *individual* writes matters. Starting from the fully pruned table, let H acquire P2's three private labels and P2 acquire H's three. Checking only the two trees present at the start accepts all 720 orders. Reconstructing after each write accepts 648 and rejects 72. For example, after H acquires 8, 9 and 10, a new tree admits P2 as a child of H beside the leaf that holds 5. Giving P2 label 5 would lower H's rank from four to three in that tree. Checking only at batch boundaries allows seven complete histories and 40 terminal tree candidates. Checking every primitive leaves one history and two terminal candidates. Both versions deliver 1 to both tips.

## A general criterion for copying a footprint

Let x initially occur only at the root and let y be any other label there. Restrict the proposed writes in this theorem to copying x to sites already holding y, with all other memberships fixed. Let F be the entire nonempty family of initial exact tree completions. For a proposed set P of x-holders containing the root, a tree is compatible with the changed holdings exactly when it belongs to F and the parent of each nonroot site in P also lies in P.

**Proof.** Every row containing x also contains y. In any collection of child rows, a cover using x may replace it by y. This holds both before and after the writes, so adding x along this footprint leaves the minimum cover size unchanged for every possible child group. Only the nesting test for x can change. Removing the added copies restores the original table, so no completion outside F can appear. The nesting condition is precisely that every x-holder's parent also holds x.

If each write must preserve every possible tree, the candidate family consequently stays exactly F. A site can receive x as soon as *every* parent it has in F holds x. Starting at the root, repeatedly admitting all such sites gives precisely the sites reachable by a finite sequence of valid single writes. A valid sequence stays inside this set by induction. Conversely, each new layer is eligible in any order, so the construction reaches all of it. Every maximal ordering ends with the same reached set. A directed cycle of as-yet-unfilled possible-parent dependencies blocks its members and sites that require them. This criterion supplies a destination set when x and y are specified. The experiment above searched over arbitrary labels and used the criterion separately to explain one observed propagation.

On the 17-, 21- and 25-site fully pruned preparations, two trees are possible in each case. Copying 1 along the footprint of 0 reaches it all. There are respectively four, six and eight admissible individual-write orders across both trees. In each tree on its own a tip could be written before its other possible parent acquired 1. A seven-site counterexample has 30 valid trees. Every tree considered separately permits copying the entire footprint, yet there is no single nonroot write valid on all 30. Two potential internal sites can each parent the other in different trees. The copy criterion was also checked directly on 590 footprint subsets across 68 attainable profiles in three- to five-site preparations.

## Where autonomous initiation still fails

After the fully pruned state's first copy, P1 holds 1 again and both lower branches lack it. At that very table there are two incompatible continuations.

| Rule available | Verified consequence |
|---|---|
| The archived withdrawal rule | Its only action on either tree removes 1 at P1 and restores the preceding state. |
| The collective copy rule | Its only action gives 1 to both H and P2. Their new holdings then prevent the P1 withdrawal. |

Executing the withdrawal first removes the parent membership needed for the copy. Executing the copy first prevents the parent from dropping it. Combining the two effects would leave children holding a label their parent lacks. If both move families remain available, the first copy and its withdrawal can alternate forever while W keeps its original holdings. The archive supplies the initial withdrawals. The choice of source event, the switch to copy growth, and continuation to a maximal state remain explicit assumptions. Determining the destination under those assumptions leaves the choice between erasure and forwarding open.

There is a further limit relevant to geometry selection. Requiring each write to preserve *all* currently possible trees ensures the family of candidate trees can only grow or stay constant from one write to the next. Such a policy can deliver a distinguishable record while geometry is ambiguous. Selecting one tree from several would require a rule that can exclude a previously compatible tree. These are statements about finite informational structures; a physical interpretation has not been tested.

## Reproduction

From this directory with Python assertions enabled, run:

```sh
python reconstructed_copy.py > /tmp/reconstructed_copy.json
diff -u reconstructed_copy_expected.json /tmp/reconstructed_copy.json
python common_parent_copy.py > /tmp/common_parent_copy.json
diff -u common_parent_copy_expected.json /tmp/common_parent_copy.json
```

[Search and controls](reconstructed_copy.py) · [Complete counts and witnesses](reconstructed_copy_expected.json) · [Footprint criterion and cyclic control](common_parent_copy.py) · [Criterion checks](common_parent_copy_expected.json) · [Earlier source replay](two_sided_receiver.py) · [Archived rank verifier](../../../demos/v16.54-parent-support-connectivity/verifier.py)

Exploratory result on the research branch, based on commit 54ad8a128a440076b3072683f961ea503d4bae48. The general footprint criterion is proved above. The source-cut comparison and batch counts are exhaustive for the stated fixtures and policy. Independent scientific review is pending.
