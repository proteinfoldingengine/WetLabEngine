# A signal about one pair forces a loss on another pair in the archived quartet

F16 · proposed Q01-R27-ADJACENT-COST · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**The archived complex rays impose a quantitative tradeoff across different pairs. The six distances alone do not.** The intrinsic result is a linear dependence of contrast matrices. To interpret a new consequence as information available elsewhere, we test every common isometric description with two complementary parts. The geometry does not supply this division or require a signal to appear.

## Fixed data and definitions

Use the four pure columns qᵢ of the [original writer](WRITER_STRENGTH.md) with rows (8,8,8,8), √3(1,1,i,i), √5(1,−1,1,−1), divided by √72. Write Pᵢ = qᵢ qᵢ†. For any isometry into two factors let N and E be the two marginal channels. No particular output dimension, coupling, recipient or time is selected. All global overlaps, ray identities and pair-plane relationships are preserved. A single static family with no such split carries no definition of a new local signal.

Use half trace norm D. For pair e = ij write dₑ = D(Pᵢ,Pⱼ), aₑ = D(N(Pᵢ),N(Pⱼ)), sₑ = D(E(Pᵢ),E(Pⱼ)). Let Lₑ = dₑ² − aₑ². Each L is nonnegative. The four neighbors of e share exactly one endpoint with e. Then

    sₑ² ≤ Cₑ Σ_{f neighboring e} L_f.

| Pair e | Cₑ |
|---|---:|
| 01 or 23 | 4944960/17161 |
| 02 or 13 | 22376088/858275 |
| 03 or 12 | 5448/25 |

Thus at least one neighboring squared-distance loss is at least sₑ²/(4 Cₑ). Neither the signalled pair nor the opposite pair is counted. The constants are certificates, not claims of optimality. Interchanging the two parts gives a second valid inequality. There is no assertion of an additive conservation law.

## Intrinsic identity and proof

For each oriented edge f = ij in ascending order use the [earlier contrast](DIRECTION_RECOVERY.md)

    Fᵢⱼ = qᵢ qⱼ† − (qⱼ† qᵢ)(Pᵢ + Pⱼ)/2.

The exact verifier expresses Pᵢ − Pⱼ as Σ_f (z_f F_f + conjugate(z_f) F_f†) over the four neighbors. For 01 the coefficients in order 02,03,12,13 are 12, −36/131, 36/131, −12. The [replay](ADJACENT_COST_REPLAY.txt) gives all six identities and Cₑ = Σ |z_f|². The same expansion fails on every three-neighbor subset. This linear statement uses only the original rays. Rephasing changes the coefficients by compensating phases.

On each pair choose phases and an eigenbasis of its difference so that its vectors are (u,v) and (v,u), real nonnegative with u²+v²=1 and d = u²−v². Then F = d (u² |+⟩⟨−| − v² |−⟩⟨+|). Put Z = E(|+⟩⟨−|). The maximum overlap of the two isometric eigenvectors after a unitary on the E factor equals ‖Z‖₁ by trace norm duality. Their N marginals are unchanged by this unitary. Contractivity under partial trace and the pure-state distance formula give a/d ≤ √(1−‖Z‖₁²). Thus ‖E(F)‖₁ ≤ d ‖Z‖₁ ≤ √L. Applying E to the expansion and using the triangle and Cauchy–Schwarz inequalities proves the bound. The auxiliary unitary proves a norm identity. It need not occur.

## Example where the signalled distance stays fixed

For a mathematical witness take H swapping coordinates one and three and killing the middle coordinate. For 0 < t ≤ 1 use B± = (I ± tH)/2. The isometry sums √B± on the input with matching orthogonal branch labels in both parts. N retains the first label and residual vector. E has only the branch probabilities. This example explicitly supplies an encoding to test feasibility, not a mechanism for autonomous activity.

The expectations of H are (h,−h,h,−h), h = 2√5/9. Hence s₀₁ = th, while a₀₁ = d₀₁. The distances on 03,12,23 are also unchanged. Only 02 and 13 contract. Both retained distances are

    [√(23/288 + th/12) + √(23/288 − th/12)]/2.

This follows by taking the trace norm of each rank-one difference in each branch. With g = qᵢ†qⱼ and Hᵢⱼ = qᵢ†Hqⱼ, the signed branch radicands are (1 ± t(Hᵢᵢ+Hⱼⱼ)/2)² − |g ± tHᵢⱼ|². Both are positive. Strict concavity gives contraction, while all four alternatives remain distinct. The loss is quadratic for small t. In fact each affected L divided by s₀₁² tends to 1/46. Two lost distances suffice and the [five-edge recovery result](DIRECTION_RECOVERY.md) rules out only one for this source.

## Same six distances, different answer

Use the [rank-four positive real Gram](INTRINSIC_PLANES.md) G obtained by taking the absolute value of each normalized overlap. Let A contain its four linearly independent unit columns in a realization, A†A = G. Set D₀ = diag(1,−1,1,−1), Y = (GD₀ + D₀G)/2 and H = (A⁻¹)† Y A⁻¹. In the same branch construction choose t = 1/100000. Positivity follows by congruence from G ± tY > 0, checked exactly.

Now Hᵢⱼ = g(Hᵢᵢ+Hⱼⱼ)/2 for every pair. Both square roots in the branch formula are the original distance times 1 ± t(Hᵢᵢ+Hⱼⱼ)/2. Their average preserves all six distances yet s₀₁ = t > 0. This preserves global identities and the six local distances. It does not preserve the complete local pure geometry. In fact a pair of orthogonal superpositions of eigenvectors of H with distinct eigenvalues loses distance on N, since its complementary cross term is nonzero. Thus the example refutes a universal six-distance cost, not the cost of leaking information from a fully recoverable quantum span.

## Scope

If all input states in the occupied span remain perfectly recoverable from N, E is constant by the [earlier recovery argument](DIRECTION_RECOVERY.md). If only distinctness is required, the tradeoff depends on the actual relationships. A static external signal is one definition of consequence. Neither an output split nor the occurrence of an effect follows from the six numbers. No physical activation is claimed.

Run [adjacent_cost.py](adjacent_cost.py) alongside direction_recovery.py and intrinsic_planes.py with Python and SymPy, assertions enabled. The [exact replay](ADJACENT_COST_REPLAY.txt) includes all contrast certificates and both examples. Independent scientific review is pending.
