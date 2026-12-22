# A finite test even when rows have different minimum sizes

This is a deduction from the archive made during Batch 36. [Source register](README.md) · [Palette bound](packing36.md) · [Finite checks](prefix36.py).

## Model and reduction

Each of r labelled rows holds a subset of a fixed palette P of k labels. Its minimum permitted size, or floor, is aᵢ with 1 ≤ aᵢ ≤ h. An edit adds or deletes one label in one row while respecting all floors. A cover meets every row. Its least size is τ. Fix two endpoints with τ = q ≥ 3. Can a path stay in the two levels q−1 and q? Row 3691 of the archive equates this question with allowing the entire unit band at those endpoints.

Order the indices by nondecreasing floor, breaking ties arbitrarily once for both endpoints. This changes no memberships. Write C(n,j) for the binomial coefficient. Give each row the weight

    wᵢ = 1 / C(aᵢ + q − 1, aᵢ).

**If a disconnected pair exists, a disconnected compact pair exists on a prefix of this same list, with the original palette and**

    sum of retained weights ≤ 1,
    q ≤ r′ ≤ C(h + q − 1, h),
    q ≤ k ≤ S′ − r′ + q − 4 ≤ (h − 1) r′ + q − 4.

Here r′ counts retained rows, S′ sums their floors and compact means every row is at its floor. The palette bound uses the [separate packing argument](packing36.md). The older palette result in row 3717 alone gives k ≤ S′ − 1. Either version gives finitely many cases for fixed h and q. We have not decided all those cases.

## Why weight above one guarantees a redundant row

Shrink every row to its floor while keeping one label from a fixed minimum cover. Shrinking cannot decrease τ, and the cover continues to work. Every edit is exact.

Choose an inclusion-minimal subfamily of rows still requiring q labels. This choice is on paper. All slots remain present. For each row E in this critical family the other critical rows have a cover T_E of size q−1. Indeed, adding one nonempty row increases τ by at most one. T_E misses E and meets every other critical row.

Use the classical Bollobás set-pairs argument, also used at a different threshold in row 3692. In a uniformly random order of P the event that all of E precedes all of T_E has probability 1/C(|E| + q − 1, |E|). For distinct E and F choose x in E ∩ T_F and y in F ∩ T_E. They are distinct. The two events would require x before y and y before x. They are therefore disjoint. Summing gives at most one, even with unequal floors.

If the total weight exceeds one, at least one row j lies outside the critical family. Its identity can differ between the endpoints. We need to retire the **same** slot at both.

## Copy before releasing

If the last row r lies outside the critical family, expand it to P and keep all other rows fixed. Otherwise expand a redundant row j to P. Delete from j all labels outside the support E of row r. This is legal because aⱼ ≤ aᵣ. Expand r to P after the copy is complete.

Every intermediate step is exact. The original critical family guards the first phase. The family with j in place of r guards the second. One minimum cover of the entire original compact tuple works throughout, since it hits E, all unchanged rows, and j during its initial expansion. No larger floor ever has to accept a smaller support.

When row r is P it imposes no condition on covers of the remaining nonempty family. Omitting it leaves τ = q. At least q rows remain since τ never exceeds the number of nonempty rows.

## Why one direction suffices

Apply this construction separately at both endpoints. Their covers and redundant slots can differ. Both retire the last index. If the reduced endpoints connected, hold the retired slot at P throughout that path. A nonempty cover already hits P, so every value of τ is preserved. Concatenating the two exact preparations, reversing the second, would connect the original pair. Hence a disconnected pair remains disconnected after this reduction. Recompact before each repetition and at the end. Stop when the total weight is at most one. Each repetition removes one index in the smaller problem.

Since every weight is at least 1/C(h + q − 1, h), the row bound follows. It is strict if any retained floor is below h. This is a reduction for testing universal connectivity. A path in the larger system may use the retired slots in other ways. We do not project such paths or infer that failure of a compressed construction obstructs a larger system.

## Examples and limits

With h = 3 and q = 5, a row of floor two costs 1/15 and a row of floor three costs 1/35. With exactly one floor-two row and the rest of floor three, 34 rows weigh 106/105. A possible obstruction reduces to at most 33 rows and then at most 66 labels. For arbitrary floors at most three the corresponding bounds are 35 rows and 71 labels. These are ceilings on a test domain, with no claim that the extreme cases are attainable.

For a small illustration take P = abcd and floors (1, 1, 2, 2, 2). Start with (P, d, ac, ab, bc). The minimum is three. Expanding bc immediately to abc lowers it to two, since a and d cover the result. First copy bc into the spare first row. The old bc can now expand to P at minimum three. Shrink the copy to b and expand ab to P. The three remaining rows b, d and ac are disjoint. Each edit of this second route is exact. This example illustrates copying even when the numerical test does not force reduction.

For a tight test of the counting step take every h-subset on h+q−1 labels once. The minimum is q. Removing one row permits its complement of size q−1 to hit all others. The sum of weights is exactly one. This shows sharpness of the critical-family count. It does not show disconnection or sharpness of a connectivity threshold.

Every rule here is for sets of labels and permitted edits. An ordering, a choice of copy and a demand to carry out a transition are additional assumptions. No physical event or external priority follows.
