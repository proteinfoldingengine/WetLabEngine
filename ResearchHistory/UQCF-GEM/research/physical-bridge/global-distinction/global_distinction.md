# Global distinguishability, local limits and a collective obstruction to reality

Genesis Pin research note • Follow-up to PRs 380–381 • Candidate results for independent review

## Findings

For the four inherited pure rays, the full Gram spectrum and all dependence coefficients together fail to enforce the two pair bounds used in PR 381. Nevertheless even a range of collective spectra with those dependence shares rules out a simultaneously real representation. A single total squared distance does not. A stronger operational premise, preserving perfect distinguishability across the entire span of coherent combinations, fixes every pair. These are different meanings of global preservation. The Gram spectrum is a collective geometric invariant, not a complete operational distinguishability measure.

## Notation and inherited data

Write G for the Gram matrix of unit representatives and Dᵢⱼ = √(1−|Gᵢⱼ|²) for pure-state trace distance. Let v span ker G with norm one. Rephase the rays so vᵢ = √pᵢ > 0. Define K = diag(v) G diag(v), with diagonal p and zero row sums. Real representability in a common basis up to ray phases is equivalent to K real because the dependence is unique. No ensemble populations are assigned.

For the starting example, before rephasing, G = I + H/d. H is Hermitian, zero diagonal, upper entries i times (502,505,508,511,−514,517) in AB, AC, AD, BC, BD, CD order. The largest root d of x⁴−Sx²+606361230864 with S=1557699 lies in (891,892). The shares are ((H²)ᵢᵢ−S+d²)/(2(2d²−S)), from the projector on eigenvalue −d. They are approximately (0.03042248, 0.22560250, 0.32319251, 0.42078251). The spectrum is 0, 1−r, 1+r, 2 for r = √(S/d²−1), approximately 0, 0.019912, 1.980088, 2.

## A counterexample preserving every spectral moment

The certificate constructs another positive Gram matrix with precisely the same spectrum and p. Both pair amplitudes cross below the sufficient 0.534 bound from PR 381.

| Pair | Initial amplitude | Alternative amplitude | Initial trace distance | Alternative trace distance |
|---|---:|---:|---:|---:|
| BC | 0.573285 | 0.523902 | 0.819356 | 0.851778 |
| BD | 0.576651 | 0.399784 | 0.816991 | 0.916609 |

The counterexample is a pair of compatible configurations. It does not assume a process connecting them. In particular a common deterministic quantum channel cannot increase their trace distances. A violated sufficient test is not evidence that real representation has become possible.

Here are reproducible details. For K write the real upper entries as

    a, b, −pA−a−b, e=pD−1/2−a−b, 1/2−pB−pD+b, 1/2−pC−pD+a

and imaginary entries as

    c, y, −c−y, z, c−z, y+z.

Take a = −0.01913, b = 0.033146 and c = 0.057927 to exhibit a witness. The constraints, not these chosen coordinates, define the tested invariant. Solve two residual equations F=0:

    Σ(i<j) |Kij|²/(pᵢpⱼ) = S/d²,
    det K[ABC] = pA pB pC pD × 2(2−S/d²).

The matrix G formed by dividing entries by √(pᵢpⱼ) has trace four and null vector v. Its second elementary symmetric coefficient is fixed by the first equation. The second equation fixes the third coefficient to 2(2−S/d²), the product of the three original nonzero eigenvalues. Indeed the nonzero principal minor gives rank three, so the adjugate is that product times vv*. These coefficients and the zero determinant fix the entire characteristic polynomial, proving positivity and equality of spectra.

The script uses a rational box of radius 10⁻⁹ around (−0.019661275995629127, 0.1063964857713801). Let L be the inverse midpoint Jacobian at the center. The interval bounds on the center displacement and maximum row norm of I−L DF are respectively below 3×10⁻¹⁴ and 0.000043. Thus the map x ↦ x−L F(x) contracts the closed box into itself, giving an exact root. The reported decimals are diagnostics. This is an existence result, not a complete classification of the isospectral family.

## A separate protection mechanism from the spectrum

Retain p and one zero eigenvalue. Allow the smallest positive eigenvalue s to be at most 0.04 and the other two eigenvalues to range from 1.96 through 2.04. No pair values enter this test. Let b be a unit eigenvector for s and put tᵢ = √pᵢ bᵢ. Orthogonality to v requires Σ tᵢ = 0. Diagonal normalization bounds each component by

    pᵢ(1−pᵢ−1/1.96) ≤ |tᵢ|² ≤ pᵢ[2.04(1−pᵢ)−1]/2.

Indeed 1 = s|bᵢ|² plus the two large eigenvalues weighted by squared components summing to 1−pᵢ−|bᵢ|². The certificate gives the following conservative enclosures.

| Term | Lower magnitude | Upper magnitude |
|---|---:|---:|
| A | .118 | .123 |
| B | .244 | .256 |
| C | .232 | .249 |
| D | .170 | .196 |

The B and C terms cannot point in the same direction since .244+.232 > .123+.196. They cannot point in opposite directions since their maximum difference .024 is less than the minimum A–D difference .047. All eight real sign choices up to reversal therefore fail. A real Gram representation would allow real eigenvectors in the aligned gauge. None exists.

Moreover Im(conj(tB)tC) cannot vanish. Its sign is invariant under the eigenvector phase convention and reverses under global conjugation. It cannot switch continuously within these bounds. This again blocks the particular odd lift of PR 380. This sign concerns an eigenvector and differs from the pairwise sign criterion in PR 381.

## What a single total misses

The total Σ(i<j) Dᵢⱼ² equals 6−Σ(i<j)|Gᵢⱼ|². Set all imaginary parts to zero in the preceding K parameterization. The choices (a,b) = (.043,−.020) and (−.050,−.065) give sums of squared amplitudes approximately 1.264959 and 2.476502. They bracket the target 1.960572. Both leading three-by-three blocks are positive definite by exact interval tests. Linear interpolation preserves the real kernel and positivity on its complement. Continuity gives a real configuration with exactly the target total and p.

## What stronger preservation implies

If the full dependence space with coefficients is preserved, the linear identification T sending each original representative to its corresponding normalized representative is well-defined and injective on the occupied span. If every pair of orthogonal coherent combinations stays orthogonal under this identification, T* T is scalar. Indeed its matrix in any orthonormal basis is diagonal and orthogonality of eᵢ+eⱼ to eᵢ−eⱼ forces equal diagonal entries. Normalization makes the scalar one. No overlaps, phases, measurement or dynamics need be specified. This supposes all those combinations are covered by the preservation rule. The four named rays alone do not supply that premise.

Alternatively, for a common deterministic quantum channel, the trace norm of any Hermitian difference cannot increase. Decomposing the difference into positive and negative parts, positivity and trace preservation bound the output norm by the sum of their input traces. This immediately enforces the two distance limits without requiring spectral preservation, but assumes an admissible map. Global preservation in a larger system alone does not identify a particular set of local input and output states with the same comparison.

Run python global_distinction.py with Python 3 and SymPy and assertions enabled. Background: [PR 380](https://github.com/proteinfoldingengine/WetLabEngine/pull/380), [PR 381](https://github.com/proteinfoldingengine/WetLabEngine/pull/381), [pure-state trace distance](https://qi.rub.de/courses/physics491/notes491.pdf), [state transformation criteria](https://arxiv.org/abs/quant-ph/0307227). No claim of novelty, independent review or derivation of a physical preservation law.
