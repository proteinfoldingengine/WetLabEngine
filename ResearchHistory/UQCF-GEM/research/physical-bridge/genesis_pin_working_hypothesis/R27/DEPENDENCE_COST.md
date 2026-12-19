# Which dependencies force losses of distinguishability?

F16 · proposed Q01-R27-DEPENDENCE-COST · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · author replay · independent scientific review pending

**Within a minimal linear dependence, a complementary distinction requires at least two distinct pairwise losses. More generally the exact boundary for a loss-free signal is whether the two rays belong to different components of the linear dependencies.** The archived quartet is one component. The very same six distances and occupied dimension admit another realization with two components.

## Meaning and scope

Take any finite family of distinct pure rays with unit representatives qᵢ. A circuit means a minimally linearly dependent subset. Group indices connected by chains of intersecting circuits. An index in none is a singleton. These are the connected components of the represented linear matroid. Nonzero pairwise overlap alone does not define these components.

Use the [earlier static test](ADJACENT_COST.md). For any common isometry with complementary marginals N and E, let Pᵢ = |qᵢ⟩⟨qᵢ| and D be half the trace norm of a difference. Define

    sᵢⱼ = D(E(Pᵢ), E(Pⱼ))
    Lᵢⱼ = D(Pᵢ,Pⱼ)² − D(N(Pᵢ),N(Pⱼ))² ≥ 0.

All global identities are preserved. No particular recipient, dimensions, phases, populations or dynamics enter the implication. Calling a difference consequential here means positive s in a complementary description. The existence of such a split, or of an actual consequence, does not follow from dependence. The balance identity below is a statement about matrices even before introducing N,E.

## Intrinsic balance

On one circuit choose its unique dependence up to scale, Σ cᵢqᵢ = 0, and write vᵢ = cᵢqᵢ. The coefficients are all nonzero. Their magnitudes are determined by the dependence, not chosen probabilities. Put Aᵢⱼ = ⟨vᵢ,vⱼ⟩. A is positive semidefinite with kernel precisely the constant vector 1.

For any Hermitian matrix H on the span, put hᵢ = ⟨qᵢ,Hqᵢ⟩, Zᵢⱼ = ⟨vᵢ,Hvⱼ⟩ and

    Rᵢⱼ = Zᵢⱼ − Aᵢⱼ(hᵢ+hⱼ)/2.

Both Z and A kill 1. Therefore R has zero diagonal, R1 = −Ah/2, and

    Σ_{i<j} Re Rᵢⱼ = 0,
    hᵀ A h = −2 Σ_{i<j} (hᵢ+hⱼ) Re Rᵢⱼ.

If h varies, the left side of the second identity is positive. Some real residual must then be positive and another negative. This is an exact signed cancellation between residuals. It is not an additive conservation law for trace distances.

## From the balance to a two-pair cost

If any complementary states differ on this circuit, take the pair of largest trace distance s. Trace norm duality supplies a Hermitian contraction B attaining that difference. Use H = E*(B), so max h − min h = 2s. B is a mathematical witness, with no measurement prescribed.

By the [contrast inequality](ADJACENT_COST.md), |Rᵢⱼ| ≤ |cᵢ cⱼ| √Lᵢⱼ. Indeed R is the scaled contraction with the adjoint of the earlier Fᵢⱼ. In the eigenbasis of Pᵢ−Pⱼ the two off-diagonal units have complementary trace norm bounded by √Lᵢⱼ / D(Pᵢ,Pⱼ), and the absolute coefficients of F sum to D(Pᵢ,Pⱼ). Hence both signs require strictly positive losses on distinct pairs within this circuit.

There is a quantitative version. Let λ be the smallest positive eigenvalue of A. For **any** excluded edge e of the circuit,

    Σ_{i<j, ij≠e} |cᵢ cⱼ| √Lᵢⱼ ≥ λ s / 4.

To prove this, subtract the endpoint sum on e from every endpoint sum in the balance. Each new coefficient is bounded by 4s. Meanwhile hᵀAh ≥ λ ‖h−mean(h)1‖² ≥ 2λs² by considering the two extreme entries. Combine and divide by 8s for s>0. Both sides scale identically with the choice of dependence. The constant is a valid bound, not asserted optimal.

If a signal distinguishes any two indices in the same component, some circuit on a connecting chain must carry a distinction. The result applies there. It does not specify the same two losses for all circuits.

## Converse across different components

The spans of distinct components form an algebraic direct sum, possibly nonorthogonal. Indeed any choice of one basis from each component using the rays has independent union, since a minimal dependence across bases would join components. Choose distinct real numbers h per component. Let T act by that scalar on each component span and put H = (T+T†)/2. Then for all pairs

    ⟨qᵢ,Hqⱼ⟩ = ⟨qᵢ,qⱼ⟩ (hᵢ+hⱼ)/2.

For sufficiently small positive u the effects B± = (I ± uH)/2 are positive. A witness isometry sends ψ to the sum of √B± ψ with matching orthogonal branch labels in both outputs. This is an existence proof only. As in the [branch formula](ADJACENT_COST.md), the two contributions to retained distance are dᵢⱼ [1 ± u(hᵢ+hⱼ)/2]/2. Their sum is dᵢⱼ while sᵢⱼ = u|hᵢ−hⱼ|/2. Thus every intercomponent pair can signal simultaneously with all listed distances fixed. No claim of full-span recoverability is made.

## Same rank and same distances in R27

The archived columns have rank three and dependence (1,−1,−1,1). All four belong to one circuit. The [previous example](ADJACENT_COST.md) attains the minimum count of two losses, on 02 and 13, with a signal on 01.

The [planar triple construction](IDENTITY_CAPACITY.md) realizes the same distances in rank three. Three rays lie in a plane, with outside ray √t a + √(1−t) n for unit a in the plane and n normal. The squared projection t is the unique root in (0.978,0.979) of

    105723387 t² − 1067015754 t + 943161967 = 0.

The triple and outside ray are separate dependence components even though every pair overlaps. Use H on (a,n) with diagonal (0,1), off-diagonal √t/(2√(1−t)) and zero on the remaining direction. Both I ± H/5 are positive. H has zero expectation on the triple and one on the outsider. Its cross matrix elements are exactly the overlap times the mean expectation. Taking u = 1/5 gives s = 1/10 on every outsider comparison and no loss on any of the six pairs. The outsider may be any of the four indices. This changes the collective realization, not just the coordinates of the original quartet.

## What dependence alone does not locate

A different four-ray circuit illustrates the limit of the [neighboring-pair bound](ADJACENT_COST.md). Normalize the columns (1,0,0), (0,2,0), (0,0,1), (−1,−2,−1). Use the same witness with u = 1/4 and H = [[−15,4,0],[4,−3,0],[0,0,17]]/8. The 01 signal is 3/16. Only 01 and 23 lose retained distance. No neighbor of 01 pays. This example changes the distances and is not the archived quartet.

Run [dependence_cost.py](dependence_cost.py) with Python and SymPy, assertions enabled. The [exact replay](DEPENDENCE_COST_REPLAY.txt) checks the archived balance, alternate circuit, and all four outsider choices. The general result is analytic. No interaction, activation or dissipation is derived.
