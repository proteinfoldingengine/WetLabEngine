# A quadratic dual excludes both free phases at the two-moment benchmark

F16/Q02-R28-COMPLEX-MOMENT-DUAL · 26 December 2026. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/64d605795e60219ef1016ebbca927c1fb8c94cb7) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8104843636) · [ref312 proof](https://github.com/proteinfoldingengine/WetLabEngine/commit/e40f638b42729e31379096124c2bb0c74320a8b0) · [ref312 exact review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8103697423). Finite conditional mathematical obstruction; independent review pending.

## Claim

At v=851/2048 of the same calibrated five-ray Gram chart, retain the other eight overlaps and the original quadratic and cubic trace targets. Allow both h–y and z–y entries arbitrary complex values. Every PSD completion that matches the quadratic trace exceeds the initial cubic trace by more than 33/1000. This holds for every possible occupied rank. Accordingly no all-arc solution can traverse this prescribed benchmark while keeping both traces. This strengthens ref312 by removing its real-second-edge condition. No optimizer convergence, phase mesh or rank restriction enters the certificate.

## Proof

Order the four fixed rays h,z,a,b first, and y last. Write the Gram matrix as G=(B,g;g†,1). B is the fixed Hermitian 4×4 block, g=(x,a) with x=(G_hy,G_zy) free in C² and a the fixed two anchor entries. The original block B0 differs only in the anchor pair, whose complex magnitude is the same: its value is (1+8i)/9, and the benchmark value is (1+d+i(8−dκ))/9, where d=(16κ−2)/(1+κ²). Direct expansion gives squared magnitude 65/81 in both cases. Let g0 be the original fixed column. Then Tr(G²)=Tr(B²)+1+2g†g and Tr(G³)=Tr(B³)+1+3g†g+3g†Bg. Quadratic retention fixes x†x=s, where s=|G_hy(initial)|²+|G_zy(initial)|². Cubic retention would require g†Bg=τ, with τ=g0†B0 g0+(Tr(B0³)−Tr(B³))/3. The verifier computes τ directly from the original block and column.

Sylvester's criterion for B is verified by positive leading minors, so PSD of G requires g†C g≤1 where C=B⁻¹. Use rational multipliers λ=−137/50 and μ=36/25. For every feasible g the quantity
```
g†Bg + λ(x†x−s) + μ(g†C g−1)
```
is a lower bound on g†Bg. Put J=B+μC, H=J_xx+λI, u=J_xa a and k=a†J_aa a−λs−μ. The displayed expression equals x†Hx+2 Re(x†u)+k, whose unrestricted minimum is k−u†H⁻¹u when H>0. The latter follows by completing the square. Outward intervals certify both leading minors of H and k−u†H⁻¹u−τ>11/1000. This proves the claimed cubic gap by the trace formula, with no appeal to numerical optimization. Interval inverses use explicit adjugates. The 65-digit computation uses the exact algebraic calibration and rational multipliers. The exploratory low-dimensional dual fit was used only to select the multipliers, including a poor boundary fit before positive-margin coefficients were found.

## Controls and boundaries

Drop the cubic target: the uncorrected benchmark column g0 is feasible with the original quadratic trace. Analytically, g0=A B[:,h]+(s_y/t_z)B[:,z] with A=p−q s_y/t_z and the real normalizing residuals s_y and t_z from ref312. Its norm as a Gram extension is A²+(s_y/t_z)²+2qA(s_y/t_z)=1, so it is PSD. The original aligned tuple also remains a static identity control.

Drop the quadratic target: set x to the anchor-projected center of the Schur ellipsoid while keeping a. It is strictly feasible by positive anchor residual. The verifier certifies its full cubic trace is below the target and the uncorrected benchmark's is above. Their convex Gram chord stays PSD, so an interior point matches the cubic trace exactly. Its squared column norm is strictly lower than g0's: the center norm and real cross inner product are both certified lower than ||g0||². Hence the two restrictions are jointly obstructive; either relaxed model gives a witness. Rephasing and permuting within retained/free coordinate groups transports the certificate, tested by direct matrix evaluation. A distinct symbolic script expands both trace identities and checks the Hermitian square completion.

The supplied inputs are the finite quantum Gram model, benchmark, calibrated fixed overlaps and exact initial trace targets. The result does not supply a receiver, physically accessible comparison, intrinsic reference, physical initiation, or actual transition. These two scalar moments are weaker than preserving the complete Gram data. Strongest next test: at this benchmark free one additional overlap, preferably one supplying the anchor coupling, and seek a certified relaxation witness or a larger obstruction. This separates a need for another comparison from a phase restriction on the original two.

Run `python3 verify.py` and `python3 independent.py`. REPLAY.txt and checksums are included.
