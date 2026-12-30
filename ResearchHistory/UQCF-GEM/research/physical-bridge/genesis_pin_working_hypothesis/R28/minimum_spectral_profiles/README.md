# Five alternatives can have just two complete spectral profiles

F16/Q02-R28-MINIMUM-SPECTRAL-PROFILES · 27 December 2026 Phoenix · working §5.10.10, companion to [195]

**Sharp answer.** Over all strictly positive weightings and complex realizations of the same five-ray table, the minimum is **two**. At occupied dimensions 3, 4 and 5 the respective minima are **2, 2 and 4**. This counts distinct distributions across eigenspaces. It does not count eigenvalues or levels of description.

## 1. Precisely what is fixed

Take [350–352] and [working §5.10.9](https://github.com/proteinfoldingengine/WetLabEngine/blob/c70a83e2cf180477fe7c398e5a4811dbc9dbb19d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5109-which-ordering-survives-every-positive-weighting). The five pure rays h,a,y,b,z have rank-one projectors P_i and squared overlaps W_ij=Tr(P_i P_j). W is symmetric with diagonal 1, ha=4/5, hy=1/2, ay=2/5, bz=1/9 and all six cross entries 1/3. Work on their occupied complex span, of dimension d. For one common weight vector w_i>0 summing to 1 set F=Σ w_i P_i. Each profile is the probability list μ_i(λ)=Tr(P_i E_λ), indexed by distinct eigenvalues of F with their **whole** spectral projectors. Equal profiles mean identical probabilities at each named eigenvalue. The list determines every moment ⟨ψ_i,F^kψ_i⟩. Conversely moments from k=0 through d−1 determine the list by Vandermonde inversion on the distinct eigenvalues. A common change of scale in F preserves these equalities.

## 2. Why one is impossible

This is the [previous obstruction, §3](https://github.com/proteinfoldingengine/WetLabEngine/blob/dc2e4852d55dd53972f314bcaa2866b34fefde93/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weight_independent_order/README.md), [independently challenged](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8128854410). Here are the steps needed for this minimum.

1. If all profiles agree then Ww is constant. Since det W=128/675 and W(4,10,12,21,21)ᵀ=32·1, necessarily w=(4,10,12,21,21)/68 and Tr F²=8/17. A block of multiplicity m has common probability mλ by weighted averaging. Hence each inverse moment is d. The columns of V are √w_i ψ_i. The projection K=V*F⁻¹V has diagonal d w_i, so d≤68/21. Independence of the five projectors follows from det W≠0 and forces d²≥5. Thus d=3.
2. The b,z principal minor of I−K gives |⟨ψ_b,F⁻¹ψ_z⟩|≤5/21. List the three eigenvalues with multiplicity. Write ⟨ψ_b,ψ_z⟩=Σ λ_k u_k and ⟨ψ_b,F⁻¹ψ_z⟩=Σ u_k with |u_k|=1. A simple block contributes one phase after division by λ. A multiple block contributes a complex number of modulus at most m by Cauchy–Schwarz. Every point in the radius-two disk is a sum of two unit phases. For radius three first subtract one unit phase pointing along the number, arbitrary at zero. The same phases work for both sums within each block.
3. Put S=Σu_k, δ=|S|≤5/21, e=Σ_{i<j}λ_iλ_j=9/34. The complementary product v_k=λ_iλ_j=λ_k²−λ_k+e≥1/68, so |Σv_k u_k|≤(15+δ)/68 by extracting 1/68 from all three terms. Expand with 2 Re(conj(u_i)u_j)=|S−u_k|²−2. This gives W_bz=7/34+eδ²−2 Re(conj(S)Σv_k u_k) ≥ (7+8δ²−15δ)/34 ≥ 856/7497. The quadratic decreases on the allowed interval. This exceeds 1/9 by 23/7497, a contradiction.

## 3. Exact witnesses in dimensions three and four

Use orthonormal coordinates e₀,e₁,e₂ and, only in dimension four, e₃. Set

- p=(13+√65)/26, s=(13−√65)/12, so ps=1/3, p(1−p)=2/13 and 1/3<s<1/2.
- (c_h,c_a,c_y)=(1,(7+3i√39)/20,(−5−i√39)/8).
- ψ_j=√p e₀+√(1−p)c_j e₁ for j=h,a,y.

All c_j have modulus one, and **2c_h+5c_a+6c_y=0**. The real parts of conj(c_i)c_j for ha,hy,ay are 7/20, −5/8, −19/20. Hence 1−2p(1−p)(1−Re(conj(c_i)c_j)) gives exactly 4/5, 1/2, 2/5.

For b,z take the plus and minus signs respectively.

- **Dimension three.** Put u=2/(9s), v=1−s−u>0 since s(1−s)>2/9. Set ψ_±=√s e₀+(√v ± i√u)e₂. The two unit vectors have squared overlap 1−4su=1/9.
- **Dimension four.** Set ψ_±=√s e₀+√(2/3−s)e₂ ± e₃/√3. Their inner product is 1/3, and they are unit vectors.

Every cross overlap squared is ps=1/3. In each case h,a span the first plane, while the residuals of b,z span the remaining coordinates. These are exact occupied dimensions.

Choose **w=(2,5,6,t,t)/(13+2t) for any t>0**. The phase cancellation makes e₁ a separate invariant line of F. Therefore each spectral projector E is block diagonal across that line and its complement, including at repeated eigenvalues (E is a polynomial in F). Each of h,a,y has the same probability p E₀₀+(1−p)E₁₁. In dimension three F is real, so conjugate b,z have identical probabilities. In dimension four the sign flip of e₃ preserves F and exchanges b,z. Thus at most two profiles occur. Section 2 forces exactly two, with classes **{h,a,y} and {b,z}**.

For a transparent check at t=1, first moments are 29/45 and 49/135. In general their difference is (42−4t)/(9(13+2t)). Even at **t=21/2**, where all five first moments equal 8/17, the profiles differ. As a separate check, the exact second moments (h minus b) at that tie differ by

- d=3, −33/2312+149√65/30056,
- d=4, −33/2312+29√65/6936.

Each difference is nonzero. These checks use the diagonal of G D G D G divided by (13+2t)² for G=Ψ*Ψ and D=diag(2,5,6,t,t). Changing just the first unnormalized weight from 2 to 3 at t=1 breaks the h,a,y tie already at first order.

## 4. Why full rank changes the answer

At d=5, V is invertible so K=I. Equal profiles force equal inverse moments 1/w_i and 1/w_j, thus equal weights. In the difference of first moments the two self terms then cancel. For any pair except b,z, the three common columns of W have a consistent weak inequality with at least one strict entry, by direct inspection. Their strictly positive weighted sum cannot tie. At least four profiles remain.

For attainment, use [351]'s real Gram matrix G_ij=√W_ij entry by entry, with equal weights. Its first three leading minors are 1, 1/5, 1/10. The remaining Schur complement has eigenvalues 2/3 and 4/3−2n, where n=(13−4√5−2√2)/3<2/3. Thus G is positive definite. The permutation exchanging b,z preserves G and so defines a unitary on the span preserving F. This gives exactly four profiles. Five vectors span at most five dimensions and §2's projector independence excludes d<3.

## 5. Interpretation and audit

Four common-witness ranks can coexist with only two spectral profiles. Two distinct questions are involved. The rank compares each pair against the same other three alternatives. The profile measures how a ray is distributed across eigenspaces of a single weighted sum. The example merges three strictly ordered alternatives. It leaves all ten pairwise overlaps unchanged. There is no conflict with the equal-weight result or with four nested descriptions in §5.10.9. The family is a witness for a minimum, without a unique physical weighting or record. The identity remains feasible. No event, clock, interaction, measurement or receiver is derived. A next question is whether a two-profile realization can also split b and z or avoid the coplanar triple.

[Scope](SCOPE.md) at 123b2542c62d0aa5ad3871ba32fb64568e24b0dd preceded exploration. The exact and diagnostic programs were [frozen](https://github.com/proteinfoldingengine/WetLabEngine/commit/0c50824207120fc0fa8263e336c71d2b5558a051) before execution. Run `python -I exact.py && python -I eigenspaces.py` with assertions on (Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5). Both first passes matched the [531-byte transcript](REPLAY.txt), SHA-256 c09ddaa8e36da584f63c8998e8ae49ae5187e608c50c9f598568a0fcac909bce. The [symbolic program](exact.py) checks the Gram moments for variable t. The [separate diagnostic](eigenspaces.py) reconstructs phases from a triangle and directly groups eigenspaces at tolerance 10⁻⁹, with four positive t values, a perturbation and a repeated-eigenvalue control. The universal arguments are analytical. No stochastic verification, tolerances in the proof or numerical inference of equality.

Exploratory disclosure. A two-class moment search on the two familiar fixed frames did not supply the witness. An exploratory script initially mixed a symbolic value and a Boolean and was corrected to use an integer indicator. Seed 2712 angular searches sampled a restricted phase range and produced approximate candidates only. A separate rank-three coordinate fit (seed 404) suggested another partition. A rank-four phase-Gram least-squares fit (seed 100, at most 80 starts per split, 300 evaluations per start), following a weight-ratio scan, suggested coplanar h,a,y with identical projections of b,z. The exact construction above follows by closing the triangle with sides 2,5,6. No other partition or classification is inferred from the explorations. Neither verifier failed. No numbered-stage closure or adoption.
