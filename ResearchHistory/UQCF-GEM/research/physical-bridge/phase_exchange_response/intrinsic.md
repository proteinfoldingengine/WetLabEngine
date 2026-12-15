# Does the information determine a generator?

Conditional negative result for the inherited weak-writer model. Reproduce with OPENBLAS_NUM_THREADS=1 python intrinsic.py in this folder. The replay imports the corrected raw preparation in relational.py, which executes the pinned paired module. The equations below establish the scope. Numerical checks are controls.

## 1. A state can define a flow without changing itself

For a finite density operator ρ, require a state-only Hermitian prescription to obey H(UρU†)=U H(ρ) U† for every basis change. Every independent unitary on each eigenspace fixes ρ. Thus H is scalar on each eigenspace and [H,ρ]=0. Its Hamiltonian state derivative vanishes. This does not cover extra local algebras, external references or dissipative prescriptions. An arbitrary scalar offset is physically irrelevant.

Example: on the occupied support the conventional modular Hamiltonian K=−log ρ is finite. The corrected focused token-pointer-carrier state has two positive eigenvalues about 0.12462 and 0.87538. The commutator with a unit-norm transition between those eigenvectors has norm 1.94938, yet [K,ρ]=0. On the support this generates a nontrivial transformation of observables. Calling the parameter physical time requires interpretation, as in [Connes and Rovelli's thermal time hypothesis](https://arxiv.org/abs/gr-qc/9406019). No logarithm of the zero eigenvalues is used.

## 2. Two inherited projectors provide nonzero candidates but no required motion

Let V be the intact isometry and B=|v_q> tensor I the token embedding. On token and pointer set P=VV† and Q=BB†. A spectator C is retained. The [overlap calculation](persistence.md) gives B†PB=K_q²/9 with eigenvalues c=2/9 parallel to q and 1/18 perpendicular. Write E_c for the corresponding input projector, R=I−P, and L_c=R B E_c B† R/(1−c). The two L_c are orthogonal projectors. N=I−P−Σ L_c projects outside span(range P, range Q).

Consider any Hermitian expression in the unital algebra of P and Q fixing the intact writer pointwise throughout evolution (remove a scalar phase). Then HP=PH=0, hence H=RHR. In a compressed word, alternating P and Q reduces to powers of B†PB between RB and B†R. Thus exactly

    H = h₁ L₁ + h₂ L₂ + h₀ N,

where indices 1,2 refer to the two c values. Conversely these projectors are spectral functions of RQR within R. Candidates R and RQR are different, nonzero and require no stated endpoint. Neither selection nor normalization follows from the pair. Even N is a nonzero operator stationary on the entire resolved input.

For a resolved input supported in Q, let w_c be the weight in B E_c B†. The probability outside Q after a dimensionless parameter s is

    Σ_c 4 w_c c(1−c) sin²(s h_c / 2).

Within each sector the initial vector splits into orthogonal P and R pieces of squared lengths c and 1−c. Only the latter receives a phase. Projection back and summation gives the formula, including for arbitrary spectator correlations. The parameter tests possible motions and does not assume a physical clock.

**Quiet-history constraint.** For one common expression with fixed coefficients across q, the archived in-plane quiet q=x has both weights positive (36/41 and 5/41). Preserving its resolved-token certainty throughout forces h₁=h₂=0. The result is then stationary on every resolved input, including the active focus. Even requiring certainty at just one common endpoint forces both phases to equal one there. The statement requires token retention, stronger than merely preserving a single carrier probability. It excludes separate q-dependent coefficients chosen from additional data.

## 3. A stronger range obstruction for the archived exchanges

Even dropping intact quietness, the algebra of P,Q leaves their joint span invariant. The same holds after adding all operations on C alone and the full resolved density ρ itself as a matrix generator, since ρ is supported on Q tensor C. All these operators commute with N tensor I_C. So do their sums, products, commutators, exponentials and spectral functions. Any channel with Kraus operators in the same algebra preserves zero outside weight. An equivalent symmetry proof uses the reflection I−2N on token and pointer. Any prescription covariant under all unitaries preserving these data, including this reflection, must commute with it. This argument does not give that symmetry to prescriptions with extra pointer-only or record-only operators, a tensor identification inside the pair, or the full writer tensor as an independent input.

In the equal focus, each single [matching or differing exchange](necessity.md) has active probability 1/33. Its populated unit line g is orthogonal to P and its token contraction B†g is parallel to the remaining axis u with squared norm 1/6. Since u is perpendicular to q, the squared projection onto the joint span is (1/6)/(1−1/18)=3/17. A reflection adds minus twice the occupied exchange amplitude. The initial state has no outside weight. Consequently the target outside probability is

    4 × (1/33) × (1−3/17) = 56/561 ≈ 0.09982175.

The same number lower-bounds the trace distance to either full target from any output confined to the span, by the binary test N tensor I. It is a probability gap, not an observed rate. A reduced carrier-only target is a different task.

## Boundary

The inherited data do support mathematical generators. The state alone cannot move itself by a fully covariant Hamiltonian prescription. The tested relational algebra cannot reach either exact joint exchange. The prior construction used a richer shared operator/carrier identification. The next issue is which symmetries survive when that inherited identification and actual accessible local operations are included, and whether any source law excludes the zero generator. No physical time, autonomous occurrence or universal impossibility claim follows.
