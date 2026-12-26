# A smaller exact rank-five path using one hinge fidelity

F16/Q02-R28-HINGE-FIDELITY-RELAXATION · 26 December 2026. Conditional author proof, independent review pending. Scope ec13e36be74db02a40274f50bb9f5b850900caf8; reservation 8097651226; working parent c3b127ba2e0e21f8ed2c23290290adb9c7006d5e. Uses the ref303 fixed-table arc and exact cubic maximum, and the calibrated ref304 case and signed review 8096673745. Observer41 comparison-algebra closure is separate.

## Result and supplied premises

On the calibrated five-ray example, an exact continuous pure-ray path retains the full cubic trace and nine pair fidelities between the aligned rank-three and tilted rank-four endpoints. This path temporarily decreases the hinge-to-site fidelity F01 = |<h,y>|² and has occupied rank five throughout its interior. Its peak decrease lies strictly between 0.017179003 and 0.017179004, smaller than the approximately 0.021291018 site-pair relaxation in ref304. The analogous positive real decrease of <h,z> along the same saturated arc is impossible at every interior point. These are specified geometric constructions and a restricted sign obstruction, with no global optimization, dynamics, receiver, physical occurrence or stasis exclusion.

## Baseline and hinge pivot

Use h,y,z,a,b and the ref304 chart, with y=p h+s e, z=q h+t e, a=l h+k a′, b=l h+k b′, l=1/3, k²=8/9. The fixed-table arc has u=1+8i+d(1−iκ), d=(16κ−2)/(1+κ²), on 1/8≤κ≤bR/(−bI). Its exact cubic excess is E=(2/3)d(bR+bIκ), zero at the endpoints and strictly positive inside. The established maximum is Emax=(2/3)(sqrt(65)|B|−(bR−8bI)), for B=bR+i bI. The ref304 residual factor is ρ=1−8xκ, x=|α|².

Pivot on (z,a,b). Let D_z be the determinant of their Gram. The Gram determinant of (h,z,a,b) is t² k⁴ d ρ/32. Indeed replacing z by e and the outer rays by a′,b′ gives the factors t² and k⁴. The remaining determinant is (1−|<a′,b′>|²)ρ=dρ/32, by outer fidelity and the ref304 determinant identity. This four-ray determinant is positive on the open arc, so the pivot is positive definite. The squared residual length of h off the pivot is σ=t² k⁴ d ρ/(32D_z).

The real coefficient A=p−qs/t is positive, and y=A h+(s/t)z. The pivot residual of y is therefore A times that of h. Replacing the pair overlap <h,y>=p by p−η leaves the three pivot rows to both remaining rays fixed. Their Schur block is [[σ,Aσ−η],[Aσ−η,A²σ]], of determinant η(2Aσ−η). In particular, an interior point is positive definite precisely when 0<η<2Aσ. Replacing h,z instead and pivoting on (y,a,b) gives the residual coefficient q−tp/s=−tA/s<0. The corresponding determinant is then negative for every η>0 in the open arc. This excludes that real-decrease rule, independently of the trace constraint.

## Uniform allowance and trace restoration

Let Y_a=<y,a>, Y_b=<y,b>, Z_a=<z,a>, Z_b=<z,b>. These overlaps stay fixed on the arc, while <a,b>=u/9. The full cubic trace decrease from changing a single real overlap p by −η is 6η(L−η), with L=2p+q(pq+st)+l Re(Y_a+Y_b). This follows by counting the six terms for each triple using the altered edge and the repeated-index pair contribution. Choose the continuous smaller root

    η = E/[3(L+sqrt(L²−2E/3))].

To certify a uniform interior margin, the supplied radical-axis calibration and outward-rounded interval checks establish A>.16, ρ>.29, L>1.14, Emax<.15 and bR+bI/8<.119, with k⁴=64/81 and t²=15/16. The upper bound for D_z is uniform because |u|=sqrt(65):

    D_z <= 1−65/81−|Z_a|²−|Z_b|²+2 sqrt(65)|conj(Z_b)Z_a|/9 < .17.

For every interior point the discriminant is greater than 1.09². Dividing both η and the Schur allowance by the same strictly positive d gives

    η/d < 2(.119)/[9(1.14+1.09)] < .012,
    2Aσ/d > 2(.16)(15/16)(64/81)(.29)/(32(.17)) > .012.

Hence the full Gram is positive definite across the continuum, including arbitrarily close to the aligned endpoint where the unfactored allowance vanishes. No sample establishes the positivity conclusion. At the endpoints η=0, and the exact original matrices return. The positive Gram square root is continuous on the PSD cone and yields the desired five-dimensional unit-ray realization through the rank changes. Only one squared overlap is relaxed. The total cubic is exactly the endpoint value.

The sole maximum attained by this path is p²−(p−η(Emax))², since η(E) and the fidelity decrease are strictly increasing across the relevant ranges. An outward-rounded interval audit brackets this maximum as stated. This is an explicit-path upper bound on the least departure over all paths. Joint conjugation and a common relabeling leave all conclusions intact. If the relaxed fidelity is fixed again, the ref303 positive cubic barrier returns within its fixed-table premises. If the two endpoints coincide, identity is allowed. A next test is whether phase freedom or alternative Gram paths can lower the overall optimum, and whether any operationally justified occurrence can realize these static alternatives.

**Replay qualification.** An initial interval replay hit an mpmath interval-complex conjugation compatibility error. The final verifier constructs conjugates by negating the interval imaginary component. This changes only the implementation of conjugation. The complete-cover certificate consists of the analytic inequalities above and the outward-rounded constants, not the separate direct-Gram sample checks.
