# An inherited preparation makes one donor-preserving repair identifiable

The previously reviewed four-clone preparation leaves the live carrier P and an unrelated row I interchangeable from current holdings, even with donor Z distinguished. A new common preparation **breaks that exact symmetry using only ordinary stock operations**, and leaves just one member of a precisely specified class of repairs. It does not assume the intended receiver or payload in that class.

Start with the same two original 17-site tables (only Z={9,z}, z=2 or 5, differs). Give the unchanged stock M4 clone sequence the list

    [(8,9),(4,7),(8,6),(6,10),(3,4),(8,9)].

No receiver, error, new support row, label payload or intermediate handoff is injected. The first three clones are the previous preparation: from the two slots W,Y the stock code produces one row {5,8} (call its actual holder P) and one row {3,8} (call its holder C). Both source arms now agree everywhere except Z. The holder P may be W or Y.

## Live asymmetry from the two replacement commands

- (6,10) reads X and the singleton holding 10, replacing the two slots D and I by {6} and {0,1,6,11}. Which slot gets which demand is immaterial. Both new holdings have 6 without 8. This ends the old interchangeability of I and P without attaching a new marker or passing a row index.
- (3,4) reads the current A and the old {2,4,5,7} row. It replaces F and C by {2,3,5,7} and {0,1,3,5,6,8,9,10,11}; the latter carries both 8 and 9, the former neither. P stays {5,8} and remains the sole 8-without-9 slot. The original surviving Z is unchanged, and the two entire arms still differ only there.

These statements are unordered slot/demand facts; the live collection of row supports is independent of how the pairs were assigned. A completed-table checker may therefore test repairs without fixing a sort order or the current name of P.

## Which correction remains?

Hold original Z distinguished as the trusted donor. Consider all inherited single clones with exactly one nontrivial row edit, with Z contributing a demand and Z itself unchanged. Do not constrain which other row changes, which label it gets, or which command is tried. The independent candidate relation of the companion repair-orbit proof allows **all** assignment priorities and even full fallback when screening, so no stock ordering is used to choose the result. Because all supports are distinct, the unchanged slots must occur as exact demands and at most one demand/fallback remains. Evaluate this finite condition directly on the displayed stock tables, for each donor-label choice in Z and every other label.

- z=2: the only member of this relation is (8,9) changing the actual P from {5,8} to {2,8}. Original stock realizes it, safe/exact at rank 7. (6,9) no longer offers a one-row repair from Z.
- z=5: the relation is empty. The same (8,9) is a no-op.

The stock case already produces the successful final clone without a between-program handoff, but it does **not** enumerate the candidate relation or choose the final command; the full list and the trusted-donor/one-row interpretation are still supplied. Other clones outside this class remain available (including, in the wrong arm, a clone overwriting Z from the stale value). This is logical identifiability within a stated repair class, not an autonomous detector, global uniqueness of evolution, or authentication of Z. The rank sequence includes an 8←7 increase after (6,10), then 8→7, so the preparation is not rank-preserving. As before there is no compatible final tree; no physical geometry, quantum phase, or material conservation is established.

Finite corroboration reconstructs the unmodified stock clone sequence from independent unordered operands and checks both original source arms, label-order reflections and shifts, both row orders, the exact eligibility relation, no edits outside P during repair, the donor overwrite alternative, rank flags and geometric null. This is an analytical witness, not a numbered campaign.
