# Full-V null commutation threshold: fixed carrier versus dilation (FVNT)

28 December 2026 UTC · F16/Q02-R28-FULL-V-NULL-COMMUTATION-THRESHOLD · prospective reservation [8157056573](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8157056573). Dependencies: [NSCR frozen proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/cff80bedef819138313cf37d5281ee486231dd8f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/null_support_context_robustness/README.md), [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8155523963); distinct observer [NFPA handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8156370643), provisional. Scope: exact analytic comparison and small symbolic fixtures only.

## Supplied and derived

Use precisely NSCR's finite complex QM, V=A⊕H, dim H=2, fixed pair b,z, common R projections √q r, strict residual Gram, S=span(b,z), K=span(r)⊕H, u=Q_N r/√d, d=||Q_N r||² in (0,1), η=√[d(1−d)], singleton R_j=|a_j><a_j| in A, c_j=|<a_j,r>|². Maximal positive null effect E is required to annihilate S and fix u (derived in NSCR from zero false positives and saturation of hypothetical restriction probability 2qd). No physical split, occurrence, extra physical state, operation or receiver is inferred; embeddings are hypothetical mathematical tests, exactly as in NSCR. Each C_j is a positive contraction. Full-V calibration cost is ||L† C_j L−R_j||op. We ask the minimum error allowing all [C_j,E]=0, not nonzero commutator minimax.

## Theorem 1: exact fixed-V threshold

First require L=I_V (or V reduces E and compression of C commutes with E|V). Put P=1_{\{1\}}(E). P u=u, P S=0. If [C_j,E]=0, then [C_j,P]=0 by finite spectral calculus, hence (I−P)(C_j−R_j)P=−(I−P)R_jP. For p_j=||P a_j||²,
 
||C_j−R_j||op ≥ ||(I−P)R_jP||op = √[p_j(1−p_j)].

Because the component of a_j on K is <r,a_j>r, its mass on u is c_j d and mass on S is c_j(1−d). Therefore c_j d ≤ p_j ≤ 1−c_j(1−d), including arbitrary rotation on the unoccupied complement. Concavity of p(1−p) yields the sharp lower bound

δ_j² ≥ min{c_j d(1−c_j d), c_j(1−d)[1−c_j(1−d)]} = c_j m(1−c_j m), m=min(d,1−d).

The second equality follows by subtracting endpoint expressions, whose difference is c_j(1−c_j)(1−2d). If d≤1/2 use E=P_u on V; otherwise E=I−P_S. Both are maximal null effects (fix u and annihilate S). For every j choose C_j=E R_j E+(I−E)R_j(I−E). This positive contraction commutes with E and its calibration error is exactly the off-diagonal block norm. The same E attains every singleton floor simultaneously, including any unequal c_j. At d=1/2 both choices attain; c_j=0 gives zero and c_j=1 yields η. Squared fixed-V threshold exceeds K-only squared threshold c_j²d(1−d) by c_j m(1−c_j)>0 for 0<c_j<1. No joint completeness constraint beyond separate positive singleton contractions is assumed. Relabeling, swapping b,z and covariant transport preserve d,c_j and the result.

## Theorem 2: the fixed-V threshold does NOT extend to arbitrary formal embeddings

The attempted extension fails because P need not reduce LV. Under NSCR's original arbitrary isometry and compressed calibration, E reduces LK but may not reduce LV. The universal K-only bound c_jη remains necessary, and Theorem 1 is an attainable upper bound. Here is an exact strict improvement using only one additional *formal* dimension.

In V=span(u,s,y,t) orthonormal, take r=(u+s)/√2, w=(u−s)/√2, A=span(r,t), H=span(w,y), b=(s+y)/√2, z=(s−y)/√2. Then q=1/4, g=0, d=1/2, S=span(s,y), strict Gram holds. The two singleton rays a_±=(r±t)/√2 have c_±=1/2. Fixed-V threshold √3/4; K-only floor 1/4.

Formal D=span(u,s,y,t_1,t_0). Isometry L fixes u,s,y and sends t→(t_1+t_0)/√2. E=P_u+P_{t_1}; it fixes Lu, annihilates LS and attains the maximum 2qd=1/4 with either target. For each sign, C_± is zero on y and has, on both (u,t_1) and (s,t_0), the identical real 2×2 block
  [[1/3, ±1/√6], [±1/√6, 1/2]].
Each block is positive of rank one with eigenvalues 0,5/6. Both C_± commute exactly with E. Further C_+ + C_- ≤ I_D (diagonal 2/3 on u,s, 1 on t_1,t_0, zero on y); they can be effects in the same mathematical POVM, with complement. No assertion that the sum equals a sharp lift of R.

On V, C_± compress to the same diagonal 1/3,1/3,0,1/2 on u,s,y,t and cross entries ±1/√12 with t from u,s. Compared to R_±, the antisymmetric vector (u−s)/√2 has difference eigenvalue 1/3. On span((u+s)/√2,t), the difference block is [[−1/6, ±(1/√6−1/2)], [±(1/√6−1/2),0]], norm ≤ 1/6 + (1/2−1/√6) < 1/3 since 1/√6>1/3. Both squared costs are exactly 1/9, strictly below fixed-V 3/16; both are above the K-only 1/16. Thus even simultaneous commuting context effects can beat the fixed-V threshold under compressed calibration, without changing the target pair, its geometry, or the rule. The formal dimension is supplied as a comparison class, not a physical state. No full-W realization is asserted. A separate mathematical requirement LV reduce E restores Theorem 1: compressing [C,E]=0 then gives [L†CL,L†EL]=0.

The exact *arbitrary-dilation* optimum is not determined; neither the fixed-V threshold nor the K-only floor is claimed sharp there. A stronger joint constraint L†(Σ C_j)L=R or exact context sharpness is outside this improvement. As NSCR shows, exact full-V calibration (zero error) is incompatible for c_j>0. Removing maximality permits scaling E toward zero, defeating a universal positive maximal-witness threshold.

## Prior-access comparison

NFPA's distinct alias shows the lossless maximal null flag cannot tell attenuation k=0 from pure phase k=i (or ±i), even with every classical lossless refinement; separate phase-sensitive effects can distinguish those hypothetical alternatives. This theorem shows that the compatibility/calibration cost of that *same* maximal null witness depends on whether the whole fixed mathematical carrier is preserved as a reducing subspace or only its compression is calibrated. An admissible formal embedding defeats an inference of the stronger fixed-V cost where only compression is justified. Neither the carrier test nor the phase-sensitive diagnostic authenticates a previous read: the very same stationary never-read whole matches every static relationship and hypothetical test. Earlier actual access, physical change, and initiation remain open, global information is not destroyed by any asserted operation (none asserted).

Falsifiers: fixed-V counterexample below the bound; failure of simultaneous pinching attainment; a failure in the explicit positive dilation or its exact compression; or an independently justified occurrence-binding principle excluding the stationary rival. Next: sharp arbitrary-dilation threshold with fixed singleton completeness if independently justified, and whether any admissible evidence of actual exercise—not diagnostic capability—excludes never-access. Independent review pending.
