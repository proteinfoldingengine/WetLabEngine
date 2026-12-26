# Which phase does the receiver read?

Three different comparisons run through the archive. Each comparison fixes a different part of the apparatus. In particular, equality of word probabilities under the signed renewals below is weaker than the equality of complete branch outputs in Batch 46.

## First calibration and a later click

Write U for the original calibrated mixer. Put t = (x−u)/√2, D = P₀ ⊗ |t⟩⟨t| and C = I−D, with P₀ on the pointer. The candidate mixer is Uθ = U(C + exp(iθ)D). The given initial preparations are supported in C. Every phase therefore gives the same initial output. The global hit effect also agrees for all θ because D lies in the fully bright input subspace.

On quiet_in_plane the first surviving state has weight **7/348** on D. At the third contact the probability of a first hit is

    (487 + 27 cos θ)/12528.

To see why only one cosine occurs, the last hit effect is phase-independent and the mixer changes only the C–D cross block on the preceding call. The initial matrices are real. The [exact calculation](sign47.py) gives 257/6264 at zero and 115/3132 at π, fixing both coefficients. This result is specific to the supplied unitary family in row 2995.

## Opposite signs

Row 2996 compares a fixed angle throughout each run with its negative. Once the first labels have been resolved, the two active diagonal pointer blocks start on real carrier rays. Subsequent complex matrices on one arm are conjugates of those on the other. No pointer sectors mix, so tracing the conditional states gives identical finite word probabilities. This argument uses the specified input support and first resolution.

In the alternative two-read experiment, retain the first record coherently. Read it once with any measurement, supply no outcome-dependent control, and resolve the second label. At ±π/2, only the second labels 3 and 4 have opposite differences. For each effect M on the first record the label-3 probability difference is Tr(MW), with W from the two pulled-back effects in row 2996. Summing absolute differences gives total variation at most the trace norm of W. Resolving the signs of W attains this value. The exact W has rank two with opposite eigenvalues. The [symbolic output](sign47.json) gives

    optimal total variation = √(751/3269808) ≈ 0.01515510126.

This is about 50.758% equal-prior classification accuracy. The two marginals alone lose the distinction in this experiment. Row 2938 instead applies a supplied four-label Fourier operation and joint correction before discarding the first record. Its first hit at the third call then differs by about 0.00104182 between signs. Dephasing first removes the difference. The benchmark requires a phase-sensitive operation.

## A comparison between contacts

Row 2992 changes the question by holding α at the second contact fixed and reversing β at the third. Start with the given real quiet_in_plane preparation, use the ordinary real contact first, and pool the misses. At the fourth contact both arms use U.

A direct expansion of U(C + exp(iα)D) on a real density gives a real even part and an imaginary part proportional to sin α. Within the three diagonal pointer blocks the only nonzero imaginary part after the second contact lies on miss 4, in pointer sector 2. Its x,u entry is sin α / 232. The β-odd part of a real read pulled back through the third contact is also purely imaginary and proportional to sin β. It pairs only with that earlier imaginary part. The exact coefficients therefore follow from evaluating the two odd parts at ±π/2. The calculation gives these differences per initial preparation.

| Result | Probability at β minus probability at −β |
|---|---:|
| Third label 3 | sin α sin β / 348 |
| Third label 4 | −sin α sin β / 348 |
| Third hit | 0 |
| Fourth first hit | −sin α sin β / 696 |

Reversing both signs preserves every displayed comparison of equal versus opposite phases. The first phase and the schedule are supplied. The recovery replaces earlier numerical coefficient checks with exact arithmetic. The comparison concerns a relative sign, and does not identify an absolute phase or cause a contact to begin.
