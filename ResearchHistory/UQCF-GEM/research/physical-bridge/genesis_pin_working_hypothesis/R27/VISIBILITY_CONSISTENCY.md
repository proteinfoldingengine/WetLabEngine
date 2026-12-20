# Does compulsory visibility force a change?

F16 · proposed Q01-R27-VISIBILITY-CONSISTENCY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**No. Visibility can exclude a joint identification while leaving every defining equation unchanged.** Two distinct questions are whether a single difference can be hidden in both descriptions and whether the existence of a visible difference makes a fixed configuration impossible.

## Inputs

Use the [disagreeing intersections](THIRD_DEPENDENCY.md) of two R27 quartets sharing their strongest pair in the radial family 0 < t ≤ 1. Let Sᵢ be their local three-dimensional spans, E the common pair plane, Pᵢ the projectors onto Sᵢ and Fᵢ the distinct intersection projectors within E. Work on S₁+S₂. Its dimension is three or four by the dimension formula. No environment or dimension cap is supplied.

A local hidden difference has zero trace and zero scores tr(ΔR) on its own seven ray projectors R. The trace condition is automatic for a difference of normalized local states. For a **joint** Hermitian difference X we explicitly test both compressions PᵢXPᵢ against those local requirements. This includes fixed local totals tr(PᵢX)=0. In dimension four these are additional constraints beyond global trace alone. No physical restriction, state selection or update rule is inferred from a compression.

## The common plane is completely determined

In the [endpoint bisector basis](INTERSECTION_BRANCHES.md), the endpoint projector difference supplies the real off-diagonal direction and F₁−F₂ supplies the imaginary off-diagonal direction. Both are nonzero. The endpoint sum and F₁+F₂ supply independent diagonal directions by the [plane identity](THIRD_DEPENDENCY.md) and the two distinct endpoint-sum eigenvalues. Hence these four projectors span all Hermitian operators on E. For a joint difference hidden in both descriptions, its compression to E vanishes.

In one local span the [hidden form](HIDDEN_IDENTITY.md) has real coordinates x,y. Compression to E vanishes exactly when y=0, since the shared strongest pair can be written as 02 and its off-diagonal entry is iy. Equivalently the other intersection score vanishes by the [cross-score formula](THIRD_DEPENDENCY.md) with nonzero coefficient. This leaves one local real direction. Its operator annihilates the local intersection line fᵢ since w₅ is the zero row and column in the intersection frame at y=0.

## Exact dimension of simultaneous concealment

| Joint span | Independent constraints | Real dimension of joint hidden differences |
|---|---:|---:|
| 3 | 9 | 0 |
| 4 | 12 | 4 |

In dimension three the same X must annihilate both f₁ and f₂. They span E. The remaining Hermitian block has dimension one and trace zero, so X=0. The two lists of scores together determine a normalized state uniquely when consistent. This is uniqueness among candidates, with no physical selection inferred.

In dimension four take a basis of E and one independent residual vector per local span, each perpendicular to E. The two residual vectors need not be mutually orthogonal. In this basis a Hermitian form is determined by its two local restrictions agreeing on E and one complex entry between the residuals. The local restrictions each have one free real coordinate after the common block vanishes. Together with the complex entry this gives four real dimensions. Each local residual diagonal vanishes by the local trace condition. The global trace functional on this kernel is zero for orthogonal residuals. For nonorthogonal residuals the inverse residual Gram matrix has a nonzero off-diagonal entry, so global trace zero removes one real degree of freedom, leaving three. Thus the four-dimensional count is for the stated local tests. For actual normalized global alternatives the count is four or three respectively. Small traceless perturbations of I/4 realize all those directions.

## A fixed geometry with visibility in both directions

Use the [exact orthogonal witness](third_dependency.py) with orthogonal residuals. Extend its two local differences by zero and normalize to trace distance one, calling them D₁,D₂. Each is Hermitian with eigenvalues 1,−1,0,0. Keep all projectors fixed. In this geometry

    tr(Fᵢ Dᵢ) = 0,     tr(F₁ D₂) = tr(F₂ D₁) = −γ,
    γ = 0.10741830165… .

For arbitrary real u,v in [−1,1] consider the static family

    ρ(u,v) = I/4 + (u D₁ + v D₂)/16.

Its trace is one and its least eigenvalue is at least 1/8 by the operator norm bound. The two existing intersection scores are

    tr(F₁ρ) = 1/4 − γv/16,       tr(F₂ρ) = 1/4 − γu/16.

Every point of the square is permissible. Each coordinate is invisible on its own seven rays and appears on the other intersection. Both scores together identify the point within this family. No assignment has to give way to another. The factor 1/16 is a convenient positivity certificate for the example. The parameters label alternatives and have no temporal meaning.

Even if one demands a common state hidden under both descriptions, equality of the two candidates always meets the zero-difference equations. Excluding a nonzero **jointly hidden** difference therefore cannot force an occurrence. If nonzero contrast and simultaneous invisibility are imposed in the three-dimensional case, the added requirements are inconsistent. Inconsistency supplies no choice of which requirement should change.

## Scope and replay

The former visibility theorem compared two distinct local differences. Combining the score lists to identify a single state asks a stronger compatibility question. The static witness uses both differences in a single family without requiring their independent physical preparation. Nothing here derives a measurement, accessibility, feedback, interaction or a law of change.

Run python visibility_consistency.py with SymPy, assertions enabled and the dependencies of third_dependency.py alongside it. [Verifier](visibility_consistency.py) · [Frozen output](VISIBILITY_CONSISTENCY_REPLAY.txt). The exact archive checks include both ranks, four independent kernel elements for orthogonal residuals, the cross coefficients and positive principal minors at all four corners. The general arguments above cover the continuous family.
