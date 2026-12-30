# How many available labels guarantee a route?

This Batch 36 deduction uses the [same editing model](prefix36.md). It strengthens the sufficient palette condition k ≥ S in archived row 3717. It does not assert necessity. Write ν for the maximum number of pairwise disjoint rows in a tuple. These rows require distinct covering labels, so ν ≤ τ. Let S = Σ aᵢ, with r positive floors and target q ≥ 3.

**Claim.** If k ≥ S − r + q − 3, any two exact-q endpoints connect while τ stays in {q−1, q}. The result allows unequal floors and uses only the original slots and labels.

## Count the gap between covering and packing

Consider a compact tuple with τ = q and m distinct active labels. In the bipartite graph of rows and their active labels, there are S incidences and r+m vertices. Let c be its number of connected components and g = S − r − m + c its cycle rank. Each component has a row, so ν ≥ c. Also q − ν ≤ g, as follows.

Choose a spanning forest. For each of the g nonforest incidences mark its row. Remove all marked rows for this counting argument only. At most g rows disappear and the remaining incidence graph is a forest.

In a forest of nonempty rows the packing and cover numbers agree. Ignore isolated label vertices and root each component at a row. Pick a deepest row. If it has a parent label, all its other labels are leaves, so every row meeting it contains that parent label. Select the row for the packing and its parent for the cover. Remove the rows hit by the parent. No surviving row meets the selected row. In a component with one row take any one of its labels. Repeat on the remaining forest. The resulting disjoint rows and covering labels have the same count. This also holds for the empty family.

Restoring the marked rows needs at most one extra covering label each. The packing already found still exists. Adding q−ν ≤ g to q−ν ≤ q−c gives

    2(q − ν) ≤ S − r + q − m.

## Separate repeated incidences without losing exactness

Choose a minimum cover H and mark one of its labels per row. Every member of H occurs as a mark, since otherwise a smaller cover works. Shrink each row to its floor retaining its mark. The cover continues to work and shrinking cannot decrease τ.

There are q distinct marks and S−r unmarked incidences. Thus m ≤ S−r+q. While m < min(k, S−r+q), an unmarked incidence x repeats a label somewhere else. Add a globally unused label y of P to that row, then delete x there. The addition cannot lower τ because replacing y by x repairs any new cover at no extra cost. The deletion cannot lower τ either. H continues to hit every row, so both edits are exact. The old label stays active and m increases by one. Repeat to equality.

At the stated palette bound the right side of the gap inequality is at most three. Integrality then forces ν ≥ q−1. When k ≥ S−r+q−1, the same argument gives ν = q.

## Why q−1 disjoint rows suffice

Fix the q−1 slots of smallest floor, ties resolved once for both endpoints. The common destination consists of disjoint, predetermined blocks of their floor sizes in these slots, with P everywhere else. These blocks fit because q−1 disjoint rows exist after splitting and the chosen floors have the smallest total.

At each prepared endpoint choose q−1 disjoint rows. Match witnesses outside the chosen slots bijectively to the missing chosen slots. Each destination floor is at most the source size. From each witness select a subset of the size needed at its final slot, including those staying in place. These subsets are disjoint. A single permutation of P carries them to the common blocks.

**Apply the permutation while the whole tuple is still exact.** For one label transposition expand the tuple slotwise to its union with its transposed version, and then shrink to that version. A cover of the union hitting with just one of the exchanged labels can add the other to hit the original tuple. A cover containing both or neither already hits it. Thus the union requires at least q−1 labels. Each intermediate tuple contains the original or transposed tuple and is contained in the union. This is the safe permutation argument in archived row 3716. Repeat transpositions to implement the planned permutation.

Keeping the witnesses, expand all other slots to P. The minimum decreases monotonically from q to q−1. For each matched pair copy the witness into its destination by shrinking P, then expand the source to P. Throughout the transfer one copy of each disjoint witness survives. One label per witness covers everything because the new copy grows or shrinks only through supersets of that witness, as does the old copy during retirement. Finally shrink each witness to its chosen block. Disjointness and nonemptiness remain, so the minimum stays q−1.

Both endpoints now reach exactly the same labelled tuple. Reverse the second route. No step needs a new slot, a temporary external label or a second unit of deviation. This construction uses choices and both endpoints. It does not supply an autonomous rule for making them.

## A test that can fail while a route succeeds

Take two disjoint triangles of pairs, ab, bc, ac and de, ef, df. On six labels the minimum is four and the largest packing is two. The gap inequality holds at equality with right side four. There is no third disjoint row at the start. Yet add d to ab, then remove b. The new ad, bc and ef are disjoint. The minimum follows 4, 3, 3. The failed initial packing test does not prove a barrier.

With seven labels the new bound applies. For example, mark a in ab, b in bc, a in ac and use d and e to cover the second triangle. Replace unmarked b in ab by the unused g, adding first. The minimum stays four. The rows ag, bc and ef are disjoint. The [independent enumeration of finite examples](anchors36.py) and [output](anchors36.json) include both cases. The controls illustrate the proof and do not certify all higher floors.
