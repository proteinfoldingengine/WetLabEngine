# Does the common line exchange distinguishability?

F16 · proposed Q01-R27-SHARED-DIRECTION · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**No exchange is forced. In the archived 14-loss case the shared line is perfectly distinguished from its perpendicular space by the retained description.** The complementary description is insensitive to every relative phase between that line and its perpendicular space. For sensitivity to appear in a compatible extension, at least three of the seven surviving distances must shrink. This minimum is attainable for every eligible pattern, even keeping the old pair equalities.

## No compulsory physical exchange

A shared line and two planes are simultaneous geometric data. Their differing distance constraints coexist in the original joint encoding. Leaving it fixed preserves every one of them. Even the two orthogonal plane projectors act as identity on the intersection, so their commutator kills that line. This does not require applying either projector. No physical transfer rate, coupling or time direction is defined by these data.

To test a narrower static question, retain the [seven-ray family](OVERLAP_COST.md), with complementary descriptions N,E of one isometric encoding. Exactly 14 distances shrink in N and E distinguishes some original alternatives. Let A and B be the planes of the two E-identical pairs and m a unit vector on their intersection. In A, N preserves all distinguishability. On B, N strictly reduces the original pair distance. The [previous calculation](HIDDEN_PAIRS.md) gives

    E(X) = tr(X) σ + tr(HX)(τ−σ),      Hm = 0.

Here H is a matrix representing the dependence of E on its input. No physical generator is supplied. The 14-loss boundary is a condition of the result, not an assumed optimization principle.

## Perfect separation and phase insensitivity are equivalent

For every x perpendicular to m, E(|m⟩⟨x|) = 0. Consequently E cannot distinguish relative phases in αm + exp(iθ)βx at fixed amplitudes. This does not make E insensitive to populations. For example it distinguishes m from the perpendicular direction in B.

For any isometry, the entries of E(|m⟩⟨x|) are cross inner products of the N vectors obtained by slicing the two joint vectors in an E basis. Vanishing is equivalent to orthogonal supports in N. Therefore, writing P = |m⟩⟨m| and R for the support projector of N(P),

    D(N(P),N(ρ)) = 1 for every state ρ supported on m⊥,
    tr[R N(ρ)] = tr[P ρ] for every input state ρ.

The second identity holds since the joint image of m lies wholly in R on the N side, while every perpendicular input lies wholly outside R. Thus even coherent inputs preserve this population exactly. No measurement of R is required. This conclusion concerns the shared line and its orthogonal complement, not the two nonorthogonal planes as wholes.

## A conditional threshold for losing this separation

Fix any of the [16 possible sets S](COMPATIBILITY.md) of seven retained edges. In another common description N′ and its complement C, test whether C(|m⟩⟨x|) can be nonzero for any x perpendicular to the **original** line. Equivalently N′ ceases to separate m perfectly from some perpendicular input. In a joint extension C may contain E together with an additional factor. No specific new receiver is selected for the lower bound.

| Edges of the original S that shrink | Can C respond to a relative phase involving m? |
|---|---|
| 0, 1 or 2 | No, in all 16 cases |
| 3 | Yes, in every pattern for some compatible realization |

This does not require that three losses suffice in every arrangement, or that any loss occurs. The count concerns the original surviving edges, not a universal threshold of 17 total losses.

## Exact finite proof

Use the [contrast test](DIRECTION_RECOVERY.md) and the [real row representation](DEPENDENCY_FEEDBACK.md). The seven unnormalized columns are D Vᵢ with D = diag(8,√3,√5). Put W = D². For each subset T of S, the nullspace of its edge rows contains the coordinates of every Y = D C*(B) D for Hermitian B. The shared line has column D Vⱼ with j = 4,5,6 determined by the pairing. All such pullbacks preserve the line exactly when

    Y Vⱼ is proportional to W Vⱼ.

This is tested on a rational nullspace basis. For every one of the 16 sets S, all seven subsets of size six and all 21 subsets of size five pass. The full set passes as well. Thus no sensitivity is possible with fewer than three losses. At size four there is always a failing matrix. This remains true after imposing both within-pair equalities on the new signal by two linear equations. The [verifier](shared_direction.py) reports a witness subset for each pattern in both tests.

For attainability let A₀ be a small Hermitian contrast defining the old seven-edge pattern and B₀ a small failing contrast on the selected subset, now in physical coordinates. Use the [joint refinement construction](COMPATIBILITY.md) with effects (I+sA₀+tB₀)/4 for signs s,t. Exact positivity and the surviving edge intersection are checked. Summing over t preserves the entire old E channel. The t probabilities distinguish some relative phases because B₀ has a nonzero cross term. With the two equality constraints imposed, neither original equal pair splits even in the combined label description. Thus sensitivity to a coherent combination and resolution of the original alternatives are distinct requirements. The construction is an existence proof. It assumes no physically available coherent preparation.

## Why counting total reductions alone would mislead

A separate isometry has 15 reduced distances and retains edges 02,05,06,25,26,56. It has equal pairs 02 and 13 in its complement yet is sensitive to phase across their shared line 5. Its six retained edges are not contained in any eligible original seven. The verifier supplies the exact matrix T in scaled coordinates, rescales it for positive binary effects and checks every edge. This example falls outside the fixed-survivor comparison.

Run shared_direction.py alongside overlap_cost.py with Python and SymPy and assertions enabled. See [exact output](SHARED_DIRECTION_REPLAY.txt). No physical exchange, compulsory activation or experimental observation has been established.
