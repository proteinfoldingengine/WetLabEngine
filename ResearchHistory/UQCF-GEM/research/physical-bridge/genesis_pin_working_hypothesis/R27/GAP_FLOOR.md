# A continuous R27 family from the exact minimum overlap

The retained level 3844 has a singular point at the exact omitted overlap 3136. We construct a continuous family from this point through every omitted level in [3136,3138]. The [checker](gap_floor.py) verifies the identities and rational bounds with SymPy.

Write C(z) = (1+iz)/(1−iz) and L(x,y) = |64+3x+5y|². Use phase pairs A = (1,1), B = (C(a),−C(b)), X = (iC(p),C(q)), Y = B/X with componentwise division. This selects witnesses only. Since L is unchanged by conjugation, the five retained levels follow from L(B) = 3844, L(X) = 4770 and L(X/B) = 3490.

Take 0 ≤ t ≤ 1/40, 0 ≤ s ≤ 1/5. Set

    a = −stR,  b = −st,  p = −tP,  q = −t,
    D = 177−128s²t²,  E = 207+177t²,  J = 15−320t,  K = 15+320t,
    R = 335/(15+√(225+335D)),  P = 2K/(E+√(E²+4t²JK)).

The first two level conditions follow by clearing positive denominators and using DR²+30R = 335 and t²JP²+EP = K. For the third, X/B = (iC(tU),−C(−tV)) with

    U = (sR−P)/(1+sRPt²),  V = (1−s)/(1+st²).

The residual L(X/B)−3490 is 4tH/((1+t²U²)(1+t²V²)), where

    H = −177U + 15V + 320tV² − 207t²UV² + t²U²(320tV²−15V).

For each t there is exactly one s in the stated rectangle with H = 0. Indeed 5/4 < R < 4/3 and 0 < P ≤ 1/9, so |U| < 1/3 and 0 < V ≤ 1. The partial derivatives obey H_U ≤ −177+30t²/3 < 0 and H_V ≥ 15−414t²/3−15t²/9 > 0. As s increases, sR increases and so does U, while V decreases. Thus H strictly decreases. At s = 0 we have U = −P, V = 1 and H ≥ 15−15t²/9 > 0. At s = 1/5 we have U > 1/8, V ≤ 4/5 and H ≤ −177/8+12+8(4/5)² < 0. The unique root varies continuously by compactness and continuity, including at t = 0.

Initially Y/X = (−1,−1), giving 3136. At t = 1/40 the second component of Y/X is −C(w), with

    w = t(2−s(1−t²))/(1−t²+2st²) ≥ 9/200.

The first component has real part at least −1. Thus L(Y/X) ≥ (56+10w²/(1+w²))² ≥ 3136+1120w²/(1+w²) > 3138. Continuity fills the whole interval. No time or selection rule enters.
