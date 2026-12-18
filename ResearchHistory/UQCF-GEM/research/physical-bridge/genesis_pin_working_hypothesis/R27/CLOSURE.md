# Return to the original phase and the local population

Revision 27 · 17 December 2026 · Conditional calculation pending independent review

**There is an exact restoring contribution under the fixed balanced generator. The new local distinction is not indispensable to that return.** This is a reversible dynamical loop in a specified model. There is no gain mechanism or independent initiation law here.

## Definitions fixed by the earlier tests

Use [local access](LOCAL.md) and the [local and correlation split](FEEDBACK.md). Keep the same α = 0 and β = ±π/2 inputs, with the spectator traced out. H = P − A is fixed. Write F(Z) = −i[P,Z], G(Z) = i[A,Z], L = F + G. The joint density difference Δ obeys Δ′ = LΔ. No intermediate operation is executed. Products of maps below are terms in derivatives of the same evolution.

Take the original informational relationship to be the **signed phase contrast** R = Δ(0), before local sensitivity appears. It contains only the off-diagonal phase blocks between B and S+A. Use Φ(Z) = Tr(RZ), an unnormalized projection onto that initial direction, and A₀(Z) = Tr(AZ), the existing token population contrast. These are diagnostics computed from the states. Neither is a new physical receiver. The projection measures alignment, not the conserved global distance.

## Exact return

Let r = √(23/24), θ = rs and z = A₀(Δ) = 5 sin(θ) cos(θ)/(432r). Then

    Φ(GΔ) = −(5/54) z
    Φ(GLΔ) = −(25/23328) cos(2θ)
    A₀(FGΔ) = −(23/12) z
    z″ = A₀(L²Δ) = −(23/6) z.

The first two expressions are the second component's contribution to the original phase projection's rate and the derivative of that contribution. They never vanish simultaneously. The second term cannot directly change the A population, since A₀G = 0. It affects the population through F. The mixed term FG accounts for half the restoring curvature; FF accounts for the other half. This is a statement about the derivative expansion at the same state. Removing G from the entire history would change the state itself. The oscillation returns, with no amplification. These coefficients are for the balanced generator and specified alternatives.

## Does the changing effect itself return?

The previous study examined GLΔ, the changing action of the second term. Propagate its contribution algebraically in the derivative expansion. For J(Z) = LGLZ,

    Φ(J(Δ)) = (115/324) z
    A₀(LJ(Δ)) = (529/72) z.

Thus a term in the third derivative reaches the original phase direction and a term in the fourth returns to the local population. These are individual contributions, not separate ordered events. On this trajectory the fourth derivative of z is (529/36)z, so this return term accounts for half.

## Is the local signal necessary?

Write X = Tr_pointer(Δ) ⊗ I/3 and C = Δ − X. Since GX = 0, both Φ(GΔ) and A₀(FGΔ) are unchanged when replacing Δ with C at the same point. Correlations alone carry those instantaneous contributions. Yet X makes a strictly nonzero higher derivative contribution whenever the token differs. With t = tan(θ/2) and h = √138 t/(1+t²)²,

    Φ(J(X)) = −25h(1423t²+1265)/111064608
    A₀(LJ(X)) = (207/10) Φ(J(X)).

At θ = π/2 the token still differs (the S and B probabilities differ across signs), while z = 0. The X and C contributions to both displayed return projections cancel exactly. This is a counterexample to a guaranteed nonzero net return through these terms at every local distinction. It does not erase every component of the joint evolution. Even aggregating all third-order contributions containing G gives a separate cancellation:

    Φ((L³−F³)Δ) = −5h(49t²−1)/100602.

At t = 1/7 this vanishes while its X part is nonzero. Neither comparison is an instruction to switch the generator.

As in the preceding study, physical controls use σ± = (7/8)I/27 + ρ±/8 and τ± = σ± ∓ X/16. Both pairs are valid and share the scaled correlation contrast. Only the latter has zero token contrast. These are separate test preparations, not interventions on the original trajectory. Their existence supports component attribution, not a claim of autonomous causal mediation.

## Derivation and verification

The [exact script](closure.py) imports the symbolic trajectory and earlier checks. In the three-sector basis the state difference acts on three equivalent copies as D/3, with D = ZW and W the diagonal sector metric. A population trace therefore uses tr(a₀D), while a product of two density differences uses tr(D₀D)/3. Substituting the exact rational half-angle propagator in the commutators proves the identities. The missing half-angle point follows by continuity. Development checks caught a trace normalization and coefficient error before publication.

The [direct replay](closure_numeric.py) separately exponentiates the 27-dimensional Hamiltonian, uses the full density matrices and compares 128 evenly spaced phases and the additional cancellation point. All passed, with maximum absolute residual below 1.5 × 10⁻¹⁶ in the author run. From the hypothesis directory run with SymPy, NumPy and SciPy

    python -B R27/closure.py
    OPENBLAS_NUM_THREADS=1 python -B R27/closure_numeric.py

The supplied Hamiltonian and preparation remain essential. This result does not derive the occurrence of an interaction, establish a new physical law or identify an arrow of time.
