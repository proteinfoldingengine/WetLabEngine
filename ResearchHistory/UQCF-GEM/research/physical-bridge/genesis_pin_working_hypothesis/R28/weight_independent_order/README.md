# What is independent of weighting?

F16/Q02-R28-WEIGHT-INDEPENDENT-ORDER · 27 December 2026 Phoenix · working §5.10.9 companion to [195]

**Answer.** The supplied relationships rank the alternatives unambiguously if each comparison uses the same third alternatives. Full weighted averages and even the probabilities of the leading direction can realize every ranking. Nevertheless a complete spectral description always retains a difference. There is a four-level hierarchy for every positive weighting, and a single construction based on the order itself works across all weights for each realization.

## Domain and distinctions

Use precisely the five distinct unit rays ψ_i and projectors P_i in [350–352] of [working R28](https://github.com/proteinfoldingengine/WetLabEngine/blob/1a1df53b0d68c851eac8b47e4c490e7f13c22bc5/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5108-can-relationships-determine-configurations-and-order-without-subsystems). Work on their occupied complex span. All phases and occupied dimensions are allowed unless a particular realization is specified. The symmetric table W_ij=Tr(P_i P_j) has diagonal 1, W_ha=4/5, W_hy=1/2, W_ay=2/5, W_bz=1/9 and the other six unordered entries 1/3. The letters identify roles for the proof. All conclusions transform with the labels.

Take arbitrary **strictly positive** weights w_i of sum 1, since common scaling is immaterial. The frame operator F=Σ_i w_i P_i is positive definite on the occupied span. These are mathematical probes. No one w is made a preparation law. Distinguish w from the independent relative test parameter u in ‖P_i−uP_j‖₁ and from the probabilities p_i of a sector. D is half trace norm at u=1. No chosen tensor factors, additional physical states, dynamics, measurement, access or clock enter.

## 1. Exactly which comparison survives?

For i and j, use the other three alternatives as shared references. The advantage of i in average squared trace distance is

**Σ_{k≠i,j} w_k (W_jk−W_ik) / Σ_{k≠i,j} w_k.**

This is nonnegative for every positive weighting exactly when each W_ik ≤ W_jk. Necessity follows by concentrating arbitrarily close to a violating witness, sufficiency term by term. Among these comparisons at least one strict coordinate gives strict advantage at every positive weighting. This argument works for any strictly increasing function of distance, and at every u>0 since ‖P_i−uP_k‖₁²=(1+u)²−4uW_ik. Thus the §5.10.8 preorder is precisely the order on which all positive common-witness averages agree. Transitivity follows by chaining external comparisons and W_ij ≤ W_il ≤ W_jl for the missing witness j when comparing i to l through j.

The table gives **{b,z} ≻ y ≻ a ≻ h**. Nine strict comparisons and one tie survive. For a over h the margin comes solely from y. Setting w_y=0 can erase it. With nonnegative weights, only the weak inequalities are assured when a denominator is nonzero.

**Changing the comparison changes the answer.** Suppose each candidate omits only itself, using r_i=Σ_{k≠i} w_k W_ik / Σ_{k≠i} w_k, with lower better. Put c=W_ij. Each average now lies between its own common-witness mean and c. We have r_i≤r_j for every positive w iff W_ik≤c≤W_jk for every shared k. To see necessity, hold the ratios on common k fixed and vary the unnormalized weights on j and i independently. One average approaches its common mean while the other approaches c. Concentration on k proves the two inequalities. The converse follows by averaging. Strictness requires some strict coordinate. Exactly six strict comparisons survive, each of b,z over each of h,a,y. This change of comparison is a diagnostic convention.

## 2. Every order occurs for two weighted summaries

### First moments over all five alternatives

The spectral profile μ_i(λ)=Tr(P_i E_λ) uses the whole eigenspaces E_λ of F. Its first moment m_i=(Ww)_i satisfies

**m_i−m_j = (1−W_ij)(w_i−w_j) + Σ_{k≠i,j} w_k(W_ik−W_jk).**

The first term can overwhelm the shared evidence. For h versus a the difference is (w_h−w_a)/5+w_y/10. Starting with unit weights before normalizing, changing only a's weight from 1 to 3/2 to 2 gives a positive difference, a tie, then a negative difference.

Exactly W(4,10,12,21,21)ᵀ=32·1. The positive leading minors of W (also W>I/10 by §5.10.8) make W invertible. Thus w₀=(4,10,12,21,21)/68 is the unique normalized complete tie, m_i=8/17. For any real vector r recording desired ordered classes, normalize W⁻¹(1+εr) to sum one. All entries remain positive for sufficiently small ε>0 and the moments have the requested order. This holds for **every realization**. All 541 ordered partitions of five alternatives occur, including 120 strict rankings. If the weights respect the b,z exchange, precisely the 75 weak orders of four classes remain possible. Indeed W and its inverse commute with that exchange. The counts follow by inserting the next symbol in a block or as a new block, with its position specified.

### Probabilities along the leading direction

A stronger failure occurs on a **single fixed realization**. Use [351]'s real Gram matrix G_ij=√W_ij with the positive square root taken separately for each entry. Its h,a,y principal block has leading minors 1, 1/5, 1/10. Its Schur complement has eigenvalues 2/3 and 4/3−2n with n=(13−4√5−2√2)/3<2/3, hence G is positive definite. Let Ψ have these five independent unit columns in the sense Ψ*Ψ=G.

Write r=2/√5, s=1/√2 and c=1/√3, so G_ay=rs. Put

- H=(1−rs)/(1+s), Y=H+r,
- X=((1−c)H+(r−c)+(s−c)Y)/(4/3−2c),
- x=(H,1,Y,X,X)ᵀ.

Every entry is positive. The first three entries of Gx agree because H+sY=1 and H+r=Y. The choice of X makes the other two agree as well. Normalize x to weights w. Then Gw=t·1 with t>c>1/2 from the **h row**, whose entries are at least c with some strictly larger. Consequently v=Ψw/√t has norm one, Fv=tv, and every p_i=|⟨ψ_i,v⟩|²=t. This is a unique simple majority direction, yet its binary comparison is silent on every pair. No degeneracy or omitted alternative is responsible.

In fact let A=1+εr′ encode any order and set B=G⁻¹A. For sufficiently small ε>0 both are entrywise positive. With Z=Σ_i B_i/A_i, set w_i=B_i/(A_i Z). Then FΨB=ΨB/Z, and the corresponding probabilities are A_i²/(AᵀB). By continuity from the tie, 1/Z>1/2 and every p_i>1/√3. All 541 weak orders occur, or all 75 respecting the exchange. Here the two constructions use **separately chosen** weights. No claim is made about arbitrary joint orders at a single w.

Only the first step needs to collapse at the tie. Near it, the leading vector has positive coefficients on five independent rays, hence lies outside every pair span. After projection onto its complement every two residuals are independent. This makes the block distance strictly larger than the binary distance by the rank-two formula in §5.10.8. Block representatives share more than 1/√3 times the leading projector, so their distance is below 1−1/√3<1/√5, the smallest full distance. Thus at the tie there are exactly three levels in this chain for every pair. At any nearby strict ranking all ten pairs have four.

## 3. Can all the complete spectral profiles collapse?

**No.** At occupied dimension five, inverse moments already give ⟨ψ_i,F⁻¹ψ_i⟩=1/w_i since Ψ is square invertible. In that case even two profiles cannot coincide across strict common-witness classes. Equality would require equal weights as well as equal first moments, contradicting the formula in §2. The following argument rules out a complete collapse in every dimension.

Assume all profiles coincide. The first moments force w=w₀ and Tr(F²)=8/17 by summing w_i m_i. On a spectral block of multiplicity m the common probability must be mλ, by taking its weighted average. In particular every inverse moment equals the occupied dimension d. Let V have columns √w_i ψ_i. Then VV*=F and K=V*F⁻¹V is an orthogonal projection with diagonal d w_i. Its b entry bounds d≤68/21<4. Also W>0 is the Hilbert–Schmidt Gram matrix of five independent projectors, hence d²≥5. We must have d=3.

The b,z principal minor of I−K gives

**|⟨ψ_b,F⁻¹ψ_z⟩| ≤ (1−3w_b)/w_b = 5/21.**

List λ₁,λ₂,λ₃ with multiplicity. We can write ⟨ψ_b,ψ_z⟩=Σ_k λ_k u_k and ⟨ψ_b,F⁻¹ψ_z⟩=Σ_k u_k with |u_k|=1. For a simple block the product of the two component magnitudes is λ. For a block of multiplicity m≥2, the block inner product divided by λ has modulus at most m by Cauchy–Schwarz. Every complex number in the disk of radius 2 is a sum of two unit phases by symmetric angles. For radius 3 subtract a unit phase along the given number, choosing any at zero, and use the radius-2 case. This treats degeneracies without choosing extra physical directions.

Write S=Σ_k u_k, δ=|S|≤5/21, e=Σ_{i<j}λ_iλ_j=9/34 and v_k=λ_iλ_j for the other two indices. Since v_k=λ_k²−λ_k+e≥1/68, we have |Σ_k v_k u_k|≤δ/68+e−3/68=(15+δ)/68. Expanding the square with 2 Re(conj(u_i)u_j)=|S−u_k|²−2 gives

**W_bz = 7/34 + eδ² − 2 Re(conj(S) Σ_k v_k u_k) ≥ (7+8δ²−15δ)/34 ≥ 856/7497.**

The quadratic decreases through 5/21. This lower bound exceeds the required 1/9 by exactly 23/7497. Contradiction. Thus some spectral block has nonconstant probabilities for every positive w and every realization. We have not proved four distinct full profiles at every rank.

## 4. A four-level consequence for the weighted frame

This is a further analytical corollary of the noncollapse proof. No numerical sampling underwrites it. For **each** spectral block P with nonconstant p_i=Tr(PP_i), put Q=I−P. Use the same four simultaneous descriptions as in §5.10.8, allowing either sector to have repeated dimension.

1. Retain normalization only.
2. Retain the two weights on P and Q.
3. Retain both full diagonal blocks PP_iP and QP_iQ.
4. Retain the whole P_i, including coherences.

Each coarser description is obtained by a common trace-preserving restriction. Binary weights can equivalently be represented by uniform states within their respective blocks scaled by those weights. Positive trace-preserving restrictions contract the trace norm of Hermitian differences, by applying positivity to the positive and negative parts. Strict gain for one u excludes reverse simulation on that pair.

**One pair gives the first two strict gains at u=1.** We need different p_i,p_j and independent projected vectors in at least one block. Indeed an indefinite rank-two difference inside that block has trace norm strictly exceeding the absolute trace. Suppose no such pair exists. In a block of dimension at least two the nonzero projections span it, so two independent projections have equal p and every other nonzero projection is independent of at least one of those two. All rays meeting that block therefore have the same p. Since p varies, at least one ray is wholly in the other block. If both blocks have dimension at least two the same reasoning makes all rays meeting that second block lie entirely inside it, contradicting nonorthogonality. If the other block has rank one it contains just one of our distinct rays wholly, and its squared overlap with every other ray is constant. No row of W has constant off-diagonal entries. This proves existence.

**The last gain is strict except possibly at one relative test weight.** On the pair span L, X(u)=P_i−uP_j has one positive and one negative eigenvalue for u>0. Equality of the full and block trace norms requires the two projected sign eigenvectors to be orthogonal in each block, including zero projections. This follows from the triangle inequality applied to the two rank-one terms in each block, with equality exactly for orthogonal supports, or by the rank-two norm formula. Thus the compression of P to L commutes with X(u). Equality at two different u would force it to commute with both nonorthogonal distinct rank-one projectors, hence be scalar on L, contradicting p_i≠p_j. The first two inequalities persist in a neighborhood of 1 by continuity. All three gains are therefore simultaneously strict for some common test weight arbitrarily close to 1. This is the all-weight comparison order, with no particular physical prior chosen. The same pair or sector need not be selected by the proof as w varies.

## 5. One reference that works for all weights

The order in §1 supplies a unique last alternative h. Take P=P_h instead of computing a weighted leading direction. Compare a against b or z. Here p_a=4/5 and p_b=p_z=1/3. The binary distance is g=7/15. The two block representatives share at least P/3, so their distance B is at most 2/3 while D=√(2/3).

Let L project onto span(h,a). Write T=P_h+P_a+3P_b+3P_z, using the coefficients solely for the following bound. Then Tr T=8, Tr T²=158/5 by W. Cauchy–Schwarz gives Tr((I−L)T)≥8−√(316/5)>1/20. For at least one j in {b,z}, the squared loss ℓ_j=‖(I−L)ψ_j‖² exceeds 1/120. With Q=I−P the determinant of the two-vector Gram of Qψ_a,Qψ_j is Δ=(1−p_a)ℓ_j>1/600 by orthogonal projection. Diagonalizing the residual difference gives B=(g+√(g²+4Δ))/2. Thus B−g=Δ/B≥Δ. For this same pair, simultaneously at all positive frame weightings, the three trace-distance gains at u=1 are

**7/15, greater than 1/600, and at least √(2/3)−2/3.**

The choice between b and z may depend on the realization. It is unnecessary to break their tie. The factors of three in the auxiliary estimate are proof coefficients only. Neither the descriptions nor h use those coefficients.

## Interpretation and verification

The all-witness rule specifies what is being compared. Comparing the same third alternatives is essential. The order identifies h without a weighting rule. A majority sector in a weighted sum solves a different problem. We have no uniqueness theorem for what nature compares. Identity preserves every relationship and every simultaneous description, so no event or chronology follows.

[Scope](SCOPE.md) 68b6a138d4049d878a78a94be8eb388f81b05f8d extended at fbe597a49b33285a1aa2b859e6190c72e89a49d4 before the [initial source freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/3eb4e248b6aa48e06cb3d25fee31e5165b268bbb). The first exact program used a slow symbolic simplification. A separate timed diagnostic stopped at 35 seconds after a [trace at 12 seconds](FIRST_DIAGNOSTIC.txt). Clearing common positive denominators at 55ff94a51ca568a5556c4484eb2448f83c683efd speeds it up. [Both initial runs](FIRST_RUNS.txt) failed a real error in the entrywise check. The b row contains the z entry 1/3 below 1/√3. The h row proves the needed lower bound on the common value, corrected before replay at 0a78998bfe31bca215147124aa730699cbb9e84e. The numerical source, domain and tolerances stayed fixed.

Run `python exact.py && python flat_numeric.py` with assertions enabled. Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. [Exact checks](exact.py) enumerate ordered partitions recursively. The [numerical implementation](flat_numeric.py) reconstructs W from [350] and enumerates surjective label vectors independently. Two passes and a fresh retrieval matched the [491-byte transcript](REPLAY.txt), SHA-256 `c42279a2baf409b15c05d176d552cc4d17d130c26fec865685f4ebfe235fead2`. These finite tests check identities, examples and bounds. General statements rest on the arguments above. For background see [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), chapters 1–3. No priority, adoption or numbered closure claim.
