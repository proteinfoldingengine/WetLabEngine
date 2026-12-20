# Does an outside possibility have to be an existing identity?

F16 / Q02–Q03 · 19 December 2026 Phoenix · Proof and exact controls · Independent review pending

## Distinction

Continue [PR 413](https://github.com/proteinfoldingengine/WetLabEngine/pull/413) at 30213ec3312a12e77c4da0c18d2b91dd410c395d. Work in the joint occupied span of finitely many distinct densities ρᵢ. For a state X its profile F(X) lists Tr(X(ρᵢ−ρⱼ)) over all pairs. The listed hull L is the convex hull of F(ρᵢ). The possible set K contains F(X) for all densities on this span. This is a convex support construction in the sense of [Weis](https://doi.org/10.1016/j.laa.2011.06.004).

An outside profile cannot equal a listed profile or any mixture of them. Separation from a compact convex set gives a real linear combination D of existing differences with Tr(XD) strictly larger than every Tr(ρᵢD). A top eigenvector of D gives a pure outside witness. The separating direction is generally nonunique. No physical realization follows. The original outside profile can itself be a mixture of other possible profiles. If an identity means an equivalence class of possible profiles it qualifies by definition. If it means an independently present alternative, adding it is an extra assumption.

The joint scope matters. A strictly positive mixture of all labels has full rank in the occupied span. Every density there can occur with sufficiently small weight as a component of that mixture, by positivity. This does not make it a component of any one original state or a member of any prescribed ensemble.

## Finite completion theorem

Call a family complete for these profiles when K = L. Assume at least two distinct labels. Then it is complete exactly when the vertices of the original state hull are normalized projectors onto mutually orthogonal subspaces. Other labels may be mixtures of these vertices.

Proof. F is injective on the affine span of the states because their difference space V is orthogonal to no nonzero element of itself. Thus profile and state vertices correspond. For each vertex ρ, an open set in V exposes it strictly among the distinct listed states. This follows by strict separation from the convex hull of the remaining states and continuity. If K = L then for every D in this open set ρ attains the maximum over all densities. Its support must lie in the highest eigenspace of D. The open set spans V, so every element of V acts as a scalar on that support, including without leakage outside it.

Two distinct vertices have orthogonal supports. Indeed their difference acts by distinct scalars there since their expectations differ by the strictly positive squared Hilbert–Schmidt norm of that difference. Restricting this difference to either support shows that vertex itself is scalar there. Normalization proves the claim. Conversely for normalized orthogonal projectors every D in V is scalar on each block. The block probabilities of any X then express its profile as a mixture of the vertices. For one label the difference space is zero and completeness is automatic.

**Corollary.** A finite enlarged list retaining the original matrices can be complete, with the profiles recomputed for the enlarged list, if and only if all original states commute. Necessity follows from the vertex theorem. For sufficiency add the normalized projectors onto the joint eigenvalue blocks. Every old state is a mixture of those block states. Any completing vertex block must be contained within one joint eigenspace since all the originals act as scalars on it. Hence every joint block needs at least one such vertex. For an original family without any normalized joint block among its labels, one added vertex per block is minimal.

This concerns a finite enlarged list and exact mixture coverage. It does not preclude infinite sets of identities. It also does not say every fixed profile projection of noncommuting states has infinitely many extreme points. Recomputing the differences matters in the corollary. A finite completion implies commuting differences and piecewise linear mixture trace distances by PR 410. Thus imposing this completion principle would exclude the curved examples.

## Six-state replay

For the PR 411 pure representatives proportional to (1,a,±i), a in {1,i,(3+4i)/5}, the averages over both signs at fixed a are (I + Re(a)X + Im(a)Y)/3 with X,Y the Pauli matrices on the first two coordinates extended by zero. Their differences span X,Y. These averages are an algebraic means to exhibit two existing directions, not a physical preparation.

The six labels project in these two coordinates to just three points (2/3,0), (0,2/3) and (2/5,8/15). Their mixtures fill a triangle. Every direction cos(θ)X+sin(θ)Y has maximum eigenvalue 1 attained on (1,exp(iθ),0)/√2, whose profile projects to (cos θ,sin θ). The whole projected possible set is the unit disk. Thus even with the original differences held fixed a finite list cannot exhaust these profiles. Exact coverage requires a distinct profile for every point on the circle, hence uncountably many. This is a property of possible states, without a postulate that they are all independently present.

The mixed copies of PR 412 also project to that disk using X and Y tensored with identity. Every component of an individual label has the same profile as its parent. This demonstrates a strict gap between individual and joint completeness.

The diagonal six-label control has 28 coordinates and 23 distinct old difference profiles. There are 25 distinct joint eigenvalue blocks, 24 singletons and one of size four. None of their normalized projectors is among the six states. Adding precisely 25 labels suffices and is minimal when the differences are recomputed. This is an existence construction. It does not require every proposed addition to be outside the hull at the stage it is introduced.

## Replay

Run python finite_completion.py with Python 3 and SymPy, assertions enabled. The accompanying text records exact checks. Run python profile_plot.py with Matplotlib and NumPy for the two-coordinate illustration. The proof is analytical and no priority claim is made.
