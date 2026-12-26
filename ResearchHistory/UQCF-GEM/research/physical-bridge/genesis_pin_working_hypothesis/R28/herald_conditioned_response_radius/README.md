# Sharp receiver benchmark at fixed heralding rates

F16/Q02-R28-HERALD-CONDITIONED-RESPONSE-RADIUS · conditional finite quantum theorem. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/ce92cbf4d2cc0232715716367d60d9d13a2bb552) · [Signed predecessor](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8083871200) · [Frozen predecessor](https://github.com/proteinfoldingengine/WetLabEngine/tree/2504b4c3c5becafbcff4d9800be9419d2dd49cae/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/receiver_response_radius).

## Statement

Use the four unlabeled eigenstates of two orthogonal qubit axes and the same selective measure-and-prepare branch, with the same equal average of the four normalized matching probabilities as in the response-radius theorem. Let q_i+ and q_i- be the four measured acceptance probabilities, assumed positive and taken in the same genuine qubit population. Let H be the joint expectation set of the two fixed calibrated binary receiver observables. Define m=(q_1+ + q_1-)/2 and b_i=(q_i+−q_i-)/(2m).

The rates are feasible if and only if both basis means equal m, |b|≤1, and m(1+|b|)≤1. At feasible rates define D=diag(1/(1−b_i²)) and

    G_0 = (1−|b|²) D (I−bbᵀ) D.
    r_G(H) = min_c max_h∈H sqrt((h−c)ᵀ G (h−c)).

The sharp upper bound on the balanced measure-and-prepare score over all compatible branches is 1/2+r_{G_0}(H)/4. An unobserved third Bloch component of the acceptance operator is unnecessary to attain this maximum. If that component is independently known as z, use G_z=(1−|b|²−z²) D (I−bbᵀ) D instead, within the corresponding operator-feasibility domain. Positive acceptances imply |b_i|<1, so the diagonal entries of D remain finite even when |b|=1.

## Proof

The acceptance operator A=T†(I)=m(I+s·σ) obeys 0≤A≤I. Taking expectations in the probes gives the equal-mean requirement and identifies the two tested components b of s. The trace-nonincreasing condition is m(1+|s|)≤1 and positivity requires |s|≤1. Both are weakest at the unmeasured component z=0. Conversely that choice realizes every feasible rate pattern on a measure-and-prepare branch, for example with a fixed prepared state.

For invertible A, any compatible measure-and-prepare branch can be filtered by A^{-1/2} into a measure-and-prepare channel of unit acceptance. Conversely a filtered qubit POVM N_k gives original effects M_k=A^{1/2}N_k A^{1/2}, summing to A. Given accepted input i±, the filtered conditional state is A^{1/2}P_i± A^{1/2}/q_i±. Half the difference of the two normalized Bloch vectors for each basis gives the columns of V. The pinned two-basis filter identity gives VᵀV=G_z, since the tested components of s are b and |s|²=|b|²+z².

For this fixed filter the response-radius proof applies to the transformed set VH. Let p_k,u_k be weights and input Bloch vectors of the filtered POVM so Σ p_k u_k=0. Its balanced score obeys

    4F = 2 + Σ_k p_k u_k·V(h_k−c) ≤ 2 + max_h ||V(h−c)||.

Minimize over c. The enclosing disk lives in the image plane, so centering there is sufficient. For positive radius choose contact points Vh_k with positive convex weights averaging to the center, and let u_k be their centered unit directions. At most three contacts suffice. N_k=p_k(I+u_k·σ) and M_k as above attain the bound with the specified rates. A point response set admits a fixed-output optimum. If A has rank one, all its positive effects are multiples of A, the normalized output is constant, and the score is exactly 1/2, consistent with G_z=0.

As z varies over feasible values, the positive semidefinite matrices G_z differ only by the scalar 1−|b|²−z². Therefore the largest possible score is attained at z=0. The known-z formula has the same attaining construction.

## Controls and scope

When both acceptance biases vanish and z is unknown, G_0=I and the previous circular benchmark returns. For the previous triangle with vertices (±3/5,0),(0,4/5), fixed acceptance (4/5,1/5,1/2,1/2) gives b=(3/5,0). The filtered metric is realized by (x,y)↦(x,4y/5). The transformed circumcenter is (0,31/800), the radius is 481/800, and the contact weights are (481/1024,481/1024,31/512). The exact attainable score is 2081/3200, below the unconstrained 21/32 by 19/3200. Direct probabilities are in the replay. A genuine unmeasured component z=1/5 leaves these four rates unchanged and strictly contracts the radius. Thus rates identify a sharp worst-case certificate without identifying the underlying acceptance operator.

The exact verifier includes infeasible rates with individually valid probabilities and equal basis means, unequal means, sign and axis relabeling, the rank-one boundary, and the original unbiased control. All are finite rational diagnostic calculations, not empirical events. No device is presumed to operate intrinsically. This gives a stronger conditional witness from data a matched experiment could already collect. The historical optical summaries still need accepted and attempted counts for genuine single-photon inputs in a common sector and the calibrated two-effect response set. A score above the bound rejects the stated measure-and-prepare account only under those conditions. It does not establish source retention, global preservation, or physical initiation.
