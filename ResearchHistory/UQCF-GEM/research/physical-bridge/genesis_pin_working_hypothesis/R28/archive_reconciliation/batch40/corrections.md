# Where equal counts hide different contributions

## A discrepancy in the historical test

The [v16.31 rule](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.31-global-component-factorization/PROOFS.md) fixes a tree and two endpoint covers. Each view is a rooted subtree containing every ancestor of any vertex it contains. Deletions are indexed by view and vertex. At each parent $v$, $f_v$ counts the minimum views needed to cover its children. The vector of those minima is $q=\tau$ and $h=\max(1,\max_v\tau_v)$.

At a fixed parent, connect two deletion events if their mixed difference is nonzero in **some** allowed background. For each connected component $C$ of that graph, the normalized contribution is $g_C(S\cap C)=f_v(S\cap C)-f_v(\varnothing)$ with the other local events absent. The parent total adds those labeled contributions to the baseline. Other-parent prerequisites can be completed first. This gives every parent-local mask a legal lift.

The [v16.32 plan](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.32-retained-state-reconstruction/PREREGISTRATION.md) asks whether these contributions distinguish covers with equal totals. The [producer](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.32-retained-state-reconstruction/producer.py#L10-L15) and [verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.32-retained-state-reconstruction/verifier.py#L11-L12) both populate the component field with pairs $(v,\tau_v)$ for positive entries. These are already determined by $q$. Agreement of the two historical counts was therefore guaranteed.

## A four-vertex counterexample

Let a root have children A, B and C. One view initially holds all three. Two backup views hold A and B separately. All include the root. Only the first view can lose A and B. C always requires it.

| Children removed from first view | Minimum views needed | Contribution from deleting A | Contribution from deleting B |
| --- | ---: | ---: | ---: |
| Neither | 1 | 0 | 0 |
| A | 2 | 1 | 0 |
| B | 2 | 0 | 1 |
| Both | 3 | 1 | 1 |

The mixed difference is $3-2-2+1=0$, so the components are singletons. The two middle states have equal $q$ and $h$ but distinct labeled contributions. Both are in the same interval. This directly limits [v16.33 Gate D](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.33-consistency-quotient-kernel/RESULTS.md). Equal totals preserve $h$. They do not ensure equal component values even where a common interval makes comparison meaningful.

**Larger family.** Keep one compulsory child C, add $m$ optional children with separate singleton backups and allow their removal only from the initial full view. For each removed subset $S$, the full view is compulsory for C and every lost child requires its own backup. Thus $f(S)=1+|S|$. Every mixed difference vanishes. The labeled component values distinguish all $2^m$ choices, whereas the total has only $m+1$ values. This is an existence result for these covers. It assumes access to the labeled contributions.

## How much the correction changes

Recompute within each fixed interval. Excess counts all members after the first in each equal-signature group. Pair counts instead sum the number of unordered pairs within those groups.

| On 4,397 intervals and 36,178 state occurrences | Bare totals | Actual component values with totals |
| --- | ---: | ---: |
| Distinct groups summed over intervals | 7,241 | 7,253 |
| Excess state occurrences | 28,937 | 28,925 |
| Indistinguishable unordered pairs | 152,973 | 152,952 |
| Intervals with at least one collision | 3,987 | 3,978 |

Twelve groups split in twelve intervals, and nine intervals became injective. The [original three-vertex example](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.32-retained-state-reconstruction/PROOFS.md) still works. A full view stays in place while an extra view loses a redundant child. In both states the sole component contributes zero. Thus even the corrected data cannot always reconstruct the original state. [All twelve splits](split40.json) · [Independent reconstruction](intervals.cpp)

## A second correction about membership

The [v16.34 definitions](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.34-fiber-component-invariant/PREREGISTRATION.md) distinguish the minimum families $M$, participation counts and essential retained incidences $E$. [F3](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.34-fiber-component-invariant/PROOFS.md) says both latter summaries are functions of $M$. This is true of participation. Membership is additionally needed for $E$.

Take the two views AC and BC. Remove C from the second view. A and B are exclusive, so both views remain necessary and the sole minimum family stays the pair of indices. All participation counts stay fixed. Essential incidence (second view, C) disappears. This explains how $E$ can change without a change of $M$. The historical failure of all three candidates to classify connected components stands.

## What the larger domain shows

[The v16.33 plan](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.33-consistency-quotient-kernel/PREREGISTRATION.md) specifies up to five vertices and four indexed views. The [report](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.33-consistency-quotient-kernel/RESULTS.md) and the producer's default run use four vertices and three views. Here repeats are allowed. Group by fixed tree, view count and exact $q$. Join covers by one incidence toggle preserving legality and $q$. For symmetry comparisons, permute tree vertices by rooted automorphisms preserving the profile. Keep every view identity fixed.

| Quantity | Through 4 vertices and 3 views | Through 5 vertices and 4 views |
| --- | ---: | ---: |
| States | 754 | 98,668 |
| Groups with the same profile | 33 | 118 |
| Disconnected groups | 4 | 14 |
| Connected components | 41 | 170 |
| Groups with several labeled minima | 23 | 98 |
| Groups with several minimum orbits | 20 | 91 |

**Why every nontrivial group has several labeled minima.** With at least two vertices and two indexed views, any permutation of view slots preserves the profile and takes a minimum to a minimum. A unique minimum would therefore have identical views, all equal to the whole tree by the union requirement. But removing a leaf from one leaves another complete view. The profile is unchanged, contradicting minimality. The permutation constructs another indexed state. It is never used to identify the two states. For one vertex or one view each group is a singleton.

**Why testing deletion neighbors suffices.** Any strictly smaller same-profile cover can be reached by leaf-first deletions preserving the union. Each local count is monotone, so equality of the endpoint profiles forces every intermediate profile to be identical. A nonminimal member therefore has an immediate same-profile deletion. [View enumeration](fiber40.py) · [Independent support enumeration and signature tests](checkfiber40.py)

The [subsequent barrier studies](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.37-certified-closure/PROOFS.md) concern excursions needed to connect different components. Component counts alone do not supply barrier magnitudes. The studies through [five](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.37-certified-closure/REPORT.md) and [six vertices](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.38-six-vertex-barriers/REPORT.md) measured unit excursions within their domains. [The later sufficient condition](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v16.39-theorem-validation/STRUCTURAL_THEOREM.md) has explicit hypotheses. No universal unit law or physical energy scale follows from this census.
