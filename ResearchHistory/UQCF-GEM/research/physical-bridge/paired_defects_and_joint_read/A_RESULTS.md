# Repairing the full-strength Julia and cyclic-shift calculation

The most accurate implementation for this particular exclusion family uses the declared strength and its known projectors. It passes the unitarity, symmetry and strict matrix tests on all six specified strengths. If only the rounded contraction matrix is available, a shared 80-digit SVD restores the tested unitarity and symmetry but leaves a measurable difference from the intended mathematical model at the last two strengths.

The original archived source and its failed runs remain available. The candidates live in [candidate](candidate/) and no archived caller selects them.

## What passed

The first execution collected all 36 comparisons in [regression.json](regression.json). The complete log is [regression.log](regression.log). Each row contains both the 18-dimensional Julia and 27-dimensional one-tail shift matrices for a nine-dimensional input, or the corresponding 4- and 6-dimensional matrices for the archived two-dimensional closure. All norms below are Frobenius norms.

| Implementation | Rows passing all operator and probability checks | Rows passing strict full-matrix comparison | Maximum unitarity error for U†U | Maximum error versus intended matrix |
| --- | ---: | ---: | ---: | ---: |
| Archived separate square roots | 9 of 10 | 8 of 10 | 6.17 × 10⁻⁹ | 3.49 × 10⁻⁸ |
| Shared NumPy SVD | 9 of 10 | 8 of 10 | 1.80 × 10⁻¹⁵ | 2.11 × 10⁻⁸ |
| Shared 80-digit SVD | 10 of 10 | 8 of 10 | 4.71 × 10⁻¹⁶ | 3.26 × 10⁻⁸ |
| Explicit exclusion family with declared g | 6 of 6 | 6 of 6 | 7.86 × 10⁻¹⁶ | 5.44 × 10⁻¹⁶ |

The archived and general SVD rows cover six exclusion strengths, Q, I, halfI and the actual archived closure. The structured routine accepts only a strength and applies only to the exclusion family. The [contract](CONTRACT.md) fixes 2 × 10⁻¹² for each operational gate and separately for strict comparison with the intended matrix. All 36 rows also pass the earlier, looser 10⁻⁷ comparison with that matrix. No full-matrix comparison excuses any operational failure.

Each nine-dimensional fixture checks both layouts, every pointer projector, all six simultaneous coordinate permutations, all 36 quiet matrix units, each matched input and the three first-use probabilities. The designated six J fixtures also check the second Julia application. The original six failed checks from [PR 267](https://github.com/proteinfoldingengine/WetLabEngine/pull/267) reproduce. Additional contracted checks of both left unitarities, both intertwining relations and four shift permutation errors expose eight more failures for the same archived endpoint. The NumPy candidate fails four permutation checks in each layout at that endpoint. The retained logs report every such failure.

## Why sharing the SVD helps

For a contraction M = L diag(s) R†, both SVD backends return the right factor as R†. In [paired_defects.py](candidate/paired_defects.py), each builder uses the same diagonal d for both positive roots.

    d = sqrt(max(0, (1 − s)(1 + s)))
    D_in  = R diag(d) R†
    D_out = L diag(d) L†

The helper rejects gaps below −10⁻¹² and retains every positive gap. The input M stays unchanged. The two diagonal matrices commute, so exact arithmetic gives D_out M = M D_in. That identity accounts for the off-diagonal blocks of the unitarity condition. At full strength the measured Julia intertwining residual fell from 4.36 × 10⁻⁹ in the archive to 1.97 × 10⁻¹⁶ with NumPy and 3.11 × 10⁻¹⁷ with 80-digit arithmetic.

The same SVD can still produce unequal numerical singular values for equivalent directions. At full strength the three matching diagonal entries of the NumPy input defect are approximately (1.49 × 10⁻⁸, 0, 0). Exchanging which matching direction carries the nonzero entry changes the matrix. Julia and shift permutation errors reach 2.98 × 10⁻⁸.

The mpmath backend reconstructs each supplied real and imaginary binary component from its exact integer ratio, computes the SVD and roots at 80 decimal digits and converts the roots back to complex128. The three matching entries agree at approximately 1.33 × 10⁻⁸. This preserves the tested symmetry. A matrix formed from floating-point amplitudes 1/√2 already contains rounding error, however. Accurate decomposition of that rounded matrix cannot recover the original model's exact strength.

## What explicit strength changes

For J†J = E and JJ† = F, where E and F are projectors, M = √g J gives the exact positive roots

    c = g / (1 + sqrt(1 − g))
    D_in  = I − c E
    D_out = I − c F.

The structured formula was known before this execution from [PR 267 comment 7572890005](https://github.com/proteinfoldingengine/WetLabEngine/pull/267#issuecomment-7572890005). The new comparison runs all four implementations under the same declared criteria. [structured.py](candidate/structured.py) uses a supplied g. It never tries to infer g from a matrix close to an endpoint. The reference instead uses explicit coordinate entries for E and F and a decomposition into the projector and its complement.

The distinction is measurable in the matching diagonal of D_in. At g = 1 the exact diagonal vanishes. At g = 1 − 2⁻⁵² it equals 2⁻²⁶, approximately 1.49 × 10⁻⁸. The structured implementation recovers both. An explicit rejecting control substitutes the endpoint for the interior strength and fails the strict comparison. A rule that rounds every sufficiently small positive gap to zero would lose this distinction.

The largest strict ideal comparison errors for the 80-digit general SVD at these two strengths are respectively 3.26 × 10⁻⁸ and 1.78 × 10⁻⁸. The distinction matters when deciding what the input represents. A solver for an arbitrary rounded contraction and a solver for a specified projective family need different input information.

## Reproduction and limits

From this directory in the published checkout, run

    python regression.py --output /tmp/genesis_regression.json

The default archived directory is the sibling genesis_covariant_actualization directory. For a separate pinned checkout supply --source-dir with the directory containing the three source modules. The test used Python 3.12.16, NumPy 2.3.5 and mpmath 1.3.0. The replay validates the archived Git blobs before executing their source and records candidate SHA256 digests. Optimized Python is excluded.

The process returns success for a complete comparison with the required rejecting controls. In the output, passes_gates records operational checks, passes_strict records strict comparison with the intended matrix, and passes_original records the historical 10⁻⁷ comparison. The per-row failures and per-method summaries determine the scientific outcome. The archived and NumPy endpoint failures remain explicitly recorded.

The candidate modules preserve existing positional calls to julia_unitary and finite_cyclic_power_dilation. They add an optional backend keyword accepting numpy or mp80. Single-defect helpers in shift_history remain unchanged. The structured path is a separate call to declared_exclusion_dilations(g). None of these candidates has been routed into production callers. The frozen examples establish numerical behavior on their specified domain only. They do not establish native selection of a coupling strength, a source of auxiliary capacity or a physical symmetry violation.
