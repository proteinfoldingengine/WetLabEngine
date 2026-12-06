# A previous transfer determines the unique one-edit repair on a fixed tree

Two preparations start from the same source and end with exactly the same holdings on the same seven-site tree. Two nontrivial contractions remain legal. The v16.23 positive gluing operation admits exactly one of their outcomes, and switching the branch of the past transfer switches which contraction it admits. The selected contraction transports three original units of a different role. An actual v16.53 worker given these preparations runs the same membership path in both. The experiments therefore distinguish a record that determines a repair from a worker that reads the record to launch that repair. [Registered test](OVERLAP_TEST.md) · [Exact receipts](glue_repair.json) · [Worker control](fixed_call.json)

## Fixed-tree witness

The root R has children A and B, each with two tips. The two roles x and y initially occupy every site with one original unit apiece. A loss moves all units at that incidence to its parent. A gain restores an incidence with zero units. Excise x from the two tips of A and then from A. Restore the three x incidences top down. Finally remove y from all four tips. The other preparation performs the x excursion on B. Each preparation starts compatible and first becomes incompatible when x regains the branch parent. All internal hitting ranks stay at one throughout preparation.

At the checkpoint x holds all seven sites and y holds R, A and B in both histories. The y units at each parent are its own original and the two tip originals. In the table, a projected grade counts units on the joint carrier in the order R, A, B. A successful repair requires a single nonnegative source on the union whose two projections equal the two current grades.

| Earlier x excursion | Projected x | Projected y | Only single edit restoring a common source | Original y units delivered to R |
|---|---|---|---|---|
| A and its tips | (4,0,3) | (1,3,3) | Remove y at A | A and its two tips |
| B and its tips | (4,3,0) | (1,3,3) | Remove y at B | B and its two tips |

For each arm the audit checks both legal losses and all four legal gains, using the stock v16.26 atomic routine and its separate receipt verifier for deletions. The archived v16.23 gluing routine returns the positive global source on the successful edit and rejects the opposite cut for incompatible overlap sources. The custody ledger independently identifies the packet. In the two- through four-branch family, all 11 preparations gave a unique edit across 122 total neighbors. The binary witness also passes 32 branch, tip and role recodings across the two preparations. The tree and preparatory operations are supplied. Site names only identify results. [Code and certificate](glue_repair.py) · [Output](glue_repair.json)

## Direction and location of a repair

Write P for the inherited map that sums at the nearest retained ancestor. It composes under consecutive contractions and preserves nonnegativity. Suppose two views are projections of a common nonnegative source g on their union. After a legal loss, project g to the new union. Composing with each new view gives the required marginals, including the pushed grade of the affected role. Thus a loss preserves existing compatibility. Conversely, if the enlarged views after a zero-on-gain edit admitted a common source, projecting it to the old union would give a common source for the old views. Pruning the new incidence recovers the old grade because its value was zero. **In any sequence of these edits a loss of compatibility requires a gain, and the first return to compatibility requires a loss.** The proof applies to an individually tracked pair on a fixed tree even when there are other roles.

Let d be the difference of the two grades after projection to their intersection J. A loss outside J leaves d unchanged. Removing a shared site v from one role removes that leaf from J, so the new discrepancy is P applied to d. It transfers the coefficient at v to its parent. Consequently a nonzero d can disappear under a single loss only when it consists of opposite coefficients at v and its parent. That condition suffices for agreement on the overlap. The reconstructed source must also pass positivity. In the witness d places +3 at R and −3 at the earlier branch. Only y is legally removable there. This gives the repair directly from the two current views and grades without a path index or a priority between candidate sites.

**What “unique” means here.** If only losses follow, the other parent can be cut first, but every route back to compatibility must eventually cut y at the indicated parent. If gains are allowed, another route exists. On the indicated branch, add y at both tips, remove x at both tips, then remove x at the parent. This restores a common source in five edits while leaving all three y originals at that parent. An immediate-repair obligation is a substantive additional assumption. Requiring compatibility at all times would also forbid the gain that generated the initial discrepancy. [All loss-only prefixes and the signed detour](glue_repair.json)

## What happened before the archived ternary read

The v16.52 certificate contains 7,236 indexed cases. The first ternary rank-two read was reached in 5,748, with earlier edits in 1,782. For every such prefix we reconstructed faithful unit transport for every unordered pair of roles with equal initial total mass. We tested whether each actual edit changed positive compatibility and whether any other one-edit repair existed. Single-role losses were tested against leaf and occupancy legality. A third-role edit leaves the pair unchanged and a zero gain cannot repair it by the theorem above. All 983 observed returns and the full candidate-loss menus at those returns were cross-checked with the original positive gluing code. [Campaign code](campaign.py) · [Counts and historical examples](campaign.json)

| Observed before the first ternary read | Pair/edit occurrences | Distinct indexed cases |
|---|---:|---:|
| Incompatible pair became compatible | 983 | 326 |
| Only one single edit could repair the pair, and it moved originals | 379 | 168 |
| Same criterion, also requiring that the pair started compatible | 231 | 102 |

In case 4599, step 14 removes role 2 at site 2 and transfers the originals from sites 2 and 4 to site 1. Of three legal pair losses, only this edit restores compatibility between roles 1 and 2. The first ternary read occurs at frame 23. In 16 cases an initially compatible pair was still incompatible at the read. Case 4521, roles 0 and 2 at frame 31, is one counterexample. Counts refer to indexed, possibly symmetry-related cases. No sampling distribution is assumed.

In the controlled binary replay, for each of four fixed presentations the v16.53 worker made identical physical edits in both histories. For A-first traversal and x-first role order it first moved originals by cutting y at A on step 5 in both arms. The earlier A excursion was repaired on step 5, the earlier B excursion on step 10. The archived caller thus provides a concrete counterexample to identifying the first repair with the cause of the move. A literal caller screen of 52 pinned scientific kernels located the gluing calls in the v16.23 overlap engine alone. Its production use tabulates marginal sources. The v16.26 primitives accept a supplied site and role or endpoint, and the normalizer takes a supplied tree, call and presentation. The screen is bounded and can miss aliases or indirect implementations. [Controlled worker](fixed_call.py) · [Pinned caller manifest](source_manifest.json) · [Caller results](source_screen.json)

The outstanding physical question is why a discrepancy on this particular shared source obliges an operation to act. The two-role witness eliminates pair choice, while in a larger system a shared-source binding also needs justification. Case 4599 and the failed case 4521 give concrete tests for a candidate producer. Its own pre-anchor input must distinguish histories and drive the different edits under fixed presentation. The algebra alone permits delay and the signed detour. Network generation and an inherited iteration law remain open. The complementary inverse problem below varies the underlying tree. [Carrier reconstruction](CARRIER.md)

## Reproduce

From the repository root, with Python and SymPy available, run the following. Each program verifies its inputs as specified in its source or pinned dependency and writes its result as JSON. The diff checks each result against the committed receipt.

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
for study in glue_repair fixed_call campaign source_screen recover local challenge overlap stock
do
    python -B "$audit/$study.py" "$PWD" | diff - "$audit/$study.json" || exit 1
done
```
