# Which sites must acquire a new holder to avoid moving any original?

The earlier silent-repair theorem determines when a covered family of grades on a fixed finite rooted tree can recover a common nonnegative source without moving any original. Here we identify the exact sites at which a new holder is compulsory and the exact minimum numbers of gains and losses. A single path attains both minima together. This addresses the distant-tip construction in the agent thread, where allowing one empty gain can remove an arbitrarily large loss-only flux obligation. [Earlier criterion](SILENT_REPAIR.md) · [Registered test](SILENT_HANDOFF_PLAN.md) · [Loss-only recursion](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7383302617) · [Distant-tip family](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7384092891)

## Simultaneous minima

Fix the finite union of held sites $U$ and nonempty ancestor-closed views $H_i$, with nonnegative grades. A single gain adds a child of a held site with zero grade. A loss removes a non-root leaf of one view and moves its grade to its parent. Coverage of $U$ is required throughout. A silent path moves zero original mass on every edit. The endpoint must have a common nonnegative source under projection of mass to the nearest held ancestor. There is no rank constraint in the theorem.

For each role let $C_i$ contain the root, its positive sites and their ancestors. Set $C=\bigcup_i C_i$. By the earlier criterion, a silent repair exists exactly when the grades restricted to these cores admit a common source on $C$. Assume this holds. For $v\in U$, let $r(v)$ be its nearest ancestor in $C$, including itself. Write

$$
K_i=\{v\in U:r(v)\in C_i\},\qquad G=\bigcup_i(H_i\cap K_i).
$$

Then the sites that **must gain some holder** on every silent repair path are exactly $U\setminus G$. The minimum number of primitive gains and the minimum number of primitive losses are respectively

$$
|U\setminus G|\qquad\text{and}\qquad \sum_i |H_i\setminus K_i|.
$$

**Why those edits are necessary.** Every silent compatible terminal view $H'_i$ satisfies $C_i\subseteq H'_i\subseteq K_i$. The first inclusion follows from preservation of all positive masses and their ancestors. For the second, take any non-root $a\in C\setminus C_i$. Some role in whose core $a$ lies has strictly positive subtree total at $a$. Role $i$ has total zero there. These totals are unchanged on a silent path. If both held $a$ at compatibility, they would have to report the same common-source subtree total. Thus $i$ cannot hold $a$, or a descendant that requires it. In particular, it cannot hold $v$ when $r(v)\notin C_i$. Every initially held incidence outside $K_i$ therefore requires a loss. Every site outside $G$ requires an eligible holder at the end and has none at entry; it must gain one before the last of its initial holders can leave.

**Why the bounds are sharp together.** $G$ is ancestor-closed and contains $C$. Each maximal connected component of $U\setminus G$ attaches at a single parent $u\in G$. Throughout that component the nearest core ancestor is $r(u)$, because it contains no core site. Choose any role currently holding $u$ with $u\in K_i$. That role is eligible at the entire component and initially holds none of it. Add it once at each component site, parents before children. All sites now have at least one eligible holder. Then trim each original incidence outside its own $K_i$, descendants first. These losses are legal because $K_i$ is ancestor-closed, and each moves zero mass. Coverage persists. The terminal views contain their cores and lie in their own eligible sets. Extend the common source on $C$ by zero to $U$. Its mass at each core site projects to the same nearest held ancestor as in $C_i$, giving exactly the required terminal grades. This construction also proves that no other site is compelled to gain a holder. The existence proof prescribes an order to exhibit an admissible path; it does not yield a physical launch or an optimization principle.

## How one distant gain removes a loss-only obligation

In the binary comb, root R has a side leaf and a child v whose subtree has $2d+1$ sites. A tip t is distance $d$ below v. Role x has all original mass at R; y has all its original v-subtree mass at v and its exterior mass at R. Both roles hold every site except the tip, held by just one. The preparation restores x before pruning y, so the union stays covered. The cores are $C_x=\{R\}$ and $C_y=\{R,v\}$. Only y can cover any part of v's subtree at a silent compatible endpoint.

| Current sole holder at t | Minimum silent gains | Minimum silent losses | y flux across v to R if only losses are allowed and compatibility is reached |
|---|---:|---:|---:|
| x | 1, necessarily a y gain at t | $2d+1$ x losses | $2d+1$ |
| y | 0 | $2d$ x losses | 0 |

With losses only, the sole tip holder must keep v, and the other must relinquish v because their subtree totals disagree. With signed edits, the first row admits a silent repair after gaining y at t. These statements concern flux accumulated **by** the compatible endpoint. [Independent review of the timing correction in the related return theorem](https://github.com/proteinfoldingengine/WetLabEngine/pull/224#issuecomment-7382483291)

For $d=1,2,4,8$, we ran the unmodified v16.52 rank-one worker on both tip preparations with both palette orders. All sixteen complete paths kept their exact rank profiles throughout and ended with verified compatible grades. Each path acquired exactly the missing tip role. When x came first, the entire $2d+1$ y packet crossed from v to R. When y came first, no original moved anywhere. At $d=8$, with x alone at t, the same entry and the same acquisition of y at t thus allowed either 17 units or zero to cross. If y already held t, the stock call still gained x there even though an optimal silent repair needs no gains. The binary fixture tests a signed repair and contains no ternary anchor. [Stock replay](silent_handoff.py) · [Packets and edit counts](silent_handoff.json)

An additional finite control exhausts the eight unlabelled rooted tree shapes with one to four sites, two roles, total grade zero, one or two for each role, all placements and all covered entry tables on each shape. An independent enumeration of common sources gives the full set of possible silent compatible endpoints. Each has a path that grows its missing zero incidences before trimming its surplus zero incidences. It suffices to enumerate integer sources here because on a covered tree each site's subtree total is determined by a holding role's integer marginal, and subtracting child totals gives integer masses. Of 7,233 covered starts, 2,071 admitted a silent repair and 124 required a gain. Mandatory gain sites and both simultaneously attained edit minima agreed throughout. This is a finite control on the proof, covering also infeasible and zero-grade data. [Enumeration](silent_handoff_check.py) · [Counts by shape](silent_handoff_check.json)

From the repository root, with Python and SymPy installed, run

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
python -B "$audit/silent_handoff.py" "$PWD" | diff - "$audit/silent_handoff.json"
python -B "$audit/silent_handoff_check.py" | diff - "$audit/silent_handoff_check.json"
```
