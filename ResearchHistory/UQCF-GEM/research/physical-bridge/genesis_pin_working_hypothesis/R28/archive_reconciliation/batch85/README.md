# Batch 85 · How much can a receiver guarantee with one fixed test?

[RD-8 derivation, row 2811](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/rd8_correction_review/DERIVATION.md) · [Historical acceptance, row 2810](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/rd8_correction_review/ACCEPTANCE.md) · [Replay](check.py)

## What the correction changed

For inputs in order o,p,u,v the desired value is the total weight on p and u. The supplied isometry maps p and u to the same system label p. The other two labels stay distinct. On the complementary system let p leave 0 and u,v,o all leave 1 in an orthonormal basis. The four joint columns are orthogonal. The two tested overlaps p–v and p–o vanish, yet u and v leave identical records. Moving one fifth of the input weight from v to u changes the desired value by 1/5 and leaves the complete complementary record fixed. For exact readout on the whole simplex the spans of the two classes of receiver supports must be orthogonal. A positive effect returning one on a state is identity on its support, and returning zero puts that support in its kernel. Conversely the projector onto the positive span works.

## Quantitative follow-up

For each label j let τⱼ be its state on the supplied receiver. Use one effect M between zero and identity. Let a be the smallest positive-class response and b the largest negative-class response. Define D as the maximum of a−b over effects, and e as the minimum of max(1−a,b). These extrema exist in finite dimension. The latter is exactly worst absolute error over all input mixtures by linearity and testing the vertices.

**(1−D)/2 ≤ e ≤ (1−D)/(2−D).** Both endpoints are sharp at every D in [0,1].

The two errors sum to at least 1−D, proving the lower bound. Take a contrast maximizer with errors x=1−a and y=b. If x≥y, mix its effect with identity with probability (x−y)/(1+x−y). The two new errors equal x/(1+x−y). At fixed sum s=1−D this is x/(1+2x−s), nondecreasing in x since s≤1. It is at most s/(1+s). If y>x mix with zero instead, interchanging x and y. This uses all effects, including randomized tests.

For the lower endpoint let every positive label give a classical bit with probability (1+D)/2 of one and every negative label probability (1−D)/2. Reading the bit attains the bound. For the upper endpoint take probabilities D and 0. In both models the largest contrast is D because any effect on diagonal states is just two response probabilities m₀,m₁ and contrast is D(m₁−m₀). In the second model the false positive is m₀ and the miss is at least (1−D)(1−m₀). Equalizing these with m₁=1 gives the upper endpoint. At D=1/2 the errors are 1/4 and 1/3. The greatest possible gap at fixed D is (3−2√2)/2, attained at D=2−√2 by differentiation.

Both constructions fit the supplied atom images. Purify each bit distribution using an inaccessible orthogonal label for each pair (j,bit), then append the required system output. Distinct labels ensure orthogonal joint columns. The receiver sees only the bit. This does not claim attainability on the full complement with those purifying labels accessible.

The result separates guaranteed contrast from accurate calibration. It presumes the classes, receiver, states and readout access. No physical initiation or novelty claim follows.
