# Does disagreement generate a third dependency on the same strongest pair?

F16 · proposed Q01-R27-THIRD-DEPENDENCY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**No third radial quartet can be assembled from the existing original rays. Disagreement instead makes simultaneous concealment under two different tests impossible.** Orthogonal hidden directions require a nonzero contrast on at least one of the other quartet’s intersection lines.

## Scope

Use [the two intersection choices](INTERSECTION_BRANCHES.md) of radial R27 quartets sharing the same strongest original pair a,b, with 0 < t ≤ 1. Here strongest means largest absolute inner product. Write E for their plane, P for its orthogonal projector, and F₁,F₂ for the distinct unit projectors onto the two derived intersections. Each difference Δᵢ is supported on its own occupied span, traceless, nonzero and invisible to its own seven projectors. Operators are extended by zero to the joint span for comparisons. No common intersection or choice of privileged quartet is supplied. A third dependency for the previous three-direction theorem must be a distinct radial quartet on a,b.

## What the existing rays can supply

Any third quartet on a,b reusing even one of the four remaining originals would share three originals with a parent. [Triple uniqueness](OVERLAP_GEOMETRY.md) forces the fourth original of that parent. The strongest pair determines t², so the same radial parameter applies. Consequently a distinct third quartet needs **two new original rays**. This conclusion is internal to the radial family.

Even promoting the six already derived intersection lines to candidate originals cannot provide either missing partner. Each partner must have unequal squared overlaps with a,b, namely 3844/5184 and (3481+9t²)/5184 in some order. Each of the three intersection lines in either quartet has equal squared overlaps with the endpoints, as seen by taking inner products of w₄,w₅,w₆ with (w₄+w₅+w₆)/2 and (−w₄+w₅−w₆)/2. No general closure under further constructed rays is assumed.

There are additional ordinary linear dependencies. The four nonshared originals span both intersection lines and therefore all of E. They span the entire joint occupied space. In dimension four those four rays are independent. Each endpoint then needs all four in its unique expansion because neither intersection equals that endpoint, and both terms of each opposite pair are needed to form its intersection. This yields two minimal five-ray dependencies, each missing one endpoint. In dimension three mixed pairs can give dependent quartets, but the uniqueness argument still excludes a third radial quartet. These two dimensions exhaust joint possibilities by the shared plane. The verifier constructs the rank-four case explicitly.

## A compulsory projector identity

Let Pₐ,Pᵦ denote the endpoint projectors, d = |⟨a,b⟩| for unit representatives, and p = (1+t²)/48 their common score on either F. Summing the two alternatives in the [bisector basis](INTERSECTION_BRANCHES.md) cancels the off-diagonal entries. The endpoint sum has eigenvalues 1±d there. Thus

    F₁+F₂ = (1−β)P + β(Pₐ+Pᵦ),    β = (2p−1)/d² = 24(t²−23)/(t²+529).

At the archive this reads 265(F₁+F₂) = 529P − 264(Pₐ+Pᵦ). Applying Δᵢ gives, for j different from i,

    tr(Δᵢ Fⱼ) = (1−β) tr(Δᵢ P).

The other intersection carries precisely the plane contrast up to a known factor. No joint measurement or propagation rule occurs in this identity.

## Two tests cannot both give zero

Use [the hidden form](HIDDEN_IDENTITY.md) and let Dᵢ = ‖Δᵢ‖₁/2. For each quartet let eᵢ be its orthogonal intersection unit representative and hᵢ = Δᵢeᵢ/Dᵢ. Let fᵢ span Fᵢ and gᵢ be perpendicular to it in E. Set qᵢ=|⟨fᵢ,hᵢ⟩|. In the 02 coordinates qᵢ = |yᵢ|/(√30 Dᵢ) by the w₄,w₅ entry of the hidden form. [Plane visibility](PLANE_VISIBILITY.md) therefore gives

    |tr(Δᵢ Fⱼ)| / Dᵢ = K qᵢ,    K = (1−β) 2t√30 / [3(47−t²)].

The opposite strongest pair gives the same modulus. From the [shared-edge decomposition](EDGE_CONCEALMENT.md), λ=20/(282−6t²) and |⟨gᵢ,hᵢ⟩|²=(1−λ)(1−qᵢ²). Put c=|⟨g₁,g₂⟩|=|⟨f₁,f₂⟩|=(23−t²)/√(529+t²), and θ=arccos c.

* If both cross scores vanish, q₁=q₂=0. The in-plane components have overlap magnitude (1−λ)c and the remaining contribution has magnitude at most λ. Thus |⟨h₁,h₂⟩| ≥ (1−λ)c−λ ≥ 0.8139074 throughout this interval. The last expression is minimized at t=1 since λ increases and c decreases.
* If the h directions are orthogonal, the triangle inequality for ray angles gives π/2 ≤ angle(h₁,g₁)+θ+angle(g₂,h₂). At least one outside angle is at least (π/2−θ)/2. Hence

    maxᵢ |tr(Δᵢ Fⱼ)|/Dᵢ ≥ K √[1−(1+sin θ)/(2(1−λ))],    j ≠ i.

The radicand stays positive because λ and sin θ increase up to their archive values 5/69 and √(23/265). At t=1 this gives a lower bound of 0.08709954. Optimality is open. The coefficient K tends to zero with t. There is no claimed uniform positive cross-score floor as t approaches zero.

The [exact reversed-pair example](EDGE_CONCEALMENT.md) has orthogonal h directions. Direct evaluation here gives 0.10741830 for each normalized cross score. Direction orthogonality alone was too narrow a definition of complete concealment. The two tests are distinct and neither supplies physical access. A nonzero static score relative to an existing projector does not demonstrate preparation, readout, interaction or initiation.

## Replay

Run python third_dependency.py with SymPy and assertions enabled beside [intersection_branches.py](intersection_branches.py) and its dependencies. The [verifier](third_dependency.py) checks the projector identity at archive strength, partner eligibility and minimal dependencies in an explicit rank-four realization, threshold algebra and the orthogonal example. [Frozen output](THIRD_DEPENDENCY_REPLAY.txt).
