# Does a derived relationship inherit the identity of its defining differences?

F16 · proposed Q01-R27-DERIVED-CONSISTENCY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics and author replay. Independent scientific review pending.

**No unconditional identification across realizations follows.** The expression is unique given the actual operators in any one realization. The same linear dependencies among its inputs do not fix the operator product across realizations. A new conditional test shows exactly what preserving the possibility of signed combinations would imply, even without matching the strength or sign of a commutator.

## What the definitions already fix

Use the [seven-vector model](INCOMPATIBILITY_IDENTITY.md) with the same normalized dependencies in fixed representatives. Write Pᵢ = F Xᵢ F†. The seven Xᵢ span the six real symmetric matrices, with one common relation. The invertible frame F has Gram matrix S+iK. S is fixed. The real skew K has upper entries (a,b,c) in order 01,02,12. The archive has K₀ with entries (0,−3,3).

Recompute D = 72² i[P₁−P₀,P₂−P₀] in each realization. The numerical factor only simplifies notation and drops out of the test. In D = F(B+iY)F† the real symmetric B has zero diagonal and upper entries (−a,b,−c). The real skew Y has upper entries (−62,69,59). This follows by directly expanding the two products. The imaginary part in this frame is fixed. The real part varies with K.

Thus K₀ and K₀/2 obey the same defining formula and retain the original normalized vector and projector relations. Even all subset ranks of the 28 projectors and first brackets agree by the [earlier rank certificate](INCOMPATIBILITY_IDENTITY.md). The two coefficient matrices of D are not proportional because Y is nonzero and unchanged while B halves. The common-state determinants are 5/3888 and 2605/1990656. The comparison uses no physical operation.

## A test with the sign and size free

For every signed real coefficient list x on the seven projectors ask whether some real number u makes

    Σ xᵢ Pᵢ + u D ≥ 0.

Equivalently, for X = Σ xᵢ Xᵢ define

    C(K) = { real symmetric X : X + u(B+iY) is positive semidefinite for some real u }.

The same coefficients define X everywhere. No u is matched across realizations, and either sign is allowed. Because D is traceless, the trace is Σ xᵢ, independent of u and K. Every nonzero positive result with positive trace can be normalized. With trace one each signed list is a common state plus a linear combination of the existing differences. This test allows signed combinations that need not themselves be physical states before the bracket term is included. It is a mathematical possibility test. Neither preparation nor access to these combinations follows from the model. Nonnegative mixture weights alone give a trivial yes by taking u=0.

## Exact inclusion theorem

For any admissible nonzero K and any admissible K′,

    C(K) ⊆ C(K′)   if and only if   K′ = mK for a real m with |m| ≥ 1.

At K=0 the cone is just the real positive semidefinite cone, included in every other one. Inclusion compares descriptions, without a time direction.

**Step 1.** Inclusion forces the zero set of zᵀB′z to be contained in that of zᵀBz for real z. For a unit z with zᵀBz nonzero take X = I−zzᵀ−εzzᵀ. For sufficiently small ε>0 choose u=2ε/(zᵀBz). The z diagonal becomes ε, the block on the perpendicular plane remains positive definite near I and the cross block is O(ε). Its Schur correction is O(ε²), so the result is positive definite. If zᵀB′z vanished, no real multiple of B′+iY could correct the negative z diagonal. In particular B′ cannot be zero.

**Step 2.** For these zero-diagonal three-by-three forms, zero-set containment forces B′ = mB. Relabel coordinates so B′₀₁ is nonzero. Near e₀ the surface zᵀB′z=0 is smooth with normal B′e₀. Since zᵀBz vanishes on that surface its gradient there is parallel to the normal, allowing zero. Thus column 0 of B is a multiple of column 0 of B′. The same holds at e₁ and the two multipliers agree by the shared 01 entry. Symmetry and zero diagonals determine the remaining entries. Neither matrix is zero. B depends invertibly on K.

**Step 3.** Let w=Bᵢⱼ be nonzero and y=Yᵢⱼ. On this pair take X with equal diagonal r>0 and off-diagonal 1. The two-by-two block can be positive only if

    r² ≥ y²/(w²+y²),

since (1+uw)²+u²y² = (w²+y²)(u+w/(w²+y²))²+y²/(w²+y²). For strict inequality use the indicated square's zero and make the remaining diagonal large enough to complete a positive definite matrix. If |m|<1, the threshold for mw is strictly higher since y is nonzero. A choice between the thresholds contradicts inclusion.

**Converse.** If Z = X+u(B+iY) is positive, then X+(u/m)(mB+iY) is the convex combination of Z and its complex conjugate with coefficients (1+1/m)/2 and (1−1/m)/2. These are nonnegative for |m|≥1. This proves the theorem.

## A finite counterexample inside the archive family

Take the signed expression

    6P₅ + 7200P₁ − (72/2000)(P₀+P₂).

Its coefficient matrix has diagonal (1999/2000,100,1999/2000), only off-diagonal 02 equal to 1 and its transpose, and negative determinant. Its physical trace is 900741/125. For K₀ adding (3/4770)D gives strictly positive leading minors. At K₀/2 the 02 principal determinant cannot exceed −4465883/8468000000 for any real u. The same signed combination thus admits a density matrix completion in one realization and none in the other. The coefficients are witnesses to a failure of implication, not initial data for the theorem.

## What follows if feasibility is retained?

* One-way inclusion from the archive requires 1 ≤ |m| < √(131/3) by positivity. The [29 squared-volume ratios](COLLECTIVE_IDENTITY.md) all equal (131−3m²)/128 ≤ 1. Equality of the two cones requires m=±1, leaving a simultaneous complex conjugation ambiguity. The common state is then fixed up to unitary identification. Signed orientation is not recovered.
* For this inclusion the four active archive-cycle edge strengths remain above 5/1728. Indeed the [two absolute edge formulas](CYCLE_WEAKENING.md) are |m|(47−m²)/1152 and |m|(1703−9m²)/452736 on this open upper range. Each is strictly above the bound by |m|≥1 and m²<131/3. No universal bound follows from the definitions alone.
* The hypothesis compares an entire set of yes-or-no answers. It is substantial. The explicit counterexample shows that the original dependencies do not entail it. This result does not prescribe a channel, an operational test, or a correspondence between commutator operators. It does compare the same labelled signed expressions and the same defining formula.

## Replay

Run python derived_consistency.py with SymPy and assertions enabled beside incompatibility_identity.py, collective_identity.py and cycle_weakening.py. [Verifier](derived_consistency.py) · [exact output](DERIVED_CONSISTENCY_REPLAY.txt). The script checks the coefficient identities, thresholds, convex identity, counterexample, volume ratio and edge bounds. The cone argument is analytical.
