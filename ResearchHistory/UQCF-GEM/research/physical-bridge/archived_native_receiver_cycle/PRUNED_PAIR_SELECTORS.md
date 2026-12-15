# How the two selector holdings arise

In the [paired receiver experiment](PAIRED_RECEIVER_RECORD.md), two singleton markers fixed the pair that a width-six branch received. Here both markers initially hold both alternatives. The historical same-union pruning rule can generate both singletons from a prior tree. A second experiment runs a single original normalization from ambiguous markers and locates the physical cuts relative to delivery.

## Two forced reductions from descendant holdings

M4 initially holds {4,7} and M5 holds {5,9}. Replace each previous marker leaf by a binary fork. Both tips of M4 hold the same one of its candidates. Both tips of M5 hold the same one of its own candidates. Only these four tips vary across preparations. The two marker roots, both sources, and the entire receiving structure agree before pruning.

Under v16.26 a deletion must leave its view ancestor-closed and the union of all views unchanged. At each marker root one label is required by its tips. The other occurs there without a supporting descendant and can be deleted while the other view still covers that site. Every other internal incidence below the global root has a supporting child. Every tip has just one covering view. Thus exactly two deletions are available anywhere in the 65-site initial tree. Either one leaves exactly the other available. Both orders reach the identical terminal state. Splitting the tips at both markers so that each candidate has a descendant eliminates all legal cuts. The rank-change trigger was false and the maximum rank change was zero on every protected cut tested.

The checker enumerates original atomic transitions from their inputs without supplying a target. It passes the resulting incidence states directly into a stock v16.53 call using the ranks measured there. The following four runs start from the same tip preparation, with M4's tips holding 7 and M5's holding 9. The receiver prior, traversal and palette order agree. Each row differs only by the indicated legal cuts before normalization.

| Actual pre-normalization deletions | Pair decoded inside W |
|---|---|
| Neither | {4,5} |
| Remove 4 at M4 | {7,5} |
| Remove 5 at M5 | {4,9} |
| Both | {7,9} |

Each cut changes one component independently in this comparison. Across four tip assignments and two presentations the checker verified all 32 full paths from the four possible cut subsets. With both cuts applied, both decoded components match the tips in every case. Bypassing a cut can give the same component if the normalizer's existing priority already selects that label. The driver supplies the transition from pruning to normalization. The tip holdings supply the upstream distinction.

The order of the two cuts is absent from their common terminal state. Even the two full atomic receipts for removing the same label at the same marker have different before and after states when the other cut is placed first. The receiver's later pair can identify both discarded labels in this family, given the two candidate sets. It cannot recover their chronology from the merged state. The evidence includes the SHA-256 identities of the independently verified atomic receipts.

## What happens when the tips supply no preference?

On the earlier 61-site tree, give the two bare markers both candidates. The initial state is now identical across the four possible terminal outcomes. All four individual marker deletions are initially legal. The transition graph has nine states, twelve edges and four terminals. Each terminal is reached in both orders and a full normalization from it writes the corresponding pair into W. This establishes the allowed choices from a common state. The pruning relation alone leaves the outcome undetermined.

## What one original normalization can do

Insert two fixed ternary branches into the enclosing hierarchy between P7 and P6. One has the nested tree and singleton peers holding 4 and 7. The other has the nested tree and singleton peers holding 5 and 9. At either branch, both peers overlap the nested tree, and the peers are disjoint from one another. The original routine selects the first overlapping pair it encounters. Its selected label gets priority in the nested tree. The two double-valued markers farther inside then see those selected labels first. Every physical holding and unordered adjacency is fixed across this experiment.

With the two ambiguous markers visited ahead of the nested tree, the first two primitive edits of the full call delete the losing label at M5 and then at M4. Each actual edit was certified against the original v16.26 atom using its full before and after state. The central path begins immediately afterward. Both selected labels make direct first exchanges into W and are retained together in the same child fork. All four outcomes occur by changing which eligible peer is visited first at the two new branches. Reversing the global palette preserves the selection at fixed peer order.

Moving just the two marker visits behind the nested tree reverses the chronology. W already holds the same selected pair at central completion while both marker roots still hold both candidates. The original call performs the two marker deletions later. For the {7,9} example, the early traversal made the cuts at edits 1 and 2 and reached the joint record by edit 326. The late traversal reached it by edit 324 and made the cuts at edits 1,315 and 1,445. Both full paths took 4,431 edits. All 16 full runs passed the historical path verifier and reproduced the predicted central trajectory frame for frame. This control distinguishes an actual earlier cut from a necessary cause of the subsequent write. In this one-call construction the prior overlap decisions determine both the cuts and the delivery. In the protected two-stage comparison, intervening on the cuts themselves changes what W receives.

The prepared tree, the original update rules and the invocation remain inputs. The protected case fixes the choice through deeper holdings. The one-call case leaves it sensitive to the traversal of two eligible peers. An internally generated resolution of that choice and an autonomous transition between the two historical rules remain open. The receipt identities in this experiment refer to freshly verified atomic records on these prepared trees.

[Pruning checker](pruned_pair_selectors.py) · [Pruning evidence](pruned_pair_selectors_results.json.gz) · [One-call checker](native_selector_pass.py) · [One-call results and edit positions](native_selector_pass_results.json.gz)

From the repository root, run with Python assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/pruned_pair_selectors.py ResearchHistory/UQCF-GEM/demos
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/native_selector_pass.py ResearchHistory/UQCF-GEM/demos
```
