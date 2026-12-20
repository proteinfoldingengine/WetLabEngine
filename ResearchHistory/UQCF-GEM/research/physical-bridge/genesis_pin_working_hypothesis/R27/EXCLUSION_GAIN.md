# Does exclusion force another permissible relationship?

F16 · proposed Q01-R27-EXCLUSION-GAIN · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay, independent scientific review pending.

**In R27 a loss can force a new sign relationship even while the original set of permissible combinations strictly shrinks.** In the archived example, two full-rank states can agree on all seven original projector values, give the same negative signed contrast, and give opposite signs of the derived difference bracket. This joint pattern was impossible in the reference geometry. It requires no extra Hilbert dimension. No particular state is forced to occur.

## Exact scope

Use the [signed completion problem](DERIVED_CONSISTENCY.md). Write X = Σ xᵢPᵢ with the same real coefficients on seven unit projectors in each realization. D = 72² i[P₁−P₀,P₂−P₀] is recomputed in each realization. The factor only follows the prior calculation. Feasibility means X+uD is positive semidefinite for some real u. This is a signed expression. An ordinary nonnegative mixture cannot disappear under this test because u=0 works.

Write A(σ)=tr(σA) for the value of an operator on a mathematical density matrix. In particular X(σ) is a signed sum and a negative value is not a negative probability. Words such as loss and gain refer to two static admissible descriptions. No operation connecting them is assumed.

## 1. A strict new sign is compulsory

For any finite-dimensional Hermitian X and nonzero traceless Hermitian D, the following are equivalent.

* No real u makes X+uD positive semidefinite.
* There are full-rank density matrices with X negative and D strictly positive, and others with X negative and D strictly negative.

Proof. By the [one-direction certificate](EXCLUSION_WITNESS.md), exclusion gives a unit ray v with zero D value and strictly negative X value. Mix its projector with an arbitrarily small positive fraction of the normalized identity. This establishes existence of a positive definite σ₀ with those same strict and zero conditions. For sufficiently small ε>0 the two matrices σ₀ ± εD have trace one, remain positive definite and have negative X value. Their D values are ±ε tr(D²). Conversely, if one u worked, negative X would force uD(σ) > 0 for every such state. Opposite signs are then impossible. The small perturbations prove existence, without a physical mixing premise.

Consequently, whenever a feasible list becomes infeasible, at least one strict sign combination becomes newly permissible. This conclusion avoids exact cancellation as an observational requirement.

## 2. When all seven original values can agree exactly

Let L be the real span of the identity and all Pᵢ. The following equivalence strengthens the result.

    Exclusion AND D outside L
        ⇔
    two full-rank density matrices with identical Pᵢ values for every i,
    common negative X value and equal, nonzero, opposite D values.

For sufficiency, subtract the Hilbert–Schmidt projection of D onto L from D, obtaining a nonzero Hermitian E. Then tr E = 0, tr(EPᵢ) = 0 and tr(ED) = tr(E²) > 0. Use σ₀ ± εE in the preceding proof. Conversely the two signs imply exclusion, and if D were in L, all its values would agree on the pair. The identity must be included because states have unit trace.

This is an existence theorem for a relationship between possible states. It neither selects a unique pair nor makes those states physically available. The trace pairing is a geometric diagnostic. No measurement is implemented.

## 3. R27 supplies the extra independence

Use the earlier coefficient frame with Gₜ = Fₜ†Fₜ = S+itK₀, projectors Pᵢ=Fₜ Xᵢ Fₜ† and D=Fₜ Dₜ Fₜ†. Xᵢ are real symmetric. Dₜ has zero diagonal and upper entries (−62i, −3t+69i, −3t+59i). For the whole archived radial family let

    T = i [[0,1,−1],[−1,0,0],[1,0,0]].

Exact multiplication gives tr(TGₜ⁻¹)=0, tr(TXᵢ)=0 for all i, and tr(TDₜ)=−262. Thus Fₜ⁻† T Fₜ⁻¹ is traceless, invisible in all seven values and nonorthogonal to D. In particular D lies outside L everywhere in this family. This verifies the extra condition from the existing geometry.

## 4. Exact comparison

Take the prior list X = 6P₅ + 7200P₁ − (72/2000)(P₀+P₂). At t=1, X+(3/4770)D is positive definite. Therefore X(σ)<0 forces D(σ)>0. At t=1/2 no coefficient works.

At the latter point put H=G₁/₂, F=F₁/₂, z=(1,0,(−46+i)/√2117)ᵀ and

    W± = zz† + 10⁻⁸(H ± T),
    σ± = F⁻† W± F⁻¹ / tr(H⁻¹ W±).

The two H ± T matrices both have positive leading minors 72, 1339, 7553. The two normalization factors agree. Their seven values agree exactly, numerically

    (0.2579922422, 0.0000001857543, 0.2579922422, 0.00012206697,
     0.9287715888, 0.0014627603, 0.0708987661).

The common X value is approximately −0.00846145. The D values are ∓0.0000486676. These magnitudes are examples, not lower bounds. The small coefficient is only a witness choice. The verifier separately checks two pure rays that have proportional original profiles, a weaker comparison than exact equality.

## 5. No replacement in the original family is required

For 0<α<1 let Z=X₀+uDα in coefficient coordinates with real X₀. Then

    (1+α)Z/2 + (1−α) conjugate(Z)/2 = X₀ + αuD₁.

If the left-hand input Z is positive, the right-hand expression is positive. Every list feasible at α was already feasible at 1. The exhibited loss at 1/2 makes inclusion strict. Thus no previously excluded list becomes feasible in that same family. The gain is the newly possible joint sign pattern conditional on negative X. The capacity to have different D values at identical projector scores already existed without that condition. No one-for-one transfer, historical record, autonomous initiation or physical redistribution is inferred.

## Reproduction

Run python exclusion_gain.py with SymPy and assertions enabled next to exclusion_witness.py and its dependencies. [Verifier](exclusion_gain.py) · [exact replay](EXCLUSION_GAIN_REPLAY.txt). The example, radial independence and nesting identities were checked symbolically. The general equivalences are proved above. The inherited exclusion verifier also reproduced its archived output.
