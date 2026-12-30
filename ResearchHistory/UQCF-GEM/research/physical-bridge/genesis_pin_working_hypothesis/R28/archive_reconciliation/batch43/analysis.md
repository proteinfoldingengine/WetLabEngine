# Can a record reveal that something changed but hide which outcome occurred?

In a two-branch tree let I mean both alternatives are open and p, s be the two leaves. Start with two labelled records (I, I). Change the first to either p or s. The second record still covers both branches, so one view still suffices. The first view used to cover both and now cannot. Even asking **every subset of the records** whether it covers both branches gives the same answers after either outcome. Yet asking whether the first view still contains p tells the outcomes apart.

The October arguments establish the tree, contraction, cover criterion and fixed minimum in §1. The precision notes and §§2–4 are December reconstruction and deductions. The examples condition on supplied records. No rule here writes, chooses or transmits one.

## 1. The two October results

Work on a fixed finite-dimensional Hilbert space. A given decreasing chain of unital star algebras retains the old center at each step. Every retained central element commutes with the next algebra. Thus the centers increase and each old minimal central projection splits into new ones, possibly unchanged. Use the identity I and every distinct minimal central projection across the chain as vertices. Write q ≤ p for inclusion of ranges. Any two vertices are nested or orthogonal, since a later atom either lies in an earlier one or misses it. Each nonroot vertex has a unique nearest strict ancestor. Children partition their parent and each internal vertex has at least two children. The final atoms are the leaves.

For a vertex p let H(p) be its ancestors including itself and V(p) all vertices x with xp ≠ 0. Equivalently V(p) is the union of the ancestor paths of the leaves under p. For a supplied strict refinement 0 < q < p, H grows strictly and V shrinks strictly. The lost vertices are exactly those meeting p but missing q. In particular some leaf below p − q disappears from this view. The ancestry persists.

A tuple of labelled vertex records covers the fixed tree when its views together contain every leaf, equivalently the join of the records is I. For one entry p replaced by q, with R the join of all other entries, an existing cover survives exactly when p − q ≤ R. The other views must retain every lost leaf. The same edit I → p works with the second entry I and fails with the second entry p. This is an endpoint test. One such edit can take several individual membership deletions.

At an internal x, let Cₓ(S) be 1 when the views indexed by nonempty S jointly cover all children of x, and 0 otherwise. Let hₓ be the smallest size of a successful S in a full cover. If any record contains x, hₓ = 1. Otherwise each record meets at most one child by nesting, so hₓ equals the number of children.

Call a cover **compatible** here if the records also have nonzero common product. This is a structural constraint. It implies they are nested. Their largest record is then their join, hence I. Every hₓ stays 1 for such covers, including every endpoint of a sequence retaining these conditions. The sum of deviations from an all-ones reference is zero. Neither positive weights separately nor the existence of a full cover implies common compatibility.

### Precision notes on the original wording

* **A structural root need never occur.** Row 2925 §3 correctly separates ancestry from event history. Its sentence about listing the ancestry by actual selections needs an explicit root convention. Take A₀ = M₂ ⊕ ℂ, A₁ the three-coordinate diagonal algebra. Select the atoms p = diag(1,1,0), then q = diag(1,0,0), both certain on state q. The list of distinct selected atoms is p,q while H(q) is I,p,q. For complete compatible atom selections through the level of q, add the bookkeeping root I, then collapse duplicates. Each earlier level has exactly one atom containing q, and no later level can add a strict ancestor. This restores the equality. A skipped level or an arbitrary nonminimal sum needs separate treatment.
* **Order and nesting differ.** Retaining the old center ensures forward refinement of every old atom. Conversely, if every old atom is a sum of new central atoms, then their span, the old center, is retained. Simple nesting alone does not imply forward refinement. The diagonal algebra on two coordinates can shrink to ℂI. Its atoms together with I still form a tree but both initial atoms merge. Row 2925 §6 also gives a four-coordinate example in which dropping retention actually produces crossing atoms.

## 2. Exactly what the coverage questions forget

Fix the labelled tree with at least two leaves and the ordered index set. Use every internal vertex x and every nonempty subset S. Do not include raw membership tests in this table.

**Single-record answers.** For record pᵢ, Cₓ({i}) = 1 exactly when x ≤ pᵢ. Indeed a record strictly below x meets only one child, a disjoint one meets none, and a containing record meets all. In any strict change p → q of entry i, the old p is internal. Its bit Cₚ({i}) changes from 1 to 0. This detects a supplied refinement even if all hₓ stay fixed. The number of lost singleton bits is the difference in counts of internal vertices under p and q, counting each internal endpoint itself.

**All answers in a compatible cover.** Any subset of records has a largest member. Its view contains all the others in that subset. Therefore Cₓ(S) is the logical OR of the singleton answers for i in S. Subset questions recover no further information in this class. The orthogonal pair (p,s) on the two-leaf tree violates this OR rule outside the class.

**Exact ambiguity.** The singleton answers identify each internal record as the largest marked vertex in the inclusion order. A leaf marks no internal vertex. If no entry is a leaf the entire tuple is fixed. Otherwise:

1. All leaf entries are the very same leaf since the product is nonzero.
2. At least one internal record is I. Let a be the smallest of the identified internal records. The shared leaf lies below a.
3. Conversely any leaf below a, placed in every leaf slot while keeping the internal records, gives a compatible cover with the identical entire table. The universal I remains present. There are exactly as many possible tuples as leaves below a.

This counts structural assignments on the given tree, before imposing any additional state weights, occurrence conditions or measurements. For the two-branch example the ambiguous tuples are (p,I) and (s,I). With a uniform input I/2 and orthogonal rank-one projections p,s, both selections have probability 1/2. The normalized conditional states have trace distance 1. A reader receiving just the coverage table has contrast 0 between the outcomes. Membership of p in the first view has contrast 1. This comparison is between supplied alternative outcomes of one preparation. It earns no source-to-receiver channel.

For overlapping nonminimal central sums the conclusion need not hold. On a three-leaf star the records e₁ + e₂ and e₂ + e₃ intersect at e₂ and cover the tree, yet neither equals I and two views are needed. They are outside this vertex convention.

## 3. Removing a branch versus changing a state

Put p = diag(1,0) and s = I − p. For a qubit with diagonal entries (1 − r,r) and off-diagonal entry c, positivity requires |c|² ≤ r(1 − r). Take 0 ≤ r < 1. Supply the outcome p and normalize its projected block, as in the [inherited selection code](https://github.com/proteinfoldingengine/WetLabEngine/blob/cc689f91a3aa7f0a0b0890fc46de06f9275f395c/ResearchHistory/UQCF-GEM/v15/v15.11/ontology_continuity_audit.py#L40-L74). The selected state is p, of initial weight 1 − r. At r = 1 conditioning is undefined.

* Comparing the diagonal state after pinching with the selected state gives trace distance r. The binary sector reader has the same total variation r. A reader always returning one symbol gives zero.
* Comparing the original state **before pinching** with p gives trace distance √(r² + |c|²). The traceless difference has eigenvalues ±√(r² + |c|²), so half its trace norm is between r and √r. Both endpoints are attainable at each r. The sector measurement still gives r.
* In particular at r = 0 positivity forces c = 0. The view loses s while the state and every fixed readout law are unchanged. Conversely at r = 1/4 a diagonal input moves by 1/4 and a pure coherent input with the same populations moves by 1/2. They undergo the same structural contraction.

A change in compatible alternatives, a change in the state, a change visible to one specified reader and the origin of that reader are separate questions.

## 4. What was enumerated in December

[Exact replay](records43.py) · [Expected JSON](records43.json). For each of 2, 3 and 4 labelled leaves, enumerate every nested-or-disjoint family containing the root and all singletons, without sibling order or level rankings. Use every ordered tuple of 1 to 4 vertices, repetitions allowed. A step replaces exactly one entry by any strict descendant. The code constructs the views and tests minima by subset search. Classes are compared only within a fixed tree and tuple length.

| Quantity | Count |
| --- | ---: |
| Trees | 31 |
| Tuples | 61,120 |
| Full covers | 37,754 |
| Compatible full covers | 9,030 |
| Strict steps from full covers | 291,401 |
| Steps retaining coverage | 188,211 |
| Of those, steps changing some minimum | 43,026 |
| Steps between compatible full covers | 36,537 |

Every one of the last 36,537 steps changes a singleton answer while keeping all internal minima at 1. The 9,030 compatible covers give 4,350 classes with identical complete answers within each class. Class sizes 1, 2, 3, 4 occur 1,574, 1,444, 760, 572 times respectively. These are counts in the stated finite enumeration. No weighting of physical histories, rate of real interactions, October test count or priority claim follows.
