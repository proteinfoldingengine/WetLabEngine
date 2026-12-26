# Joint odd-product witness and a uniform binary error gap

**F16/Q02-R28-REVERSE-ERROR-WITNESS — 21 December 2026.** Exact conditional finite-QM theorem, proposed working R28 extension only. [Scope frozen before exact checker](https://github.com/proteinfoldingengine/WetLabEngine/blob/359276c35d1a24c808c4b1d82b4d6047d8daa689/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/REVERSE_ERROR_WITNESS_SCOPE.md) discloses the analytic derivation already known. [Ref230](https://github.com/proteinfoldingengine/WetLabEngine/blob/3d89c4811d42ad6c3793329c74443f1b8a1cbe45/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/REVERSE_CONDITIONAL_DISTINCTION.md), [independent disposition](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7928985841).

## Question and result

For the unchanged global isometry W from ref230 (logical dimension three, carrier C dimension three, record E dimension five), can the incompatibility of its two quiet relationships be recognized without tracking the eigenspaces of a hypothetical readout? And can arbitrarily small *approximation* evade the binary distinction threshold?

Supply standard finite-dimensional quantum mechanics, the tensor split, W, target U=[u] with orthonormal quiet z,x and active u, and the restricted mathematical scalar-effect class F=A0⊗B + A1⊗(I−B), where 0≤B≤I_E and 0≤A0,A1≤I_C. These are arbitrary complex effects (not assumed projective). Set p_s=⟨Ws|F|Ws⟩ for s=z,x and q=1−⟨Wu|F|Wu⟩, and δ=max(p_z,p_x,q). Then

    Tr(l† l n) = 1/27,
    δ ≥ 1/6561.

The ordinary operator-norm error ||W†FW−U||∞ is at least δ, so the same gap applies to that error. This is a conservative bound, not the optimal binary error (no optimization performed). The exact target can be reached using the prior three-alternative construction. This is a new quantitative constraint and a shorter exact witness, not another claim that an interaction or receiver must occur.

## 1. A cubic invariant of the two cross relations

Let n=Tr_C(|Wx><Wu|), l=Tr_C(|Wz><Wu|). With the orthonormal f0,…,f4, a=f1−f3, b=f1+f4, c=f2−f3, d=f2−f4, prior W gives n=(ac†+bd†)/6 and l=f0c†/3. In particular c†c=2, d†c=1, c†a=1, c†b=0, so Tr(l†l n)=c†(ac†+bd†)c/54=2/54=1/27. Separately Tr(n)=Tr(l)=0. The two Gram matrices of a,b and c,d each equal [[2,1],[1,2]], so n has nonzero singular values 1/2 and 1/6. l has sole singular value √2/3≤1/2. Equivalently the exact checker verifies positive semidefiniteness of I/4−n†n and I/4−l†l by all principal minors. Both norms are at most 1/2.

For any Hermitian involution J (J²=I), define t_d=(t+JtJ)/2 and t_o=(t−JtJ)/2. If n,l are both off-diagonal (n_d=l_d=0), the odd word l†l n is also odd under conjugation by J. Cyclic trace invariance forces its trace to vanish. Consequently the nonzero cubic invariant alone excludes every common binary grading, including arbitrary rotations and extending unused dimensions, without choosing a basis or the orientation of J. The exact binary support lemma of ref230 supplies the reduction from POVM to grading; section 2 below gives a robust reduction directly. This witness is sufficient for obstruction, not a universal characterization of all binary-incompatible pairs.

## 2. Quantitative reduction from arbitrary effects

Write B0=B, B1=I−B. For s=z or x let C_s=Tr_C(|Ws><Wu|), and define subnormalized pure vectors v_sj=(I_C⊗√B_j)W|s⟩ and v_uj similarly. Define p_sj=||(√A_j⊗I)v_sj||², q_j=||(√(I−A_j)⊗I)v_uj||². Then Σ_j p_sj=p_s; Σ_j q_j=q; and Σ_j||v_sj||²=Σ_j||v_uj||²=1, because W is an isometry and Σ B_j=I.

The sandwiched cross X_sj=√B_j C_s √B_j equals the partial carrier trace of |v_sj><v_uj|. Splitting the partial trace by A_j and I−A_j (cyclicity on the traced carrier) expresses it as two partial traces of rank-one cross operators. For any vectors v,w, ||Tr_C |v><w|||_1≤||v||||w||, by trace-norm duality against a record operator of norm at most one (or matrix factorization). Thus
    ||X_sj||_1 ≤ √(p_sj (||v_uj||²−q_j)) + √((||v_sj||²−p_sj)q_j).
Summing and applying ordinary scalar Cauchy–Schwarz gives
    Σ_j ||X_sj||_1 ≤ √(p_s(1−q)) + √((1−p_s)q) ≤ 2√δ.

Let P be the spectral projection of B for eigenvalues ≥1/2, Q=I−P, J=P−Q. On P, B0≥1/2; on Q, B1≥1/2. Each restricted inverse square root has norm at most √2 (the empty projection gives a zero term). Thus ||P C_s P||_1≤2||X_s0||_1 and ||Q C_s Q||_1≤2||X_s1||_1, by the trace-norm multiplication inequality. The diagonal direct sum has trace norm equal to the sum, hence
    ||n_d||_1 ≤ 4√δ,    ||l_d||_1 ≤ 4√δ.
No physical record selection or thresholding is used to implement F: P,Q are only an analytical partition of the supplied arbitrary B.

The off-diagonal parts have operator norms at most those of n,l, since each is half their difference with its unitary conjugate. Thus the odd trace Tr(l_o† l_o n_o)=0 and every full/off-diagonal norm in the following product is at most 1/2:
    l†l n − l_o†l_o n_o = l_d†l n + l_o†l_d n + l_o†l_o n_d.
Hölder and triangle inequalities bound its trace modulus by (2||l_d||_1+||n_d||_1)/4 ≤ 3√δ. Since the actual invariant is 1/27, δ≥(1/81)²=1/6561. This covers B with overlapping, complex or strictly interior supports, and all carrier effects without assumptions of rank, physical alignment, operation order or optimality. With B=I the one-alternative case is a special case. Exact impossibility follows at δ=0. Witness and inequality are unchanged by transporting the model under a complex local unitary or a record isometric extension by empty directions.

## 3. Controlled alternatives and premise audit

For n alone the ref230 involution f0↦f0, f1↦f1, f2↦−f2, f3↦−f4, f4↦−f3 makes n purely odd; l alone is odd under 2[f0]−I. The joint cubic witness is not a separate relation or a new measurement: it is a contraction of existing cross operators. The exact three-projector record construction and conditional carrier effects of ref230 give δ=0. Dropping z-quiet alone leaves binary logical diag(1/6,0,1); the simultaneous witness does not apply to that relaxed error definition. For a genuinely overlapping binary record effect B=(3P+Q)/4, taken with the merged ref230 projectors P=[f0]+[f1]+[f3−f4], Q=I−P, and their corresponding carrier effects, the three errors are (1/4,5/24,5/36), safely above the lower bound. The stationary isometry I_C⊗f0 has both crosses zero and realizes the exact local target with one alternative: information preservation alone does not imply any error cost. The globally preserved isometric encoding never becomes less globally distinguishable; the lower bound refers only to the supplied restricted access class and this specified response. Neither a generic separable/LOCC bound nor a physical instrument is inferred.

The original software evidence is already delimited by ref221 [routed closure contrast](https://github.com/proteinfoldingengine/WetLabEngine/blob/c3c4b40ee540642d2e35d1f56edb723290a124d9/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ROUTED_CLOSURE_CONTRAST.md): the caller uses G and computes but does not consume the relative closure contrast. Ref230 confirms no inherited consumer of these conditional effects. This theorem does not extend those software observations to a physical occurrence. It narrows the conditional distinction: even without exact target precision, an admissible two-branch reverse scalar comparison cannot independently satisfy both quiet conditions with arbitrarily small errors. A third branch remains a possibility under the stipulated class, not a derived realized branch or a native trigger. Physical consequence remains NOT_DERIVED. Strongest new premise would be an independently observed inherited occurrence that relies on both cross relationships and the relevant admissible record access; compare stationary, silent, source-disturbing and global-only alternatives without supplying the missing consumer.

## 4. Exact checks and reproducibility

[Author checker](verify_reverse_error_witness.py) reconstructs W from its original five projector products and computes both crosses by explicit carrier partial trace. It verifies the odd trace, norm certificates by all principal minors, individual gradings and zero odd traces after projection, exact three-alternative and relaxed binary effects, nonprojective overlapping binary control, stationary null, simultaneous complex basis transport and embedding into seven record dimensions. [Frozen replay](REVERSE_ERROR_WITNESS_REPLAY.json): 299 deterministic exact checks, Python 3.12 / SymPy 1.14.0, two byte-identical replays, SHA256 ee4eaba7c528ccb3198aa3a10c0b5937f51e5576a66420b93bd5b8546f5216fa. No seeds, simulation, new campaign or optimization. These author checks do not prove the universal bound by enumeration; that follows from section 2. Independent review pending. Strongest mathematical falsifier: any admissible binary effect on this exact W with δ<1/6561 or a failed trace/compression inequality. Bounds not sharp; target, tensor cut, instrument, effect class and logical quiet/active definitions remain supplied. No new adoption or academic/empirical validation.
