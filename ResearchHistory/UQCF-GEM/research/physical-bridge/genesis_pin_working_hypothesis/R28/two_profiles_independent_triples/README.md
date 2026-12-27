# Two complete profiles with all ten triples independent

F16/Q02-R28-TWO-PROFILES-INDEPENDENT-TRIPLES · 27 December 2026 Phoenix · working §5.10.11, companion to [195]

**Yes.** There is a realization in complex dimension three in which any three of the five rays span the whole space. Exactly two complete spectral profiles occur. The classes are **{h,a} and {y,b,z}**. In particular, even the three rays with the same profile span the entire space. The [previous lower bound](https://github.com/proteinfoldingengine/WetLabEngine/blob/2262719d07d5d1525270400afd1ee6c9fedc4dd0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#51010-what-is-the-minimum-number-of-distinct-complete-spectral-profiles) still applies under this extra restriction. Hence the restricted minimum is also two.

## 1. Question and supplied data

Fix [350–352]. For unit representatives ψ_i of h,a,y,b,z put P_i=ψ_iψ_i* and W_ij=Tr(P_i P_j). W has diagonal one, ha=4/5, hy=1/2, ay=2/5, bz=1/9 and the other six unordered entries 1/3. For one common w_i>0 with Σw_i=1, put F=Σw_i P_i. The complete profile is the list Tr(P_i E_λ) indexed by distinct eigenvalues λ of F, where E_λ projects onto the whole corresponding eigenspace. The question concerns existence over choices of weights and realizations of this one table.

## 2. Twelve real equations

In label order take the following columns r_i and divide by √n_i, with n=(1,5,2,3,3).

```text
h = (1, 0,      0)
a = (2, 1,      0)
y = (1, A+iB,   C)
b = (1, D+iE,   F₀+iG)
z = (1, H+iI₀,  J+iK)
```

F₀ and I₀ are real coordinates. The [center](center.txt) lists A,B,C,D,E,F₀,G,H,I₀,J,K,u in order as exact finite decimals. Define the unnormalized weights v and S=Σv_i by

```text
v = ((15u+2)/16, 5(13u+6)/96, (18−25u)/48, 21(2−u)/64, 21(2−u)/64)
S = 17/8 + 7u/16
Wv = (1+u,1+u,1,1,1)ᵀ.
```

Take w=v/S, L=Σ v_i r_i r_i*/n_i and q_i=‖L r_i‖²/n_i. Let p consist of the following real polynomials.

1. r_i* r_i−n_i for i=y,b,z.
2. |r_i* r_j|²−n_i n_j W_ij for the six pairs among a,y,b,z.
3. q_a−q_h, q_b−q_y and q_z−q_y.

The first two norms and the four overlaps with h are automatic. At a zero these are the prescribed unit rays and L=SF. The first moments of F are (Wv)_i/S. The second moments are q_i/S². Within each class the zeroth, first and second moments agree. If there are k≤3 distinct eigenvalues, the first k rows starting with order zero give an invertible Vandermonde matrix on those eigenvalues. Thus the probabilities for every whole eigenspace agree within each class, also for a repeated eigenvalue. The first moments of the two classes differ by u/S>9/50 in our box. This separates them exactly.

## 3. Existence with strict margins

Use the closed max-norm box of radius ρ=10⁻¹⁴ around the rational center c. The decimals specify the center of the search region. Existence follows from the bounds below. The two verification programs use rational arithmetic throughout. The following bounds suffice for a proof.

- On the box all coordinates have modulus below 2, u>21/50, each v_i>3/20, S<7/3 and u/S>9/50 by the two endpoints. Here u is about 0.4287774041.
- [Polynomial verification](exact.py) forms all fifteen geometry residuals and drops the six identities. Each component of p has degree at most 8 and sum of absolute coefficients below 100000. At c, ‖p(c)‖∞<10⁻¹⁹. The exact inverse R=Dp(c)⁻¹ has maximum absolute row sum below 1000 and ‖Rp(c)‖∞<ρ/100.
- For one monomial of total degree d≥2, the sum of the absolute second partials on this box is bounded by its absolute coefficient times d(d−1)2^(d−2). Consequently the derivative of T(x)=x−Rp(x) has induced maximum row norm at most 1000·8·7·2⁶·100000·ρ=0.003584<1/100, by integrating Dp along the segment from c. Thus ‖T(x)−c‖∞<2ρ/100. The contraction theorem gives a fixed point in the box, unique there. Invertibility of R makes it a zero of p.
- For each triple U the polynomial d_U=|det[r_i]_(i∈U)|²/∏_(i∈U)n_i has degree at most 4 and coefficient sum in absolute value below 1000. The first row is constant. The first derivative bound therefore gives d_U(x)≥d_U(c)−4·2³·1000·ρ>1/500 for **all ten triples**. The smallest of these lower bounds occurs at h,a,b (about 0.00219113). At the zero, d_U is the squared determinant of the unit columns. No triple fits in any complex plane.

[Separate interval verification](interval.py) inverts W directly, forms the raw Gram matrix G and computes q_i=(G B G B G)_ii/n_i with B=diag(v_i/n_i). Forward interval derivatives enclose Dp throughout the box. Exact elimination at c gives an inverse, ‖I−R Dp(box)‖∞<1/2 and center displacement <ρ/2. The sum of these two contributions is strictly inside the radius. Column subtraction with the scale of a restored checks all ten determinant intervals separately.

## 4. Further consequence and limits

A separate observation after the planned test is that no unitary or antiunitary permutes these rays nontrivially. The overlap row multisets force h,a,y to be fixed individually, leaving only the possible exchange of b,z. A unitary fixing the three pairwise nonorthogonal spanning rays has the same phase on each, hence is scalar on their span. An antiunitary fixing them would conjugate and preserve their cyclic product ⟨h,a⟩⟨a,y⟩⟨y,h⟩=(2+A+iB)/5. Its imaginary part B/5 is strictly below −0.08 by the center and radius, excluding that possibility. This concerns the symmetry of the realized rays. The table itself permits swapping b,z, and the example has equal weights for them.

The example disproves necessity of a dependent triple. It supplies neither a classification of all minimizing realizations nor a mechanism selecting these weights. It does not require physical change, a receiver or a time order. Identity remains possible.

## 5. Reproduction and correction record

The [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/7f566d4988adef0eba43c13bcacdce79cbf105eb/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/two_profiles_independent_triples/SCOPE.md) and [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8131746658) disclosed an earlier exploratory h,y | a,b,z fit. Its [first exact check](https://github.com/proteinfoldingengine/WetLabEngine/tree/12f359a3874cc3da823e8c8a1aa2ea77c1da49e1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/two_profiles_independent_triples/) rejected it. Two exploratory overlap equations omitted a constant. See [failure and correction](FIRST_RUN.txt). The earlier [reviewed minimum](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8131026303) used a different, exact construction. Its result is unaffected.

After correcting those two search equations, the first seed-404 pass found h,a | y,b,z. Refinement only locates the box. The [revised polynomial test](https://github.com/proteinfoldingengine/WetLabEngine/commit/d15f42311350df6d72279ba4a17d4ca46f22c9e2) and [interval test](https://github.com/proteinfoldingengine/WetLabEngine/commit/fcbff3d62a48418d7f04f36c5a4b298b769ae3c3) were frozen before execution. The new partition and determinant target were selected after exploration. No random inputs enter either verifier.

With assertions enabled, Python 3.12.16 and SymPy 1.14.0, run `python -I exact.py && python -I interval.py` from this directory. The interval program uses only the standard library. Both runs matched the [598-byte output](REPLAY.txt), SHA-256 `2f8616cbab278dfe472ceec754604447dba0df39ec728992a8cdbc538ea8d9cd`. Controls detect a zero inverse, a displaced center, dependent columns and the insufficiency of first moments. In particular, using v at u=0 on the certified rays ties all first moments while the interval test separates second moments. No numbered-stage closure or adoption.
