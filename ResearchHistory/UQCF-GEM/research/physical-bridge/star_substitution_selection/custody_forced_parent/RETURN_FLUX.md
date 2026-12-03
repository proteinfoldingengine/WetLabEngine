# What must cross an edge when two views agree again?

Two preparations on the same binary tree end at the same holdings. In both, y has three original units at each branch. An earlier x excursion emptied one branch of all x originals. If x holds that branch at any later compatible checkpoint, all three y originals there must have gone to its parent. The endpoint need not repeat the rest of the table. Swapping only the past x excursion swaps the compulsory y packet. Other packets may move on a longer path.

The [silent-repair theorem](SILENT_REPAIR.md) allows the empty role to withdraw. Here a single endpoint incidence can rule out every such detour; there is no assumption of immediate repair or of a shortest path. The conditional endpoint requirement is substantive. [Prospective question](RETURN_FLUX_PLAN.md) · [Earlier matched preparations](RESULT.md)

## One local requirement forces an identified transfer

Work on a finite rooted tree. Each role holds an ancestor-closed set. A non-root leaf loss sends its whole packet to its parent; gains give zero. The current union is preserved, without a fixed-rank constraint. Write S_i(v) for the total mass of role i in the subtree rooted at v. It includes all held descendants, even when the local grade at v is zero. Only transport across the edge from v to its parent can change S_i(v). Each unit crosses that edge at most once. Thus the total amount crossing is exactly the drop in S_i(v).

Suppose S_x(v)=0. It stays zero. At any later compatible checkpoint at which x holds v, a nonnegative common source must have total zero throughout that subtree, because projection to a view holding v preserves the subtree total. For another role y holding v at that checkpoint, S_y(v) must therefore also vanish. If y does not hold v then ancestor closure already implies it has no mass below v. Hence **every y original currently in that subtree must cross from v to its parent before or upon reaching that checkpoint**. If y initially has positive subtree mass, its first loss of v after the checkpoint transports the entire amount at once: leaf legality first requires every held descendant to have drained. This argument requires neither common initial data nor the full table to return.

In the earlier binary fixture y already holds its three originals together at the branch parent. The obligatory positive cut therefore fixes the role, site, three original identities and receiver. It fixes neither the next instruction nor how many other transfers occur. The single-incidence condition is sharp for these two preparations: the verified five-edit route relinquishes x's branch incidence and restores compatibility while moving no original.

## Exact minimum for a return to the original holdings

For this extension assume at least two roles initially held the entire tree T with the same strictly positive finite mass b(v) at every site, using independent role copies. Take a reachable checkpoint with holdings H_i covering T. Endpoints in this section must be compatible and must restore each H_i exactly. Temporary changes in rank and arbitrary finite sequences of legal edits are allowed.

Let B_v be the original mass in the subtree at v. For each role currently holding v, S_i(v) equals B_v if it has never cut v and zero otherwise. A first cut drains the whole subtree and every later gain is empty. This is the [accepted transport normal form](FIRST_CUT_GLUING_THEOREM.md). Call v blocked if **any current holder** reports zero subtree mass at v. Form K by discarding every blocked site and all its descendants. The root remains.

**Theorem.** The sets of sites with strictly positive *subtree total* in the terminal common source are exactly the root-containing ancestor-closed subsets D of K. The greatest such choice K minimizes the total transported mass on every role and edge simultaneously. This gives an attained lower bound for each edge independently of any assumed optimization law.

**Necessity.** At the returned table, every holder of v reports the terminal common-source subtree total there. Its role total is either B_v or zero, since it either retained v through all of history or cut it. Any holder that has already drained v rules out B_v forever. Nonnegativity forces the common subtree total to vanish also at every descendant of a blocked site, including descendants private to other views. The positive subtree sites are ancestor-closed and therefore form a D contained in K. They include the root by total conservation.

**Attainment.** Fix any such D. Put C_i = D intersect H_i. Every v in C_i has been continuously retained by i from initial preparation. Begin by filling all views to T with zero gains. For each role in turn, shrink its view to C_i by legal leaf losses, then refill it to T with zeros. Another full role maintains coverage during this operation. Lastly trim each role to its original H_i. Coverage persists because the final holdings themselves cover T. That last trim moves no original since the role's mass is on C_i. The current grade on C_i is the projection of b to C_i: these sites were never cut, and the shrink brought all outstanding descendant units to their nearest retained ancestors.

A terminal common source is the projection of b to D extended by zero elsewhere. Projecting this source to H_i gives exactly the projection to C_i since both D and H_i are ancestor-closed. Strict positivity gives common subtree total B_v at every site in D and zero elsewhere. This exhibits a finite admissible path, without attributing the fill-and-trim construction to the archived worker.

For a non-root v, the exact transported mass for endpoint D is

$$
F_i(v;D)=S_i(v) - B_v\,\mathbf 1_{\{v\in D\cap H_i\}} .
$$

Here S_i(v) is measured at the starting checkpoint. For a nonholder it is zero, as is the terminal role total. Since all permissible D are contained in K, choosing K attains the componentwise lower bound. The terminal common grade for this choice is determined by its subtree totals. Different edit words can realize it. A compatible checkpoint already attains zero additional flux at a compatible return by retaining its grades; the theorem gives no iterative mechanism that forces further positive moves.

## Exact check and native control

| Earlier x excursion | Closed repair attaining the lower bound | Original packet delivered to root |
|---|---|---|
| Left, sites 1,2,3 | Lose y at 1 and regain it empty | y originals from 1,2,3 |
| Right, sites 4,5,6 | Lose y at 4 and regain it empty | y originals from 4,5,6 |

The sole positive transfer in each two-edit word is the compulsory packet. A second legal closed word empties the other branch as well, showing why the necessary event does not predict an exclusive history. A silent open word succeeds while x is absent from the disputed branch. The checks use the stock v16.23 positive gluing operation, verify its source against both marginal grades, record every moved original and independently verify each atomic loss with the v16.26 receipt checker.

The unmodified v16.52 rank-one normalizer was also run from the common holding table with each fixed palette order. With x first it finishes with x on the whole tree and y at the root. Both three-unit y packets cross in each preparation, including the mandatory packet. With y first it finishes with y on the whole tree and x at the root. The disputed y packet stays in place in both preparations. Both endpoints are compatible. For each fixed palette the complete membership path is identical across the two custody histories. This worker realizes both sides of the endpoint condition under different supplied palettes; it does not read the vacancy to choose between them. The binary fixture has no original rank-two ternary read. [Reproduction code](return_flux.py) · [Packets, endpoints and physical paths](return_flux.json)

Run from the repository root with Python and SymPy:

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
python -B "$audit/return_flux.py" "$PWD" | diff - "$audit/return_flux.json"
```

The next physical test can now be local: look for an inherited operation that requires **jointly consistent reuse of the previously emptied incidence** with its original provenance binding. A mere membership read at v is insufficient; the worker can read an inconsistent view. A compatibility check accepting an already selected endpoint also leaves acquisition and launch open. The new theorem specifies the unavoidable packet if the physical reuse requirement can be derived.
