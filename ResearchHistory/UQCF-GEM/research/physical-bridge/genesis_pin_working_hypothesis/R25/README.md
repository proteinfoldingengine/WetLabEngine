# Revision 25 evidence and reproduction guide

Aaron Spradlin, UQCF-GEM research program, December 15, 2026

The primary hypothesis concerns how quantum informational relationships acquire distinguishable consequences while preserving global quantum information. The Genesis Pin is a subsidiary hypothesis about the elementary dependency. This supplement documents conditional checks of those ideas. The contacts, preparation choices and access to the readout are supplied in the examples. Independent scientific review of Revision 25 is pending.

The [previous manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/78aecd3afff70921a4129a8ec7a4bf487cc9e199/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md) retains its original wording. Its [reproduction packet](../R24/README.md) supplies the eight source replays and exact controls. The [review addendum](ADDENDUM.md) is a historical document from before adoption of Revision 25. Its title and status describe that earlier stage. The [four receiver sources](receiver_sources.md) preserve the discussion bodies behind notes 87–90. They came from one GitHub account. No independent R25 verdict follows from those posts.

## Focused and distributed inputs

The [source for note 72](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/always_on.md) supplies the simultaneous generator, signed runs, initial resolution and final read. We reconstructed it using the [original writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/paired.py#L20-L62) and [corrected preparation](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/relational.py#L32-L50). G projects onto the antisymmetric combination of the two exchange coordinates. Q selects token units ux and xu with pointer z. Both generators leave the old carrier alone.

For the two fixed Hamiltonians H = G ± Q, set Y₀ to the initial joint state and compute Yⱼ = −i[H,Yⱼ₋₁]/j. Subtract the two series, trace to the pointer, then apply the real tag-3 effect. Its x,u block has entries 1/4, 1/6, 1/6, 1/9 in row order. The first nonzero powers are as follows.

| Resolved preparation | Joint | Pointer | Tag 3 | Leading tag-3 difference |
|---|---:|---:|---:|---:|
| (z+x)/√2 | 2 | 3 | 4 | −s⁴/1980 |
| (z+x+u)/√3 | 1 | 1 | 2 | 131s²/26244 |
| Uniform complex rays weighted by the Born density | 1 | 2 | 2 | 17s²/34020 |

The first line reproduces the focused result. The other two probe its scope. The last line averages the unnormalized output states after resolution. It differs from evolving the intact writer. The code verifies the coefficients numerically using four Gauss nodes per simplex coordinate and five phase values per relative angle. The Born-weighted matrix is polynomial of degree at most four each in q and its conjugate. The phase grid removes all nonconstant harmonics. The remaining integrand is a polynomial of degree at most four in the squared amplitudes before the simplex Jacobian. Orders are local Taylor orders in the supplied evolution parameter.

For R = qq†, the token is vec(6R−I)/(3√3). Its selected weight is (8/3)|qₓ|²|qᵤ|². For all coordinates nonzero, this lies strictly between zero and one. Since the original reduced input is positive on the x,u plane, the filter (I+R)/√2 gives positive z weight. The selected and unselected token sectors then have a nonzero off-diagonal block at pointer z. Exact initial commutation with Q is confined to a set of probability zero under this continuous law.

The stronger statement in the [addendum, section 2](ADDENDUM.md#2-exact-extent-of-the-initial-silence-obstruction) holds for a fixed Hermitian term on this token and pointer, the stated full input family, and exact joint commutation on a positive-measure set. The earlier carrier vectors n,z are independent and all four raw entries are nonzero. Each dyad between resolved columns must therefore commute with the term. Real analyticity and positive Born density extend the identity, and continuity fixes a common eigenvalue on their span. The missing direction and rank calculation show why the fixed exchange then commutes with that term. This reasoning does not apply to approximate quietness, a silent outcome, a specially supported input law or a coupling to the old carrier.

## The populated receiver

The [addendum, section 1](ADDENDUM.md#1-a-response-without-an-initially-silent-receiver) distinguishes the sign of an incoming phase under fixed evolution. Its successful output channel is independent of that phase even as the event frequency changes. T alone can give sign contrast. Neither the joint term in H nor its necessity follows from the sign contrast. Here P is the writer range, T the traceless token sector and D = T(I−P). These differ from Q and G above. The two experiments use different inputs and observables.

## A four-preparation test

This is a new illustrative calculation for Revision 25. The aim is to test whether changing one relationship alters a specified receiver’s ability to distinguish a second one. No partner choice or activation law is inferred. Use the same nine-dimensional token, three-dimensional pointer, intact isometry V and click amplitude D as in the preceding section. Use a maximally entangled pointer and untouched three-level reference.

In the chosen matrix-unit basis let A project onto the three antisymmetric token matrices and B onto the five symmetric traceless matrices. Include the pointer identity in both projectors. The scalar token sector is C = I−A−B and T = A+B. The transpose convention and this decomposition are supplied. Weighting the writer blocks gives

    V†AV = a I,   V†BV = b I,   V†CV = c I,
    a = 1/24,     b = 5/72,     c = 8/9.

Prepare the token with U = C + exp(iα) A + exp(iβ) B. This is reversible. Each UV is an isometry. The marginal of the token is scalar on the traceless sector and therefore unchanged. The pointer plus reference marginal is unchanged because the rotation acts only on the token. For either α, the two preparations β = ±π/2 have the same global inner product c+a−b = 31/36. This checks the amount of the global distinction before the common read.

Write m = c + a exp(iα) + b exp(iβ). Since V†UV = m I, the successful amplitude is DUV = [(exp(iα)−m) A + (exp(iβ)−m) B]V. Orthogonality gives

    p(α,β) = a |exp(iα)−m|² + b |exp(iβ)−m|².

| First phase α | β = +π/2 | β = −π/2 | Total variation for click and no click |
|---|---:|---:|---:|
| 0 | 2815/23328 | 2815/23328 | 0 |
| π/2 | 128/729 | 2303/11664 | 85/3888 |

For a binary output the total variation distance equals the absolute click-probability difference. Both outcomes have positive probability in every arm. The first phase changes which distinction the binary read can expose. A particular outcome never becomes newly possible. Other outputs may distinguish the preparations even when this flag cannot.

A coherent completion of the read can be specified with orthogonal outcome registers and amplitudes D and √(I−D†D). Their squared operators sum to the identity. Keeping the entire coherent output gives an isometry, including for inputs entangled with a spectator. This demonstrates compatibility with global preservation in a model. Turning the flag into a classical result and ignoring other registers makes only a restricted output available. No mechanism that realizes the completion or chooses the phases has been derived.

## Reproduction

Run with Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0, with assertions enabled. The local checks below require no network access or repository clone.

| Command | Recorded output | Scope |
|---|---|---|
| `python Genesis_Pin_R24_Checks.py` | [review_run.txt](review_run.txt) | Reconstruction of onset, decoder, Fourier coefficients and modular rank checks |
| `python verify_addendum.py` | [verify_addendum.txt](verify_addendum.txt) | Exact rank and channel and phase checks |
| `python four_arm.py` | [four_arm.txt](four_arm.txt) | Exact symbolic four-preparation test with a fixed binary readout |

For the earlier eight calculations, use the [R24 manifest](../R24/inputs.json) and the [R24 runner](../R24/replay.py). The [R25 replay log](replay.txt) records the repeat. All 24 input objects were hash checked. The filter's baseline is the output recorded in R24. The seven other baselines are from the upstream investigations. Success of a replay checks consistency of calculations under the supplied assumptions. Physical implementation and external review are separate questions.
