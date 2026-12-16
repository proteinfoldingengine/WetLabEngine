# Can any of the twenty charts exclude stationarity?

15 December 2026 · Genesis Pin · For independent review · Physical bridge NOT_DERIVED

**None of the 20 excludes stationarity under the tested constraints.** A single reversible operation that acts on 3,219 other chart inputs leaves all 20 exactly fixed. A different operation allows every legal first withdrawal, with arbitrarily small positive probability of departure. Both use the same inherited legal edits, preserve global inner products and respect relabeling. They are countermodels to a claim of necessity. Neither is proposed as the physical law.

There is also a conditional restriction in the other direction. Eight charts occur in pairs where **reversibility forbids departure** if the two possible histories transform identically in the remaining record under the relabeling that exchanges the sources. A single additional distinction between the histories removes that obstruction.

## What the twenty are

We repeated the [prior enumeration](https://github.com/proteinfoldingengine/WetLabEngine/blob/c31733cb2ac0ae8857ee192214b0d930417af425/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_relational_consequences/PATH.md) from the [unchanged atomic function](https://github.com/proteinfoldingengine/WetLabEngine/blob/c31733cb2ac0ae8857ee192214b0d930417af425/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L5-L36). The scope is rooted trees through five vertices, with one to four distinct initial rows covering the tree. The script tests each candidate withdrawal and accepts exactly those allowed by the source. Of 3,522 starting charts, 3,416 permit a move, and 20 raise the global cover number h on every permitted first move.

| IDs in the [complete table](audit.txt) | Charts | Legal first moves per chart | Cover | Conditional obstruction with invariant records |
|---|---:|---:|---|---|
| 01–08 and 15–16 | 10 | 1 | 1 → 2 | None |
| 09–12 | 4 | 1 | 1 → 2 | Two pairs |
| 13–14 | 2 | 2 | 1 → 2 | None |
| 17–20 | 4 | 1 | 2 → 3 | Two pairs |

The twenty are enumerated sources. They reduce to 16 classes under rooted-tree automorphisms and holder-row permutations, or eight if one additionally disregards root-only rows. The latter identification is optional. The tests retain the original twenty.

**Common structure.** Every global leaf already has exactly one holder. If a leaf were held twice, pick a minimum row cover of its parent's children and retain one row in that cover witnessing this leaf. Dropping it from another holder preserves that entire cover and is a legal quiet move, a contradiction. Every legal edit among the twenty therefore removes a vertex that is a tip in one row but an internal vertex in the tree. Its descendants are held elsewhere. No global leaf changes hands. Each chart has a unique terminal descendant formed by keeping the root and paths to the leaves already held by each row.

The starting rows satisfy the chart's ancestor-closure and union conditions. Those conditions allow a row to retain an internal vertex without any child in that row. Deleting all such tips would be an additional normalization requirement. Having a uniquely specified terminal chart does not impose that requirement.

## Stationarity without assuming a clock

Use the chart as an orthogonal basis label, with a common blank auxiliary. Test stationarity as a fixed density operator under a candidate transformation, $U\rho U^\dagger=\rho$. This algebraic condition requires no time parameter, iteration or reset. A fixed chart can still have a changing hidden state. The counterexample below fixes even the full prepared vector. We do not posit that a particular U is executed.

Allow the unchanged chart and any legal first withdrawal as possible support. Imposing a strict move or a terminal output on every nonterminal input would answer the question by assumption. The [source function](https://github.com/proteinfoldingengine/WetLabEngine/blob/c31733cb2ac0ae8857ee192214b0d930417af425/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L20-L32) takes a row and vertex as arguments and computes a consequence of an accepted withdrawal. It does not require the call. The archived [two-leaf terminal lift](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L78) has a different domain and explicitly supplies terminal correction.

For each of these twenty cases all strict legal descendants have $h=h_{\rm old}+1$. We checked every such descendant. Thus for any supported output, even a superposition,

$$
\Pr(h>h_{\rm old})=\Pr(\text{chart departure}).
$$

The identity fixes the consequence of leaving. It puts no positive lower bound on either side.

### A nontrivial operation that leaves all twenty fixed

For every source S allow all legal withdrawals of a **global leaf**. If none exist, leave the blank input unchanged. Otherwise pair $|S,0\rangle$ with the normalized uniform sum of the legal destination charts, each tagged by the removed row and vertex. These are precisely fields returned by atomic. Using them as an orthogonal physical record is a supplied construction. From each destination and these two indices the original chart is reconstructed by reinsertion. Consequently different source sums have disjoint support, and all are orthogonal to the blank inputs. Swap each such orthogonal pair and fix the rest. The same formula works under any simultaneous relabeling of rows and vertices with the receipt relabeled accordingly.

This single unitary has no case list or preferred destination. It acts on 3,219 sources in the stock enumeration. It leaves all 20 selected inputs, including every coherent superposition of them within a common chart space, unchanged. Restricting the eligible edits to global leaves is a counterexample choice, not an inherited restriction. Even if this choice is disallowed, identity preserves every input unless there is an independent requirement for nonzero transfer.

### A control with all legal edges present

Instead include every legal atomic withdrawal in the tagged sum $y_S$. The same reinsertion test succeeded on all 19,995 source–edit pairs. On each orthogonal plane spanned by $b_S=|S,0\rangle$ and $y_S$ use a real rotation

$$
b_S\mapsto\sqrt{1-p}\,b_S+\sqrt p\,y_S,\qquad
y_S\mapsto-\sqrt p\,b_S+\sqrt{1-p}\,y_S .
$$

For any fixed $0<p\le1$, all permitted moves have positive weight. Every selected input departs with probability p. The graph alone gives no value of p. Demanding full positive support makes those specific blank inputs nonstationary, but the demand is the missing dynamical premise. These are different fixed operators, not a time series. Neither construction requires the reverse columns on nonblank inputs to be withdrawals. Forcing withdrawal-only support on the entire closed finite space would [exclude strict movement altogether](https://github.com/proteinfoldingengine/WetLabEngine/blob/931a23af2d0fb27d4bc7c706980fc5c9fe1d0020/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_capacity_without_recurrence/README.md).

An additional control gives the source two internal states. Exchange their normalized sum with $y_S$ and fix their difference. Both named internal basis states have departure probability 1/2, but their equal-population superpositions with opposite signs give 1 and 0. The latter state is exactly fixed. This extra model does not assume the inherited blank has two modes. It shows why nonzero matrix entries on individual basis states need not exclude coherent stationary states.

## Why eight charts can be forced to stay

For IDs 09 and 10 use the tree with parents (−1,0,0,1,2). Its two inputs and their sole common destination are

| Source | Only possible withdrawal | Destination |
|---|---|---|
| (013),(0124) | 1 from the second row | (013),(024) |
| (0123),(024) | 2 from the first row | (013),(024) |

A row such as 013 contains vertices 0,1,3. Exchanging the two root branches and the two rows interchanges the sources A and B while fixing the destination T. The other pairs are 11/12, 17/18 and 19/20. The destination is terminal in each pair, so allowing later descendants opens no extra route.

The legal output for A is supported on A and T, and for B on B and T. Let a and b be the record vectors at T, including all auxiliary systems. Orthogonality of the full outputs gives $\langle a|b\rangle=0$. Covariance under the exchanging relabeling gives $b=Ra$ for its record action R. If R is identity, this requires $\|a\|^2=0$. Both charts must stay, although a tag or phase may still change. This is **conditional on** the chosen relabeling symmetry, the ordinary permutation action on the source charts, and the record being invariant under that exchange.

If both routes have positive weight, two orthogonal record directions at T are necessary, and the exchange must carry one to the other. Equivalently for an involution, the record vector must have equal weight in its even and odd sectors. With T's blank fixed, two nonblank directions plus the blank suffice. The script checks both the obstruction and attainability on the entire relabeling closure, not just the four displayed pairs.

There are 146 labeled sources in that closure. Of their distinct first destinations, 100 have one source and 38 have two. For a trivial record action use a shared nonblank label on unique destinations and leave the colliding inputs unchanged. This permits motion on exactly 12 of the original twenty. With two nonblank labels, use their invariant sum for unique destinations. At a collision mark which of two interchangeable branches is involved. For IDs 09–12 this is the removed branch. For 17–20 it is the other root child in the losing row. The labels exchange under that branch swap, and the outputs are orthogonal. The pairwise construction then allows all 20 to move. These sharpness tests concern this closed test family on blank inputs, with other blank charts fixed. They are not a derivation of a physical record or a launch.

## Does the existing receipt distinguish those pairs?

Yes at the software level. The final [receipt comparison](audit.txt) checks every field except the full before/after charts. The losing row index differs in **all four pairs**. The removed leaf field differs in 09/10 and 11/12 only. For 17/18 and 19/20 the index is the only difference outside the full charts. The trigger, parent, cover numbers and their changes coincide within each pair.

A tag recording the row index in orthogonal states would therefore suffice for these collisions. Under the exchanging symmetry the two corresponding row labels are swapped. A trigger-only tag would fail. An index is an argument to the existing software call, so its appearance in the receipt cannot establish how the row was physically selected or how the index is retained.

## Implication

The next test is whether an unchanged downstream operation retains and uses the losing row distinction once the source chart is unavailable. A record that cannot do so would forbid their departure under covariance. One that can do so permits departure but leaves the question of nonzero weight open. No assumption of compulsory normalization, a physical clock, or spontaneous selection was used.

## Verification

[Enumeration](audit.py) · [Twenty rows and collision counts](audit.txt) · [Unitary controls](quantum.py) · [Results](quantum.txt)

With the sibling stock source present, run from this directory using Python 3.12 and NumPy 2.3.5 with assertions enabled.

~~~bash
set -eo pipefail
for name in audit quantum
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The enumeration checks the original Git blob ID and every tagged destination. The numerical matrices are the finite restrictions to the twenty prepared columns and their active output directions. The construction on the whole space follows by orthogonality. The closure tests check the simultaneous action on the larger relabeling orbits. No general result about every possible quantum dynamics is claimed.
