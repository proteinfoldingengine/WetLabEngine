# Recovering prerequisites from unordered membership records

Exploratory follow-up to 969fbe585f7865fc35ca746671a849f31093faef. See HIERARCHY_PROTOCOL.md and PARTIAL_HIERARCHY_PROTOCOL.md. Source is the prior [private leaf analysis](RELATIONAL.md) and [stock chart code](../kl_leaf_access/stock/atomic.py). No claim of independent review or full workflow closure.

## What is intrinsic

Input R is a set of distinct observed membership sets. Preserve equality of a node across observations. Discard chart names, state grouping, repetition counts, ordering, parent data, root marker and temporal direction. All nodes are observed. For each node x let H(x) be the rows containing x. H(x) contained in H(y) says every observation with x contains y. This implication preorder is invariant under relabelings. Identical profiles form equivalence classes. The classes have a unique partial order with a unique immediate-neighbor relation. In general this need not be a tree. Co-occurrence alone does not prove necessity outside the observed domain.

In a candidate rooted tree, ancestry requires profile containment. Conversely if each edge satisfies containment, every observed row is ancestor closed. In particular any universal node can serve as root of a star, so no nonroot parent is forced by ordinary view compatibility alone with a fixed root. The star may predict additional views or different edits. A unique hierarchy for a particular input requires more conditions.

## Exact recovery with a full private-leaf family

Assume a finite rooted tree, each leaf assigned to one chart, fixed across the family, and all views consistent with this assignment and ancestor closure represented. The input is pooled across configurations, not four simultaneous participants. If all profiles differ, x implies y exactly when y is an ancestor of x (including equality). To prove the converse take a nonancestor y. If x is a leaf, no other leaf is assigned to its chart since coassigned leaves have identical profiles. The minimal path to x excludes y. If x is internal, some chart omits y because y differs from the universal root. Add the path to x there. No assigned leaf changes and y is still absent. Completeness supplies the separating observation. Thus the unique immediate strict superset of each nonroot profile gives its parent. No order of observations is used.

## Partial observations and an exact weaker test

Retain fixed private leaf ownership, but allow any subset of the views, all nodes observed and chart count unknown. For a compatible tree intersect each observed row with its leaf set. The resulting sets must be equal or disjoint in pairs, since a leaf identifies one chart and the chart retains every leaf assigned to it. Conversely assign one chart per distinct nonempty part and a leafless chart if needed. Observed rows are legal alternatives for their respective charts. Other charts can use their minimal paths when completing each configuration. Coverage of the whole tree follows from leaf coverage. Extra leafless charts are harmless. This proves the test.

With distinct profiles a node is a leaf exactly when its profile is minimal. A proper descendant of an internal node has strictly smaller profile. If a leaf profile had a strict subset from another node, that node would itself have a descendant leaf (possibly itself) co-occurring with the original leaf and having a strictly smaller profile, impossible under fixed ownership. Conversely when all and only minimal profiles are leaves, one must still ensure the equal-or-disjoint test for arbitrary data. In the tested pools this holds because they were generated under fixed ownership. Select candidate trees by containment and this test, retaining every solution. No priority rule is necessary.

## The earlier example

The only input rows are {r,w}, {r,x,w}, {r,x,y,w}, {r,x,y,z}. The sole universal node is r. The minimal profiles are z and w. Under fixed private ownership these are the two leaves. x and y must both have children. w can have only r as parent. To give y a child requires z. Then x must have y. Thus r has children x and w, x has child y and y has child z. No named starting state or supplied parent map was needed. All 120 simultaneous node renamings were checked for the containment recovery.

Without ownership, six trees fit. With ownership even partial observations force one. Removing {r,x,w} leaves two opposite orders for x,y under ownership. The star remains an ordinary compatibility counterexample: at rows {r,x,y,w} and {r,x,y,z} it allows four withdrawals instead of the chain's one. If the private-leaf hypothesis is dropped, these rows can therefore have different physical menus under the same archived test.

The three possible w-holder rows differ by single memberships along an undirected path. Both orientations preserve the static data. With the inherited terminal withdrawal rule y must go before x. Under ancestor-closed additions x must enter before y. The direction of logical implication is available from inclusion. Physical direction and actual occurrence are not.

## Reproduction and limits

Run python3 hierarchy.py and python3 partial_hierarchy.py with assertions enabled. The second repeats the first. Compare hierarchy.txt and partial_hierarchy.txt. All 700 labeled rooted trees on 2 through 5 vertices, arbitrary root, and 2 or 3 charts gave 11,472 leaf allocations and 1,556 distinct pooled inputs. Of 882 pools with distinct profiles, all recovered exactly under the complete model. Under the weaker partial interpretation 630 of those 882 forced one labeled tree and 252 permitted alternatives. Among the 674 pools with ties, 256 were unique under completeness and 418 ambiguous. The partial search allowed up to n+1 charts, sufficient by the equal-or-disjoint proof. The five-node full and omitted-row cases also passed independent superset enumeration. Counts refer to this constructed census, not rates in nature.

The weaker condition is still substantive. The stock union rule permits shared leaves and does not require fixed single ownership. Matching node identities across records is assumed. This is an identifiability proof for an analyst with the stated records. It supplies no participant access, time direction, physical interaction or quantum law.
