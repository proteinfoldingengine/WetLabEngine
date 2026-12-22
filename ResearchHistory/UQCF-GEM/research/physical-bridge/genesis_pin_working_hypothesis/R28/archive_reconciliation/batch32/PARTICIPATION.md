# How many roots must be unfinished at once?

**Result for the A5 family, m ≥ 6.** The least possible peak number of unfinished roots is **m−3 with temporary edits** and **m−2 with destination-directed edits**. Both minima are attained while the hitting number stays in {m−1, m}. The lower bounds already hold if we require only the lower limit m−1. This sharpens the [archived participation bound](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/overlapping-guard-exchange/UNBOUNDED_REPAIR_PARTICIPATION.md) for this family. The matching constructions and directed lower bound below are December reconciliation work.

## Setting

Use the m × m array of labels (i,j). Write Rᵢ for row i and Cᵢ for column i, with indices 1 through m. The m+1 labelled slots start as all rows in order followed by a second copy of R₁. They finish as all columns followed by a second C₁. Every support must have size at least m. One move adds or removes one label in one slot. A cover hits every support, and τ is the smallest possible size of a cover. At each endpoint τ = m.

Count o old slots still equal to their own starting support, n new slots equal to their own final support and d = m+1−o−n unfinished slots. We minimize the largest d along a path. In the directed class, each differing incidence changes exactly once and common incidences stay present. Every slot indexed i therefore contains (i,i) and stays inside Rᵢ ∪ Cᵢ. The extra slot has index 1.

## Why at least m−3 are needed

This is the original A5 argument. Pair as many old rows and new columns as possible. One cell covers each pair. Paying one more cell for every unpaired or unfinished slot gives τ ≤ max(o,n)+d = m+1−min(o,n). Thus min(o,n) ≤ 2. Since old and new supports cannot differ by one toggle, n−o changes by at most one per move. It goes from negative to positive. At equality o = n ≤ 2, hence d ≥ m−3. This works even with revisits.

## Attaining m−3 with temporary edits

**Prepare.** Replace the duplicate R₁ by C₁, then R₄ by C₄. A replacement adds all missing destination labels before deleting obsolete ones. The other m−1 original rows outside slot 4 protect the lower bound, and the diagonal covers. Freeze R₁, R₂, C₁ and C₄. The other m−3 slots have indices 3,5,…,m.

**Pack outside the two fixed rows.** These m−3 sets are disjoint m-sets in a pool of m(m−2) labels. They can be rearranged to any disjoint m-sets there. To install a missing target label, first move its current owner to a free label if necessary. That owner cannot need this label since targets are disjoint. Install it at its intended slot and remove one nontarget. Each exchange adds before deleting. At compact boundaries m labels are free. Correct memberships increase strictly, so this finishes. Disjointness of the moving slots and the two rows gives m−1 disjoint roots throughout.

Put m−4 disjoint m-sets inside the rectangle outside both fixed rows and both fixed columns. It has (m−2)² = m(m−4)+4 cells. Put slot 3 on m cells of the two fixed columns outside the two fixed rows, available since 2(m−2) ≥ m.

**Change the protection.** Replace slot 3 by m cells on the two fixed rows outside the two fixed columns. During this entire replacement it avoids the four corners where the fixed rows meet the fixed columns. To cover the two fixed rows and two fixed columns with two cells, both cells would have to be corners. Covering slot 3 as well therefore costs at least three cells. The m−4 rectangle sets are disjoint from each other and from all five of those supports. This gives τ ≥ m−1. For the upper bound one corner covers R₁ and C₁, and each other slot costs at most one label. This same upper bound works throughout both packing stages.

**Finish.** Now the moving slots avoid the fixed columns. Pack them into their respective destination columns in the pool outside C₁ and C₄, using the same argument. Replace R₂ by C₂ under the other m−1 completed columns, then R₁ by C₁ under all the completed columns. The diagonal covers again. At most m−3 slots were unfinished in the middle, and at most one during the outer replacements. This meets the lower bound.

## Why every directed route needs at least m−2

Suppose a directed path kept d ≤ m−3. Then o+n ≥ 4 and min(o,n) ≤ 2. Here o never increases and n never decreases. Consequently the path passes from (o,n) = (3,2) through a nonempty interval at (2,2) to (2,3). Indeed it cannot pass through (3,3) or (2,1), and one move changes at most one count by one.

Call the two persistent old row indices O and the two persistent new column indices N. Let J be the m−3 slots unfinished during this interval. The following constraints use τ ≥ m−1.

1. **Before entry**, the three old rows must be distinct. Otherwise two cells cover those rows and the two columns, leaving only m−4 other slots. No unfinished slot can touch any old row. A cell there would cover both, and two more cells could match the other two rows with the columns. Counting the other m−5 slots gives at most m−2. By symmetry, **after exit** the three columns are distinct and no unfinished slot touches any new column.
2. Every slot in J has index outside O by its retained diagonal and the entry condition, including the distinct third row that just departed. Similarly each has index outside N by the exit condition. During the interval the J supports are pairwise disjoint. Otherwise two corners cover the fixed roots and at most d−1 cells cover J. Further, if one J support touches a fixed row and a **different** J support touches a fixed column, these two cells plus one remaining corner and d−2 other cells give a cover of size d+1 = m−2.
3. Immediately before entry, all J supports, counting the departing row, avoid O. Immediately before exit one contains the entire third destination column, hence touches O. Consider the first addition making a J support touch O, possibly the entry edit itself. **Just before this addition**, the J supports avoid O and are disjoint since they are subsets of their disjoint post-addition supports. Only the edited slot can touch N, by point 2 applied just after the edit. Its index lies outside N, so its row-or-column restriction allows at most two cells in N.
4. At least one cell in the (m−2)² rectangle outside O and N is unavailable to all J slots. Choose a row outside O and a column outside N whose respective indices occur in none of J. Such choices exist because |J| = m−3. No slot in J can contain that cell. Thus the total number of cells available to the disjoint J supports is at most (m−2)²−1+2. Their floors require m(m−3). The shortfall is m−5 > 0.

This contradiction excludes every directed order under the proposed peak. The missing cell in point 4 matters at m = 6. Temporary edits invalidate the row-or-column restriction.

## Attaining m−2 with directed edits

Replace the duplicate R₁ by C₁ first. Keep R₁, R₂ and that C₁ fixed. For each pair of indices i,j ≥ 3, interchange (i,j) and (j,i) in their two slots by adding both new memberships and then deleting both old ones, one edit at a time. At a completed exchange the first m roots are a disjoint partition. During each exchange only two parts overlap, so they still need at least m−1 labels altogether with the other parts. The diagonal always covers every slot.

Next, for every i ≥ 3 replace (i,1) by (1,i) in slot i, adding first. R₂ and all slots indexed i ≥ 3 are pairwise disjoint throughout this stage. From now until the last replacement, the duplicate C₁ and these same slots i ≥ 3 are pairwise disjoint. Replace (3,2) by (2,3) in slot 3, completing C₃. Replace R₂ by C₂. Finish each remaining i ≥ 4 by replacing (i,2) with (2,i). Finally replace R₁ by C₁ with all m columns fixed elsewhere.

All floors hold. Each differing membership changes once, for 2(m²−1) edits. Until slot 3 finishes only the m−2 slots indexed 3 through m can be unfinished. Its completion frees room to change slot 2. Thus the peak is exactly m−2.

## What the original transposition route spends

The archived construction transposes every off-diagonal pair, including index 1 and its duplicate, with full expansion to the union before contraction. It also uses exactly 2(m²−1) edits. For any order of those pair exchanges, look at the first exchange after which some index will have participated in all its pairs. At its full expansion every index has already participated at least once, yet no slot has completed its final contraction. All m+1 are then unfinished. The higher peak belongs to this construction. It is avoidable even at minimum edit count.

[Exact-hitting replay of both constructions](spokes32.py) · [results for m = 6, 7, 8 and 12](spokes32.json) · [original transposition replay](roles32.py). The scripts use zero-based indices. These are proof checks on specified paths. The lower bounds come from the arguments above. No optimum over other endpoint families, physical trigger, simultaneous edits or literature priority is claimed.
