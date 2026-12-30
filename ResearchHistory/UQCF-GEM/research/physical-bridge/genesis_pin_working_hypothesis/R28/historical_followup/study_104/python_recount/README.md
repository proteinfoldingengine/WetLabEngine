# Study 104 · Compiler-free checks

These coordinator checks use the [archived study](https://github.com/proteinfoldingengine/WetLabEngine/tree/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/) at 66a31a33 and its PR #169 input at d6344204. All checking scripts verify the input hashes. Use Python 3.12 with NumPy and SymPy, without -O. No C++ compiler or original wall clock is needed.

## Multichart tables

Place independent.py in the archived 03_multichart_search directory. Put equal_population_receiver_writes/verify.py from PR #169 at src/pr169_verify.py within that directory as specified in INPUTS.md. Run the following from 03_multichart_search.

```sh
python -B independent.py > recount.json
```

The program builds the incidence types from the 25-point shape, checks exactly two copies of each of 484 types, and enumerates all requested translation classes. It reads the archived tables only after computing its results. Compare the output with [independent.json](independent.json). The three tables match in every count and listed example. Runtime, floating Fourier coefficient and historical software execution are outside this comparison.

- Distinct original types differ on at least eight charts. With at most one deletion per copy and at most three observed charts, different types still differ on the complement. Only copies in the same family can coincide there.
- Within each family the two deletion masks are disjoint, with zero for an unedited copy. Two copies become equal on the complement exactly when both deletions are inside the observed set. In that case the two observed patterns contribute one unordered pair to the mixed profile. Identical unedited copies contribute no mixed pair.
- Each source uses disjoint choices of types in the two alternatives. If a source remains outside the observed set, the complement records its deletion in different families. If every source is observed, the two complement multisets coincide. This determines when the cross term vanishes.
- On one or two observed charts, a deletion contributes to the histogram only at an observed source. Its effect then depends on at most one other chart. The code checks equal incidence counts there for every translated vector. Triple histograms are compared directly. The profile test uses the pair-mixed criterion from the original study within its stated premises.

The fixed pattern passed all 17,566,780 single and pair tests at three sources. Among the 20,480 assignments in the separate variety test, 62 failed with 1,008 failing tests. The three representative triple-erasure tables are separate controls. This recount uses the supplied coherent relabeling lift.

## Small validation cases

Run compact_replay.py with the root of the archived kl_chart_model_tests_2026-12 folder as its argument. The program uses a temporary directory. It restricts the partial trace to the union of the two occupied row supports. Every omitted row and column is zero in all four blocks. Deleting common zero padding leaves the diagonal test, maximum absolute deviation and trace norms invariant. The calculation uses the original numerical tolerances.

The [output](compact.txt) matches the original XOR table, the 496 random erasures and the 22 historical checkpoints of the twin-column validation excluding elapsed time. All 18 cases outside the pair-mixed criterion fail beyond the diagonal in the numerical test, agreeing with the [exact calculation](../small_worlds/). The two additional instances are a new continuation. They are excluded from the historical count. These are computational comparisons within a supplied model.

## Direct L4 replay

Run `python -B direct_l4.py /path/to/kl_chart_model_tests_2026-12` with the original files. For a separate check of the cached method, this runs the original numerical code without memoization. The first stop uses the archived 76,369 worlds. The second search stops at three examples with a guard of 1,000 eligible pairs. The guard is never reached. All 15 progress checkpoints and the final count agree, and the [JSON hash](direct.txt) matches the complete historical run. The comparison excludes timestamps and the interrupted run appended after the first DONE line.

## Fourier magnitude

Run `python -B fourier.py` under the same conditions as independent.py with mpmath installed. The [comparison](fourier.txt) covers all eight oriented shapes and 121 momenta. The ordinary double-precision minimum matches the original stored number. An 85-digit evaluation based on counts in each residue class differs from the stored minimum by less than 7 × 10⁻¹⁵. This is a numerical comparison, without interval certification.

There is also an exact nonvanishing check. Each sum evaluates a polynomial of degree at most ten at a primitive eleventh root of unity. Its integer coefficients count the 25 points by their phase residue. A vanishing sum would require a multiple of the minimal polynomial 1 + x + ⋯ + x¹⁰, hence eleven equal counts. Their total would be divisible by 11. Since 25 is not divisible by 11, none of the 968 sums vanishes.

### Exact minimum and nonvanishing

Run `python -B exact_fourier.py` from the same 03_multichart_search directory with the PR #169 source in place. Only the standard library is needed. The [output](exact_fourier.txt) covers every orientation and momentum. The script reads the 25 coordinates directly from the hash-checked original input. It does not read a numerical answer.

Let x be the largest root of x⁵ + x⁴ − 4x³ − 3x² + 3x + 1. The exact minimum **magnitude squared** is 31 + 12x − 17x² − 4x³ + 2x⁴. The minimum occurs 32 times. The magnitude is strictly between 0.2039743522386704573002952492395549228883 and 0.2039743522386704573002952492395549228884.

For a primitive eleventh root z with argument 2π/11, put x = z + z⁻¹. Pair conjugate powers in 1 + z + ⋯ + z¹⁰ = 0. The polynomials for zʲ + z⁻ʲ start at 2 and x and obey Pⱼ₊₁ = xPⱼ − Pⱼ₋₁. This gives the quintic. Its five roots are 2 cos(2πj/11) for j = 1 through 5. Five separate sign changes isolate them and select the largest, corresponding to j = 1.

Each squared magnitude is an integer sum over ordered pairs of points, grouped by residue difference. The script reduces those sums to degree at most four using the quintic. Rational bounds on x give disjoint intervals for all 36 distinct squared magnitudes. The least lower endpoint is positive. Squaring the two rational endpoints printed above brackets the entire least interval. This certifies the minimum without floating-point arithmetic.
