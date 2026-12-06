# What overlap cardinalities determine about a rank-one withdrawal

This is a prepared classical incidence theorem extending the [three-leaf control](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7442226943). It is not part of the independent review of receiver custody. There is no new inference about physical dynamics.

## Exact worst-case gap

Let R have n leaves, each holding the marked role x, and let R hold at least one other role. Maintain leaf-cover rank exactly one throughout primitive single-incidence edits. Write M for the maximum number of leaves initially holding a single surviving role. The minimum edit distance to the specified R−x is 2n−M+1: remove x from all n leaves and R, and first spread one surviving role to at least the n−M leaves that lack it. Any successful path ends with a common surviving role, giving the lower bound; retain x while spreading a maximal survivor to attain it. A new role not initially at R cannot improve the bound.

Match the number of common roles of every subset of at most k leaves for 0≤k<n. At the empty subset we use the center palette size, and the common marked x contributes equally to all counts. If one arm has M<k, the largest subset with a surviving role is itself among the queries, so the two M values agree. Otherwise both M values are at least k: a surviving k-fold overlap in one arm guarantees one in the other. Thus the two distances can differ by at most n−k. The result compares counts, not the identities of the labels in each intersection.

For sharpness, classify each surviving role by its footprint S of leaves and write Δ(S) for fast multiplicity minus slow multiplicity. Choose Δ([n])=1, set Δ(S)=0 for k<|S|<n, and for |S|=s≤k take

    Δ(S) = (−1)^(k−s+1) C(n−s−1,k−s).

Put the positive columns in the fast arm and the negative columns in the slow arm, with a center-only role for an empty footprint. For every query T with t=|T|≤k their counts differ by zero. Set N=n−t and K=k−t<N. The full footprint contributes one; the small footprints subtract the sum over 0≤j≤K of (−1)^(K−j) C(N,j) C(N−j−1,K−j), which is one. Indeed, this is the coefficient at z^K in

    (1−z)^(N−1) Σ_j C(N,j) (z/(1−z))^j = (1−z)^(−1).

Terms j>K do not affect the coefficient, including the formal series at j=N. This also matches the two palette sizes at T empty. The slow arm contains a survivor on every k-set and none on a larger set. Hence M_fast=n and M_slow=k, attaining distances n+1 and 2n−k+1. Every current nonempty leaf-subset cover number is one because x is common.

## Smallest equal palette attaining this gap

The construction is economical: among pairs attaining the full n−k gap, the smallest possible number of surviving roles in **each** center palette is

    P(n,k) = Σ_{0≤s≤k, k−s even} C(n,s) C(n−s−1,k−s).

To see this, orient the arms so the larger footprint maximum is n and the smaller is k; equality in the gap requires both. Every high-footprint surplus Δ(U), |U|>k, is therefore nonnegative, with at least one at U=[n]. For each such U, the same construction confined to U gives the unique extension of that unit surplus to footprints of size ≤k that annihilates all query counts. Uniqueness is the triangular system Δ(S)+Σ_{V⊃S}Δ(V)=0 at |S|≤k with higher values fixed. By linearity, all high footprints contribute to a fixed small S with the same sign (or zero if S⊈U). Thus when k−|S| is even, the slow arm must contain at least C(n−|S|−1,k−|S|) copies of S from the full-footprint surplus alone. Summing gives the bound. The displayed construction, with only one high-footprint surplus, attains it. If k=n−1 this reduces to 2^(n−1) surviving roles per palette.

For n=4, k=2, both arms use nine surviving roles and the distances are 5 and 7. For n=5, k=4, both arms use sixteen surviving roles and the distances are 6 and 7 despite matching all proper intersection counts. An independent exact integer/zeta-transform calculation checked all 54 pairs with 2≤n≤10, 0≤k<n against overlap equality, palette sizes, and the two distances.

## Scope

The result concerns unlabeled intersection counts and a prepared rank-one star; x and the withdrawal are specified. It does not produce a stock launch, source custody, quantum coherence, intrinsic timing, or minimum-edit execution. There is an established quantum analogy, not an identification: Walck and Lyons show that generalized GHZ states can differ globally while their proper-subsystem marginals agree ([Phys. Rev. Lett. 100, 050501](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.100.050501)). Here the object hidden by coarse statistics is an exact prerequisite cost in a classical incidence model.
