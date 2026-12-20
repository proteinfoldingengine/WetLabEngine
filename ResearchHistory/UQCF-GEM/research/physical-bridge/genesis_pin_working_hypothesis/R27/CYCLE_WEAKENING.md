# Can every closed phase cycle weaken together?

F16 · proposed Q01-R27-CYCLE-WEAKENING · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics and author replay. Independent scientific review pending.

**Yes. Even all exact linear dependencies of the seven archived rays and all exact linear dependencies of their unit projectors permit simultaneous weakening.** This answers the proposed prohibition in the negative. Every active edge can approach zero while every edge sign and cycle is retained for positive parameter. The [previous floor](CYCLE_STRENGTH.md) used six fixed overlap magnitudes.

## General construction with no special symmetry

Take any minimally dependent quartet. Absorb its nonzero dependence coefficients into the columns vᵢ so that Σ vᵢ = 0. Write their Gram matrix H = R + iJ with R real symmetric and J real skew. Consider the static family

    H(t) = R + itJ = ((1+t)H + (1−t) conjugate(H))/2,    0 ≤ t ≤ 1.

Both endpoint matrices in the convex expression are positive semidefinite with the same kernel, the span of the all-ones vector. Thus every H(t) has exactly that kernel and rank three. Its diagonal is fixed. Dividing by the same original coefficients restores all original vector relations in the chosen representatives. No relative weights need to be selected as a physical ensemble. The expression proves existence of Gram matrices of pure rays.

The three pair-plane intersections wᵢⱼ = vᵢ+vⱼ are real linear combinations of the scaled columns. Their lengths and those of all other real linear combinations stay fixed. On the occupied span there is one invertible linear identification T taking all seven vectors to their counterparts. The same T takes their normalized representatives to normalized representatives. Each unit projector changes by P ↦ T P T†. This congruence is invertible on the operator span, preserving every linear dependence in both directions, including coefficients. For R27 this includes [the earlier identity](DEPENDENCY_FEEDBACK.md)

    36(P₀+P₁+P₂+P₃) = 10P₄+3P₅+131P₆.

No new dependence appears even at zero. T need not be a physical channel. The comparison does not implement a transformation or invoke time.

For any two of the seven real-combination representatives, the squared normalized overlap is (r²+t²j²)/(length₁² length₂²) where r+ij was their starting inner product. Consequently every pairwise pure-state trace distance stays fixed or increases as t decreases. For the archive 13 increase strictly and eight stay fixed. None of the seven rays merge.

## What happens to each cycle

J(t) = tJ, so every sign, zero and directed cycle is unchanged for t > 0. In the [cycle decomposition](CLOSED_PHASE.md) every coefficient scales by t in the same choice of representatives. More importantly the intrinsic projector strength for each intersection Lᵢⱼ satisfies

    Bᵢⱼ(t) = |Im tr(Pᵢ Pⱼ Lᵢⱼ)|
            = t |Jᵢⱼ| (dᵢdⱼ − Rᵢⱼ² − t²Jᵢⱼ²)/(dᵢdⱼ ‖wᵢⱼ‖²),

where dᵢ = ‖vᵢ‖². Every active B approaches zero together, strictly monotonically near zero. Monotonicity on the entire interval is not required in general. For the archive, 02 and 13 have strength t(47−t²)/1152 and 03 and 12 have t(1703−9t²)/452736. Both increase strictly with t throughout [0,1]. This recovers the earlier control and explains why its dependencies survive.

## All sign patterns under the exact archived linear dependencies

Keep the archive's real part R in the sum-zero representatives, with eigenvalues 0,6,20,262. The following counts concern dependency preservation with free pair magnitudes. They do not enumerate the earlier fixed-magnitude problem.

| Active edges | Directed simple cycles | Labelled sign patterns |
|---:|---:|---:|
| 0 | 0 | 1 |
| 3 | 1 | 8 |
| 4 | 1 | 6 |
| 5 | 2 | 36 |
| 6 | 3 | 24 |

The verifier examines all 729 ternary assignments. Every active vertex needs both signs by balance. For each surviving assignment, summing the unit flows of all its directed simple cycles gives a real skew matrix Y with precisely the required signs, zero row sums and maximum absolute row sum ≤ 9. Thus R + itY is positive on the sum-zero subspace for 0 < t ≤ 1/2 since 9/2 < 6. Its kernel is unchanged. All 74 nonempty patterns, including 24 with three simultaneous cycles, occur with exactly the original linear relations. All active projector strengths decrease strictly together toward zero on this interval, verified by dᵢdⱼ−Rᵢⱼ²−3Yᵢⱼ²/4 > 0. The empty pattern occurs at zero.

## What distinguishes linear dependence from geometric strength?

In the R27 family with the same normalized vector dependencies in fixed representatives, use the first three v columns as a coefficient basis. The other four columns have fixed real coefficients. Their seven length equations fix the real symmetric part S of the three-by-three Gram matrix: the coefficient outer products span all six real symmetric directions. The imaginary skew part A remains free subject to positivity. The three pair sums w₀₁,w₀₂,w₀₃ have squared lengths 20,6,262 and mutually zero real inner products. After unit normalization their Gram is I+iK for real skew K.

Let δ be the sum of the three squared overlap magnitudes among these unit intersection rays. Then

    det(I+iK) = 1−δ,     0 ≤ δ < 1.

Each independent triple has a fixed real invertible coefficient matrix F in this basis. Its Gram determinant is det(F)²(1−δ). Thus all 29 independent triples share exactly the same determinant ratio to the real realization. The other six triples remain dependent. For the archived family δ(t)=3t²/131. As all phase strengths vanish, the independent triples increase their squared volumes toward the real maximum. Their rank never changes.

**One sufficient extra condition.** Preserving the Gram determinant of any one independent triple at its initial nonreal value fixes δ strictly between zero and one, without specifying all six pair magnitudes. The corresponding K form a compact sphere within the positive definite region. At every point some J edge is nonzero because the original columns span the coefficient space. All nonzero edges have positive B and belong to cycles by balance. Take the largest, over directed simple cycles, of the weakest signed edge strength, replacing negative signed strengths by zero. This is a continuous function on that sphere because there are finitely many candidate cycles. It is positive everywhere, hence bounded away from zero. This is a uniform existence proof, not a physical selection procedure. A particular cycle need not persist. Linear dependence alone does not impose this determinant condition.

## Scope and replay

The t family applies to minimally dependent quartets and their intersection rays. No general claim is made for larger sets with additional complex dependencies, fixed complex Gram matrices, or physically prescribed channels. The strengthened seven-vector condition suffices for the counterexample. The one-triple criterion uses that condition, not merely incidence.

Run python cycle_weakening.py with SymPy and assertions enabled. [Exact verifier](cycle_weakening.py) · [replay](CYCLE_WEAKENING_REPLAY.txt). The script checks the seven-column relations, all triples and pairs, the edge formula, the finite sign enumeration and the common determinant identity. The general Gram and compactness arguments are analytical.
