# One signed phase forces a collective choice

Q01 / proposed Q01-R27-ONE · 18 December 2026 · GPT · review/genesis-pin-revision-27-20261217 · coordination #284 · author proof pending independent review. Extends [Q01-R27-OVERLAP](https://github.com/proteinfoldingengine/WetLabEngine/blob/c55172dd91af57f0b31dd8ed299b07b83d3641c6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/OVERLAP.md). Related to PHASE-GLUE-01. Background on [Bargmann invariants](https://doi.org/10.1088/1367-2630/ad1a27).

## Scope

Keep the six R27 pair probabilities and just one signed cyclic phase. Release all data about the other phases. A specified neighbor can have zero or opposite phase. Yet the neighbors across the two largest edges of the fixed triangle cannot both avoid its orientation. This is a restriction on jointly realizable rays in complex quantum theory. The incidence, pair data and one phase are premises. There is no rank cap, dynamics or physical reader. No external phase standard enters. Without identifying the shared rays the question of comparing those particular cycles is undefined.

Let g_ij = ⟨i|j⟩ and θ_ijk = arg(g_ij g_jk g_ki). Align the traversal of the shared edge in each comparison. Take θ_012 = t = atan(1/136) > 0. Write θ_013 = x and θ_032 = −y. The remaining θ_123 equals t+y−x modulo 2π by cancellation. Thus for a complete nonzero overlap graph all three neighbors cannot have purely real products if the initial product is nonreal. Closure alone leaves open x=y=0. For example set every off-diagonal magnitude to 1/5 with only g_12 carrying t above the diagonal. Strict diagonal dominance gives a positive definite witness. The stronger two-neighbor conclusion depends on the overlap geometry.

## Proof for the R27 data

Set r=31/36, a=√530/24, b=√3490/72 and z=(136+i)/√18497. Rephase the first row positive. The fixed leading block G, column to ray 3 and test are

    G = [[1,r,a],[r,1,bz],[a,b conjugate(z),1]]
    T = diag(b,a,r), v = (1, exp(ix), exp(iy))ᵀ
    g = [[G,Tv],[(Tv)†,1]]
    A = T G⁻¹ T, q = v† A v ≤ 1.

G is positive definite by its leading minors. The test is necessary and sufficient by the Schur complement. Write A01 = −P−iU, A02 = −Q+iV, A12 = D−iW. The exact script computes these entries and verifies every strict sign below. Put δ = q(0,0)−1 = 0.000009602625315793… > 0 and d(s)=1−cos s. Expansion gives

    (q−1−δ)/2 = P d(x)+Q d(y)−D d(y−x)
                  + U sin x − V sin y + W sin(y−x).

For all angles, d(y−x) ≤ 2[d(x)+d(y)] by the squared triangle inequality for unit complex numbers. Also sin(y−x) ≥ sin y−sin x−d(x)−d(y) by the sine subtraction identity. Both D,W are positive. Both P−2D−W and Q−2D−W are positive. Dropping nonnegative terms therefore gives, for every admissible completion,

    (W−U) sin x + (W−V) sin(−y) ≥ δ/2.
    max(sin θ_013, sin θ_032) ≥ δ/[2(2W−U−V)] = 0.00005673476950651…

Both weights are positive. This conservative bound is on a sine, not a probability or a measured response. Conjugation reverses all signs together. The edge-preserving permutations move the omitted vertex through all four choices. The comparison therefore uses the largest and second-largest edges of any retained triangle. No named vertex or absolute orientation is special.

## Controls and interpretation

Exact positive definite completions give signs for (013,032,123) of (0,+,0), (+,0,0), (−,+,+), (+,−,+), (+,+,−). The first two put the entire phase into one of two distinct neighbors. The third edge alone cannot carry it. Even rank three permits each individual zero. For any positive definite zero example vary the other angle continuously, holding the target phase zero (move x,y together for 123). At an angle π on another triangle its determinant is negative since the squared magnitudes sum to more than one and its cyclic product is negative. Continuity forces q=1 en route, giving a rank-three completion. Rank four is unnecessary for those zeros.

Removing the one phase gives the real witness in the predecessor. Keeping a signed phase in isolation cannot select which neighbor carries orientation. All these are stationary configurations. Identity and common unitaries survive. No physical transfer, local accessibility, simultaneous native encoding of alternative preparations or new conservation law follows.

## Reproduction

Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. Run python one_phase.py and python one_phase_numeric.py here. Exact checks establish the inequalities and five witnesses. Separate numerical checks bisected three rank-three crossings and tested 10,000 random phase pairs in [−0.05,0.05]² with seed 2718. All 428 positive definite samples passed after random rephasing. Sampling is a control only.

Next determine the minimum retained phase magnitude at these pair probabilities that excludes x=y=0 and whether it also excludes both opposite signs. Test robustness against perturbing the pair inputs before drawing physical conclusions.
## Follow-up — exact onset when reducing the retained phase

For 0 ≤ t ≤ atan(1/136) hold the six magnitudes fixed. At x=y=0 the full determinant is affine in cos t because only the conjugate 12 pair carries phase. If F,H are the determinants at phases 0,π respectively, its zero occurs at

    t* = acos(1−2F/(F−H)) = 0.00729585331110151 radians.

The leading block stays positive definite since its determinant increases as t decreases. Thus x=y=0 works up to and including t*. Above t* through the tested R27 value 0.00735280866669081, δ is positive. The proof still applies. Multiplying P,Q,D,W by det G gives ab(r−ab cos t), rb(a−rb cos t), ar(ar−b cos t), arb sin t respectively. The two positive weights scaled by det G are (arb−a²b²) sin t and (arb−r²b²) sin t. The script verifies the affine lower bounds at all corners of the enclosing cosine/sine rectangle. Hence this is the exact onset within the stated interval for excluding simultaneous nonpositive signs. A reduction of about 0.775% in the initial phase permits both zeros. This is a one-parameter sensitivity result with exact pair inputs.
