# Sharing a record constrains where a distinction can exist

UQCF-GEM • 16 December 2026 • Mathematical result pending independent review

Two exact reciprocal pairs sharing a record cannot carry arbitrary independent choices. They can coexist unchanged. If a coherent relative phase is present across distinct compatible alternatives, it is inaccessible in every two-row reduction. This conditional redistribution of accessibility is a statement about the structure of states. No motion or phase preparation follows.

## Joining two constraints without a time index

Use the same rooted tree and [reciprocal cover theorem](../kl_mutual_cover/README.md). A row r(x) is the ancestor closure including the root of a subset x of the n nonroot leaves. Write bar x for the complementary leaf subset. A reciprocal pair has form (r(x), r(bar x)). There are d = 2^n ordered possibilities.

Impose this condition on AB and BC with the *same* B. The simultaneous solutions are exactly

$$|r(x),r(\bar x),r(x)\rangle.$$

The constraints imply A = C without a direct constraint on AC. Each solution is a static witness. Pairwise minimality differs from minimality under the single three-row union rule. We retain both original pair constraints throughout. The overlap is given, its physical origin is open.

For independent pairs with separate middle copies there are d² choices. Joining them permits d. If the copies agree, nothing needs correction. If they disagree, their exact specified values have no common extension. For a single shared leaf bit the same reasoning applies just to that bit, halving the independent count when all other leaf bits are free. Merely referring to the same tree vertex in two separate records imposes no equality of their membership bits.

## Quantum consequence

In the orthonormal row representation the two support projectors are diagonal and commute. Their intersection has dimension d. In a density supported there, tracing any row kills every off-diagonal term between distinct x, because that row carries distinct orthogonal labels. Both adjacent pair densities must therefore be diagonal with matching weights indexed by the outer label. This is also sufficient for extension by the corresponding diagonal mixture. If only some leaf bits are shared, only coherences between different shared labels are necessarily removed by tracing a row that distinguishes them.

For one leaf, omitting the mandatory roots, the two states

$$|\psi_\pm\rangle=(|010\rangle\pm|101\rangle)/\sqrt2$$

are orthogonal and have identical pair reductions, also identical to the equal incoherent mixture on those charts. The sign requires joint access. No assumption selects the coherent alternatives over the mixture. Prescribing a pure coherent reciprocal state for even one pair is incompatible with exact reciprocity of the other. A coherent triple does not reproduce that pure pair marginal.

## How much must give way?

For any d² orthonormal global encodings in the available three-row space and joint exact projector P of rank d, the sum of their P weights is at most tr P = d. Thus mean weight outside exact reciprocity is at least 1 − 1/d with equal input weights. A larger ambient space cannot increase that rank while the records and exact conditions remain the same. This is a dimension bound for independent labels, not a probability of spontaneous change.

The bound is attainable using the same three rows if both pairs need only cover the tree. Encode the two independent outer leaf strings x,z as (x, complement of their bitwise intersection, z), taking ancestor closure per row. Both pairs cover, the outer strings remain distinguishable, and exact reciprocity holds precisely when x = z. This is an existence witness for an isometry, with no prescribed physical implementation. It uses redundancy already allowed under coverage. If capacity means only the exact subspace, or a fixed count of memberships, this relaxation is unavailable in general. No fourth record is used.

## Sharp local tradeoff

For one nonroot leaf both pair covers allow just 010, 011, 101, 110, 111. Sharing just this bit suffices for the following bound on its reduced state, even with other degrees traced out. Let δ be weight outside {010,101} within those five. Let c_AB and c_BC denote the 01,10 entries of their respective two-bit reduced densities. Partial trace gives c_AB = ρ[011,101] and c_BC = ρ[101,110]. Positivity of two-by-two minors yields

$$|c_{AB}|^2+|c_{BC}|^2\le p_{101}(p_{011}+p_{110})\le (1-\delta)\delta.$$

Equality holds for the normalized state proportional to |101⟩ + q(|011⟩ + |110⟩)/√2 with real q ≥ 0, δ = q²/(1+q²), and by continuity at δ = 1. The two pairs share the available coherence equally here. For the four-input encoding above, the mean union defect is 1/2 and each pair has defect 1/4. None of these weights specifies a time or rate.

## Reproduce

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` here with Python 3.10+ and SymPy. The [script](check.py) reuses the [reciprocal audit](../kl_mutual_cover/check.py), [enumerator](../kl_branch_origin/scan.py) and [archived rules](../kl_leaf_access/stock/atomic.py). [Exact output](results.txt) sums counts across 85 tree shapes through seven vertices. All 901 joint assignments admit empty factorization. The closed forms above apply beyond this cutoff.
