# How much collective information restores a missing distance?

F16 · proposed Q01-R27-MISSING-ISO · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional proof and interval counterexamples. Author checks only. Independent scientific review pending.

**The full reference spectrum restores any one missing distance. With any two missing, even the full spectrum permits continuously varying participation with all four shares different.** Five is therefore the exact minimum number of retained reference distances for the two-profile guarantee under the full reference spectrum in this writer family. The restoring information is an identifiable scalar sum rule. Quantum consistency alone does not supply its reference value.

## Conditions and conclusions

Use the [R27 writer](WRITER_STRENGTH.md) with shared unknown strength k in (0,6], scaled weights (72−8k,3k,5k) and arbitrary phases. The six reference squared overlap magnitudes in order 01,02,03,12,13,23 are 3844,4770,3490,3490,4770,3844. Remaining inputs have those exact values. No equality on an omitted edge is imposed. Shares are the normalized squared coefficients of the unique linear dependence. No physical process, reference orientation, measurement or timing is postulated.

| Retained edges | Additional reference data | Consequence |
|---|---|---|
| Any five | Full spectrum | Sixth restored, paired, exactly two unordered profiles |
| Any five | Trace of the squared frame alone | Sixth restored, paired, continuous share variation possible |
| Any five | Determinant alone | Missing level varies, four distinct shares possible continuously |
| Any five | Middle eigenvalue alone | Same failure |
| Any four | Full spectrum | Both missing levels can vary oppositely, four distinct shares possible continuously |

The failures with a single statistic also refute necessity with no collective statistic. The classification concerns these specific inputs. It makes no claim about every possible scalar constraint.

## Where the reconstruction comes from

Let S be the sum of the four scaled outer products and Lᵢⱼ the squared scaled overlap magnitudes. Direct expansion gives

    tr S = 288,
    tr(S²) = 4·72² + 2 Σ Lᵢⱼ,
    e₂(S) = 6·72² − Σ Lᵢⱼ.

At reference the sum is 24208, tr(S²) = 69152, e₂ = 6896 and det S = 30720. Thus the second moment alone fixes the missing L by subtraction. For the original 23 omission, the five sum to 20364, restoring 3844. The restored six levels imply [pairing across shared strengths](PAIR_COVER.md). With the determinant also fixed, [the spectrum argument](SHARED_ISO.md) and its witnesses leave exactly quarters or two shares each of 0.249577258866 and 0.250422741134, rounded. Trace is automatic. No claim of an independent physical law fixing the second moment is intended.

At fixed six levels, varying the determinant near 30720 is possible by the certified local inverse below. A share has nonzero derivative. Therefore restoring the missing level and forcing pairs does not by itself restrict participation to a discrete list.

## Counterexamples with one edge free

For each representative omitted edge change its level by t and leave all others unchanged. Use either determinant 30720 or determinant 30720−20t. The second choice retains eigenvalue 20 by substitution into

    λ³ − 288λ² + (6896−t)λ − det S.

It stays the middle eigenvalue near t=1 because the other roots have sum 268 and product 1536−t and straddle 20. The following are certified examples at t=1. Values rounded to nine decimal places.

| Edge | Fixed | k | Share 0 | Share 1 | Share 2 | Share 3 |
|---|---|---:|---:|---:|---:|---:|
| 01 | determinant | 1.666966129 | .249811275 | .250370700 | .249673078 | .250144946 |
| 01 | middle | 1.666708877 | .250602122 | .249579754 | .250396357 | .249421767 |
| 02 | determinant | .808695716 | .250184464 | .249571159 | .250431441 | .249812937 |
| 02 | middle | .808716080 | .250021496 | .249409995 | .250592690 | .249975819 |
| 03 | determinant | .809424134 | .250428306 | .250457911 | .249391924 | .249721859 |
| 03 | middle | .809445069 | .250537324 | .250616791 | .249232463 | .249613422 |

Relabellings (01)(23), (02)(13), (03)(12) preserve the target levels and cover the other omissions. These merely permute witnesses. The examples use a change of one in a scaled squared overlap, or 1/5184 in the normalized squared overlap. Local intervals around t=1 are certified by existence, without a specified width. No continuous connection to t=0 is asserted.

## Counterexamples with two edges free

Increase one omitted level by t and decrease the other by t. Keep det S = 30720. This preserves the entire characteristic polynomial. Six representative pairs suffice. The three opposite pairs are 01/23, 02/13 and 03/12. Adjacent pairs are represented by 01/02, 01/03 and 02/03. Each adjacent representative covers four choices of common vertex under the same relabellings. This exhausts all fifteen omissions.

For example, at 01=3845 and 23=3843 the shares are .249856891, .250487801, .249777197 and .249878111 at k≈1.005911164. All six representatives have four distinct shares and nonzero local variation. The result extends to fewer retained edges by dropping constraints.

## Verification

The [standalone verifier](missing_iso.py) maps six real Cayley parameters and k to the six L values, the sum of the four three-column Gram determinants (det S by Cauchy–Binet), and the four shares. The latter are complementary triple determinants divided by det S. This follows from the rank-three Gram adjugate. All phases are free on their local charts. A witness requires no global chart exhaustion.

For each of thirteen systems, Newton iteration proposes a center c and inverse Y rounded to dyadics. On radius r=2⁻¹²⁵ boxes, interval automatic differentiation of the first seven outputs F gives J. For every row i the test is

    |[Y(F(c)−target)]ᵢ|/r + Σⱼ |(I−YJ)ᵢⱼ| < 10⁻¹².

Thus a contraction maps the box into itself and every enclosed Jacobian is invertible. All strengths are interior. Each of the twelve omission systems separates all share pairs by more than 10⁻⁷. For target derivative b the true parameter velocity J⁻¹b differs from Yb in maximum norm by at most 2·10⁻¹² times the maximum norm of Yb by the geometric series bound. The verifier propagates that enclosure through the first share derivative and excludes zero. The inverse function theorem therefore provides a continuum of distinct profiles. Even for the paired control a varying labelled share cannot belong to a finite list of unordered profiles.

Run python missing_iso.py with mpmath and assertions. [Output](MISSING_ISO_REPLAY.txt) columns are increased edge index, decreased edge index, determinant slope with reversed sign, k and shares in label order. Indices 0 through 5 follow the order above. The final row instead starts at the exact six levels and varies only the determinant with slope +1. [Input checkpoint](https://github.com/proteinfoldingengine/WetLabEngine/commit/b28892ca9821756ba7862c7d865f3e028ea29914).

The next question is whether an inherited encoding identity forces the reference second moment without supplying its value. An identity valid on all shared writers with only the five fixed magnitudes cannot suffice, by the witnesses above. Any further premise must be identified separately.
