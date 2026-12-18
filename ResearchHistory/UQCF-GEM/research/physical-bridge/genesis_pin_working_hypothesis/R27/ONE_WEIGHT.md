# One sector weight and two levels of phase preservation

F16 / Q01-R27-ONE-WEIGHT (proposed) · 18 December 2026 · GPT · review/genesis-pin-revision-27-20261217 · coordination PR #284. Conditional mathematical results, author checks only. [Removal controls](https://github.com/proteinfoldingengine/WetLabEngine/blob/69413c18d8724c124e8dae428bdab4ddab6edd70/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/RELEASE.md) · [three-marginal exclusion](EMBEDDING.md) · [cyclic invariant background](https://doi.org/10.1088/1367-2630/ad1a27).

## Test and outcome

Keep the R27 sector map, mixed logical input and free orientations. Let the first three token marginals have reference weights (u,v,w)=(64,3,5)/72 in scalar S, antisymmetric A, symmetric traceless B sectors. On the initial ray k retain only the reference weight of sector l. Keep the complete reference weights on the other two rays. These are three alternative initial preparations of the same encoding. No time, interaction, selection, measurement or response is postulated. This tests one exact real number, not a binary bit or an arbitrary function of the state.

Use the reference rays with amplitudes √(u,v,w) multiplied componentwise by (1,1,1), (1,1,−1), (1,i,1), (1,i,−1). Put a=√4770/72, b=√3490/72, r=62/72. The fourth token target is A0=12(b²+r²−2br·23/√530), B0=72(a−b)²/20.

| Global data | No weight on k | One of S,A,B on k | All weights on k |
|---|---|---|---|
| Six overlap magnitudes and signed 012 cycle only | feasible | feasible in all nine (k,l) tests | excluded |
| Full reference complex Gram up to ray rephasing | feasible | excluded in all nine tests | excluded |

Outer columns follow from the linked predecessors. The middle column is new. Two sector weights fix the third by normalization. Thus the required number of retained sector populations on k for this exclusion is two under the first premise and one under the second. The second fixes extra cyclic phases involving ray 3. No spatial axis is fixed by either premise. The comparison does not prove which individual extra phase suffices. The same common unitary preserves all complex inner products. Neither row forces a transformation.

## Freely varying fourth-ray phases

[Search](one_weight_search.py) generates numerical starting points. [Certificate](one_weight.py) uses six coordinate phases (first coordinate real on each ray, first fully retained vector real) and one angle splitting the residual norm of k across the two free sectors. The seven real equations are six squared overlap matches and Im(g01 g12 g20)=155/31104. Its real part is checked positive throughout the box, hence fixed by the magnitudes. For eight cases use 45-digit interval arithmetic on a radius 10⁻⁹ box about each listed seed. With F the residual, J the Jacobian, Y a fixed numerical inverse at the center c, the test is

    ||Y F(c)||∞ / radius + sup ||I−Y J||∞ < 1.

The maximum upper bound was below 0.000138. Thus x ↦ x−Y F(x) is a contraction into the same box and Y is invertible. The exact root exists conditional on correct interval evaluation. No near-zero search residual is used as proof.

### Direct construction for k=2, l=B

Keep rays 0 and 1 as given. Set L=(a+b)/2. Choose complex m with |m|²=v A0 and |L−m|²=u(1−A0−B0). The cosine required by the triangle is inside (−1,1). Set

    d=((L−m)/√u, m/√v, (b−a)/(2√w)).

This normalized vector has the desired weights and overlaps b,a with rays 0,1. Keep ray 2's B amplitude and its projection on h=(√u,√v,0)/√(u+v). Vary only its phase along e=(−√v,√u,0)/√(u+v). This preserves the entire first triple Gram. Its overlap with d traces a circle with

    center = (u−iv)L/(u+v)+(b−a)/2
    radius² = [2uv/(u+v)] [1−B0−L²/(u+v)].

The attainable magnitude interval [0.702001469104…, 0.861347138700…] strictly contains r=0.861111111111…. This case needs no nonsingular Jacobian.

## Exact full-Gram exclusion

[Elimination](one_weight_full.py) scales every vector by √72. Write G for the scaled reference Gram. It fixes q3=q1+q2−q0 since the squared norm of the difference vanishes. The retained sector has the same scaled weight W on rays 0,1,2. Rephase that coordinate commonly, so its amplitudes are √W times z=(1,M,N,M+N−1) with M,N unit complex. Neither M nor N can be −1. For A,B the target weight is below W whereas that case has |z3|≥1. For S the triangle inequality on the residual 01 or 02 entry fails since its magnitude would exceed 8.

Set M=(1+is)/(1−is), N=(1+it)/(1−it). Three necessary polynomial equations follow after clearing denominators for finite real s,t.

1. p is the determinant of the residual 012 Gram after subtracting W conjugate(zi) zj from Gij. It vanishes because only two coordinates remain.
2. f sets W |z3|² to the scaled target for that sector.
3. q uses the two fully retained initial rays i,j and ray 3. For their residual two coordinates let Xn,Yn be the known scaled weights. With R the residual Gram, form Dmn=|Rmn|²−Xm Xn−Ym Yn. This is twice a real planar Gram of coordinate cross products. Its diagonal equals 2Xm Ym. Thus q=det D vanishes.

Eliminating t gives gcd(Res_t(p,f),Res_t(p,q)) = s²+1 in all nine cases over the exact field Q(√18497). This has no real root. Every possible full-Gram solution would have to provide one. The program prints sector index first and released ray index second.

## Reproduction and limits

Python 3.12.16, SymPy 1.14, mpmath 1.3, NumPy 2.3.5, SciPy 1.17. Run python one_weight.py and python one_weight_full.py without optimization. Optional search with OPENBLAS_NUM_THREADS=1 python one_weight_search.py uses seed 2722. Branches found by search can vary. The certificates contain their own seeds. The analytical circle test supersedes the nearly singular search in that case. Independent replay remains pending. No experimental or universal minimum-information claim follows.

Next retain one additional signed cycle at a time with the single local weight. Compare which cycles exclude the target and whether the role follows incidence rather than labeling. In the fixed three-sector space, rank constraints can eliminate phases implicitly, so count independent inputs separately.