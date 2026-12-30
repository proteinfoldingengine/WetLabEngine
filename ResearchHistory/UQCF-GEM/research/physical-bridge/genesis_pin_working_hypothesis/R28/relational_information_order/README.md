# What is ordered when no subsystems are given?

F16/Q02-R28-RELATIONAL-INFORMATION-ORDER · 27 December 2026 Phoenix · Working R28 §5.10.8 · companion to [195]

**Result.** The two complementary states in §5.10.7 lose their intermediate levels when stripped of the tensor division and tested by individually intrinsic sharp descriptions. The five existing alternatives in [350–352] do much more. Their overlap table orders four classes of alternatives and forces four strictly ordered descriptions even for one and the same pair in each realization. These two counts answer different questions. There is no proof of a unique ordering rule or of events happening.

## What is being compared

Work on the finite complex span of the supplied alternatives. An intrinsic construction here commutes with changes of basis and relabelings. None of the constructions uses the phase of a representative vector. They also respect simultaneous conjugation. A sharp description is restriction to a unital complex *-subalgebra, represented on the original space by the trace-preserving Hilbert–Schmidt projection. This tests which expectations are retained. A sector derived in this way is a direct sum decomposition, with no independently prescribed tensor factors. Neither restriction nor comparison is a physical operation in the model.

We use D(X,Y) = ‖X−Y‖₁/2. A single mathematical channel taking all finer representatives to the coarser ones implies ‖X−uY‖₁ cannot increase for any pair and u≥0. Indeed a positive trace-preserving map takes the positive and negative parts to positive operators of equal respective traces, and the triangle inequality gives the bound. A strict gain at u=1 therefore excludes even a reverse channel on that pair. We use explicit forward maps, without assuming an equivalence between binary norm tests and joint simulation in general.

## 1. What is lost with the tensor division

Let R be any rank-two projection on dimension eight, T=I−R. Keep precisely σ=R/2 and ρ=T/6 from §5.10.7. Every individually specified algebra A must be invariant as a set under U(2)×U(6) acting on the two blocks. Uniqueness of orthogonal projection makes E_A(R) commute with that group. Block phases kill off-diagonal entries and rotations within each block force E_A(R)=aR+bT. If a=b, trace fixes a=1/4 and both restricted states are I/8. Otherwise R=(E_A(R)−bI)/(a−b) belongs to A, so the states are retained exactly. Hence the only distances are 0 and 1, both attained. A countable invariant collection also has every member fixed, since a connected group's orbit in the metric space of algebra projections cannot be countable unless a singleton.

The scope matters. All lines inside R together form an invariant continuum with binary distance 1/2 per line. The pair singles out no such line. Arbitrary noisy channels lie outside the sharp-description claim. If an oblique ray L already accompanies R, the supports X of RLR and Y of TLT are individually determined rank-one projections. The successive partitions {I}, {Y,I−Y}, {X,Y,I−X−Y}, {X,Y,R−X,T−Y} give distances 0, 1/6, 1/2 and 1 by summing absolute probability differences. This holds even for Tr(RL)=1/4, when L itself is silent. L is extra data in this control. We do not add it to the bare pair.

## 2. What the alternatives themselves determine

Take the five unit rays of [350–352], with P_i their projectors and W_ij=Tr(P_i P_j). The complete table has diagonal 1, W_ha=4/5, W_hy=1/2, W_ay=2/5, W_bz=1/9 and the other six unordered weights 1/3. The letters only identify entries for the proof. Allow every complex realization and all possible occupied dimensions.

**Comparison against all common alternatives.** Write i ≽ j when W_ik ≤ W_jk for each k distinct from both. This is exactly “at least as distinguishable from every common third ray at every relative weight”, since diagonalizing the difference on the two-ray span gives ‖P_i−uP_k‖₁²=(1+u)²−4uW_ik. The relation is reflexive. If i ≽ j ≽ l are distinct, all external tests chain, and the missing test at j follows from W_ij ≤ W_il ≤ W_jl using j ≽ l at i and i ≽ j at l. Thus this is a preorder. Strict comparison means the converse fails. It need not be total in general.

| Most distinguishable first | Total overlap s_i = Σ_j W_ij | Comparison with next class |
|---|---|---|
| b, z | 19/9 | Each beats y at h |
| y | 77/30 | Beats a at h |
| a | 43/15 | Beats h at y |
| h | 89/30 | Last |

The remaining shared comparisons are weak inequalities in the same direction, as direct substitution shows. No sum-based ranking was imposed. Each strict comparison also orders the sums. The nine strict unordered comparisons coexist with the b,z tie. Orthogonal or equiangular families tie everywhere. This order uses supplied alternatives, it does not produce five physical states from the bare pair.

**Joint simulation is a stronger demand.** No strict row comparison in this table admits a single channel sending P_i to P_j while fixing all three common alternatives. In an isometric representation, pure outputs require product images of the input vectors. The three fixed nonorthogonal rays have the same environment vector because their inner products are preserved. Hence W_ik/W_jk must have a common value for all three k. The table violates this for every strict comparison. This mathematical test assumes no actual external system.

**Derived configurations.** Set F=Σ_i P_i, the ordinary frame operator, counting each distinct ray once. This sum specifies no preparation probabilities. For the whole spectral projections Π_λ of F form the profiles μ_i(λ)=Tr(P_i Π_λ). These are the existing alternatives restricted to the algebra generated by F. They are unchanged by a basis choice within a repeated eigenvalue. The first moment is s_i, forcing at least four distinct profiles. With m distinct eigenvalues, equality of moments of orders 0 through m−1 is equivalent to equality of profiles by the Vandermonde determinant. Moment r is (G^(r+1))_ii for the vector Gram G.

Both four and five profiles are attained. Normalize each vector h=(1,0,0), a=(2,1,0), y=(1,0,1), b=(1,i,i). With z=(1,−i,−i) in [351], conjugation preserves F and exchanges b with z, forcing identical profiles. With z=(1,−i,i) in [350], the b minus z second moment is 4/15. This gives five. Accordingly W alone does not force a fifth profile or an ordering of b against z. If one compares the derived profiles by their first moments, lower first moment agrees with the all-third-ray order on this table. The tie can persist in this order even when the profiles differ.

## 3. Four descriptions from the same relationships

Write t for the largest eigenvalue of F. Since t≥s_h=89/30>5/2 and Tr F=5, the sector P with weight exceeding all the remaining weight together exists and has rank one. Equivalently P is the positive spectral support of 2F−5I. Let Q=I−P, d the occupied dimension, p_i=Tr(PP_i), q_i=1−p_i and u_i=Qψ_i for unit representatives ψ_i. The spectral projection depends on the actual rays. W certifies these results uniformly without specifying the numerical P across completions.

| Description | Retained data for an alternative | Representative |
|---|---|---|
| 0. Scalar | Normalization | I/d |
| 1. Binary | Weight on P and its complement | p_i P + q_i Q/(d−1) |
| 2. Block | Also the full residual within Q | p_i P + u_i u_i* |
| 3. Full | Also coherences between P and Q | P_i |

Deleting cross terms, replacing the Q block by its trace times Q/(d−1), and retaining only the total trace times I/d are common channels from finer to coarser. All four descriptions exist simultaneously. The first is a silent baseline, leaving three informative levels.

For any pair put g=|p_i−p_j| and δ_ij=q_i q_j−|⟨u_i,u_j⟩|²≥0. Their distances are respectively

**0, g, B=(g+√(g²+4δ_ij))/2, D=√(1−W_ij).**

Indeed the residual difference has trace p_j−p_i and product of its two eigenvalues −δ_ij, padding by zero if needed. Consequently B−g≥δ_ij since B(B−g)=δ_ij and B≤1.

### Separate witnesses with larger bounds

Because 0≤F−tP≤(5−t)Q, we have (s_i−5+t)/(2t−5) ≤ p_i ≤ s_i/t. Hence p_h−p_b>1/10. On subtracting 1/10 from the lower bound for h minus the upper bound for b, the numerator over 90t(2t−5) is 72t²−518t+950, with positive leading coefficient and negative discriminant.

For the middle gain the leading minors of W−I/10 are 9/10, 17/100, 13/125, 853/11250 and 2059/37500. Thus W>I/10. Also q_b≥77/267>1/4. Compress to the plane L spanned by the range of P and u_b. The Hilbert–Schmidt Gram of the five LP_iL has rank at most four. Its difference from W, taken as W minus the compressed Gram, is positive since compression is an orthogonal projection in operator space. On a unit vector in the compressed Gram kernel the difference exceeds 1/10, so its trace does too. The projection loss of ray i is δ_bi/q_b. Thus the trace is Σ_i [1−(1−δ_bi/q_b)²] ≤ 8 max_i δ_bi/q_b, since the b term vanishes. Some pair b,i has B−g>1/320.

Finally p_h and p_y both exceed 1/2 since their s values exceed 5/2. Their block representatives share a positive part min(p_h,p_y)P. Hence B<1/2 while D=1/√2, giving D−B>(√2−1)/2.

### One pair witnesses all three gains

Take the four cross comparisons i∈{h,a}, j∈{b,z}. We prove that **for every completion at least one of these pairs works**, without requiring a common named pair for all completions.

1. Every cross pair has g=p_i−p_j>1/16. The weaker a bound above minus the b upper bound minus 1/16 has numerator 630t²−4351t+7600 over 720t(2t−5), again positive by its discriminant.
2. Put M=max δ_ij over the four cross pairs and S=P_h+P_a+3P_b+3P_z. Tr S=8 and Tr S²=158/5. Every rank-two projection L loses Tr((I−L)S)≥8−√(316/5)>1/20 by Cauchy–Schwarz. Choose k∈{h,a} of larger q, write ℓ for the other, and take L spanning P and u_k. Since ‖P_h+P_a‖∞=1+√(4/5), q_k≥(1−√(4/5))/2>1/20. The losses for b,z are each at most 20M. If q_ℓ>0, apply the trace-distance triangle inequality to normalized residual rays k,b,ℓ, whose mutual distances are √(δ_ij/(q_i q_j)). Multiplying by √q_ℓ and squaring gives loss δ_kℓ/q_k ≤ (√(q_ℓ δ_kb/(q_k q_b))+√(δ_ℓb/q_b))² ≤4M/q_b≤16M. Zero q_ℓ gives zero loss. Thus 1/20<136M and some cross pair has B−g>1/2720.
3. Every cross pair has p_j≥1/9. For t≥3 use the increasing lower bound (t−26/9)/(2t−5). Below 3 the decreasing lower bound for h gives p_h>29/30. Then 1/√3≤√p_j+√(1−p_h) implies √p_j>1/3. Put D=√(2/3), c=√((1+D)/2), s=√((1−D)/2). Rephase to positive overlap. Write ψ_i=c e₊+s e₋ and ψ_j=s e₊+c e₋, where the orthonormal e₊,e₋ diagonalize P_i−P_j with eigenvalues ±D. Inverting gives ‖Pe₋‖≥(c/3−s)/D>0 since s/c=√3−√2<1/3. Also p_i−p_j=D(‖Pe₊‖²−‖Pe₋‖²)>0. The two block restrictions of e₊,e₋ therefore share at least ‖Pe₋‖²P. By linearity B≤D(1−‖Pe₋‖²). This proves D−B≥(c/3−s)²/D>0.

Taking the pair from step 2 gives all three strict inequalities. Any attempted reverse channel incurs maximum trace-distance error at least half the gain, by contraction and the triangle inequality.

## What this settles

There is a tensor-free witness of ordered distinguishability in existing relational data. There is no claim that this table must exist, that the constructions exhaust all intrinsic orders, that four is maximal, or that a coarse description is physically accessed. A stationary realization satisfies every inequality. Reading the descriptions in either direction changes none of the data. The identity preserves all global information, and no premise here excludes it. A strict loss of distinguishability under restriction does not demonstrate loss or evolution of the global state.

### Method and reproduction

For mathematical background see [finite frame operators, §7.2](https://faculty.sites.iastate.edu/esweber/files/inline-files/book_final.pdf#page=203) and [Watrous, The Theory of Quantum Information, chapters 1–3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The bounds above are derived here with no priority claim.

[Scope](SCOPE.md) at 4206aac0ed25dc54f1221d8b14b25516aff4210e. [Exact checks](verify.py) and [independent numerical implementation](numerical.py) frozen at a6a538f264d608545fafcb5ffe105d3765867433. Run `python verify.py && python numerical.py` with assertions enabled. Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. First execution passed, second and clean downloads reproduced the [464-byte transcript](REPLAY.txt), SHA-256 `0422dd1896085e652c44643351d72f432f5afa7bdde7c6777329e69bf0d255a3`. All 120 permutations, two exact moment examples, three numerical frames, 300 transformed realizations, six rejected numerical perturbations. These finite checks supplement the analytic proof. No numbered stage or adopted change.
