# Either additional anchor phase restores two-moment contact

F16/Q02-R28-THIRD-OVERLAP-CONTACT · 26 December 2026. [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/c8e873a2b5545231957cf11ea16a46ac68295914) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8106256622) · [reviewed two-edge obstruction](https://github.com/proteinfoldingengine/WetLabEngine/commit/b77d0d3194ba693edaf7e614ff5380f3c50ec1c2) · [signed exact review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8105217730). Conditional mathematical construction and bound. Independent review pending.

At the same calibrated five-ray benchmark v=851/2048, retain all six entries of the four-ray principal block and either one of the two original y–anchor overlaps. Then there exists a positive definite completion that retains both original trace moments and the magnitude of the other y–anchor overlap. Freeing the phase of either y–anchor overlap is sufficient as the only additional freedom beyond ref316, provided the original two complex corrections may still redistribute their squared magnitudes. The freed anchor’s complex change must have modulus above 5/1000 when a is retained and above 3/1000 when b is retained, in the fixed calibration. These are certified lower bounds, without a claim of sharpness.

## Construction

Use order (h,z,a,b,y), and write the Gram matrix as G=(B,g;g†,1). Let g0 be the benchmark column from the pinned calibration, also the original column before changing the anchor pair in B. The squared anchor-pair magnitude is 65/81 in both B and the original B0. Thus quadratic retention fixes the column squared norm, and cubic retention reduces to g†Bg=τ, with τ=g0†B0g0+(Tr(B0³)−Tr(B³))/3. B is positive definite. For any column, the Schur slack is 1−g†B⁻¹g, positive exactly at positive definite completions. The cubic excess on the fixed-norm sphere is 3(g†Bg−τ).

Arrange the two site entries in x ∈ C² and denote the retained and released anchor indices by k and j. Let w(t)=(w₁+t,w₂), t ∈ [−1/1000,1/1000], and z be a nonzero complex constant. Set x(t)=||x0||w(t)/||w(t)||, g_k=(g0)_k and g_j=|(g0)_j| z/|z|. In the following rows, all six listed integers are divided by 100000, with the three real parts followed by the three imaginary parts of w₁,w₂,z.

| Retained anchor | Real part triple | Imaginary part triple |
|---|---|---|
| a | 46171, 84250, 40108 | −27805, −36558, 13509 |
| b | 50063, 89139, −10499 | −19854, −22200, 22689 |

The normalization keeps the sum of the two old squared magnitudes exact and keeps each anchor magnitude exact. The segment has strict Schur slack above 1/100 throughout. At the endpoints g†Bg−τ is below −1/10000 and above +1/10000, respectively. These signs and slack are certified by outward interval arithmetic with exact rational constants. Continuity gives a root on each segment. The segment is a mathematical existence argument at one benchmark value. It does not prescribe traversal of the calibration arc or physical evolution.

## Necessity of a nonzero released-anchor change

Use ref316’s rational dual multipliers λ=−137/50 and μ=36/25 even when the third entry may change. Put J=B+μB⁻¹, H=J_xx+λI, K=J_xa (where subscript a here denotes the two-anchor block), and D=J_aa−K†H⁻¹K. Completing the square in x gives the feasible lower bound a†Da−λ||x0||²−μ for g†Bg. Here both anchor moduli remain fixed, so the only variable contribution to this lower bound is the real cross term. At the original anchor vector a0, the bound exceeds τ by δ>11/1000. If only anchor j moves, the cross term can fall by at most 2|D₁₂| |(g0)_k| |g_j−(g0)_j|. Hence a witness must have anchor chord at least δ/(2|D₁₂| |(g0)_k|). Outward intervals certify it exceeds 5/1000 for k=a and 3/1000 for k=b. A common rephase of the chart transports all entries and the certificate. The choice of which anchor changes is not forced.

## Controls and limitations

The independently structured author checker forms full 5×5 matrices, checks both original moment targets using matrix multiplication, and certifies strict positivity on the entire segments by interval LDL elimination. It also permutes and rephases the endpoint matrices and rejects a changed third modulus and the wrong cubic sign. Restoring both fixed anchor phases reinstates the ref316 dual obstruction. The exact original matrix is still a stationary baseline. Two matching traces do not establish preservation of all quantum information. For example, the labelled triangle product B_ha B_ab B_bh changes because B_ha=B_bh=1/3 and B_ab changes along the supplied benchmark. That product is invariant under common unitaries and independent ray rephasing. No native receiver, coupling, access, occurrence, continuous whole-arc solution or physical exclusion of stasis is derived.

The rational coordinates were suggested by deterministic local floating-point feasibility fits after registration and rounded. Some fits, including both phase-restricted local residual fits, did not converge to equality. The proof uses the signed, normalized interval brackets, not those solver outcomes. The first verifier attempted to certify a chord threshold of 1/100 and rejected it. Both original narrower phase-only fit diagnostics and the failed assertion are retained. The final thresholds follow from the displayed dual; they are not optimality claims. The conclusion leaves open whether both old magnitudes can also stay individually fixed, or whether a continuation exists through every arc value. The next test is an all-arc extension with this same phase-only relaxation and a calibrated residual budget, retaining stationary alternatives.

## Reproduction

From this directory, with Python 3.12.16 and mpmath 1.3.0, run `python3 contact.py` and `python3 independent_contact.py`. The source `verify.py` is the exact frozen ref316 verifier, copied byte for byte solely for calibration helpers. The optional deterministic fitting and common-phase diagnostics require NumPy and SciPy and are separate from the proof.
