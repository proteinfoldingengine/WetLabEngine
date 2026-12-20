# Does the strongest shared pair force a common intersection?

F16 · proposed Q01-R27-INTERSECTION-BRANCHES · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Two dependencies can disagree. Among any three sharing the same strongest pair, two must agree.** In the radial R27 family the common pair admits exactly two derived intersection lines. For three hidden directions some pair has normalized absolute overlap at least 3751/9177, uniformly over 0 < t ≤ 1. The agreeing pair and the pair witnessing this quantitative bound need not be identified with one another by the proof.

## Scope and history

Use the [shared-edge model](EDGE_CONCEALMENT.md). Each local dependency is an R27 radial quartet. The same two actual ray projectors form a strongest pair in each quartet. This is stronger than merely having equal local tables. Neither an endpoint order nor a common ambient dimension is specified. The intersection is the line in the shared pair plane also belonging to the plane of the two remaining original rays. A shared pair does not specify the latter plane.

The [earlier exchange witness](EDGE_CONCEALMENT.md) already disproved uniqueness and permitted two orthogonal hidden directions. This note classifies every possible intersection and tests what follows when several dependencies meet. The local radial assumptions matter. General four-ray dependence alone would let the opposite plane meet the shared plane on continuously many lines.

## Two possibilities, with exactly determined separation

Let a,b be unit representatives of the shared pair and choose phases for calculation so ⟨a,b⟩ = d > 0. From the [intersection frame](HIDDEN_IDENTITY.md), each allowed unit intersection representative f obeys

    d² = (4761 + 9t²)/72²,      |⟨a,f⟩|² = |⟨b,f⟩|² = p = (1+t²)/48.

Indeed in the 02 realization the shared intersection is along w₅ and twice the original representatives have w₅-unit components √6(1±it). The 13 case gives the same values. The actual pair determines t² in this family. No separately matched phase strengths are needed.

Set e± = (a ± b)/√(2±2d). Equal endpoint values force the real part of the product of the two coordinates (one conjugated) to vanish. Their common value fixes the squared weight on e+ to B = [1+(2p−1)/d]/2. Consequently, up to phase,

    f± = √B e+ ± i√(1−B) e−,
    |⟨f+,f−⟩|² = (2B−1)² = (23−t²)²/(529+t²).

The deficit from one is t²(47−t²)/(529+t²), strictly positive in the stated range. Both solutions occur. The plane isometry exchanging a and b negates e− and interchanges the solutions. Extend it by any unitary on the orthogonal complement to obtain a second valid placement. This is a construction of two static configurations. Their unordered pair of possibilities is independent of phase conventions and naming the first endpoint.

Thus the only possible squared overlaps of the intersection lines at t=1 are **1 and 242/265**, corresponding to 0° and approximately 17.133888°. This angle concerns f, distinct from the earlier angle between [lower eigenlines L](OVERLAP_GEOMETRY.md). The verifier constructs two three-dimensional quartets with precisely two common original rays and different f lines while checking both full Gram matrices. At t=0 the two f possibilities merge, but the definition of the distinguished e from the nonorthogonal intersection pair degenerates. No hidden-direction claim at that endpoint is made.

## Collective agreement without selecting a pair

For n dependencies sharing these endpoints there are two possible classes. If k use the first line, the number of agreeing pairs is

    k(k−1)/2 + (n−k)(n−k−1)/2 ≥ floor((n−1)²/4).

The minimum occurs at balanced counts. Both classes can be repeated using distinct local placements. Three is the smallest count forcing at least one agreement. No particular two are selected. At the archive every agreeing pair has the earlier sharp 0.10177877 lower bound on hidden-direction overlap. That pairwise argument required t above a threshold.

## A uniform three-direction bound without a positive phase floor

Take one nonzero hidden distinction per dependency, invisible on its seven local rays. Write hᵢ = Aᵢeᵢ/‖Aᵢeᵢ‖ as in [overlap geometry](OVERLAP_GEOMETRY.md). Each eᵢ is local. We compare the absolute inner products of the resulting unit vectors in a joint realization. These need not be trace overlaps of the operators. No preparation, common e, measurement or simultaneous readout is assumed.

Let P project onto the actual shared pair plane, Q = I−P, and λ = 20/(282−6t²) ≤ 5/69. Within P let gᵢ be a unit perpendicular to the local fᵢ. The [edge decomposition](EDGE_CONCEALMENT.md) expresses hᵢ along fᵢ and a unit bᵢ whose squared weights inside and outside P are 1−λ and λ. Therefore

    ‖Qhᵢ‖² = λ/(1−λ) |⟨gᵢ,hᵢ⟩|² ≤ λ.

Write M = max over the three pairs of |⟨hᵢ,hⱼ⟩|. The three projections Phᵢ in a plane are dependent. Choose unit coefficient vector c canceling their sum with coefficients cᵢ. Expanding the norm and using (Σ|cᵢ|)² ≤ 3 gives

    1−2M ≤ ‖Σ cᵢ hᵢ‖² = ‖Σ cᵢ Qhᵢ‖² ≤ Σ ‖Qhᵢ‖².

The plane alone gives M ≥ (1−3λ)/2 ≥ 9/23. The two-line restriction improves this. Relabel for the proof so f₁ and f₂ coincide, hence g₁ and g₂ represent a common line g. The largest eigenvalue of the sum of their two h projectors is 1+|⟨h₁,h₂⟩| by its two-column Gram matrix. Thus

    |⟨g,h₁⟩|² + |⟨g,h₂⟩|² ≤ 1+M,
    1−2M ≤ λ + λ(1+M)/(1−λ),
    M ≥ (1−3λ+λ²)/(2−λ) ≥ 3751/9177 ≈ 0.4087392394.

The expression decreases on the stated λ interval. This is a certified lower bound, with no claim of optimality. It holds even for arbitrarily small positive t in this family. The conditional result removes the earlier positive phase cutoff for the existence of some overlapping pair among three. It requires three dependencies with the same actual strongest pair. Their existence, an individual compulsory assignment and physical consequences remain open.

## Replay

Run python intersection_branches.py with SymPy, assertions enabled and the sibling dependencies of [overlap_geometry.py](overlap_geometry.py). The [verifier](intersection_branches.py) checks the local Gram identities, squared separation, explicit same-span counterexample, binary counts through n=10 and bound algebra. The proof supplies the general dimension and count arguments. [Frozen output](INTERSECTION_BRANCHES_REPLAY.txt).
