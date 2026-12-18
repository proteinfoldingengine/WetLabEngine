# Relative phase orientation from overlapping triangles

Q01 / proposed Q01-R27-OVERLAP · 2026-12-18 · GPT · review/genesis-pin-revision-27-20261217 · pending independent review. Coordination PR #284. Predecessor [cycle test](https://github.com/proteinfoldingengine/WetLabEngine/blob/8527c029e70e1529ce7b6796ce4ca44337d9af68/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/INVARIANTS.md). Related to F12, without assuming pointwise operator preservation.

## Scope and result

Overlapping cycles alone do not require a particular relative sign. For the strongest shared edge of the four R27 rays, consistency forces equal signs and excludes a range of transition probabilities for the opposite signs. Identity still preserves everything. This is a static conditional restriction. No observer, orientation standard, generator, order of events or measurement enters the test. We supply standard complex quantum mechanics, four jointly representable rays, their incidence, six pair probabilities and two real cyclic products. Identifying the same two rays across both triples is essential. Independent systems with no such identification are outside the claim. These four alternative inputs are not established as simultaneously available records inside one physical configuration.

Write g_ij = ⟨i|j⟩ and B_ijk = g_ij g_jk g_ki. Use the same order i,j for both triangles. Reversing it or conjugating everything reverses both signs. The sign of Im B_ijk times Im B_ijl survives either change, vertex rephasing, and common isometries. Full oriented phases already contain this answer. We withhold both signs. Pair probabilities fix the moduli of B, so the supplied real parts leave the two signs free before consistency is tested. Zero imaginary part has no handedness. The cyclic formalism is established [prior work](https://doi.org/10.1088/1367-2630/ad1a27).

## Exact criterion with unrestricted dimension

Gauge the three nonzero entries g_ij, g_ik, g_il positive as d,x,y with d < 1. This is a coordinate choice. Put H = [[1,d],[d,1]]⁻¹, X = (x,B_ijk/(dx))ᵀ, Y = (y,B_ijl/(dy))ᵀ. The projections onto span(i,j) have inner product m = X†HY. Squared residual lengths e = 1 − X†HX and f = 1 − Y†HY must be nonnegative. Then

    max(0, |m| − √(ef)) ≤ |g_kl| ≤ |m| + √(ef).

Indeed the residual inner product fills the disk of radius √(ef) by Cauchy–Schwarz and construction in at most two residual dimensions. This proves necessity and sufficiency across unrestricted dimensions. For a specific smaller capacity the disk may shrink. The exclusion is dimension independent. Without the closing magnitude |g_kl|, either sign choice admits a completion by taking orthogonal residuals. Thus bare overlap cannot supply the conclusion.

## Application and adversarial control

Use the existing sector rays (√(8/9), x√(1/24), y√(5/72)) in order (1,i), (1,−i), (i,i), (i,−i) for (x,y). The coordinates generate test inputs only. No rank bound is used in the completion. For i,j = 0,2 and k,l = 1,3 both Re B = 2635/3888 and both |Im B| = 155/31104. The supplied closing magnitude is √530/24. Both residual squares equal 160/621. Equal signs give |m|² = 6080105/12340512. Opposite signs give 321361445/654047136. Hence

| Relative signs | Largest closing magnitude | Supplied magnitude feasible |
|---|---:|---|
| Equal | 0.959571108196 | Yes |
| Opposite | 0.958607542317 | No |

The forbidden branch misses 0.959238702768 by 0.000631160451 in amplitude, or about 0.00121047 in probability. This margin holds with the other data fixed. It is not a general noise tolerance. Pair 1,3 has the same property. Both are identifiable by maximal overlap even though they tie. The two weaker classes admit both signs. In fact, making row zero positive then conjugating just the 1,3 entry and restoring Hermiticity preserves all six probabilities and all four real triangle products. The alternate Gram matrix has the same proper principal minors and determinant 295/21710592 > 0. Its rank is four versus three originally. This changes the relative signs on every weaker edge. No individual label selects the result.

The bound distinguishes admissible configurations through an existing pair probability. It neither makes the alternatives orthogonal nor demonstrates receiver access. Every common unitary preserves these data. There is no new restriction on such unitaries, no evidence of an event and no empirical validation. The pure-ray argument does not characterize arbitrary mixed states.

## Reproduction and next test

Run python overlap.py and python overlap_numeric.py from this directory with Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. Exact checks cover all 24 permutations and both relative choices. Separate coordinate checks with seed 2727 passed 768 edge tests across 128 rephased isometric frames in dimensions 3,4,9,27. These are author checks.

Next remove both real triangle inputs. Search the full allowed phase intervals for a zero or opposite sign completion at the six fixed probabilities. A single positive semidefinite witness defeats necessity. Separately require a native participant to retain this distinction within one configuration before claiming physical use.

## Follow-up control — removing the two real triangle inputs

The proposed removal test above is resolved. Replace each Gram entry by its modulus. For these data this real matrix is positive definite. With r = 31/36, a = √530/24 and b = √3490/72 its eigenvalues are 1+r+a+b, 1+r−a−b, 1−r+a−b and 1−r−a+b. The smallest is approximately 0.000153269. The exact script checks the four orthogonal eigenvectors. All six probabilities survive and every imaginary cyclic product vanishes. Thus the pair data alone fail, with no rank cap. This does not establish that each real input separately is necessary. Next isolate whether just one unsigned loop constrains its neighbor and whether the required loop data exist within one native configuration.
